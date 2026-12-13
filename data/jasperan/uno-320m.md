# jasperan/uno-320m

## Resumen

uno-320m es un modelo de clasificación probabilística de decisiones tipadas desarrollado por jasperan como proyecto independiente. No es un modelo generativo: dado un estado (texto que describe una situación, típicamente el contexto de un agente) y una o varias preguntas con opciones definidas por el llamante, devuelve en una sola pasada hacia delante una probabilidad calibrada para cada opción. Se enmarca en la categoría de modelos "System One" o de decisión rápida, pensados para insertarse en bucles de agentes como compuerta probabilística.

El modelo parte del backbone `jhu-clsp/mmBERT-base` (MIT), al que se le ha practicado un ajuste fino completo y se le ha añadido una cabeza de decisión con marcadores de opción entrenada desde cero. Cuenta con 307.533.313 parámetros reales en safetensors (el autor lo describe como ~322M) y una ventana de contexto limitada a 512 tokens. Soporta inglés y español, y está enfocado a decisiones de memoria de agente (almacenar, actualizar, olvidar, recuperar, ignorar), control de agente (continuar, observar, escalar, parar), enrutamiento y triaje de flujos de trabajo.

Su relevancia radica en que ofrece una alternativa determinista y calibrada a usar un LLM generativo para decisiones binarias o de elección múltiple dentro de pipelines de agentes: menor latencia, menor coste y probabilidades explícitas sobre las que aplicar umbrales. Publica métricas de calibración (ECE 0.033 en test interno) y resultados en un conjunto externo de decisiones tipadas (0.759 de accuracy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone `jhu-clsp/mmBERT-base`) con cabeza de decisión de marcadores de opción entrenada desde cero |
| Parametros totales | 307.533.313 (safetensors); el autor indica ~322M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite declarado en limitaciones) |
| Tipos de cuantizacion | Exportación ONNX en fp16 incluida (`model_fp16.onnx`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés y español |
| Licencia | Apache-2.0 (backbone mmBERT-small MIT; licencias del dataset por fuente) |
| Formato de pesos | safetensors, PyTorch, ONNX (fp16) |

## Arquitectura y entrenamiento

El modelo reutiliza un encoder transformer `jhu-clsp/mmBERT-base` completamente ajustado y le añade una cabeza de decisión propia basada en marcadores de opción. Soporta tres tipos de pregunta: `noul` (probabilidad binaria de "sí"), `choice` (distribución sobre un conjunto de opciones) y `score` (distribución ordinal más nivel esperado). La inferencia se realiza en una única pasada hacia delante por decisión, sin generación de texto, y el orden de las opciones se aleatoriza durante el entrenamiento para evitar sesgos posicionales.

El entrenamiento se realizó sobre el split de train del dataset `jasperan/uno-decisions` (101.957 decisiones, incluyendo enriquecimiento v2) con entropía cruzada suave contra distribuciones de probabilidad gold, 5 épocas con early stopping (mejor época: 2). Posteriormente se aplicó un ajuste fino estilo RLCD con funciones de scoring propias (Brier, log score, ranked probability score) anclado por KL al checkpoint de SFT, 1 época seleccionada en validación. Las temperaturas de escalado por tipo de pregunta se ajustaron únicamente en el split de calibración. Se incluye un export ONNX fp16 con una diferencia máxima de probabilidad de 0.0003 respecto al modelo PyTorch.

## Capacidades

- Clasificación probabilística de decisiones tipadas: devuelve una probabilidad calibrada por opción en una sola pasada.
- Tres tipos de pregunta: `noul` (binaria), `choice` (distribución sobre opciones) y `score` (ordinal con nivel esperado).
- Decisiones de memoria de agente: store, update, forget, retrieve, ignore.
- Control de agente: continue, observe, escalate, stop, needs-review, riesgo y urgencia.
- Enrutamiento de intenciones y triaje de flujos de trabajo.
- Multilingüe inglés y español, incluyendo ejemplos con code-switching EN/ES.
- Robustez a permutación de opciones (91,8% de acuerdo en argmax, |Δp| medio 0.026 en 800 filas de validación).
- Resistencia a inyección de prompt en el estado (un intento de inyección no alteró una decisión de forget, que se mantuvo en 0.90).
- No genera texto, no hace tool calling ni razonamiento multi-paso; es una compuerta probabilística.

## Casos de uso

- Memoria de agentes conversacionales: decidir si una información debe almacenarse, actualizarse o descartarse antes de escribir en la memoria a largo plazo, usando la probabilidad calibrada para fijar umbrales conservadores.
- Enrutamiento de intenciones en asistentes: clasificar la consulta del usuario entre un conjunto cerrado de herramientas o flujos con una distribución de probabilidad explícita, sin coste de generación.
- Triaje de riesgo y urgencia: puntuar `score` ordinal para priorizar tickets o alertas, aprovechando el nivel esperado que devuelve el modelo.
- Control de bucles de agente: decidir entre continuar, observar, escalar o parar en cada iteración, con latencia de ~21 ms por decisión en GPU A10.
- Filtrado previo a revisión humana en acciones irreversibles: usar la probabilidad como señal de escalado cuando cae por debajo de un umbral configurable.
- Procesamiento por lotes de decisiones: con ~2,7 ms por decisión en lotes de 32 en A10, apto para clasificar grandes volúmenes de estados estructurados en pipelines offline.
- Soporte bilingüe en operaciones con usuarios hispanohablantes: decisiones de memoria e intención en español con calidad cercana al inglés (0.733 frente a 0.764 en test).

## Benchmarks y rendimiento

| Eval | n | Accuracy | Brier | ECE |
|---|---:|---:|---:|---:|
| uno-decisions test | 6.976 | 0.754 | 0.333 | 0.033 |
| uno-decisions validation | 6.218 | 0.768 | 0.309 | 0.045 |
| LocalLLaMA typed-decisions test (externo, nunca entrenado) | 2.000 | 0.759 | 0.341 | 0.060 |

Desglose en test: inglés 0.764 (n=4.630), español 0.733 (n=2.346). Por tipo: choice 0.767, noul 0.796, score 0.700. La versión v1 obtuvo 0.712 en test y 0.744 en el conjunto externo; el enriquecimiento v2 y la pasada RLCD explican la mejora (SFT-only v2: 0.740 / 0.735). El autor compara con el especialista Laya de 421M (0.766 en flujos typed-decisions) y con su hermano `uno-150m` (0.759), señalando que las definiciones de métrica pueden diferir y que Laya no se ejecutó localmente.

Latencia declarada: ~21 ms por decisión individual en GPU A10, ~2,7 ms en lote de 32; ~26 ms por decisión en CPU con 8 hilos bajo carga moderada.

## Requisitos de hardware

- VRAM estimada: el modelo tiene ~307M parámetros; en fp32 requiere aproximadamente 1,2 GB de pesos, en fp16 unos 0,6 GB. Con overhead de activaciones y runtime, cabe holgadamente en GPUs de consumo.
- GPU recomendadas: A10 (referencia de latencia del autor), cualquier RTX 30/40 series, T4, L4, A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM; también es viable en CPU (26 ms por decisión con 8 hilos).
- Opciones de despliegue: PyTorch con `transformers` + `safetensors` (scripts `uno_model.py` e `inference.py` incluidos en el repo), export ONNX fp16 (aplicando las temperaturas de `config.json` a los logits). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el modelo no es generativo).
- Latencia y throughput: ~21 ms/decisión en A10 individual, ~2,7 ms/decisión en lote de 32; ~26 ms/decisión en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (typed-decisions) | Idiomas | Licencia |
|---|---:|---|---|---|---|
| uno-320m | ~307M | 512 | 0.759 (externo) | EN, ES | Apache-2.0 |
| uno-150m (mismo autor) | ~150M | no disponible | 0.759 (externo) | EN, ES | no disponible en la informacion |
| Laya (especialista typed-decisions, Convai) | 421M | no disponible | 0.766 (publicado por el autor de Laya) | no disponible | no disponible en la informacion |
| jhu-clsp/mmBERT-base (backbone) | ~307M | no disponible | no aplica (no es especialista en decisiones) | multilingüe | MIT |

