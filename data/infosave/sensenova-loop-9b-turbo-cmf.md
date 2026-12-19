# infosave/SenseNova-Loop-9B-Turbo-cmf

## Resumen

SenseNova-Loop-9B-Turbo-cmf es una cuantizacion en 4 bits del modelo SenseNova-Loop-9B de SenseNova, empaquetada en el formato CMF propio del motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning. El modelo base emplea una arquitectura de transformer con bucle (*looped transformer*): 24 de sus capas se ejecutan dos veces, y cada pasada mantiene sus propias claves y valores, lo que duplica el coste de memoria de atencion en prompts largos respecto a una pila sin bucle.

La propuesta de este archivo es precisamente resolver ese coste: mantiene en la tarjeta grafica solo las primeras 8192 filas del prompt en atencion exacta, expulsa a RAM o a disco las claves y valores de las filas posteriores y, antes de las ultimas 512 filas, reconstruye las 14 capas de atencion completa como un campo lejano (*far field*) con 32 puntos de referencia por cabeza. El resultado es una memoria de tarjeta que no crece con la longitud del texto y una velocidad de decodificacion que se mantiene estable a partir de cierto punto.

Es relevante ahora porque permite manejar contextos de hasta 524 288 tokens (con un limite por defecto de 32 768 ampliable mediante `CMF_MAX_SEQ`) en una GPU de 24 GB como la RTX A5000, con 8,3 GB de VRAM a 128 000 tokens frente a los 16,5 GB del archivo estandar. Incluye ademas capacidades de vision (pipeline `image-text-to-text`) y una API HTTP compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (*looped transformer*), 24 capas ejecutadas dos veces; 8 capas de atencion completa, 6 de ellas en ambas pasadas (14 en total por token) |
| Parametros totales | 9B (segun el nombre del modelo base SenseNova-Loop-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524 288 tokens en el modelo; 32 768 por defecto en `cortiq` (`CMF_MAX_SEQ` lo amplia) |
| Tipos de cuantizacion | Q4TP (4 bits), formato CMF |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivo unico para `cortiq`, 5,7 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B es un transformer con bucles: 24 de sus capas se aplican dos veces, y cada pasada conserva sus propias claves y valores. De las 8 capas de atencion completa, 6 participan en ambas pasadas, de modo que cada token genera 14 conjuntos de claves y valores. Esta duplicacion es la que hace que un prompt largo cueste el doble de memoria que en una pila sin bucle, y es el problema que el formato CMF de esta version cuantizada aborda.

El mecanismo de gestion de contexto largo descrito en la model card funciona en tres fases: las primeras 8192 filas del prompt se leen con atencion exacta; las filas posteriores se expulsan de la GPU a RAM o a archivos a medida que se leen; y antes de las ultimas 512 filas, cada una de las 14 capas se reconstruye como campo lejano, manteniendo exactas las primeras 4 filas y las ultimas 1800, y resumiendo el resto en 32 puntos de referencia por cabeza. El autor cita una solicitud de patente (No. 19/738,763). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento opcional (`enable_thinking`, desactivable con `--no-think`).
- Procesamiento de imagen y texto (`image-text-to-text`): acepta imagenes como parte `image_url` (data URL o URL HTTP/HTTPS) y responde sobre ellas.
- Soporte de *tool calling* / *function calling* mediante el parametro `tools` de la API de chat.
- Decodificacion especulativa con tokens borrador (`--greedy` o `temperature: 0`), desactivada automaticamente en peticiones con imagen.
- Contexto largo con memoria acotada: hasta 524 288 tokens, con atencion exacta en las primeras 8192 filas y campo lejano para el resto.
- Multilinguee en ingles, ruso y chino.
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) con panel web integrado.
- Continuacion incremental de turnos: un turno que continua el anterior solo lee lo nuevo.

## Casos de uso

- Analisis de documentos extensos en local: con 524 288 tokens de contexto y 8,3 GB de VRAM a 128 000 tokens, el modelo puede resumir o extraer datos de informes, expedientes o libros completos en una RTX A5000 sin segmentar el texto. La model card reporta 4 de 4 aciertos recuperando hechos plantados en 60 000, 120 000 y 240 000 caracteres de Wikipedia (hasta 56 000 tokens).
- Revision de codigo y generacion en pipelines: el soporte de `tools` y la API compatible con OpenAI permiten integrarlo en flujos de CI/CD mediante el cliente `openai` de Python apuntando a `base_url="http://127.0.0.1:8080/v1"`.
- Atencion al cliente multi-turno: el servidor mantiene conversaciones con `CMF_MAX_SEQ` configurable y solo procesa lo nuevo en turnos de continuacion, lo que reduce el coste por turno en dialogos largos.
- Analisis de graficos e imagenes tecnicas: el pipeline `image-text-to-text` permite enviar una imagen (por ejemplo, un grafico) y pedir la lectura de sus valores, segun el ejemplo de la model card.
- Despliegue en hardware sin CUDA: el mismo archivo funciona con Vulkan, DX12 o Metal; en Vulkan sobre una RTX A5000 a 128 000 tokens consume 5,8 GB y genera a 46,2 tok/s.
- Procesamiento de prompts muy largos con disco como respaldo: la opcion `--o1-spill` mueve las filas del prompt a archivos, permitiendo 250 000 tokens en una tarjeta de 24 GB con 8,3 GB de VRAM y 50,4 tok/s.
- Extraccion de informacion de articulos o corpus en ruso o chino: el modelo declara soporte para en, ru y zh, adecuado para tareas de recuperacion y resumen en esos idiomas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre una RTX A5000 (24 GB), no benchmarks estandar:

