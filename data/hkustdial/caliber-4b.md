# HKUSTDial/Caliber-4B

## Resumen

Caliber-4B es un modelo especializado en schema linking para bases de datos empresariales, desarrollado por HKUSTDial como parte del proyecto Caliber (Scalable Probabilistic Schema Linking for Enterprise Text-to-SQL). Se trata de un fine-tuning completo (language backbone y `lm_head`) de Qwen/Qwen3.5-4B entrenado exclusivamente sobre esquemas sinteticos generados por reglas (`HKUSTDial/Caliber-Synth`), sin etiquetas de bases de datos empresariales reales. Su proposito es puntuar hasta K=120 tablas candidatas en un unico forward pass, sin decodificacion autoregresiva, produciendo probabilidades calibradas para seleccionar las tablas relevantes ante una consulta en lenguaje natural.

El modelo resuelve un cuello de botella concreto en pipelines Text-to-SQL sobre almacenes de datos con cientos de tablas: identificar que tablas son relevantes antes de generar la consulta SQL. Frente a enfoques basados en recuperacion lexica o en generacion autoregresiva, Caliber-4B ofrece un readout multi-tabla en un solo paso y calibracion post-entrenamiento con temperatura T*=1.0583, lo que permite integrar las puntuaciones en un marco probabilistico con presupuesto de seleccion (budget).

Su relevancia actual radica en la combinacion de tamano contenido (4B parametros, desplegable en una unica GPU A800 con vLLM), licencia Apache 2.0 y resultados reportados en benchmarks empresariales no vistos durante el entrenamiento (Spider-Ent, BIRD-Ent y BEAVER), con una latencia mediana de 2.04 s en BEAVER sobre 1xA800 con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-4B), fine-tuning completo de backbone y `lm_head` |
| Parametros totales | 4B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 10.4 GB) |

## Arquitectura y entrenamiento

Caliber-4B parte de Qwen/Qwen3.5-4B, un transformer decoder-only, y aplica un fine-tuning de parametros completos sobre el backbone de lenguaje y la cabeza `lm_head` durante 500 pasos con batch size 32. El entrenamiento se realiza exclusivamente sobre `HKUSTDial/Caliber-Synth`, un dataset de almacenes empresariales sintetizados mediante reglas, sin ninguna etiqueta procedente de bases de datos empresariales reales.

La innovacion principal es el objetivo de entrenamiento y el mecanismo de lectura. La funcion de perdida combina Cross-Entropy con Brier Loss (lambda_Brier = 2.0) y Hard-Negative Margin Loss (lambda_Margin = 0.15, tau_m = 2.0), disenada para producir probabilidades calibradas y separar tablas relevantes de negativos dificiles. Tras el entrenamiento se aplica una temperatura post-entrenamiento T* = 1.0583, almacenada en `cal_meta.json`. El modelo incorpora un readout multi-tabla de un solo forward pass (`caliber_readout.json`) que puntua hasta K=120 tablas candidatas sin decodificacion autoregresiva, lo que reduce drasticamente la latencia frente a esquemas generativos.

## Capacidades

- Schema linking para Text-to-SQL: puntuacion de relevancia de tablas candidatas (hasta K=120) ante una pregunta en lenguaje natural y un esquema de base de datos.
- Probabilidades calibradas: salidas calibradas mediante Brier Loss y temperatura post-entrenamiento, aptas para umbrales y presupuestos de seleccion (budget).
- Readout multi-tabla en un unico forward pass, sin generacion autoregresiva.
- Integracion con vLLM mediante prefijo caching y con la libreria `caliber` (`CaliberLinker`, `VLLMScorer`).
- Soporte de pipeline `image-text-to-text` declarado en los metadatos de Hugging Face, aunque la model card no documenta capacidades de vision.
- Capacidades multilingues: solo ingles.
- Tool calling / function calling: no documentado.
- Modo thinking o razonamiento explicito: no documentado.

## Casos de uso

