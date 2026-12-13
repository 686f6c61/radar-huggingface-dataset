# LeiGong/vlm_3d_tracking_annotator_opensource_checkpoints

## Resumen

Este repositorio no es un modelo entrenado por su autor, sino un espejo (mirror) de checkpoints de terceros. LeiGong publica copias byte a byte de 13 snapshots de Hugging Face de modelos de visión-lenguaje y texto, fijados en el commit concreto que se evaluó en el pipeline `open_source_vlm_test` del proyecto `vlm_3d_tracking_annotator` (rama `lei/open-source-vlm-eval`). El objetivo es preservar las revisiones exactas evaluadas, ya que los repositorios upstream pueden cambiar o desaparecer.

El repositorio agrupa modelos de familias muy distintas: la serie Qwen3.5 (0.8B, 2B, 4B, 9B y 27B en FP8), Qwen3.8-27B-FP8, Gemma 4 31B (bf16 y FP8-dynamic), MolmoPoint-8B y Molmo2-VideoPoint-4B de AllenAI, Muse-Glimmer-30B, Inkling-Small y GLM-5.3-Flash. El tamaño total del repo es de 1306,7 GB, dominado por los checkpoints grandes en bf16 y FP8.

Su relevancia es práctica para reproducibilidad: quien quiera replicar los resultados del pipeline de anotación de tracking 3D dispone de las revisiones exactas, con sus licencias originales incluidas. No hay pesos nuevos ni fine-tuning propio; cada carpeta es un snapshot upstream intacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agregado heterogeneo: transformers densos y arquitecturas especificas de cada upstream) |
| Parametros totales | variable por carpeta: 0.8B, 2B, 4B, 8B, 9B, 27B, 30B, 31B; Inkling-Small y GLM-5.3-Flash sin recuento publicado en la card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y FP8 (FP8-dynamic en Gemma 4 31B) |
| Idiomas soportados | no disponible |
| Licencia | other, `mixed-upstream-licenses` (cada carpeta conserva su LICENSE original) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No aplica un entrenamiento propio: el repositorio es un agregado de snapshots. Cada carpeta contiene los pesos en safetensors del repositorio upstream en el commit indicado, con sus ficheros de licencia y términos. Las arquitecturas incluyen transformers densos (Qwen3.5, Gemma 4), modelos de point tracking con componente de visión-lenguaje (MolmoPoint-8B, Molmo2-VideoPoint-4B, servidos por vLLM 0.29 con `trust_remote_code`), y arquitecturas propietarias de servicio específico (`MuseGlimmerForConditionalGeneration`, `InklingForConditionalGeneration`, `Glm5Next`).

La innovación técnica del repositorio es de ingeniería de reproducibilidad: fijación de commits, inclusión de licencias upstream y un `MIRROR_MANIFEST.json` con recuento de ficheros y commits del espejo. La carga se hace por subcarpeta con `huggingface_hub.snapshot_download` y `allow_patterns`, o apuntando `vllm serve` o `transformers` al subdirectorio local. Cinco carpetas están marcadas como evaluadas (Qwen3.5 0.8B/2B/4B/9B/27B-FP8, Qwen3.8-27B-FP8, Gemma 4 31B FP8-dynamic y MolmoPoint-8B); el resto figuran como planificadas y no evaluadas.

## Capacidades

