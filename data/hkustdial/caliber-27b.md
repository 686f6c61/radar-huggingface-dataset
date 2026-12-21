# HKUSTDial/Caliber-27B

## Resumen

Caliber-27B es un modelo especializado en schema linking para text-to-SQL empresarial, desarrollado por HKUSTDial como parte del proyecto Caliber (Scalable Probabilistic Schema Linking for Enterprise Text-to-SQL). Se obtiene mediante fine-tuning completo de Qwen/Qwen3.5-27B (backbone de lenguaje y `lm_head`, 500 pasos, batch 32) exclusivamente sobre datos sinteticos generados por reglas (HKUSTDial/Caliber-Synth), sin etiquetas reales de bases de datos empresariales.

Su funcion principal no es generar SQL, sino puntuar y seleccionar tablas candidatas de esquemas grandes (hasta 539 tablas en los benchmarks reportados) en un unico forward pass, devolviendo probabilidades calibradas. El modelo aplica una temperatura post-entrenamiento de 1.1329 y una lectura multi-tabla de hasta K=120 candidatas sin decodificacion autoregresiva, lo que reduce drasticamente la latencia frente a enfoques autoregresivos.

Es relevante porque aborda un cuello de botella real en pipelines text-to-SQL sobre almacenes de datos empresariales: la seleccion fiable de tablas relevantes cuando el esquema contiene cientos de tablas. Su licencia Apache 2.0 y su integracion con vLLM y la libreria `caliber` facilitan su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-27B, backbone de lenguaje + `lm_head`) |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Caliber-27B parte de Qwen/Qwen3.5-27B y realiza un fine-tuning completo (full-parameter) del backbone de lenguaje y de la cabeza `lm_head` durante 500 pasos con batch size 32. El objetivo de entrenamiento combina tres terminos: entropia cruzada, perdida de Brier con lambda=2.0 y una perdida de margen sobre negativos duros con lambda=0.15 y tau_m=2.0. Este diseno busca que las probabilidades de relevancia de tablas esten calibradas, no solo bien ordenadas.

La innovacion principal es la lectura multi-tabla en un unico forward pass: el modelo puntua hasta K=120 tablas candidatas simultaneamente sin decodificacion autoregresiva, mediante el fichero `caliber_readout.json` incluido en el repositorio. Tras el entrenamiento se aplica una temperatura de calibracion T*=1.1329, almacenada en `cal_meta.json`. Los datos de entrenamiento provienen integramente de HKUSTDial/Caliber-Synth, un dataset sintetico generado por reglas a partir de almacenes empresariales simulados, sin utilizar etiquetas de bases de datos reales.

## Capacidades