- Schema linking en pipelines Text-to-SQL empresariales: dado un esquema con cientos de tablas (301-539 en Spider-Ent), el modelo puntua las candidatas en un solo forward pass y permite seleccionar un subconjunto con presupuesto (budget) antes de invocar al generador de SQL, reduciendo el contexto y los errores de tabla.
- Generacion de SQL asistida en almacenes de datos grandes: el subconjunto de tablas seleccionado por Caliber-4B se pasa como contexto al modelo generador, mejorando la precision de la consulta final en entornos con esquemas extensos.
- Enrutamiento de consultas en asistentes de datos: las probabilidades calibradas permiten decidir si la confianza del schema linking es suficiente para responder automaticamente o si conviene escalar a revision humana.
- Integracion en agentes de analitica de datos: el modelo actua como primer paso de un agente multi-paso que enlaza esquema, genera SQL y valida resultados, con latencias de ~2 s por consulta en BEAVER sobre 1xA800.
- Evaluacion y monitorizacion de calidad de esquemas: las puntuaciones calibradas (ECE ~0.07-0.08, Brier ~0.18) sirven para detectar consultas ambiguas o esquemas mal documentados en produccion.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B con licencia Apache 2.0, puede servirse en una unica GPU A800 con vLLM y prefix caching, adecuado para equipos que no pueden desplegar modelos de 27B o mayores.
- Investigacion en calibracion probabilistica: el modelo y su dataset sintetico permiten estudiar tecnicas de calibracion (Brier, temperature scaling) en tareas de recuperacion estructurada.

## Benchmarks y rendimiento

| Benchmark | Full-Hit | Calibracion | Latencia mediana (1xA800 vLLM) |
|---|---|---|---|
| Spider-Ent (@5, 301-539 tablas) | 96.84% | ECE: 0.069 / 0.080 | 2.04 s |
| BIRD-Ent (@5, 328-439 tablas) | 90.16% | Brier: 0.183 / 0.182 | No disponible |
| BEAVER (@15, MySQL real MIT/OpenStack) | 75.77% | No disponible | No disponible |

Los resultados corresponden a bases de datos de evaluacion no vistas durante el entrenamiento, segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo pesa 10.4 GB en safetensors (probablemente precision bf16/fp16 para 4B parametros, aunque el autor no lo confirma).
- GPU recomendadas: A800 para el despliegue de referencia con vLLM (latencia mediana de 2.04 s en BEAVER).
- Cabe en GPU consumer: no confirmado por el autor; por tamano de pesos (10.4 GB) seria compatible con GPUs de 16-24 GB en precision completa, pero no hay dato oficial.
- Opciones de despliegue: vLLM (`vllm serve HKUSTDial/Caliber-4B --enable-prefix-caching --port 8000`) y libreria `caliber` (`pip install git+https://github.com/HKUSTDial/Caliber.git`).
- Latencia y throughput: latencia mediana de 2.04 s en BEAVER sobre 1xA800 con vLLM; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliber-4B | 4B | No disponible | Schema linking calibrado, readout multi-tabla | Apache 2.0 | Hugging Face |
| Caliber-9B | 9B | No disponible | Schema linking calibrado (misma familia) | No disponible en la informacion | Hugging Face |
| Caliber-27B | 27B | No disponible | Schema linking calibrado (misma familia) | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo base generalista | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (`Caliber-Synth`) generados por reglas; el rendimiento en esquemas empresariales reales puede degradarse respecto a los benchmarks reportados (BEAVER, con MySQL real, obtiene 75.77% frente a 90-96% en Spider-Ent y BIRD-Ent).
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La longitud de contexto no esta documentada, lo que dificulta planificar el despliegue en esquemas muy extensos.
- El pipeline declarado es `image-text-to-text`, pero la model card no describe capacidades de vision; conviene verificar antes de asumir soporte multimodal.
- Riesgo de alucinacion en la puntuacion de tablas: las probabilidades calibradas mitigan pero no eliminan la seleccion erronea de tablas, especialmente con negativos dificiles.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de los benchmarks citados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe revisarse.
- El recuento de parametros (4B) no esta verificado por Hugging Face; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Modelo recien publicado (0 descargas, 0 likes en el momento de la consulta): no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HKUSTDial/Caliber-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/HKUSTDial/Caliber-Synth
- Codigo: https://github.com/HKUSTDial/Caliber
- Familia de modelos: https://huggingface.co/HKUSTDial/Caliber-9B y https://huggingface.co/HKUSTDial/Caliber-27B
