# hurtbadly/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-oQ4e-mtp

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-oQ4e-mtp es una cuantizacion de 4 bits en formato MLX del fine-tune Heretic de Inkling 2 Mini, un modelo mixto de expertos (MoE) multimodal con arquitectura de transformer en bucle (looped transformer) publicado por Thinking Machines Lab el 20 de noviembre de 2026. El fine-tune original, de DavidAU, aplica abliteracion con la herramienta Heretic y sustituye la plantilla de chat por Turbo Brilliance, que aNade modos de razonamiento con nombre. Esta version, creada por hurtbadly, no existia previamente en formato MLX y reduce el checkpoint de 49,8 GiB en BF16 a 15,7 GiB.

El modelo base tiene 24 capas de decodificador, de las cuales las capas 6 a 17 se ejecutan tres veces con los mismos pesos, de modo que cada token atraviesa 48 pasos de capa. Cada capa incorpora un bloque feed-forward MoE con 128 expertos y un router que envia cada token a 8 de ellos. En total son 26,4B de parametros, con 3,4B activos por token (5,4B contando las dos pasadas extra del bucle). El contexto alcanza hasta 1M de tokens, con atencion local de 1.024 tokens en 20 capas y atencion global en las capas 5, 11, 17 y 23. El modelo es relevante porque combina atencion de largo alcance, multimodalidad (entrada de imagen y texto) y decodificacion especulativa mediante un modelo borrador DSpark de 3 capas, todo cuantizado para ejecutarse en un Mac de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) multimodal con bloques MoE; 24 capas de decodificador (capas 6-17 ejecutadas 3 veces, 48 pasos por token) |
| Parametros totales | 26,4B (no verificado) |
| Parametros activos | 3,4B por token; 5,4B contando las dos pasadas extra del bucle |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 4 bits en expertos; 8 bits en atencion, embedding y cabeza de vocabulario; total 4,915 bits/peso sin borrador; vision encoder y borrador sin cuantizar |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 16,9 GB; descarga 16,8 GB |

## Arquitectura y entrenamiento

Inkling 2 Mini es descrito por Thinking Machines como un transformer autorregresivo en bucle multimodal, el primero de este tipo que publica el laboratorio. Consta de 24 capas de decodificador; las capas 6 a 17 comparten pesos y se ejecutan tres veces, por lo que cada token atraviesa 48 pasos de capa. Cada capa tiene un bloque feed-forward de mezcla de expertos con 128 expertos y un router que selecciona 8 por token. La atencion es local con ventana de 1.024 tokens en 20 capas y global en las capas 5, 11, 17 y 23. Las imagenes pasan por un vision transformer de 23 capas y se proyectan al mismo espacio oculto que el texto. Junto al modelo principal hay un modelo borrador DSpark de 3 capas en `mtp.safetensors`, que propone varios tokens simultaneamente y el modelo principal los verifica (lo que oMLX denomina Lightning MTP).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El fine-tune de DavidAU aplica abliteracion con Heretic, que elimina la direccion en las activaciones responsable de las negativas a responder, y sustituye la plantilla de chat por Turbo Brilliance, con modos de razonamiento con nombre. Segun la model card, en un build Heretic concreto (no necesariamente el cuantizado aqui) las negativas en 100 prompts de prueba cayeron de 100 a 5 (7 de 97 con razonamiento activado), MMLU paso de 78,7% a 77,0% y la divergencia KL respecto al base es de 0,120. Esta cuantizacion almacena los expertos a 4 bits y la atencion, embedding y cabeza de vocabulario a 8 bits; el vision encoder y el borrador DSpark quedan intactos, con el archivo del borrador identico byte a byte al del modelo base (SHA-256 `7c3b651317f01f73bcf4e1dceba66ef8b7e1a1eac6bc171e882e690a4b10a1d2`).

## Capacidades

- Generacion de texto y razonamiento en modo thinking, activado por defecto; se puede desactivar enviando `"chat_template_kwargs": {"enable_thinking": false}`, aunque en una prueba el modelo siguio escribiendo 40 tokens de razonamiento antes de una respuesta de 7 tokens.
- Comprension de imagenes y texto (pipeline `image-text-to-text`) mediante un vision transformer de 23 capas proyectado al espacio del texto.
- Mezcla de expertos con 8 de 128 expertos activados por token, lo que permite una capacidad de 26,4B parametros con solo 3,4B activos.
- Contexto de hasta 1M tokens, adecuado para tareas de largo alcance.
- Decodificacion especulativa mediante el modelo borrador DSpark de 3 capas (Lightning MTP en oMLX), activada con `mtp_enabled`.
- Multilinguee: ingles y chino.
- Modos de razonamiento con nombre de la plantilla Turbo Brilliance (los modos concretos no se detallan en la informacion disponible).
- Comportamiento con muchas menos negativas que el modelo base debido a la abliteracion Heretic.
- Servido via API compatible con OpenAI en oMLX (la model card se corta a mitad de frase en este punto).

## Casos de uso

