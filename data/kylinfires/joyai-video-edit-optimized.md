# kylinfires/JoyAI-Video-Edit-optimized

## Resumen

JoyAI-Video-Edit-optimized es una bifurcación optimizada del modelo de edición de vídeo JoyAI-Video-Edit, desarrollado originalmente por JD Open Source (jd-opensource). El modelo base es un sistema de video-to-video que permite modificar secuencias de vídeo existentes guiándose por una imagen de referencia y una instrucción en lenguaje natural, manteniendo la coherencia temporal entre fotogramas. Esta bifurcación, publicada por el usuario kylinfires, no modifica la arquitectura del modelo sino que se centra en reducir los requisitos de despliegue mediante operadores portables, una cadena de herramientas de cuantización y la documentación de conclusiones medidas sobre precisión y consumo de VRAM.

La relevancia de esta versión radica en que hace viable la inferencia del modelo en GPUs de consumo. El modelo original en bf16 ocupa 31,8 GB de pesos, lo que exige hardware de gama alta. Mediante cuantización int8 por canal, la bifurcación reduce el peso a 15,2 GiB manteniendo e incluso mejorando la similitud de identidad de la referencia (0,359 frente a 0,314 del bf16). Además, incorpora técnicas de ahorro de memoria como el almacenamiento en caché de K/V del flujo de texto, la descarga de pesos a memoria de host y el streaming por bloques del DiT, que permiten ejecutar sesiones de vídeo en tarjetas de 16 GB e incluso de 8 GB.

El modelo está publicado bajo licencia Apache-2.0, soporta inglés y chino, y se integra en el ecosistema diffusers con pipeline de video-to-video. La bifurcación incluye herramientas de cuantización (RTN int4, int8, atención int8 + MLP int4) y un cliente WebSocket sin interfaz gráfica para validación automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con flujos separados de imagen y texto, 40 bloques |
| Parametros totales | Aproximadamente 16,1 B (8,05 B flujo de imagen + 8,05 B flujo de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | bf16, int8 por canal, int4 con group size 64, atencion int8 + MLP int4 (gs=16), fp8 para streaming |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 fragmentado), pesos cuantizados propios, fp8 para streaming por bloques |

## Arquitectura y entrenamiento

El modelo base JoyAI-Video-Edit emplea una arquitectura DiT (Diffusion Transformer) con 40 bloques, en la que cada bloque separa el procesamiento en dos flujos paralelos: un flujo de imagen (img_attn + img_mlp, 201 M de parametros por bloque) y un flujo de texto (txt_attn + txt_mlp, otros 201 M por bloque). Cada flujo representa el 49,5% de los parametros por bloque, lo que da un total de aproximadamente 16,1 B de parametros. La atención combina QK-norm con RoPE 3D para preservar la coherencia espacio-temporal entre fotogramas.

La bifurcación no reentrena el modelo: parte de los pesos del modelo base y aplica optimizaciones de despliegue. Entre ellas destacan la reimplementación en PyTorch puro de los kernels CUDA de `joyomni_ops` (LayerNorm+modulate, QK-norm+3D RoPE, RMSNorm) con una fidelidad verificada del 99,997% de elementos idénticos y una desviación máxima de 1 ulp de bf16, lo que permite ejecutar en ROCm y CPU. También añade capas lineales weight-only int4 e int8, y un mecanismo de streaming de bloques DiT que mantiene los 40 bloques en memoria de host y los intercambia por PCIe durante la inferencia. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Edición de vídeo guiada por instrucciones en lenguaje natural: transforma una secuencia de vídeo existente según un prompt textual.
- Transferencia de identidad mediante imagen de referencia: sustituye o preserva la identidad de la persona de referencia en el vídeo de salida.
- Coherencia temporal entre fotogramas gracias a la atención con RoPE 3D y al procesamiento por chunks de 8 fotogramas.
- Generación en streaming: procesa la secuencia por bloques con un estado de sesión persistente, lo que permite emitir fotogramas de forma continua.
- Soporte multilingüe de instrucciones en inglés y chino.
- Ejecución determinista: con `seed_everything(seed)`, dos sesiones consecutivas con el mismo prompt y semilla producen fotogramas idénticos (138 dB de PSNR).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso basado en agentes.

