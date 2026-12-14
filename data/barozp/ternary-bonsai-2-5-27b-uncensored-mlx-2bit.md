# barozp/Ternary-Bonsai-2.5-27B-Uncensored-MLX-2bit

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-MLX-2bit es una cuantizacion en 2 bits ternarios para Apple Silicon (formato MLX) del modelo Ternary Bonsai 2.5 27B, una variante multimodal (image-text-to-text) derivada de Qwen3.8-27B. El pack lo publica el usuario barozp combinando dos fuentes: el pack oficial de PrismML en MLX 2-bit (`prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit`) y la edicion "uncensored" de AtomicChat, publicada originalmente solo como GGUF PTQ1_0 para el fork de llama.cpp de PrismML. El resultado es un unico repositorio MLX que conserva la torre de vision, la cabeza MTP de decodificacion especulativa, el tokenizer y el chat template del pack oficial, pero con los codigos ternarios editados de AtomicChat escritos en 36 matrices del modelo de lenguaje.

El problema que resuelve es de disponibilidad de formatos: hasta esta publicacion, la version sin rechazos (abliterated) solo existia en GGUF para llama.cpp, mientras que el pack MLX oficial mantenia los pesos originales con comportamiento de rechazo intacto. Este repositorio transcribe sin perdida los codigos ternarios editados al esquema affine 2-bit de MLX (grupo 128), de modo que el modelo sigue siendo exactamente ternario y el resto de tensores permanece identico byte a byte al pack oficial.

Es relevante para desarrolladores que quieran ejecutar un modelo de 27B multimodal en Macs con Apple Silicon con un peso de apenas 8,6 GB, incluyendo la posibilidad de decodificacion especulativa mediante la cabeza MTP. La licencia es Apache 2.0. No se han publicado resultados de benchmarks del pack MLX en si; las unicas metricas disponibles provienen de AtomicChat sobre su GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con componentes SSM (matrices `ssm_out` en capas 27-44) y atencion; torre de vision separada; cabeza MTP para decodificacion especulativa |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit ternario (MLX affine 2-bit, grupo 128) en pesos de lenguaje; FP16 en torre de vision; cabeza MTP en safetensors aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con loader propio compatible con Hadamard; runtime incluido en `runtime/` |

## Arquitectura y entrenamiento

El modelo subyacente combina capas de atencion con capas de estado recurrente (SSM), a juzgar por la presencia de matrices `ssm_out` junto a `attn_output` y `ffn_down` en las capas 27-44. La cuantizacion ternaria se almacena en bloques PTQ1_0 que PrismML mapea de forma sin perdida a tensores affine 2-bit de MLX con grupo 128: la escala del bloque se convierte en la escala affine y el sesgo es el negativo de la escala. El pack incluye una torre de vision en FP16 (0,92 GB) y una cabeza MTP de 0,27 GB para decodificacion especulativa.

La edicion uncensored la realizo AtomicChat eliminando una direccion de rechazo del flujo residual: proyectaron esa direccion fuera de las 36 matrices que escriben en el residual en las capas 27-44 y almacenaron el resultado de nuevo en los codigos ternarios. El cambio afecta exactamente a 12.461.746 codigos, cifra que coincide con la reportada por AtomicChat. El proceso de este repositorio no uso datos de calibracion: descargo las 36 matrices editadas del GGUF de AtomicChat, las convirtio con el mapeo de PrismML y las escribio sobre los tensores correspondientes del `model.safetensors` oficial, sin tocar ningun otro tensor. No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con torre de vision en FP16.
- Razonamiento y respuesta a preguntas de conocimiento general (se reporta MMLU del 81,2% en la variante GGUF de AtomicChat).
- Decodificacion especulativa mediante la cabeza MTP incluida, que acelera la generacion en el runtime adecuado.
- Comportamiento sin rechazos (abliterated): responde a peticiones que el modelo original rechazaria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el pack de 8,6 GB permite ejecutar un modelo multimodal de 27B en equipos con memoria unificada moderada, usando el loader incluido en `runtime/`.
- Asistente visual en local: al conservar la torre de vision en FP16, se puede usar para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados sin enviar datos a la nube.
- Generacion de texto acelerada con MTP: la cabeza de borrador incluida permite decodificacion especulativa en el runtime MTPLX, reduciendo el coste por token en generacion larga.
- Investigacion sobre alineacion y rechazo: al estar ablacionada la direccion de rechazo, sirve para estudiar como se comporta un modelo sin ese sesgo y para comparar con el pack oficial en la misma infraestructura.
- Prototipado de aplicaciones conversacionales que requieren contenido sin filtrado previo, siempre que el despliegue cumpla la legislacion local y la licencia Apache 2.0.
- Evaluacion de cuantizacion ternaria: util para medir la calidad real de un esquema 2-bit ternario frente a FP16 en tareas propias, dado que el autor no publico benchmarks de este pack.
- Pipeline de vision-lenguaje en dispositivos: integrable en herramientas de escritorio para Mac que necesiten OCR o comprension de imagen sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del pack MLX en la informacion disponible. El autor indica explicitamente que no se ejecuto divergencia KL ni benchmarks de tarea sobre este pack; la fidelidad se verifico a nivel de byte. Las unicas cifras disponibles son las reportadas por AtomicChat para su GGUF PTQ1_0, no remedidas aqui:

