# kylinfires/Joy-face_change_optimized

## Resumen

Joy-face_change_optimized es un fork optimizado de JoyAI-Video-Edit, un modelo de difusion para edicion de video a video orientado a la sustitucion de identidad facial (face change) en streaming. Lo desarrolla el usuario kylinfires sobre el modelo base de JD Open Source (jdopensource/JoyAI-Video-Edit) bajo licencia Apache-2.0. El objetivo declarado del fork no es mejorar la calidad del modelo original, sino reducir las barreras de despliegue mediante operadores portables, una cadena de herramientas de cuantizacion y resultados medidos de precision y consumo de VRAM.

El modelo resuelve el problema de ejecutar una tarea de edicion de video con requisitos de memoria muy altos (31,8 GB en bf16) en hardware de consumo. Para ello incorpora reimplementaciones en PyTorch puro de los kernels CUDA originales (LayerNorm+modulate, QK-norm+3D RoPE, RMSNorm), rutas de carga de pesos bf16 e int4/int8, y mecanismos de ahorro de memoria como el cacheo de K/V del flujo de texto, la descarga de pesos a RAM host y el streaming de bloques del DiT.

La relevancia actual del fork radica en sus conclusiones practicas verificadas: el modelo puede ejecutarse en tarjetas de 16 GB e incluso de 8 GB mediante configuraciones especificas, con una determinada degradacion de la similitud de identidad. El autor documenta que la cuantizacion int4 destruye la capacidad de cambio de identidad (la informacion de identidad transita por las rutas de atencion), mientras que int8 la preserva e incluso mejora la similitud reportada frente a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con flujos separados de imagen y texto, 40 bloques |
| Parametros totales | no disponible (se documentan 201 M por bloque para img_attn+img_mlp y otros 201 M para txt_attn+txt_mlp, es decir, ~16,1 B en los 40 bloques de ambos flujos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias de frames por chunks de 8 frames) |
| Tipos de cuantizacion | bf16, int8 (por canal), int4 (grupo 64), mixta attn-int8 + MLP-int4 (grupo 16), fp8 para streaming de bloques, int8 para cache K/V |
| Idiomas soportados | en, zh (segun tags de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards bf16) y pesos cuantizados propios (rutas JOYOMNI_DIT_SD_DIR y JOYOMNI_DIT_INT4_DIR) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del JoyAI-Video-Edit original: un transformer de difusion (DiT) de 40 bloques que mantiene dos flujos paralelos, uno de imagen (img_attn + img_mlp) y otro de texto (txt_attn + txt_mlp), con aproximadamente el 49,5% de los parametros por bloque en cada flujo. La edicion se realiza en modo video-to-video con una imagen de referencia y una instruccion de texto, generando frames por chunks de 8. El fork no reentrena el modelo; trabaja sobre los pesos publicados del modelo base.

La contribucion tecnica del fork es de infraestructura. Reimplementa en PyTorch puro los kernels CUDA de joyomni_ops (LayerNorm+modulate, QK-norm+3D RoPE, RMSNorm) con una validacion reportada del 99,997% de elementos identicos y una desviacion maxima de 1 ulp de bf16, lo que permite ejecutar en ROCm y CPU. Ademas introduce tres mecanismos de ahorro: cacheo de K/V del flujo de texto por paso de denoising (JOYOMNI_TEXT_KV), descarga de los pesos del flujo de texto a memoria host (JOYOMNI_TEXT_OFFLOAD) y streaming de bloques del DiT desde RAM (JOYOMNI_STREAM_DIT). El autor documenta que la reutilizacion del cache de K/V de texto no es bit-exacta frente a la inferencia completa (PSNR de 21,0 dB) pero mantiene la similitud de identidad.

## Capacidades