- Asistente local en Mac con contexto muy largo: el modelo soporta hasta 1M tokens, por lo que puede mantener conversaciones multi-turno o procesar documentos extensos en un Mac de 24 GB con 12,6 GiB de memoria mediante `moe_expert_offload_enabled` y `moe_expert_offload_resident_fraction=0.69`.
- Analisis de imagenes y documentos: la entrada multimodal (vision transformer de 23 capas) permite describir imagenes o responder preguntas sobre ellas combinadas con texto.
- Generacion de codigo y razonamiento tecnico: el modo thinking por defecto favorece tareas de razonamiento paso a paso; los modos de la plantilla Turbo Brilliance permiten elegir el nivel de profundidad.
- Atencion al cliente automatizada en ingles y chino: el soporte de ambos idiomas y la ventana de 1M tokens permiten mantener historiales largos por sesion.
- Procesamiento de texto sin filtros de negativa: el fine-tune abliterado reduce las negativas, util para tareas editoriales o creativas donde el base rechazaria; el uso corre a cargo del usuario bajo la Acceptable Use Policy del modelo base.
- Despliegue local con aceleracion especulativa en Mac: el borrador DSpark de 3 capas permite generar entre 25 y 54 tokens/s en un M5 Pro de 24 GB, util para prototipos de aplicaciones conversacionales.
- Prototipado en macOS con API compatible con OpenAI via oMLX: permite conectar la aplicacion al endpoint local sin claves ni costo de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion. La model card cita cifras del build Heretic de DavidAU (no necesariamente el cuantizado aqui): MMLU 77,0% (el base 78,7%), divergencia KL 0,120 y negativas en 100 prompts de prueba de 100 a 5 (7 de 97 con thinking activado). No hay datos de HumanEval, GSM8K u otros benchmarks.

## Requisitos de hardware

- VRAM/memoria: el checkpoint completo ocupa 16,6 GiB cargado; con `moe_expert_offload_resident_fraction=0.69` baja a 12,6 GiB y con 0.32 a 7,8 GiB, a costa de velocidad.
- GPU recomendadas: Apple Silicon Mac con 24 GB o mas (probado en M5 Pro de 24 GB); se recomienda al menos un Mac de 32 GB según Thinking Machines para el modelo base (publicado en NVFP4/MXFP8, ~20 GB).
- Cabe en GPU consumer: si, en Mac de Apple Silicon de 24 GB con aplicaciones cerradas; no en GPU NVIDIA porque la libreria es MLX.
- Despliegue: oMLX (v0.8.4 probado), con `mtp_enabled` para decodificacion especulativa y `moe_expert_offload_enabled` para offload; no se probo con mlx-lm ni mlx-vlm.
- Latencia/throughput: 25 a 54 tokens/s en un M5 Pro de 24 GB con el borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-oQ4e-mtp | 26,4B totales, 3,4B activos | Hasta 1M tokens | 25-54 tokens/s en M5 Pro 24 GB; MMLU 77,0% segun build Heretic citado | Apache 2.0 | Hugging Face, formato MLX, 16,9 GB |
| mlx-community/Inkling-2-Mini-oQ4e-mtp | Igual que el base (26,4B totales, 3,4B activos) | Hasta 1M tokens | No disponible | Apache 2.0 | Hugging Face, MLX; misma cuantizacion oQ4e pero de los pesos base, sin modificacion Heretic |
| DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X | 26,4B totales | Hasta 1M tokens | No disponible para este fine-tune en particular | Apache 2.0 | Hugging Face, BF16 (49,8 GiB) |
| yanauto/Inkling-2-Mini-heretic-full-GGUF | 26,4B totales | Hasta 1M tokens | MMLU 77,0% en la variante citada | No disponible | Hugging Face, GGUF |

## Limitaciones y advertencias

- Alucinaciones: el modelo es un transformer MoE autoregresivo y puede generar contenido incorrecto; la abliteracion aumenta el riesgo en temas sensibles porque reduce las negativas.
- Comportamiento de abliteracion: la model card avisa de que el modelo se niega menos y que el uso del output es responsabilidad del usuario; las cifras de MMLU (77,0%) y KL (0,120) corresponden a un build Heretic concreto y pueden no reflejar exactamente los pesos cuantizados aqui.
- Contexto en prueba: el checkpoint solo se probo con oMLX 0.8.4; no se sabe si el contexto de 1M tokens se mantiene tras la cuantizacion ni si hay degradacion en extremos largos.
- Idiomas: solo ingles y chino; otros idiomas no estan soportados.
- Licencia: Apache 2.0 permite uso comercial, pero la Acceptable Use Policy del modelo base de Thinking Machines es el punto de partida recomendado por el autor.
- Hardware: requiere Apple Silicon y MLX; no puede desplegarse con vLLM, llama.cpp, TGI u otros runtimes de GPU.
- Thinking: el razonamiento esta activado por defecto; en la prueba de desactivarlo mediante `enable_thinking: false` el modelo aun genero 40 tokens de razonamiento antes de la respuesta.
- Sin benchmarks publicados para este cuantizado en concreto; no hay datos de HumanEval, GSM8K ni otros.
- Sin descargas ni likes al momento del analisis (repo creado el 1 de enero de 2027); el ecosistema de soporte es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/hurtbadly/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-oQ4e-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fine-tune de DavidAU: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X
- GGUF companion: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF
- Cuantizacion equivalente de mlx-community: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Build Heretic de yanauto: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-full-GGUF
- MLX: https://github.com/ml-explore/mlx
- oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