Nota: la comparación con Laya procede de la model card de uno-320m; el autor advierte que las definiciones de métrica pueden diferir y que no ejecutó Laya localmente.

## Limitaciones y advertencias

- Entrenado mayoritariamente con estados sintéticos o estructurados: se espera degradación con prosa real desordenada, documentos largos (tope de 512 tokens) y dominios fuera de operaciones de agente, enrutamiento de intención/herramientas y los flujos del entrenamiento.
- Fuentes de test más débiles: supply-chain 0.40, healthcare claims 0.49, procedural 0.57, SOC disposition 0.56; algunas etiquetas del harness son solo resultados débilmente predecibles desde los campos visibles.
- Calibración buena en distribución (ECE 0.033 en test) pero peor en externo (0.060): conviene reajustar temperaturas con decisiones etiquetadas propias antes de usar las probabilidades como compuerta de acciones irreversibles.
- El español es más fuerte en decisiones de memoria e intención; los estados estilo harness en español con valores de campo en inglés también están representados en el entrenamiento.
- No es un chatbot general, ni un guardrail de seguridad, ni sustituye la revisión humana en acciones irreversibles.
- Licencia Apache-2.0 para el modelo; las licencias de los datos de entrenamiento son por fuente según la dataset card, lo que puede condicionar el uso comercial de derivados.
- Sin descargas ni likes en el momento de la consulta (modelo recién publicado), lo que limita la validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/uno-320m
- Dataset de entrenamiento: https://huggingface.co/datasets/jasperan/uno-decisions
- Modelo hermano: https://huggingface.co/jasperan/uno-150m
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-base