- Schema linking multi-tabla: puntuacion de hasta 120 tablas candidatas en un solo forward pass.
- Probabilidades calibradas: salidas adecuadas para umbrales y decisiones de presupuesto (budget) en pipelines de seleccion.
- Text-to-SQL como soporte: el modelo se integra en pipelines text-to-SQL, aunque su tarea directa es la seleccion de esquema, no la generacion de SQL.
- Razonamiento sobre esquemas empresariales de gran escala (cientos de tablas).
- Soporte de conceptos: la API `CaliberLinker.link` acepta `question`, `schema`, `concepts` y `budget`.
- Capacidad multimodal heredada: el pipeline declarado es image-text-to-text (propiedad del modelo base Qwen3.5-27B), aunque el uso documentado es textual.
- Integracion con vLLM mediante `VLLMScorer` y soporte de prefix caching.
- No se documenta soporte explicito de tool calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Seleccion de tablas en text-to-SQL empresarial: dado un esquema con cientos de tablas y una pregunta en lenguaje natural, el modelo devuelve las tablas mas probables con probabilidades calibradas, permitiendo fijar un presupuesto (budget) de tablas antes de pasar a un generador de SQL.
- Pipelines de analitica conversacional sobre almacenes de datos: integrado via `caliber` y vLLM, permite que un asistente de BI identifique las tablas relevantes en milisegundos a segundos (latencia mediana reportada de 9.46 s en BEAVER con 1xA800) y reduzca el contexto enviado al generador.
- Enrutamiento de consultas en plataformas multi-dominio: con esquemas de 300-500 tablas (como en Spider-Ent y BIRD-Ent), el modelo acota el espacio de busqueda antes de la generacion, mejorando la precision del pipeline completo.
- Automatizacion de informes sobre bases de datos MySQL reales: el benchmark BEAVER (bases MIT/OpenStack MySQL) demuestra uso sobre esquemas reales con un full-hit del 88.60% a @15.
- Sistemas de preguntas y respuestas sobre datos corporativos: el modelo actua como primera etapa de un pipeline RAG sobre metadatos, seleccionando tablas y conceptos antes de recuperar datos o generar consultas.
- Evaluacion y monitorizacion de pipelines text-to-SQL: las probabilidades calibradas (ECE 0.096/0.108, Brier 0.162/0.170) permiten umbralizar la confianza y derivar consultas ambiguas a revision humana.
- Investigacion en schema linking probabilistico: el modelo y su dataset sintetico sirven como linea base reproducible para experimentos de calibracion y seleccion de esquema.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Spider-Ent (@5, 301-539 tablas) | Full-Hit | 98.01% |
| Spider-Ent | ECE (BIRD-Ent / BEAVER) | 0.096 / 0.108 |
| Spider-Ent | Latencia mediana BEAVER (1xA800, vLLM) | 9.46 s |
| BIRD-Ent (@5, 328-439 tablas) | Full-Hit | 95.24% |
| BIRD-Ent | Brier (BIRD-Ent / BEAVER) | 0.162 / 0.170 |
| BEAVER (@15, MySQL real MIT/OpenStack) | Full-Hit | 88.60% |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 54.7 GB en safetensors, lo que orienta a un despliegue en precision completa o semi-precision sobre GPU de gran memoria.
- GPU recomendadas: el autor reporta latencia mediana de 9.46 s en BEAVER con 1xA800 y vLLM; no se documentan otras GPU.
- Cabe en GPU consumer: no disponible; por el tamano del modelo (27B) y el repositorio de 54.7 GB, no es esperable en GPU consumer de 24 GB sin cuantizacion, y no se documentan recetas de cuantizacion.
- Opciones de despliegue: vLLM (documentado, con `--enable-prefix-caching`), transformers; la libreria `caliber` proporciona `VLLMScorer` y `CaliberLinker`.
- Latencia y throughput: latencia mediana de 9.46 s en BEAVER con 1xA800 y vLLM; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliber-27B | 27B | no disponible | Schema linking calibrado (single-forward, K=120) | Apache 2.0 | Hugging Face, vLLM, `caliber` |
| Caliber-9B | 9B | no disponible | Schema linking calibrado (misma familia) | Apache 2.0 | Hugging Face |
| Caliber-4B | 4B | no disponible | Schema linking calibrado (misma familia) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-27B | 27B | no disponible | Modelo base generalista | no disponible en la informacion | Hugging Face |

La comparativa se limita a la familia Caliber y al modelo base, ya que no se proporcionan datos de benchmarks de alternativas externas.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (Caliber-Synth) sin etiquetas reales de bases de datos empresariales; el rendimiento en esquemas reales puede diferir del sintetico, aunque se reportan resultados en BEAVER con MySQL real.
- Solo soporta ingles (language: en); no se documenta cobertura multilingue.
- La tarea es schema linking, no generacion de SQL; usarlo como generador de SQL no es su proposito documentado.
- Longitud de contexto no documentada; esquemas muy grandes pueden requerir troceado o presupuesto de candidatas.
- Riesgo de alucinacion en la puntuacion de tablas no evaluado en la informacion disponible.
- Las probabilidades calibradas dependen de aplicar la temperatura T*=1.1329 de `cal_meta.json`; omitirla invalida la calibracion.
- El recuento de parametros (27B) proviene del nombre del modelo y no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del dataset sintetico.
- No se documentan soporte de tool calling, agentes ni modo thinking; no asumirlos en produccion sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HKUSTDial/Caliber-27B
- Codigo: https://github.com/HKUSTDial/Caliber
- Dataset: https://huggingface.co/datasets/HKUSTDial/Caliber-Synth
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Caliber-4B: https://huggingface.co/HKUSTDial/Caliber-4B
- Caliber-9B: https://huggingface.co/HKUSTDial/Caliber-9B
