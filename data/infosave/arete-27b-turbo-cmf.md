# infosave/Arete-27B-Turbo-cmf

## Resumen

Arete-27B-Turbo-cmf es una cuantización de 4 bits del modelo NousResearch/Arete-27B, un post-entrenamiento de Qwen3.8-27B realizado por Nous Research, publicada por el usuario infosave bajo el formato propietario CMF (Cortiq Model Format). El modelo está diseñado para inferencia de contexto largo con huella de memoria acotada: según la model card, mantiene 14,8 GB de memoria de dispositivo con 64 000 tokens de contexto frente a los 21,5 GB de la versión sin Turbo, reduce el tiempo hasta el primer token de 612 s a 443 s y decodifica a 27,2 tok/s frente a 16,2 tok/s.

La propuesta técnica se apoya en un techo fijo de memoria: las primeras 8192 filas del prompt se atienden con atención exacta en la tarjeta (4096 en una GPU de 16 GB), las claves y valores de las filas posteriores se descargan a RAM o SSD, y antes de las últimas 512 filas se construye un "campo lejano" que conserva las primeras 4 y las últimas 1800 filas exactas y comprime el resto en 32 puntos de referencia por cabeza. Además, 248 filas se seleccionan por puntuación para permanecer exactas, de modo que contraseñas y códigos presentes en el texto no se degraden.

El modelo se distribuye como un único archivo CMF de 14,1 GB para el motor de inferencia `cortiq`, escrito en Rust sin Python ni frameworks de ML, con backend Vulkan, DX12, Metal y CUDA. Con CUDA decodifica a 49 tok/s y, junto al borrador DFlash 2 (archivo opcional de 1,3 GB), alcanza hasta 102 tok/s en código. La licencia es Apache 2.0 y los idiomas declarados son inglés, ruso y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, post-entrenada por Nous Research); detalles de capas no disponibles |
| Parámetros totales | 27B (según el nombre del modelo base); número exacto no disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131 072 tokens con `CMF_MAX_SEQ=131072`; valor por defecto del servidor: 32 768 tokens; atención exacta en las primeras 8192 filas (4096 en GPU de 16 GB) |
| Tipos de cuantización | 4 bits con escalas en escalera ("ladder scales"), formato q4tp; borrador DFlash 2 también en 4 bits |
| Idiomas soportados | Inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format), archivo único `arete-27b-turbo.cmf` (14,1 GB) más `arete-27b-turbo.dflash.cmf` opcional (1,3 GB) |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, descrito en la model card como el post-entrenamiento de Nous Research sobre Qwen3.8-27B. La model card no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención) ni los datos de entrenamiento, el número de tokens vistos o si se emplearon técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación destacable está en la capa de inferencia introducida por el formato CMF Turbo: un mecanismo de atención con techo fijo de memoria de dispositivo (solicitud de patente n.º 19/738,763). Las claves y valores de las filas más allá del umbral exacto se expulsan de la GPU hacia RAM o SSD; antes de las últimas 512 filas se reconstruye un campo lejano por capa que mantiene exactas las primeras 4 y las últimas 1800 filas y resume el resto en 32 puntos de referencia por cabeza, de forma que el coste por token deja de crecer con la longitud del texto. Un mecanismo de puntuación por fila conserva exactas las 248 filas más relevantes. Para acelerar la decodificación, el modelo no incluye cabeza de borrador propia: en CUDA puede usar el borrador DFlash 2 externo con decodificación especulativa cuando la temperatura es 0 y antes del sello de contexto.

## Capacidades

- Generación de texto en inglés, ruso y chino.
- Modo de razonamiento con etiquetas think: sin `--no-think` el modelo razona antes de responder; `enable_thinking: false` solicita respuesta directa.
- Atención exacta en prompts cortos (menos de 8192 tokens) y atención aproximada con campo lejano y filas exactas seleccionadas en prompts largos.
- Soporte de tool calling / function calling en el endpoint `/v1/chat/completions` (parámetro `tools`).
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) con streaming de respuestas.
- Ejecución con decodificación especulativa mediante el borrador DFlash 2 en CUDA (hasta 102 tok/s en código).
- Ejecución con desbordamiento a SSD (`--o1-spill`) para equipos con poca RAM.
- No se declaran capacidades de visión, audio ni multimodalidad; la cuantización es solo de texto.

## Casos de uso