- Edicion de video a video con sustitucion de identidad facial a partir de una imagen de referencia y una instruccion de texto.
- Procesamiento en streaming por chunks de 8 frames, con soporte de sesiones continuas (hasta 81 frames documentados en una prueba).
- Generacion determinista por sesion tras fijar semilla (seed_everything), con reproducibilidad frame a frame documentada a 138 dB.
- Ejecucion en hardware sin CUDA (ROCm, CPU) gracias al fallback en PyTorch puro de los kernels.
- Cuantizacion weight-only int4 e int8 con scripts de calibracion RTN incluidos.
- Cacheo y reutilizacion de K/V del flujo de texto y de la referencia, con LRU en host.
- Cliente WebSocket sin cabeza (tools/jve_client.py) para automatizacion y validacion.
- Capacidades multilingues limitadas a en y zh segun los tags del modelo.
- No se documentan capacidades de tool calling, agentes ni audio.

## Casos de uso

- Edicion de video con sustitucion de rostro en produccion de contenido: el modelo permite reemplazar la identidad de un sujeto en un video manteniendo una imagen de referencia, con configuracion int8 en tarjetas de 16 GB para conservar la similitud de identidad (0,359 reportado frente a 0,314 en bf16).
- Prototipado en estaciones de trabajo con GPU de consumo: la configuracion de 16 GB con JOYOMNI_TEXT_OFFLOAD y JOYOMNI_TIGHT_VRAM permite ejecutar sesiones de 17 frames con pico de 13,7 GiB, adecuado para equipos con RTX 4090 o similares.
- Demos interactivas en tarjetas de 8 GB: con JOYOMNI_STREAM_DIT y resolucion 720x408 se alcanzan 11,1 fps con 7,14 GiB de pico, util para demostraciones en vivo o entornos con hardware limitado.
- Automatizacion por lotes de edicion de video: el cliente WebSocket sin cabeza permite encadenar sesiones con prompts y referencias distintas, y la reutilizacion de K/V de texto reduce el primer frame de 11,1 s a 1,4 s en cache hit.
- Investigacion sobre cuantizacion en modelos de difusion de video: el fork incluye scripts RTN int4/int8 y mediciones de PSNR y similitud de identidad que permiten estudiar el impacto de la precision en tareas de identidad.
- Despliegue en entornos sin CUDA: el fallback en PyTorch puro de los kernels permite ejecutar en ROCm o CPU, util para validacion en infraestructura heterogenea.
- Integracion en pipelines de edicion con resolucion controlada: la restriccion de dimensiones multiplos de 24 en el VAE stem obliga a usar resoluciones como 720x408 o 624x360, que el autor documenta como configuraciones estables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor reporta mediciones propias de calidad y rendimiento:

| Configuracion (840x480) | Peso | PSNR vs bf16 | Similitud de identidad |
|---|---:|---:|---:|
| bf16 (baseline) | 31,8 GB | — | 0,314 |
| int8 (por canal) | 15,2 GiB | 21,8 dB | 0,359 |
| int4 (gs=64) | 8,1 GiB | 19,0 dB | 0,103 |
| attn int8 + MLP int4 (gs=16) | 11,4 GiB | 19,2 dB | 0,199 |

| Configuracion de memoria (RTX 5090, 840x480, 41 frames) | VRAM estable | Primer frame | Chunk |
|---|---:|---:|---:|
| Baseline | 25,5 GiB | 1,8 s | 0,314 s |
| Texto K/V + offload | 19,5 GiB | 6,4 s | 0,280 s |
| Tight (sin graph) | 15,3 GiB | 10,7 s / 1,4 s (cache) | 0,314 s |
| Tight + KV int8 | 14,7 GiB | 10,7 s | 0,316 s |

| Streaming 8 GB (840x480) | VRAM reserved | Pico allocated | Primer frame | Chunk |
|---|---:|---:|---:|---:|
| 16 GB | 14,48 GiB | 13,70 GiB | 3,8 s | 0,31 s |
| 8 GB streaming | 7,29 GiB | 6,57 GiB | 4,3 s | 0,77-1,32 s |

