# HKUSTDial/Caliber-9B

## Resumen

Caliber-9B es un modelo especializado en schema linking probabilístico para pipelines de text-to-SQL sobre bases de datos empresariales. Lo desarrolla HKUSTDial y se obtiene mediante ajuste fino completo de Qwen/Qwen3.5-9B (backbone de lenguaje y `lm_head`, 500 pasos, batch 32) sobre el dataset sintético HKUSTDial/Caliber-Synth, generado por reglas, sin etiquetas reales de empresas. Su función no es generar SQL, sino puntuar y ordenar tablas candidatas de un esquema con probabilidades calibradas en una sola pasada forward.

El modelo destaca por dos decisiones de diseño: un objetivo de entrenamiento que combina entropía cruzada, pérdida de Brier (lambda=2.0) y margen sobre negativos duros (lambda=0.15, tau_m=2.0), y una temperatura post-entrenamiento fijada en T*=1.1323 (almacenada en `cal_meta.json`). El readout permite puntuar hasta K=120 tablas candidatas en un único forward pass sin decodificación autorregresiva, lo que reduce la latencia frente a enfoques que generan la selección token a token.

Es relevante porque el schema linking es el cuello de botella habitual en text-to-SQL empresarial: esquemas con cientos de tablas hacen inviable pasar todo el esquema al generador de SQL. Caliber-9B aborda ese paso con puntuaciones calibradas (ECE y Brier medidos) y latencia de 3,05 s en un A800 con vLLM, lo que lo hace apto para integrarse como etapa previa a un generador de SQL en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-9B), ajuste fino completo de backbone y `lm_head` |
| Parametros totales | 9B (según nombre del modelo y base Qwen3.5-9B; recuento no verificado en la información disponible) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; repo de 18,8 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Caliber-9B parte de Qwen/Qwen3.5-9B, un transformer decoder-only, y aplica ajuste fino de todos los parámetros del backbone de lenguaje y de la cabeza `lm_head` durante 500 pasos con batch size 32. El entrenamiento se realiza exclusivamente sobre HKUSTDial/Caliber-Synth, un dataset de almacenes empresariales sintetizados por reglas, sin datos ni etiquetas de empresas reales.

La innovación principal está en el objetivo y en el readout. La pérdida combina entropía cruzada con una pérdida de Brier (lambda_Brier=2.0) para forzar calibración de probabilidades y una pérdida de margen sobre negativos duros (lambda_Margin=0.15, tau_m=2.0) para separar tablas relevantes de distractores difíciles. Tras el entrenamiento se aplica una temperatura T*=1.1323, guardada en `cal_meta.json`, que debe respetarse en inferencia para mantener la calibración. El readout de múltiples tablas (`caliber_readout.json`) puntúa hasta K=120 tablas candidatas en una sola pasada forward, sin generación autorregresiva, lo que permite obtener un ranking probabilístico completo con una única llamada al modelo.

## Capacidades

- Schema linking probabilístico multi-tabla: puntúa hasta K=120 tablas candidatas en un solo forward pass y devuelve probabilidades calibradas.
- Ranking con presupuesto: la librería `caliber` expone `link(question, schema, concepts, budget)` para seleccionar las top-k tablas según un presupuesto configurable.
- Calibración explícita: temperatura post-entrenamiento T*=1.1323 y métricas ECE/Brier reportadas, pensadas para umbrales y decisiones aguas abajo.
- Soporte de esquemas empresariales grandes: evaluado en bases con 301–539 tablas (Spider-Ent) y 328–439 tablas (BIRD-Ent).
- Integración con vLLM: servido como endpoint compatible con OpenAI (`vllm serve ... --enable-prefix-caching`), con `VLLMScorer` como cliente.
- Pipeline `image-text-to-text` declarado en Hugging Face, aunque la model card describe únicamente uso de texto (pregunta + esquema + conceptos); no se detallan capacidades de visión.
- Capacidades multilingües: solo inglés.
- Tool calling, agentes y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Schema linking previo a generación de SQL en almacenes empresariales: dado un esquema de cientos de tablas y una pregunta en lenguaje natural, Caliber-9B devuelve las top-k tablas relevantes con probabilidad calibrada, que se pasan al generador de SQL. Es adecuado porque puntúa hasta 120 tablas en un solo forward pass y mantiene latencias de segundos.
- Enrutamiento de consultas en asistentes de datos: usar las probabilidades calibradas para decidir si la pregunta es respondible con el esquema disponible (umbral sobre la probabilidad máxima) o debe derivarse a un humano.
- Recuperación de tablas en pipelines RAG sobre catálogos de datos: sustituir o complementar la búsqueda vectorial por un scorer semántico específico de esquemas, con ranking top-k controlado por `budget`.
- Selección de conceptos y columnas en entornos con esquemas ambiguos: combinado con la lista de `concepts` que acepta `CaliberLinker.link`, el modelo desambigua tablas con nombres similares usando la pregunta y los conceptos aportados.
- Evaluación y monitorización de calidad de schema linking: al estar calibrado (ECE ~0,07 en Spider-Ent), las probabilidades sirven para construir métricas de confianza y alertas cuando la confianza cae por debajo de un umbral.
- Despliegue en infraestructura de inferencia existente: al servirse con vLLM como endpoint compatible con OpenAI, se integra en stacks ya montados para otros modelos sin cambiar el cliente.
- Benchmarking interno de pipelines text-to-SQL: usar Full-Hit@5/@15 como métrica reproducible para comparar cambios en el generador de SQL o en el preprocesado del esquema.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre bases de datos de evaluación no vistas durante el entrenamiento:

