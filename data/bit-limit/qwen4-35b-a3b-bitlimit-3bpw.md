# bit-limit/Qwen4-35B-A3B-BitLimit-3bpw

## Resumen
Qwen4-35B-A3B-BitLimit-3bpw es una cuantizacion de 2.9 bits por peso (bpw) del modelo multimodal Qwen/Qwen4-35B-A3B, un MoE de 35.000 millones de parametros totales con 3.000 millones activos y 256K de contexto. El repositorio lo mantiene el usuario bit-limit y se distribuye bajo licencia Apache 2.0 heredada del modelo base. El objetivo es reducir la huella en VRAM del nucleo transformer cuantizado a 11,70 GiB (15,18 GiB contando embeddings, LM head, normas y encoder de vision en BF16), manteniendo una capacidad declarada cercana a FP8.

La relevancia practica esta en el despliegue: el modelo base completo cubre mas de 55 GiB, pero esta version traslada la tabla PLE de n-gramas de 38,15 GiB al host (RAM o NVMe) mediante streaming de los shards del repositorio base, de modo que el nucleo cuantizado y los modulos densos caben en una unica GPU de 48 GB como una RTX 4090 D. El ID del repositorio indica "3bpw" pero la model card y el tag declaran 2.9 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal, con tabla PLE de n-gramas en lado host |
| Parametros totales | 35B segun la model card; los metadatos del Hub del repo cuantizado suman 5.029.804.755 pesos |
| Parametros activos | 3B (modelo MoE) |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | BitLimit 2.9 bpw para el nucleo transformer; BF16 para embeddings, LM head, normas y encoder de vision; KV cache en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors, cargables con la libreria vLLM mediante plugin |
| Tamaño del repositorio | 16,3 GB en el Hub; 15,18 GiB de peso total en GPU segun la model card |
| Fecha de creacion | 2026-12-27 |
| Descargas / likes | 110 descargas, 2 likes |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es una arquitectura MoE de tipo qwen4_moe con 35B de parametros totales y 3B activos por token, ventana de 256K y capacidad multimodal (pipeline image-text-to-text), con soporte de razonamiento y tool calling. El checkpoint distribuido aqui es una cuantizacion post-entrenamiento realizada por bit-limit con su esquema BitLimit a 2.9 bpw sobre el nucleo transformer (10,80 GiB de pesos MoE + 0,90 GiB de pesos densos), dejando en BF16 los embeddings, el LM head, las normas y el encoder de vision (visual.*), que ocupan 3,48 GiB.

Una particularidad tecnica es el tratamiento de la tabla PLE de n-gramas del modelo base, de 38,15 GiB en BF16: en lugar de duplicarla en el repositorio cuantizado, el plugin bitlimit-vllm la transmite en streaming desde Qwen/Qwen4-35B-A3B o desde una carpeta local indicada con --ple-dir, hacia RAM fijada (pinned_ram) o NVMe, sin consumir VRAM. No se indica en la informacion disponible numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) segun el modelo base.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, encoder de vision en BF16).
- Tool calling y function calling.
- Capacidad de agentes y razonamiento encadenado.
- Contexto extendido de 256K tokens.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Cuantizacion agresiva a 2.9 bpw con capacidad declarada cercana a FP8.

## Casos de uso
- Atencion al cliente multi-turno: con 256K tokens de contexto el modelo mantiene conversaciones largas con historial extenso; el nucleo cuantizado de 11,70 GiB permite servir la sesion en una GPU de 48 GB.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text y el encoder de vision en BF16 permiten extraer informacion de documentos escaneados o capturas dentro de una misma conversacion.
- Asistentes con tool calling en produccion: el servidor OpenAI-compatible de bitlimit-serve exponen function calling para integraciones con APIs externas y bases de datos.
- Despliegue en una sola GPU de gama profesional-consumer: con 15,18 GiB de pesos, una RTX 4090 D de 48 GB puede ejecutar el modelo a 116,8 tok/s en decodificacion con concurrencia 1 y 930,1 tok/s con concurrencia 32 (datos medidos por el autor con vLLM 0.36.0).
- Servicio de alto rendimiento en prefill: los 9.992 tok/s de prefill sobre 37K tokens lo hacen adecuado para resumir o procesar documentos largos en tareas batch.
- Escalado horizontal con tensor parallelism: la opcion --tp 2 distribuye el modelo en varias GPU para mayor concurrencia o menor latencia en entornos de produccion.