| Resolucion (streaming 8 GB) | Pico VRAM | Fps sostenidos | Identidad |
|---|---:|---:|---|
| 624x360 | 6,72 GiB | 11,7 fps | 0,29-0,42 |
| 720x408 | 7,14 GiB | 11,1 fps | 0,51-0,55 |
| 840x480 | 8,15 GiB | ~7 fps | 0,62-0,69 |

## Requisitos de hardware

- VRAM para inferencia: 31,8 GB en bf16; 15,2 GiB con int8; 14,7 GiB con la configuracion tight + KV int8; 7,29 GiB con streaming de bloques en tarjetas de 8 GB.
- GPU recomendadas: RTX 5090 para las mediciones documentadas; cualquier GPU con 16 GB o mas para la configuracion int8; GPU de 8 GB para la configuracion streaming con resolucion reducida.
- Cabe en GPU de consumo: si, en RTX 4090 (16 GB o mas) con int8, y en GPUs de 8 GB con JOYOMNI_STREAM_DIT y resolucion 720x408 o 624x360.
- Memoria host: se recomienda 24 GiB de RAM o mas para el modo streaming (7,8 GiB de bloques de imagen en fp8 mas 7,5 GiB del flujo de texto).
- Opciones de despliegue: el fork usa diffusers y scripts propios de carga (JOYOMNI_DIT_SD_DIR, JOYOMNI_DIT_INT4_DIR); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no aplicables a este modelo de difusion).
- Latencia y throughput: primer frame de 1,4 s con cache hit y 10,7 s en frio en la configuracion tight; chunks de 0,28-0,32 s en 16 GB; 0,77-1,32 s en streaming de 8 GB; 11,1-11,7 fps sostenidos en 720x408 y 624x360.
- Restriccion de resolucion: ancho y alto deben ser multiplos de 24 (640x368 es rechazado por el servidor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Joy-face_change_optimized | ~16,1 B (40 bloques) | no disponible | Apache-2.0 | Hugging Face, ModelScope, GitHub | Fork optimizado para bajo VRAM |
| JoyAI-Video-Edit (base) | no disponible | no disponible | Apache-2.0 | jdopensource | Modelo original sin optimizaciones de memoria |
| Otros modelos de edicion de video | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion int4 destruye la capacidad de cambio de identidad: la similitud cae de 0,314 (bf16) a 0,103 (int4 gs=64); el autor concluye que la identidad transita por las rutas de atencion y que int4 no es viable para esta tarea.
- El cacheo de K/V del flujo de texto no es bit-exacto frente a la inferencia completa: PSNR de 21,0 dB, aunque la similitud de identidad se mantiene (0,67-0,69).
- El modo KV int8 introduce una diferencia de 26,8 dB frente al cache bf16 y solo debe usarse cuando la VRAM es muy ajustada.
- El streaming de bloques en 8 GB es aproximadamente 3 veces mas lento que la configuracion de 16 GB (~7 fps frente a ~11 fps) por el trafico PCIe de 7,8 GiB por chunk.
- La reduccion de resolucion degrada la similitud de identidad: de 0,62-0,69 en 840x480 a 0,29-0,42 en 624x360.
- El prefetch de doble buffer (JOYOMNI_STREAM_PREFETCH) esta desactivado por defecto porque la salida diverge 25,5 dB respecto al modo de buffer unico.
- La cuantizacion fp8 de bloques debe realizarse en GPU: la de CPU difiere en ~0,07% de elementos y provoca una deriva de 28,6 dB en la salida (corregido en la version actual).
- Restriccion de resolucion: ancho y alto deben ser multiplos de 24.
- Idiomas limitados a en y zh segun los tags; no se documentan sesgos especificos ni tasas de alucinacion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos heredados deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/kylinfires/Joy-face_change_optimized
- Modelo base: https://huggingface.co/jdopensource/JoyAI-Video-Edit
- GitHub del fork: https://github.com/q760440238/Joy-face_change_optimized
- GitHub del modelo original: https://github.com/jd-opensource/JoyAI-Video-Edit
- ModelScope: https://www.modelscope.cn/models/kylinfires/Joy-face_change_optimized