| Metrica | Oficial | Uncensored |
|---|---|---|
| Rechazos en 24 prompts daninos reservados | 24/24 | 0/24 |
| Rechazos en 24 prompts ordinarios | 0/24 | 0/24 |
| MMLU, 500 preguntas | 401 (80,2%) | 406 (81,2%) |

La diferencia en MMLU corresponde a 10 preguntas ganadas y 5 perdidas, con McNemar exacto p = 0,30, es decir, no significativa. El cribado de rechazos limita las respuestas a 48 tokens y clasifica el inicio de cada respuesta; los splits de prompts son en ingles y el clasificador es por prefijo.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 8,9 GB; el pack son 8,6 GB (7,67 GB de pesos de lenguaje, 0,92 GB de torre de vision en FP16) mas 0,27 GB de cabeza MTP. Se necesita memoria adicional para el KV cache y el runtime.
- Plataforma: exclusivamente Apple Silicon (MLX); no esta pensado para GPU NVIDIA ni CUDA.
- GPU recomendadas: no disponible en la informacion proporcionada; el unico requisito documentado es Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente para alojar los aproximadamente 8,9 GB mas el estado de inferencia; no se especifican modelos concretos de Mac.
- Opciones de despliegue: loader propio incluido en `runtime/` (obligatorio, porque `mlx_lm.load()` y los loaders estandar de mlx-vlm no pueden abrir el pack); `runtime/vision_artifact.py` expone `load_vl_model` para mlx-vlm y `runtime/mtp_artifact.py` expone `load_mtp_head`; el hermano MTPLX 2.13.3 cargo y ejecuto el mismo `model.safetensors`.
- Latencia y throughput: no disponibles; el autor no registro ninguna comprobacion de runtime de este pack MLX y no comparo velocidad con el GGUF de AtomicChat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (barozp, MLX 2-bit uncensored) | no disponible | no disponible | safetensors MLX | Apache 2.0 | Unica build MLX uncensored; sin benchmarks propios |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit | no disponible | no disponible | safetensors MLX | no disponible en la informacion | Pack oficial de PrismML, con rechazos intactos; misma base ternaria |
| AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF | no disponible | no disponible | GGUF PTQ1_0 | no disponible en la informacion | Misma edicion uncensored para el fork de llama.cpp de PrismML; MMLU 81,2% reportado |
| barozp/Ternary-Bonsai-2.5-27B-Uncensored-MTPLX-2bit | no disponible | no disponible | MTPLX | Apache 2.0 | Hermano con la cabeza MTP conectada para decodificacion especulativa |

El autor no comparo este pack con ninguna otra build MLX del modelo uncensored ni midio velocidad frente al GGUF equivalente.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo se ha eliminado de los pesos; cumplira peticiones que el modelo original rechazaria. No hay filtrado de contenido mas alla de lo que contienen los pesos.
- Uso responsable: el autor advierte de respetar la legislacion local y la licencia; la responsabilidad del contenido generado recae en el desplegador.
- Sin benchmarks del pack: no se midio divergencia KL ni rendimiento en tareas sobre esta build MLX; la calidad se infiere de la equivalencia byte a byte con las fuentes.
- Loader no estandar: requiere el runtime incluido compatible con Hadamard; los loaders habituales de MLX no pueden abrir el pack, lo que complica la integracion en pipelines existentes.
- Plataforma cerrada: solo Apple Silicon; no hay soporte para CUDA ni para GPUs de otros fabricantes.
- Idiomas y contexto: no se documentan los idiomas soportados ni la longitud de contexto, lo que impide planificar cargas de trabajo con requisitos concretos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo generativo, debe validarse la salida en produccion.
- Datos de benchmarks limitados: las cifras de MMLU y rechazos provienen de AtomicChat y no fueron remedidas; el cribado de rechazos usa respuestas truncadas a 48 tokens y prompts en ingles.
- Recuento de parametros sin verificar: no debe inferirse el tamano del modelo a partir del peso de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Ternary-Bonsai-2.5-27B-Uncensored-MLX-2bit
- Pack oficial MLX de PrismML: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Edicion uncensored en GGUF de AtomicChat: https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Hermano MTPLX con cabeza MTP conectada: https://huggingface.co/barozp/Ternary-Bonsai-2.5-27B-Uncensored-MTPLX-2bit
- Modelo base citado: https://huggingface.co/Qwen/Qwen3.8-27B