## Casos de uso

- Edición de vídeo en producción con GPUs de consumo: con la cuantización int8 (15,2 GiB) el modelo cabe en tarjetas de 16 GB como la RTX 5090, permitiendo editar clips de 840×480 a unos 0,31 s por chunk de 8 fotogramas tras el primer fotograma.
- Sustitución de identidad en postproducción: la imagen de referencia permite cambiar la persona que aparece en un vídeo manteniendo la coherencia temporal; con int8 la similitud de identidad medida es de 0,359, superior al bf16.
- Retoque de vídeo en directo o streaming interactivo: con el modo de streaming por bloques y una GPU de 8 GB se alcanzan 11,7 fps a 624×360 y 11,1 fps a 720×408 en sesiones de 81 fotogramas, adecuado para demostraciones en vivo o prototipos interactivos.
- Despliegue en estaciones de trabajo con 8 GB de VRAM: el modo `JOYOMNI_STREAM_DIT=1` mantiene los bloques DiT en memoria de host y permite ejecutar sesiones completas con un pico de 6,72 GiB, útil para equipos con GPUs de gama media.
- Automatización de pipelines de edición por lotes: el cliente WebSocket sin interfaz (`tools/jve_client.py`) permite encadenar trabajos con imagen de referencia, instrucción y secuencia de fotogramas de forma programática.
- Investigación en cuantización de modelos de difusión: la documentación de las pérdidas de PSNR y similitud de identidad por configuración (int8, int4, atención int8 + MLP int4) sirve como referencia para estudiar qué capas son sensibles a la cuantización en modelos de vídeo.
- Ejecución en hardware no NVIDIA: la reimplementación en PyTorch puro de los kernels permite ejecutar el modelo en ROCm y CPU, aunque con latencias mayores y sin datos de rendimiento publicados para esas plataformas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de la propia bifurcación sobre calidad y consumo, no benchmarks estándar de la comunidad (MMLU, HumanEval, etc.), que no aplican a un modelo de vídeo.

Calidad de cuantización (840×480, mismos pesos, material y prompt):

| Precision | Tamano de pesos | PSNR vs bf16 | Similitud de identidad |
|---|---:|---:|---:|
| bf16 (base) | 31,8 GB | — | 0,314 |
| int8 por canal | 15,2 GiB | 21,8 dB | 0,359 |
| int4 (gs=64) | 8,1 GiB | 19,0 dB | 0,103 |
| atencion int8 + MLP int4 (gs=16) | 11,4 GiB | 19,2 dB | 0,199 |

Consumo de VRAM y latencia (RTX 5090, 840×480, 41 fotogramas):

| Configuracion | VRAM estable | Primer fotograma | Chunk |
|---|---:|---:|---:|
| Base | 25,5 GiB | 1,8 s | 0,314 s |
| + K/V de texto + descarga de pesos | 19,5 GiB | 6,4 s | 0,280 s |
| + modo tight (sin CUDA graph) | 15,3 GiB | 10,7 s / 1,4 s (cache) | 0,314 s |
| + tight + KV int8 | 14,7 GiB | 10,7 s | 0,316 s |

Streaming en GPU de 8 GB (limite duro `JOYOMNI_VRAM_CAP_GB=8`):

| Metricas | Configuracion 16 GB | Streaming 8 GB |
|---|---:|---:|
| VRAM reservada estable | 14,48 GiB | 7,29 GiB |
| Pico asignado | 13,70 GiB | 6,57 GiB |
| Primer fotograma | 3,8 s | 4,3 s |
| Chunk (8 fotogramas) | 0,31 s | 0,77–1,32 s |

Rendimiento por resolucion en 8 GB (streaming + KV int8):

| Resolucion | VRAM pico | Fps sostenidos | Identidad ref↔out |
|---|---:|---:|---|
| 624×360 | 6,72 GiB | 11,7 fps | 0,29–0,42 |
| 720×408 | 7,14 GiB | 11,1 fps | 0,51–0,55 |
| 840×480 | 8,15 GiB | ~7 fps | 0,62–0,69 |

## Requisitos de hardware