| Benchmark | Full-Hit | Calibración | Latencia mediana (1xA800 vLLM) |
|---|---:|---|---:|
| Spider-Ent (@5, 301–539 tablas) | 96,84% | ECE: 0,070 | 3,05 s |
| BIRD-Ent (@5, 328–439 tablas) | 92,31% | Brier: 0,182 | No disponible |
| BEAVER (@15, MySQL real MIT/OpenStack) | 79,33% | No disponible | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo ocupa 18,8 GB en safetensors, lo que es coherente con pesos en fp16/bf16 de un modelo de ~9B; la VRAM real de inferencia no se detalla.
- GPU recomendadas: la model card reporta latencia medida en 1xA800 con vLLM; no se mencionan otras GPU.
- GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: vLLM (`vllm serve HKUSTDial/Caliber-9B --enable-prefix-caching --port 8000`), con cliente `VLLMScorer` de la librería `caliber`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 3,05 s en BEAVER con 1xA800 y vLLM; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliber-9B | 9B (base Qwen3.5-9B) | No disponible | Schema linking calibrado, single-forward multi-tabla | Apache 2.0 | Hugging Face, vLLM |
| Caliber-4B | No disponible | No disponible | Misma familia Caliber | No disponible en la información | Hugging Face |
| Caliber-27B | No disponible | No disponible | Misma familia Caliber | No disponible en la información | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | No disponible | Modelo base generalista | No disponible en la información | Hugging Face |

La model card enlaza Caliber-4B y Caliber-27B como parte de la misma familia, pero no aporta sus especificaciones ni sus resultados. No se dispone de comparativas con otros modelos de schema linking en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos generados por reglas (Caliber-Synth), sin etiquetas de empresas reales; el rendimiento puede degradarse ante esquemas reales con convenciones de nombres muy distintas a las sintéticas.
- Solo inglés: no hay soporte declarado para preguntas ni esquemas en otros idiomas.
- La calibración depende de usar la temperatura T*=1.1323 de `cal_meta.json`; servir el modelo con otra temperatura invalida las probabilidades calibradas y las métricas ECE/Brier reportadas.
- El modelo no genera SQL: es un scorer de schema linking; requiere un generador de SQL aguas abajo.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con esquemas o preguntas muy largos.
- No se reportan sesgos ni evaluaciones de robustez; al ser un modelo ajustado sobre datos sintéticos, el riesgo de alucinación se manifiesta como puntuaciones altas sobre tablas inexistentes o irrelevantes en esquemas atípicos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- El pipeline declarado en Hugging Face es `image-text-to-text`, pero la model card solo describe uso de texto; no hay evidencia de capacidades de visión.
- Sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HKUSTDial/Caliber-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/HKUSTDial/Caliber-Synth
- Código: https://github.com/HKUSTDial/Caliber
- Caliber-4B: https://huggingface.co/HKUSTDial/Caliber-4B
- Caliber-27B: https://huggingface.co/HKUSTDial/Caliber-27B
