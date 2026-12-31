# Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom

## Resumen

Gemma 4 E4B-it es un modelo multimodal de generacion de texto e imagen desarrollado por Google, distribuido aqui en el repositorio de terceros Kawlyn como paquete optimizado para GPUs AMD RDNA4 (RX 9070 XT y RX 9060). El paquete empaqueta los pesos oficiales en cuantizacion Q4_K_M junto con un cabezal de Multi-Token Prediction (MTP) en Q8_0 y un proyector de vision `mmproj-F16`, todo en formato GGUF y listo para su uso con la libreria `hrx-loom v0.3.0`.

El problema que resuelve es el despliegue eficiente de un modelo multimodal de aproximadamente 5 GB en tarjetas graficas de consumo AMD con 8 y 16 GB de memoria, mediante decodificacion especulativa con MTP, streaming de Per-Layer Embeddings (PLE) y una ventana de contexto configurable de 8K u 32K segun el preset. Es relevante ahora porque permite alcanzar 199-281 tok/s en decodificacion y 16,9 ms de tiempo hasta el primer token en una RX 9070 XT, cifras muy superiores a las de `llama.cpp` ROCm con `draft-mtp`.

El modelo base es el checkpoint instructivo `gemma-4-E4B-it`, publicado originalmente por Google y redistribuido por Unsloth en GGUF. La ficha refleja el paquete Loom, no un finetune nuevo: los pesos son los del modelo base con una configuracion de inferencia especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), con cabezal Multi-Token Prediction (MTP) y Per-Layer Embeddings (PLE) |
| Parametros totales | no disponible (el archivo Q4_K_M pesa 4.977.171.584 B; el nombre "E4B" indica escala de 4B efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K con preset `chat-16gb`; 8K con preset `chat-8gb` |
| Tipos de cuantizacion | Q4_K_M (pesos principales), Q8_0 (cabezal MTP), F16 (proyector de vision `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Libreria de inferencia | `hrx-loom` v0.3.0 (`loom-serve`), tambien via Lemonade Server |
| Hardware objetivo | AMD RDNA4: RX 9070 XT (16 GB) y RX 9060 (8 GB), `gfx1201` |
| Pipeline | `image-text-to-text` |
| Repositorio | Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom (descargas: 50; likes: 0; tamano: 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Gemma 4 en variante instructiva. Sobre el checkpoint base, este paquete anade tres piezas clave: un cabezal Multi-Token Prediction (MTP) en Q8_0 con `draft_depth=3` para decodificacion especulativa, streaming de Per-Layer Embeddings (PLE), y un proyector de vision `gemma4v` en F16 (`mmproj-F16.gguf`, 990.372.672 B) que habilita entrada de imagen.

Los pesos provienen de `unsloth/gemma-4-E4B-it-GGUF` en la revision `bfc15c382204943c3a8fff0c750b94ae2364d7a3`, e incluyen tres archivos con SHA-256 fijado: `gemma-4-E4B-it-Q4_K_M.gguf`, `mtp-gemma-4-E4B-it.gguf` y `mmproj-F16.gguf`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor no publica datos de entrenamiento propio: se trata de un empaquetado y ajuste de configuracion de inferencia.

## Capacidades

- Generacion de texto instructivo y conversacional en formato chat.
- Razonamiento de varios pasos y respuesta a instrucciones complejas.
- Generacion y edicion de codigo.
- Comprension de imagen y respuesta visual (`image-text-to-text`) mediante el proyector `gemma4v`.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Soporte de contexto largo: hasta 32K tokens en el preset de 16 GB.
- Despliegue local en GPUs AMD RDNA4 mediante `loom-serve` y Lemonade Server.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en escritorio: con 32K de contexto y 16,9 ms de TTFT, el modelo sostiene conversaciones multi-turno con historial extenso en una RX 9070 XT sin depender de la nube.
- Analisis de imagenes en local: el pipeline `image-text-to-text` con proyector F16 permite hacer preguntas sobre capturas, diagramas o fotos con ~0,7-0,8 s de latencia por consulta de imagen.
- Generacion de codigo asistida en IDE: la decodificacion de ~280 tok/s en tareas de codigo (caso `code`) lo hace viable para autocompletado y explicacion de fragmentos en tiempo real.
- Procesamiento de documentos largos: el preset de 8K o 32K permite resumir y extraer informacion de contratos, informes o articulos en memoria local.
- Prototipado de investigacion en IA multimodal: util para experimentar con decodificacion especulativa MTP y PLE sin requerir NVIDIA ni servicios externos.
- Despliegue en estaciones de trabajo con GPU AMD economicas: el preset `chat-8gb` cabe en una RX 9060 de 8 GB con 8K de contexto, habilitando inferencia multimodal en hardware de gama media.
- Servicio HTTP local con `loom-serve` y 8 workers para atender peticiones concurrentes de un equipo pequeno.

## Benchmarks y rendimiento

Datos del autor medidos en RX 9070 XT, comparando Loom MTP (`d=3`) frente a `llama.cpp` ROCm `b12973` con `draft-mtp`:

| Caso | Loom TTFT (ms) | llama-mtp TTFT (ms) | Loom dec (tok/s) | llama-mtp dec (tok/s) | Loom pp (tok/s) | llama-mtp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 16.9 | 177.7 | 97.1 | 28.7 | 1242.4 | 118.2 |
| `essay` | 17.6 | 595.7 | 198.7 | 93.7 | 1588.0 | 47.0 |
| `code` | 20.9 | 43.5 | 280.5 | 147.7 | 1629.5 | 781.0 |
| `1k_pp` | 120.6 | 184.9 | 178.5 | 93.1 | 8469.3 | 5522.8 |
| `2k_dec` | 222.8 | 337.4 | 172.4 | 83.4 | 9122.9 | 6024.9 |
| `8k_pp` | 943.6 | 1223.1 | 138.0 | 74.4 | 8500.2 | 6558.1 |
| `8k_dec` | 828.4 | 1155.7 | 183.6 | 93.1 | 9698.3 | 6951.8 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas de inferencia, no de calidad.

## Requisitos de hardware

- VRAM estimada: los pesos Q4_K_M ocupan 4,98 GB, el cabezal MTP 98,7 MB y el proyector de vision 990 MB; con KV cache y overhead se recomienda 15 GB para el preset `chat-16gb` y 7,5 GB para `chat-8gb`.
- GPU verificadas: AMD RX 9070 XT (16 GB) y AMD RX 9060 (8 GB), arquitectura RDNA4 (`gfx1201`).
- Cabe en tarjeta de consumo de 8 GB (RX 9060) con preset `chat-8gb` y contexto de 8K.
- Despliegue: `loom-serve` (standalone, con `amdgpu://`) o Lemonade Server (`lemonade pull Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom`).
- Latencia medida en RX 9070 XT: TTFT de 16,9-20,9 ms en prompts cortos, 943,6 ms en prefill de 8K; decodificacion de 97-280 tok/s; prefill de hasta 9.698 tok/s en 8K.
- Imagen: QA visual en ~0,7-0,8 s en RX 9070 XT y 0,73 s verificado en RX 9060.
- Soporte de otras GPUs (NVIDIA/cuDNN) no disponible; la libreria `hrx-loom` esta orientada a AMD `amdgpu`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom | no disponible (cuantizado a 4,98 GB; clase "E4B") | 8K / 32K segun preset | 199-281 tok/s dec, 9,7K tok/s pp, 16,9 ms TTFT en RX 9070 XT | apache-2.0 | HF + Lemonade + loom-serve |
| unsloth/gemma-4-E4B-it-GGUF | no disponible (mismo checkpoint base) | depende del runner | no disponible en la informacion; sin MTP ni proyector de vision configurados | apache-2.0 | HF, `llama.cpp` |
| `llama.cpp` ROCm `b12973` con `draft-mtp` sobre Gemma 4 E4B-it | no disponible | no disponible | 29-148 tok/s dec, 47-6.951 tok/s pp, TTFT 43-1.223 ms (medido por el autor) | apache-2.0 | local |

La comparativa se limita al mismo checkpoint base y al runner alternativo medido; no hay datos disponibles de otros modelos multimodales de la misma clase.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgo.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad.
- Limitacion de contexto: el preset `chat-8gb` restringe la ventana a 8.192 tokens; el contexto mayor (32K) exige una GPU de 16 GB.
- Soporte de idiomas no declarado; la model card no enumera idiomas verificados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del checkpoint base `gemma-4-E4B-it` de Google, no detalladas aqui.
- Es una distribucion de terceros (Kawlyn) con 50 descargas y 0 likes; no es un reparto oficial. Conviene validar los SHA-256 de los archivos antes de desplegar.
- Dependencia de `hrx-loom v0.3.0` y de drivers AMD RDNA4; no se garantiza portabilidad a otras GPUs ni backends.
- El repositorio de Hugging Face ocupa 0.0 GB porque los pesos se descargan por referencia desde `unsloth/gemma-4-E4B-it-GGUF` en una revision fija; si ese repositorio cambia o se retira, la descarga puede fallar.
- Las cifras de rendimiento son autoconsumo del autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom
- Modelo base en GGUF: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
