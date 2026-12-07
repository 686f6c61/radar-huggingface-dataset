# Jundot/clef-flash-oQ3e

## Resumen

clef-flash-oQ3e es una cuantizacion mixta en formato MLX del modelo Cloudflare/clef-flash, un modelo de decision de 9B derivado por post-entrenamiento de Qwen/Qwen3.5-9B. A diferencia de un modelo generativo convencional, clef-flash convierte un estado y un esquema de preguntas tipadas en decisiones, devolviendo una probabilidad para cada opcion permitida de cada pregunta en un unico forward pass. Esta version la publica el usuario Jundot dentro del ecosistema oMLX, una herramienta de cuantizacion mixta orientada a Apple Silicon.

El checkpoint conserva los tres componentes del modelo original: el backbone de lenguaje Qwen3.5-9B (8.954B parametros logicos), el codificador de vision (0.456B) y la cabeza de esquema conjunta (joint schema head, 0.122B), que se copia sin modificar desde el modelo fuente. El pipeline declarado es image-text-to-text, lo que confirma el soporte de entradas multimodales.

La relevancia de esta ficha radica en que comprime un modelo de 9.532B parametros logicos en 5.108 GiB de almacenamiento con una media efectiva de 4.603 bits por peso, manteniendo precision adaptativa por capas. Esta pensada para servir el modelo en hardware Apple mediante MLX y el endpoint `POST /v1/systemone` de oMLX, no para despliegues CUDA convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5-9B + codificador de vision + joint schema head) |
| Parametros totales | 9.409.813.744 (safetensors); 9.532B logicos segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ3e: affine 3/4/5/6/8 bits con grupo 64 y BF16 para capas sensibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 5.5 GB) |

## Arquitectura y entrenamiento

El modelo fuente es un transformer multimodal basado en Qwen3.5-9B, con un backbone de lenguaje de 8.954B parametros, un codificador de vision de 0.456B y una cabeza de esquema conjunta de 0.122B que produce distribuciones de probabilidad sobre opciones tipadas. La innovacion funcional es el joint schema head: en lugar de generar texto libre, el modelo evalua simultaneamente todas las preguntas de un esquema y asigna una probabilidad a cada opcion permitida en una sola pasada, lo que lo convierte en un modelo de decision estructurada.

Esta version no reentrena el modelo: aplica cuantizacion mixta oQ3e con oMLX 0.8.0. El algoritmo asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (128 muestras x 512 tokens) y un reajuste ponderado de escala y sesgo por minimos cuadrados. El resultado es una distribucion de 6.604B pesos en 3 bits (69,3%), 1.483B en 4 bits (15,6%), 0.811B en 5 bits (8,5%), 0.050B en 6 bits, 0.005B en 8 bits y 0.579B en BF16 (6,1%). La media efectiva es de 3.868 bits/peso para el backbone de lenguaje y 4.603 bits/peso para el checkpoint completo. La model card indica que la revision del 19 de noviembre de 2026 re-cuantiza con un redondeo oQe refinado que reduce el error al mismo tamano y velocidad. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Decision estructurada: devuelve una probabilidad por cada opcion permitida de cada pregunta de un esquema tipado en un unico forward pass.
- Entrada multimodal: el pipeline image-text-to-text y la presencia del codificador de vision confirman procesamiento conjunto de imagenes y texto.
- Razonamiento sobre estado: evalua un estado (contexto) frente a un esquema de preguntas, lo que habilita clasificacion y puntuacion condicionada.
- Salida probabilistica calibrada por opcion, apta para umbrales y ranking.
- Servicio mediante el endpoint `POST /v1/systemone` de oMLX.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de decisiones en pipelines: dado un estado del sistema y un esquema de opciones (por ejemplo, reintentar, escalar o descartar), el modelo devuelve probabilidades por opcion que el orquestador puede umbralizar sin parsear texto libre.
- Clasificacion documental con imagenes: gracias al codificador de vision, se puede enviar un documento escaneado junto con un esquema de preguntas tipadas (tipo de documento, campos presentes) y obtener probabilidades por cada etiqueta.
- Moderacion y triaje de contenido: el joint schema head permite evaluar simultaneamente varias preguntas de politica sobre un mismo estado, reduciendo el numero de llamadas al modelo.
- Puntuacion de candidatos en sistemas de recomendacion o matching: cada opcion del esquema recibe una probabilidad comparable, lo que simplifica el ranking frente a la generacion de texto y posterior parsing.
- Validacion de formularios y extraccion estructurada: el modelo puede puntuar la probabilidad de cada valor permitido de un campo, util para detectar entradas ambiguas o inconsistentes antes de persistirlas.
- Inferencia local en Apple Silicon: al estar en formato MLX con 5.108 GiB, se puede servir en un Mac con memoria unificada suficiente para prototipos y pruebas de integracion sin GPU dedicada.
- Evaluacion de decisiones en simulaciones: en entornos de investigacion, el modelo puede actuar como politica probabilistica sobre estados discretos definidos por un esquema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el checkpoint ocupa 5.108 GiB en disco; la inferencia requiere al menos esa cantidad mas el espacio de activaciones y cache, por lo que se recomienda un minimo practico de 8-12 GB de memoria disponible.
- Hardware objetivo: Apple Silicon con MLX (la libreria declarada es mlx). No hay soporte declarado para CUDA en esta publicacion.
- GPU recomendadas: no disponible para CUDA; en Apple, equipos con memoria unificada de 16 GB o superior.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no se confirma compatibilidad con RTX 4090 u otras GPU NVIDIA en la informacion disponible.
- Opciones de despliegue: oMLX 0.8.0 o superior mediante `POST /v1/systemone`; otros servidores (vLLM, llama.cpp, Ollama, TGI) no estan confirmados para este formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| clef-flash-oQ3e | 9.532B logicos (4.603 bits/peso) | no disponible | MLX safetensors | Apache-2.0 | Cuantizacion mixta de Cloudflare/clef-flash |
| Cloudflare/clef-flash | 9B aprox. | no disponible | safetensors (original) | Apache-2.0 | Modelo fuente sin cuantizar, mismo joint schema head |
| Qwen/Qwen3.5-9B | 9B aprox. | no disponible | safetensors | no disponible | Backbone base del que deriva clef-flash; modelo generativo, no de decision |

La comparacion con alternativas de la misma categoria (modelos de decision estructurada) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de decision, no generativo: no produce texto libre; su salida son probabilidades sobre opciones de un esquema predefinido, lo que limita su uso a tareas encuadradas en ese formato.
- Cuantizacion agresiva: el 69,3% de los pesos esta en 3 bits, lo que puede degradar la calibracion de las probabilidades frente al modelo original; se recomienda validar umbrales tras la cuantizacion.
- Dependencia de oMLX: el checkpoint esta pensado para el endpoint `/v1/systemone` de oMLX 0.8.0; no se garantiza su funcionamiento en otros runtimes.
- Revision reciente: la model card advierte de que la version del 19 de noviembre de 2026 cambia el redondeo; copias anteriores deben descargarse de nuevo.
- Idiomas, contexto y sesgos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo probabilistico sobre opciones acotadas, el riesgo se traslada a una mala calibracion mas que a texto inventado.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el fichero LICENSE del repo y las condiciones del modelo fuente Cloudflare/clef-flash.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible, por lo que la evaluacion en produccion debe hacerse con un conjunto propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/clef-flash-oQ3e
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request de mejora oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento del redondeo oQe: https://github.com/jundot/omlx/pull/5292