- VRAM para inferencia en bf16: 31,8 GB de pesos, con un consumo estable medido de 25,5 GiB en RTX 5090 a 840×480; requiere GPUs de 32 GB o más (A100 40 GB, H100).
- VRAM con cuantización int8: 15,2 GiB de pesos; cabe en GPUs de 16 GB (RTX 5090, RTX 4080/4090 con margen limitado) y en A100 40 GB con holgura.
- VRAM con streaming por bloques: pico de 6,72–7,14 GiB a 624×360 y 720×408; viable en GPUs de 8 GB (RTX 3070/4060 Ti, etc.) con al menos 24 GiB de RAM de sistema.
- GPUs recomendadas: RTX 5090 para bf16 o int8 a 840×480; A100/H100 para despliegues de mayor volumen; GPUs de 8 GB con streaming para prototipos.
- Cabe en GPU de consumo: sí, con int8 en 16 GB y con streaming en 8 GB; el modo de 8 GB es aproximadamente 3 veces más lento por chunk (0,77–1,32 s frente a 0,31 s).
- Opciones de despliegue: el repositorio usa diffusers y scripts propios; incluye un cliente WebSocket sin interfaz (`tools/jve_client.py`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: 11,1–11,7 fps sostenidos en 8 GB a 624×360 y 720×408; unos 7 fps a 840×480 en 8 GB; 0,31 s por chunk de 8 fotogramas en 16 GB a 840×480.
- Restricciones de resolución: la VAE exige que ancho y alto sean múltiplos de 24 (640×368 es rechazado por el servidor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JoyAI-Video-Edit-optimized | ~16,1 B | 840×480, chunks de 8 fotogramas | Apache-2.0 | Hugging Face, ModelScope, GitHub | Bifurcación con cuantización y streaming para GPUs de 8–16 GB |
| JoyAI-Video-Edit (base) | ~16,1 B | No disponible | Apache-2.0 | GitHub jd-opensource | Modelo original en bf16, 31,8 GB de pesos; requiere GPU de 32 GB |
| Otros modelos de edición de vídeo | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantización int4 destruye la capacidad de sustitución de identidad por referencia (similitud 0,103 frente a 0,314 del bf16); solo int8 preserva esa capacidad. La información de identidad circula íntegramente por la vía de atención, por lo que cuantizar solo la atención a int4 también la invalida (0,027).
- El almacenamiento en caché de K/V del flujo de texto no es bit a bit equivalente a la inferencia completa: PSNR de 21,0 dB frente al modelo sin caché, aunque la similitud de identidad se mantiene (0,67–0,69).
- El modo `JOYOMNI_KV_DTYPE=int8` introduce una diferencia de 26,8 dB respecto a la caché en bf16; solo debe usarse cuando la VRAM sea el factor limitante.
- El streaming por bloques reduce la velocidad aproximadamente 3 veces (0,77–1,32 s por chunk frente a 0,31 s) y exige al menos 24 GiB de RAM de sistema.
- La doble memorización anticipada (`JOYOMNI_STREAM_PREFETCH=1`) está desactivada por defecto porque la salida diverge 25,5 dB respecto a la versión de un solo búfer.
- La reducción de resolución degrada la similitud de identidad: de 0,62–0,69 a 840×480 a 0,29–0,42 a 624×360.
- El modelo solo soporta instrucciones en inglés y chino; no se documenta soporte de otros idiomas.
- No se han publicado datos sobre sesgos, riesgo de alucinación visual ni comportamiento en dominios distintos al de los materiales de prueba.
- Aunque la licencia es Apache-2.0, el modelo base y los pesos derivados pueden estar sujetos a las condiciones del proyecto original; conviene revisar los términos de jd-opensource antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar alojados en el propio repositorio de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/kylinfires/JoyAI-Video-Edit-optimized
- Hugging Face (bifurcación referenciada en la model card): https://huggingface.co/kylinfires/Joy-face_change_optimized
- GitHub del proyecto original: https://github.com/jd-opensource/JoyAI-Video-Edit
- GitHub de la bifurcación: https://github.com/q760440238/Joy-face_change_optimized
- ModelScope: https://www.modelscope.cn/models/kylinfires/Joy-face_change_optimized
- Modelo base en Hugging Face: https://huggingface.co/jdopensource/JoyAI-Video-Edit