| Escenario | Este archivo (Turbo-cmf) | Archivo estandar |
|---|---|---|
| CUDA, 128 000 tokens: VRAM | 8,3 GB | 16,5 GB |
| CUDA, 128 000 tokens: primer token | 140 s (142) | no disponible |
| CUDA, 128 000 tokens: velocidad | 49,9 tok/s | 30,5 tok/s |
| CUDA, 250 000 tokens: VRAM | 8,3 GB | no disponible |
| CUDA, 250 000 tokens: primer token | 265 s | no disponible |
| CUDA, 250 000 tokens: velocidad | 50,4 tok/s | no disponible |
| Vulkan, 128 000 tokens: VRAM | 5,8 GB | 19,4 GB |
| Vulkan, 128 000 tokens: primer token | 213 s | no disponible |
| Vulkan, 128 000 tokens: velocidad | 46,2 tok/s | 23,5 tok/s |
| Recuperacion de hechos (60k/120k/240k caracteres) | 4 de 4 en cada longitud | 4 de 4 en cada longitud |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,3 GB en CUDA y 5,8 GB en Vulkan con prompts de 128 000 a 250 000 tokens en una RTX A5000; los prompts de menos de 8192 tokens usan atencion exacta y el consumo sera menor, aunque no se detalla.
- GPU recomendadas: RTX A5000 (24 GB) es la referencia medida por el autor; cualquier GPU con al menos 8-9 GB de VRAM deberia poder cargar el archivo en CUDA, y con menos en Vulkan, aunque no hay mediciones publicadas para otras tarjetas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay datos medidos.
- Opciones de despliegue: `cortiq` (CLI y servidor HTTP compatible con OpenAI), version 0.9.5 o superior; backend CUDA, Vulkan, DX12 o Metal. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token de 140 s a 128 000 tokens y 265 s a 250 000 tokens en CUDA; 49,9-50,4 tok/s en CUDA y 46,2 tok/s en Vulkan. Para prompts cortos no se publican cifras.
- Almacenamiento: el archivo CMF ocupa 5,7 GB; con `--o1-spill` se necesita espacio en disco para las filas expulsadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-Turbo-cmf | 9B | 524 288 | Apache 2.0 | CMF / cortiq | Hugging Face, 292 descargas |
| SenseNova-Loop-9B-cmf (estandar) | 9B | 524 288 | Apache 2.0 | CMF / cortiq | Hugging Face |
| SenseNova-Loop-9B (base) | 9B | 524 288 | Apache 2.0 | safetensors (presumible) | Hugging Face |

La diferencia principal entre el archivo Turbo y el estandar es el consumo de memoria y la velocidad en prompts largos (8,3 GB frente a 16,5 GB y 49,9 frente a 30,5 tok/s en CUDA a 128 000 tokens), con la misma tasa de recuperacion de hechos. No se dispone de datos para comparar con modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- Solo funciona con el motor `cortiq` (Rust) version 0.9.5 o superior; no es compatible con vLLM, llama.cpp, Ollama ni otros runners habituales.
- El servidor no comprueba API key por defecto y escucha en todas las interfaces salvo que se pase `--host 127.0.0.1`; en produccion debe aislarse.
- El limite de contexto por defecto es de 32 768 tokens; hay que fijar `CMF_MAX_SEQ` para aprovechar el maximo de 524 288.
- Las filas posteriores a las primeras 8192 se resumen en 32 puntos de referencia por cabeza; la model card advierte que un campo lejano por si solo pierde informacion fina (menciona el ejemplo de una contrasena), aunque no detalla el mecanismo de filas exactas que lo compensa.
- La decodificacion especulativa se desactiva en peticiones con imagen.
- Solo se declaran los idiomas en, ru y zh; el rendimiento en castellano no esta documentado.
- Los datos de rendimiento proceden del propio autor y de una unica GPU (RTX A5000); no hay verificacion independiente.
- No hay informacion sobre sesgos, tasa de alucinacion ni datos de entrenamiento del modelo base.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base; no se publican evaluaciones comparativas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/SenseNova-Loop-9B-Turbo-cmf
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Archivo estandar CMF: https://huggingface.co/infosave/SenseNova-Loop-9B-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