- Análisis de documentos largos en GPU de gama media: con 64 000 tokens el modelo ocupa 14,8 GB de memoria de dispositivo, por lo que un informe extenso puede procesarse en una tarjeta de 16-24 GB sin truncar el contexto, manteniendo exactas las filas relevantes para preguntas al final del prompt.
- Resumen y extracción de datos de informes en local: el servidor `cortiq serve` expone una API compatible con OpenAI, de modo que cualquier cliente Python con `base_url` puede enviar un documento y pedir un resumen con `temperature: 0`, sin depender de servicios en la nube.
- Asistente de código en CUDA con decodificación especulativa: con `CMF_DFLASH=1` y el borrador DFlash 2 el modelo alcanza hasta 102 tok/s en código, adecuado para autocompletado y generación de funciones en un flujo de desarrollo local.
- Atención al cliente multilingüe (inglés, ruso, chino): conversaciones multi-turno con hasta 32 768 tokens por defecto y 131 072 configurable; las continuaciones de un turno anterior solo releen lo nuevo, lo que reduce el coste de cada turno.
- Procesamiento por lotes con poca VRAM o poca RAM: el desbordamiento a SSD (`--o1-spill`) permite ejecutar el modelo en máquinas sin GPU dedicada o con memoria insuficiente, a costa de latencia.
- Integración en pipelines con tool calling: el endpoint de chat acepta `tools`, lo que permite conectar el modelo a funciones externas (búsqueda, cálculo, APIs) dentro de flujos automatizados.
- Despliegue en entornos sin Python: al ser un binario Rust con backend Vulkan, DX12, Metal o CUDA, encaja en contenedores mínimos o sistemas donde no se quiere instalar PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento proporcionados son mediciones de inferencia de la model card:

| Métrica | Arete-27B-Turbo-cmf | Referencia sin Turbo (según la model card) |
|---|---|---|
| Memoria de dispositivo a 64 000 tokens | 14,8 GB | 21,5 GB |
| Tiempo hasta el primer token a 64 000 tokens | 443 s | 612 s |
| Velocidad de decodificación a 64 000 tokens | 27,2 tok/s | 16,2 tok/s |
| Decodificación en CUDA | 49 tok/s | no disponible |
| Decodificación en CUDA con DFlash 2 (código) | hasta 102 tok/s | no disponible |

Mediciones realizadas con cortiq 0.8.63 (Vulkan) y 0.8.69 (CUDA).

## Requisitos de hardware

- VRAM estimada: 14,1 GB para el archivo de pesos en 4 bits; 14,8 GB de memoria de dispositivo medidos con 64 000 tokens de contexto. En una GPU de 16 GB el umbral de atención exacta baja a 4096 filas.
- GPU recomendadas: tarjetas NVIDIA con CUDA (soporte de DFlash 2 y decodificación especulativa); también funciona con Vulkan, DX12 o Metal, aunque sin borrador DFlash en Vulkan.
- Cabe en GPU de consumo de 16 GB o más (por ejemplo, una RTX 4090 de 24 GB); en 16 GB funciona con el umbral exacto reducido a 4096 filas.
- Opciones de despliegue: motor `cortiq` (binario Rust, `cargo install cortiq-cli`, con `--features cuda` para NVIDIA); servidor HTTP compatible con OpenAI mediante `cortiq serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato CMF no es compatible con ellos según la información disponible.
- Desbordamiento a SSD con `--o1-spill` para equipos con poca RAM.
- Latencia y throughput: 443 s hasta el primer token con 64 000 tokens; 27,2 tok/s a 64 000 tokens; 49 tok/s en CUDA; hasta 102 tok/s con DFlash 2 en código.
- El borrador DFlash 2 añade 1,3 GB al despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Turbo-cmf | 27B (cuantizado a 4 bits) | hasta 131 072 tokens (32 768 por defecto) | 27,2 tok/s a 64k; 49 tok/s CUDA; hasta 102 tok/s con DFlash 2 | Apache 2.0 | Hugging Face, formato CMF para cortiq |
| NousResearch/Arete-27B | 27B | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (modelo base) |
| Qwen3.8-27B Turbo (infosave) | 27B (cuantizado a 4 bits) | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face, formato CMF para cortiq |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a lo indicado.

## Limitaciones y advertencias

- La atención exacta solo cubre las primeras 8192 filas (4096 en GPU de 16 GB); más allá se usa un campo lejano aproximado con 32 puntos de referencia por cabeza, lo que puede perder información en documentos muy largos salvo en las 248 filas seleccionadas como exactas.
- Un turno que continúa el anterior solo lee lo nuevo; pasado el sello de un documento largo, un turno nuevo relee toda la conversación, con el coste de latencia correspondiente.
- El servidor no comprueba clave de API y por defecto escucha en todas las interfaces; hay que usar `--host 127.0.0.1` para mantenerlo local.
- El formato CMF es propietario del motor `cortiq`; no hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La decodificación especulativa con DFlash 2 solo está disponible en CUDA, con temperatura 0 y antes del sello de contexto; en Vulkan no se usan borradores.
- El modelo base es un post-entrenamiento de Qwen3.8-27B; no se detallan sesgos conocidos ni riesgos de alucinación específicos en la información disponible.
- Idiomas soportados limitados a inglés, ruso y chino; no se declara soporte de español.
- La cuantización a 4 bits puede degradar la precisión frente al modelo base; no hay benchmarks publicados que lo cuantifiquen.
- El repositorio tiene 41 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Arete-27B-Turbo-cmf
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Qwen3.8-27B Turbo (misma tecnología): https://huggingface.co/infosave/Qwen3.8-27B-Turbo-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