## Benchmarks y rendimiento
La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. Solo se reportan metricas de rendimiento de inferencia medidas por el autor con vLLM 0.36.0 y bitlimit-serve en una RTX 4090 D de 48 GB, con KV cache en BF16, contexto de 256K, PLE en RAM fijada y CUDA Graph completo:

| Metrica | Valor |
|---|---|
| Decode C=1 | 116,8 tok/s (8,57 ms) |
| Decode C=4 | 287,8 tok/s |
| Decode C=8 | 448,1 tok/s |
| Decode C=16 | 693,0 tok/s |
| Decode C=32 | 930,1 tok/s |
| Prefill (37K tok) | 9.992 tok/s |

## Requisitos de hardware
- VRAM: 15,18 GiB para pesos en GPU (11,70 GiB de nucleo cuantizado + 3,48 GiB en BF16), mas el espacio de KV cache en BF16 para el contexto de hasta 256K y los tensores de activacion.
- GPU recomendada segun el autor: RTX 4090 D de 48 GB, donde midio throughput y latencia.
- Requisitos de entorno: Linux, GPU NVIDIA SM80 o superior, Python 3.11-3.13, driver >= 580 y CUDA 12.x.
- RAM/NVMe del host: la tabla PLE de 38,15 GiB se carga en RAM o NVMe; no consume VRAM.
- Opciones de despliegue: vLLM >= 0.36.0 con el plugin bitlimit-inference; no se menciona soporte de llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: 8,57 ms por token en decodificacion con concurrencia 1 y 9.992 tok/s de prefill sobre 37K tokens, segun las cifras del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 256K | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-BitLimit 2.9bpw | 2.9 bpw en nucleo, 35B totales del base | 256K | 116,8 tok/s C=1 en RTX 4090 D 48GB | Apache 2.0 | Hugging Face + plugin vLLM |
| Alternativas cuantizadas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks del modelo base ni de otras cuantizaciones equivalentes en la informacion proporcionada, por lo que no es posible comparar calidad frente a FP8, INT4 o AWQ.

## Limitaciones y advertencias
- No hay resultados de benchmarks de calidad publicados; la afirmacion de capacidad cercana a FP8 proviene del autor y no esta respaldada con metricas en el repositorio.
- El checkpoint llama al repositorio "3bpw" pero la model card y los tags declaran 2.9 bpw; conviene verificar la configuracion real antes de asumir una relacion exacta de compresion y calidad.
- Requiere el plugin bitlimit-inference y vLLM >= 0.36.0; no funciona con herramientas de inferencia estandar sin adaptacion, y la informacion no declara compatibilidad con llama.cpp, Ollama o TGI.
- Necesita acceso a los shards del modelo base Qwen/Qwen4-35B-A3B (o una carpeta local via --ple-dir) para cargar la tabla PLE de 38,15 GiB; sin ella el modelo no puede servirse.
- La transmision de la tabla PLE desde disco o red introduce dependencia de E/S del host, lo que puede afectar la latencia en sistemas con almacenamiento lento.
- El repositorio tiene pocas descargas (110) y 2 likes, y fue creado el 2026-12-27: no hay evidencia de uso extendido.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son los habituales de un modelo multimodal de 35B cuantizado y hereda los del modelo base.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue fuera del modelo base.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bit-limit/Qwen4-35B-A3B-BitLimit-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin de inferencia: https://github.com/bit-limit/bitlimit-inference
