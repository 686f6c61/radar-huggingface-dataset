# mxwashington/fda-recall-sorter-ettin-150m

## Resumen

El modelo `fda-recall-sorter-ettin-150m` es un clasificador de texto multi-etiqueta desarrollado por el usuario `mxwashington` (publicado tambien en Kaggle como `mwashington4/fda-recall-sorter-ettin-150m`) que ordena el texto del campo `Reason for Recall` de los retiros de alimentos de la FDA en siete etiquetas de peligro o causa: `allergen`, `pathogen`, `contamination`, `mislabeling`, `processing_failure`, `regulatory_violation` y `other`. Se presenta como una "research preview" y no debe emplearse para decisiones de seguridad alimentaria.

Tecnicamente se trata de un fine-tuning del encoder `jhu-clsp/ettin-encoder-150m` del Johns Hopkins University Center for Language and Speech Processing, un `ModernBertModel` con 149.014.272 parametros de backbone y 149.019.655 en total al incluir la cabeza lineal de 7 salidas. La arquitectura es encoder-only con pooling medio consciente de mascara, `Dropout(0.1)` y una capa `Linear(768, 7)`, entrenada con `BCEWithLogitsLoss` y umbral plano de 0.5 por etiqueta.

Su relevancia es doble: por un lado demuestra que un encoder pequeno (150M) puede alcanzar un Micro F1 de 0.9452 en una tarea de clasificacion de peligros alimentarios; por otro, es un caso de estudio metodologico sobre el uso de etiquetas sinteticas generadas por un LLM (Kimi K3.1 Pro) y de un test key asistido por modelos, con todas sus limitaciones declaradas de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ModernBertModel` (encoder-only) con pooling medio consciente de mascara, `Dropout(0.1)` y cabeza `Linear(768, 7)` |
| Parametros totales | 149.019.655 (149.014.272 de backbone + cabeza de 7 salidas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | `max_length=256` tokens en entrenamiento; contexto nativo del encoder base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (conserva `Copyright (c) 2025 Johns Hopkins University Center for Language and Speech Processing`) |
| Formato de pesos | safetensors (repo de 0.6 GB, libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un clasificador multi-etiqueta construido sobre el encoder `jhu-clsp/ettin-encoder-150m` (familia Ettin, basada en ModernBERT). El flujo es: tokens de entrada (hasta 256) -> `ModernBertModel` con `hidden_dim=768` -> pooling medio que ignora los tokens de relleno -> `Dropout(0.1)` -> `Linear(768, 7)` -> logits por etiqueta. La perdida es `BCEWithLogitsLoss`, lo que permite que varias etiquetas se activen simultaneamente. En inferencia se aplica un umbral plano de 0.5 a todas las etiquetas, con dos reglas post-hoc: la etiqueta `other` se suprime cuando cualquier etiqueta de peligro supera el umbral, y si ninguna lo supera se devuelve la etiqueta de mayor probabilidad como respaldo.

El entrenamiento uso 7.582 eventos de `FDARecall_train_v2.csv` (tras eliminar 73 eventos casi duplicados de la v1), con un split estratificado por etiquetas raras 90/10 que dejo 6.824 eventos de entrenamiento y 758 de validacion. Hiperparametros: AdamW con `lr=5e-5` y `weight_decay=0.01`, schedule coseno con 10% de warmup lineal, 6 epocas, batch de 32, `max_length=256`, autocast `bf16` con pesos maestros en FP32 y semilla `20261203`. Se ejecuto en una NVIDIA L4 en Modal durante 209,19 segundos de GPU (3,49 minutos), unas 3,2 veces mas rapido que el modelo comparador EmbeddingGemma 2 (271M). Un aspecto metodologico central es que las etiquetas de entrenamiento fueron generadas por el LLM `kimi-k3.1-pro` (no por anotadores humanos), y que varias reglas de etiquetado se redefinieron despues de inspeccionar los fallos del test, sin reentrenar el modelo (deriva de reglas entre las sentencias 8 y 16).

## Capacidades

- Clasificacion de texto multi-etiqueta en siete categorias de peligro o causa en retiradas de alimentos de la FDA.
- Deteccion de alergenos no declarados (p. ej. cacahuetes) a partir del texto de motivo de retirada.
- Deteccion de patogenos (p. ej. *Listeria monocytogenes*, *Salmonella*).
- Deteccion de contaminacion fisica o quimica (plasticos, cuerpos extranos).
- Deteccion de errores de etiquetado (`mislabeling`).
- Deteccion de fallos de procesamiento (`processing_failure`, p. ej. proceso no registrado o subprocesado).
- Deteccion de infracciones regulatorias (`regulatory_violation`).
- Etiqueta de respaldo `other` para casos que no encajan en las categorias anteriores.
- Salida de probabilidades por etiqueta, lo que permite umbrales alternativos o ranking.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un clasificador puro de texto en ingles.

## Casos de uso

- Triaje automatizado de retiradas en un sistema de gestion de calidad: el modelo clasifica el campo `Reason for Recall` en milisegundos y permite enrutar cada caso al equipo adecuado (alergenos al equipo de etiquetado, patogenos a microbiologia, etc.).
- Enriquecimiento de bases de datos historicas de retiradas de la FDA: procesar lotes de registros para anadir etiquetas de peligro y habilitar analitica agregada por categoria y por ano.
- Monitorizacion de alertas regulatorias en tiempo real: un pipeline que consume feeds de la FDA y clasifica cada nueva entrada para disparar notificaciones segmentadas por tipo de peligro.
- Investigacion en seguridad alimentaria: analisis de tendencias de causas de retirada por categoria de producto o por fabricante, usando las probabilidades por etiqueta como variable continua.
- Filtrado previo en pipelines de anotacion humana: el modelo pre-etiqueta los casos y los anotadores solo revisan los de baja confianza, reduciendo el coste de anotacion.
- Baseline ligero para experimentos de clasificacion de peligros: al ser un encoder de 150M y MIT, sirve como referencia reproducible frente a modelos mayores (EmbeddingGemma 2) o LLMs generativos.
- Clasificacion en entornos con recursos limitados: su tamano permite ejecutarlo en CPU o en GPUs de consumo para lotes pequenos o prototipos.

## Benchmarks y rendimiento

Evaluacion final sobre el test key v6 (`FDARecall_test_labeled_v6.csv`, 500 eventos, nunca usado en entrenamiento ni en seleccion de umbral), umbral plano de 0.5:

| Etiqueta / metrica | Soporte test | Precision | Recall | F1 (Ettin 150M) | F1 profesor `kimi-k3.1-pro` |
|---|---:|---:|---:|---:|---:|
| `allergen` | 196 | 0.9608 | 1.0000 | 0.9800 | 0.9949 |
| `pathogen` | 160 | 0.9688 | 0.9688 | 0.9688 | 0.9907 |
| `contamination` | 84 | 0.9310 | 0.9643 | 0.9474 | 0.9882 |
| `mislabeling` | 48 | 0.9000 | 0.7500 | 0.8182 | 0.8989 |
| `processing_failure` | 12 | 0.8000 | 0.6667 | 0.7273 | 0.9565 |
| `regulatory_violation` | 11 | 1.0000 | 0.7273 | 0.8421 | 1.0000 |
| `other` | 10 | 0.7273 | 0.8000 | 0.7619 | 0.8889 |
| **Micro F1** | **521** | **0.9462** | **0.9443** | **0.9452** | **0.9817** |
| **Macro F1** | | | | **0.8637** | **0.9597** |
| **Exact Match** | **500** | | | **465/500 (93.0%)** | **486/500 (97.2%)** |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es generativo sino un clasificador especifico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (149M parametros, ~0,6 GB de pesos), y unos 0,3 GB en FP16/BF16. El repo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se entreno en una NVIDIA L4 y se verifico la inferencia en CPU (Modal CPU).
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU o CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (libreria de referencia), servidores de inferencia compatibles con `text-classification` (endpoints compatibles), y potencialmente `text-embeddings-inference`/`vLLM` no aplican de forma estandar al ser un clasificador; llama.cpp requeriria conversion a GGUF no documentada.
- Latencia y throughput: no se publican cifras de latencia por peticion; se conoce el coste de entrenamiento (209,19 s de GPU en L4) y que el entrenamiento fue 3,2x mas rapido que EmbeddingGemma 2. El paso de inferencia es de un unico forward pass sobre hasta 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Micro F1 (test v6) | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| `fda-recall-sorter-ettin-150m` | 149M | 256 (entrenamiento) | Clasificacion multi-etiqueta FDA | 0.9452 | MIT | Hugging Face + Kaggle |
| EmbeddingGemma 2 (modelo comparador) | 271M | no disponible | Clasificacion multi-etiqueta FDA | no disponible en la ficha | no disponible | no disponible |
| `kimi-k3.1-pro` (profesor, LLM) | no disponible | no disponible | Etiquetado generativo | 0.9817 | no disponible | DigitalOcean Serverless Inference |

La comparacion directa con EmbeddingGemma 2 se menciona en la model card en terminos de velocidad de entrenamiento (3,2x mas rapido el Ettin), pero no se aportan sus metricas F1 en el test v6. El profesor `kimi-k3.1-pro` supera al clasificador en todas las etiquetas, lo que es esperable al ser un LLM de mayor capacidad y la fuente de las etiquetas de entrenamiento.

## Limitaciones y advertencias

- Etiquetas de entrenamiento sinteticas: los 7.582 eventos de entrenamiento fueron etiquetados por `kimi-k3.1-pro`, no por personas, lo que introduce sesgos y errores sistematicos del profesor en el modelo alumno.
- Test key asistido por modelos: el test key de 500 eventos fue etiquetado por GPT Astra y revisado por Claude, con 37 de 500 eventos aun marcados como `unsure=true`; los casos dificiles los resolvio Marcus.
- Deriva de reglas sin reentrenar: varias reglas de etiquetado se reescribieron despues de inspeccionar los fallos del test, pero el modelo se entreno con las reglas anteriores (sentencias 8 a 16), por lo que su comportamiento no refleja las reglas finales.
- Alta varianza en etiquetas raras: `processing_failure` (12 ejemplos), `regulatory_violation` (11) y `other` (10) tienen muy poco soporte en test, por lo que sus F1 pueden variar notablemente con pocos eventos.
- No apto para decisiones de seguridad alimentaria: la model card lo declara explicitamente como research preview, no valido para determinaciones de cumplimiento ni alertas publicas de retirada.
- Solo ingles: no soporta otros idiomas, lo que limita su uso en retiradas de agencias no angloparlantes.
- Riesgo de alucinacion de etiquetas: al ser un clasificador, el riesgo se manifiesta como falsos positivos o negativos, especialmente en las clases minoritarias y en textos ambiguos.
- Licencia MIT permisiva: permite uso comercial, pero el aviso de copyright de JHU debe conservarse; no obstante, el uso comercial en contexto de seguridad alimentaria queda desaconsejado por la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/mxwashington/fda-recall-sorter-ettin-150m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Modelo en Kaggle: https://www.kaggle.com/models/mwashington4/fda-recall-sorter-ettin-150m
- Repositorio del modelo base (JHU CLSP): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