- Generación de texto e image-text-to-text (pipeline declarado: `image-text-to-text`).
- Point tracking en vídeo: las carpetas de AllenAI (MolmoPoint-8B, Molmo2-VideoPoint-4B) están orientadas a tracking de puntos, con el tag `tap-vid-davis`.
- Anotación asistida de tracking 3D: caso de uso central del pipeline `vlm_3d_tracking_annotator` al que sirve el repositorio.
- Modelos de razonamiento y código: presumibles en la serie Qwen3.5 y GLM-5.3-Flash, aunque no se detallan capacidades por carpeta en la card.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Reproducción de experimentos: descargar la subcarpeta exacta evaluada en el pipeline `open_source_vlm_test` para replicar métricas sin riesgo de que el upstream haya cambiado de revisión.
- Anotación de tracking de puntos en vídeo: usar MolmoPoint-8B o Molmo2-VideoPoint-4B para generar anotaciones de puntos sobre secuencias, con el modelo servido en vLLM 0.29 y `trust_remote_code`.
- Comparativa A/B de precisión: emplear `google--gemma-4-31B-it` (bf16) frente a `RedHatAI--gemma-4-31B-it-FP8-dynamic` para medir la degradación introducida por la cuantización FP8-dynamic.
- Evaluación de modelos pequeños en hardware limitado: Qwen3.5-0.8B (1,6 GB) y Qwen3.5-2B (4,3 GB) permiten pruebas rápidas en una sola GPU consumer antes de escalar a modelos mayores.
- Servicio de inferencia con vLLM: apuntar `vllm serve` al subdirectorio local de Qwen3.5-27B-FP8 o Gemma 4 31B FP8-dynamic para desplegar un endpoint image-text-to-text sin depender de la disponibilidad del repo upstream.
- Archivo a largo plazo: conservar revisiones fijas de modelos que podrían retirarse o reetiquetarse en Hugging Face, útil en entornos de investigación con requisitos de trazabilidad.
- Pruebas de arquitecturas exóticas: las carpetas planificadas (Muse-Glimmer-30B, Inkling-Small, GLM-5.3-Flash) sirven para validar el soporte de vLLM 0.29 sobre arquitecturas nuevas antes de adoptarlas en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Qwen3.5-0.8B: 1,6 GB de pesos; cabe en cualquier GPU consumer con 4 GB o más.
- Qwen3.5-2B: 4,3 GB; GPU consumer de 8 GB.
- Qwen3.5-4B: 8,7 GB; GPU consumer de 12-16 GB.
- Qwen3.5-9B: 18,0 GB; GPU de 24 GB (RTX 4090, A10G) o 2x consumer.
- Qwen3.5-27B-FP8 y Qwen3.8-27B-FP8: 28,8 GB cada uno; una GPU de 40-48 GB (A100 40GB, L40S) o 2x RTX 4090.
- Gemma 4 31B FP8-dynamic: 31,0 GB; GPU de 48 GB o 2x 24 GB.
- Gemma 4 31B bf16: 58,3 GB; requiere una GPU de 80 GB o más (A100/H100).
- MolmoPoint-8B: 32,4 GB; GPU de 48 GB.
- Molmo2-VideoPoint-4B: 18,1 GB; cabe en una GPU de 48 GB según la card.
- Muse-Glimmer-30B: 55,5 GB en bf16; requiere 2x 48 GB.
- GLM-5.3-Flash: 305,8 GB en FP8; requiere 4x 80 GB Hopper con la arquitectura `Glm5Next` en vLLM.
- Inkling-Small: 495,4 GB; requiere tensor parallel sobre 4 o más GPUs de 180 GB.
- Despliegue: vLLM 0.29 (soporte declarado para Molmo2, MuseGlimmer, Inkling y, con versión específica, Glm5Next), `transformers` y `huggingface_hub.snapshot_download` para descarga selectiva por carpeta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (agregado) | 0.8B a 31B evaluados; hasta ~500 GB en planificados | no disponible | Mixta upstream | Hugging Face, mirror |
| Qwen3.5-27B-FP8 (upstream) | 27B | no disponible | upstream Qwen | Hugging Face, fuente canónica |
| Gemma 4 31B-it (upstream) | 31B | no disponible | upstream Google | Hugging Face, fuente canónica |
| MolmoPoint-8B (upstream) | 8B | no disponible | upstream AllenAI | Hugging Face, fuente canónica |

La comparación relevante no es de rendimiento sino de rol: este repositorio frente a los repositorios upstream individuales. La ventaja del mirror es la fijación de commits y la disponibilidad de la revisión evaluada; la desventaja es que duplica almacenamiento y no ofrece garantías de mantenimiento más allá de lo que haga el autor.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe citarse como modelo propio ni atribuirse a LeiGong la autoría de los pesos.
- Licencias mixtas: cada carpeta conserva la licencia upstream; el uso comercial depende de la licencia de cada modelo concreto y debe revisarse carpeta por carpeta.
- Cinco carpetas están planificadas y no evaluadas; no hay resultados del pipeline para ellas.
- El tamaño del repo (1306,7 GB) hace inviable una descarga completa en la mayoría de entornos; es obligatorio usar `allow_patterns` para bajar solo la subcarpeta necesaria.
- Riesgo de desactualización: si el upstream publica correcciones o retira pesos, el mirror mantiene la revisión antigua, lo que puede ser deseable para reproducibilidad pero no para producción.
- Dependencia de versiones específicas de vLLM (0.29, y una release con `Glm5Next` aún no identificada), lo que limita el despliegue con otras herramientas.
- Sin información sobre sesgos, alucinación, idiomas o comportamiento multilingüe; esos riesgos deben evaluarse en cada modelo upstream.
- Descargas y likes a cero: sin señal de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LeiGong/vlm_3d_tracking_annotator_opensource_checkpoints
- Repositorio GitHub del pipeline: https://github.com/XuweiyiChen/vlm_3d_tracking_annotator (rama `lei/open-source-vlm-eval`)
- Upstreams evaluados: https://huggingface.co/Qwen/Qwen3.5-0.8B, https://huggingface.co/Qwen/Qwen3.5-2B, https://huggingface.co/Qwen/Qwen3.5-4B, https://huggingface.co/Qwen/Qwen3.5-9B, https://huggingface.co/Qwen/Qwen3.5-27B-FP8, https://huggingface.co/Qwen/Qwen3.8-27B-FP8, https://huggingface.co/RedHatAI/gemma-4-31B-it-FP8-dynamic, https://huggingface.co/allenai/MolmoPoint-8B
- Upstreams planificados: https://huggingface.co/allenai/Molmo2-VideoPoint-4B, https://huggingface.co/google/gemma-4-31B-it, https://huggingface.co/meta-models/Muse-Glimmer-30B, https://huggingface.co/thinkingmachines/Inkling-Small, https://huggingface.co/zai-org/GLM-5.3-Flash
