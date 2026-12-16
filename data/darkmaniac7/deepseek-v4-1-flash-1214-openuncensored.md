# darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored

## Resumen

DeepSeek-V4.1-Flash-1214-OpenUncensored es un checkpoint derivado del modelo oficial DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek), publicado por el usuario darkmaniac7 el 15 de diciembre de 2026. Se trata de una edición de eliminación de rechazos (refusal-removal) realizada por OpenUncensored y aplicada sobre el checkpoint base, que sustituye 124 tensores en los shards que los contienen y conserva intacta la estructura de archivos, nombres de tensor, dtypes, formas e índice del checkpoint oficial (revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`).

El modelo es multimodal de tipo image-text-to-text, con pesos en formato FP8 (F8_E4M3 para pesos y F8_E8M0 para escalas), y está pensado para servirse directamente sin scripts de ensamblaje adicionales. Su relevancia radica en que permite ejecutar el modelo base sin los filtros de rechazo originales manteniendo compatibilidad total con los motores de inferencia que cargan el checkpoint oficial, y en que el autor publica una receta de despliegue medida sobre 4 GPU A100 80GB.

El repositorio pesa 510,3 GB, distribuido en 48 shards de safetensors, y se publica bajo licencia MIT. Existe además un repositorio de overlay de 1,7 GB para quienes ya dispongan del checkpoint oficial y quieran alternar entre ambos sin duplicar el almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); componentes de visión (vision tower) y tablas Engram; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar y el autor advierte de no inferir tamaño a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la receta de servicio menciona prefills fríos de 100K tokens) |
| Tipos de cuantizacion | FP8 (F8_E4M3 para pesos, F8_E8M0 para escalas); el tag del repo indica 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. La model card indica que el checkpoint contiene un vision tower, tablas Engram (que se construyen a partir del checkpoint oficial y son compatibles con esta versión) y expertos enrutados, lo que sugiere una arquitectura mixta con componentes de mezcla de expertos, pero no se especifican número de capas, dimensión de modelo ni número de expertos.

El entrenamiento del modelo base no está documentado en la información disponible. Respecto a la edición: se han modificado 124 tensores in-place en 40 de los 48 shards (`model-00003` a `model-00042`), concretamente `layers.N.attn.wo_b.weight` y `.scale` para las capas 0-31 (formas F8_E4M3 [5120, 8192] y F8_E8M0 [160, 256]) y `layers.N.ffn.shared_experts.w2.weight` y `.scale` para las capas 10-39 (F8_E4M3 [5120, 2304] y F8_E8M0 [160, 72]). Los shards `model-00001`, `model-00002` y `model-00043` a `model-00048` son idénticos byte a byte al checkpoint oficial. El autor verifica con sha256 por tensor que los 124 tensores editados coinciden con los del overlay publicado y que los 96.085 restantes coinciden con los oficiales.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text), según el pipeline declarado.
- Procesamiento de imágenes junto con texto, al incluir vision tower.
- Edición orientada a eliminar rechazos: el modelo no aplica los filtros de rechazo del checkpoint original en las capas y expertos compartidos modificados.
- Compatibilidad de carga directa con cualquier motor que cargue el checkpoint oficial de DeepSeek-V4.1-Flash, sin scripts ni orden de carga especial.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso y modo de pensamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio conversacional multimodal sin filtros de rechazo: el modelo puede atender peticiones de imagen y texto en un endpoint compatible con la API de chat completions (`/v1/chat/completions`), útil en entornos de investigación donde se necesita estudiar el comportamiento del modelo base sin la capa de rechazo.
- Evaluación comparativa de seguridad: al disponer de la versión oficial y de la editada con los mismos tensores salvo 124, permite medir el efecto de la edición de rechazo sobre benchmarks de seguridad y utilidad con una única receta de despliegue.
- Investigación sobre ediciones de pesos: los shards reescritos y la verificación sha256 por tensor facilitan reproducir y auditar la edición, y el overlay de 1,7 GB permite reconstruirla desde los archivos publicados por OpenUncensored.
- Despliegue en clústeres de GPU de 80 GB: la receta medida sobre 4x A100 80GB con TP4 permite servir una réplica por socket de CPU, y con 8 GPU añadir una segunda réplica para más usuarios concurrentes.
- Procesamiento de documentos largos con imágenes: los prefills fríos de 100K tokens medidos en la receta indican viabilidad para entradas de contexto muy largo combinando texto e imagen.
- Integración en pipelines existentes de DeepSeek-V4.1-Flash: al conservar `config.json`, tokenizador, plantilla de chat y `model.safetensors.index.json` oficiales, se puede sustituir el checkpoint en un despliegue ya existente sin cambiar el código de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo publica mediciones de infraestructura: 4x NVIDIA A100 80GB PCIe (una réplica TP4), límite de potencia 300 W por GPU, PCIe 4.0 x16, host con dos AMD EPYC 7302 y 377 GB de RAM, con HBM overclockeada a 1,94-2,1 GHz (stock 1,512 GHz) y offset de +200 MHz en núcleo; el servidor de 8 GPU con ambas réplicas ocupadas consume entre el 55 % (media) y el 71 % (pico) de una UPS de 2.700 W. No se reportan tokens por segundo ni latencias.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 510,3 GB en FP8 y la receta de referencia usa una réplica TP4 sobre 4x A100 80GB (320 GB de VRAM agregada).
- GPU recomendadas: 4x NVIDIA A100 80GB PCIe por réplica (medido); el motor `domrockt/dsv41-sm80-hostkv` está construido para GPU SM80 de 80 GB.
- No cabe en GPU de consumo: el tamaño del checkpoint (510 GB) y la configuración TP4 medida lo descartan en tarjetas como RTX 4090.
- Opciones de despliegue: motor `domrockt/dsv41-sm80-hostkv` con la receta `github.com/darkmaniac7/dsv41-flash-a100-recipe` (script `serve.sh`, variables `MODEL_DIR` y `R1_GPUS`); otros motores que carguen el checkpoint oficial deberían funcionar, aunque el autor solo ha medido el citado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Escalado: con 8 GPU se recomiendan dos réplicas TP4 independientes (una por socket de CPU) en lugar de TP8, para evitar colectivos de tensor-parallel por el camino inter-socket (SYS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OpenUncensored (este) | no disponible | no disponible | sin benchmarks publicados | MIT | Hugging Face, 510,3 GB |
| DeepSeek-V4.1-Flash-1214 (oficial) | no disponible | no disponible | sin datos en la información disponible | no disponible | Hugging Face (checkpoint base) |
| DeepSeek-V4.1-Flash-1214-Uncensored (OpenUncensored) | no disponible | no disponible | sin datos en la información disponible | MIT (según la model card) | Hugging Face (edición de origen) |
| DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay | no disponible | no disponible | sin datos en la información disponible | MIT | Hugging Face, 1,7 GB |

No se dispone de datos de benchmarks ni de especificaciones de parámetros y contexto para ninguno de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- La edición elimina los rechazos del modelo base: puede generar contenido que el checkpoint oficial rechazaría, con implicaciones legales y de seguridad según el uso.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Licencia MIT declarada por el autor; conviene verificar que la licencia del checkpoint base de DeepSeek permite la redistribución de derivados.
- El recuento de parámetros del repositorio está sin verificar y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- Solo se ha medido el motor `domrockt/dsv41-sm80-hostkv`; el comportamiento en otros motores es una expectativa del autor, no un resultado verificado.
- Las mediciones de rendimiento se hicieron con GPU overclockeadas (HBM a 1,94-2,1 GHz y +200 MHz de núcleo); con tarjetas de stock se espera un rendimiento unos pocos por ciento inferior, según estimación del autor no medida en este modelo.
- El checkpoint ocupa 510,3 GB, lo que exige almacenamiento NVMe y un host con suficiente RAM (377 GB en la configuración medida).
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored
- Checkpoint base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Edición de OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio overlay: https://huggingface.co/darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay
- Receta de servicio: https://github.com/darkmaniac7/dsv41-flash-a100-recipe
- Motor de inferencia: https://github.com/domrockt/dsv41-sm80-hostkv
