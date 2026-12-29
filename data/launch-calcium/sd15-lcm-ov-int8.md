# launch-calcium/sd15-lcm-ov-int8

## Resumen

sd15-lcm-ov-int8 es una conversión de Stable Diffusion 1.5 con el adaptador LCM-LoRA fusionado, exportada a formato OpenVINO IR y comprimida a INT8 para generar imágenes de texto en CPU. Lo publica el usuario `launch-calcium` bajo la librería `diffusers`, con la finalidad declarada de ofrecer text-to-image rápido sin GPU.

El modelo resuelve la latencia típica de SD 1.5 en CPU combinando dos técnicas: el scheduler `LCMScheduler` con LCM-LoRA fusionado (`lora_scale=1.0`), que permite generar con 4 pasos y `guidance_scale=1.0` sin CFG, y la compresión de pesos con NNCF (`INT8_ASYM`) sobre el `text_encoder` y el UNet. El repositorio pesa 1,2 GB e incluye un decodificador TAESD opcional de 2,4 MB para acelerar la decodificación.

La relevancia de esta conversión es su despliegue en entornos sin aceleración hardware: según las mediciones del autor, en una máquina de 8 vCPU se obtienen entre 5,4 y 5,8 segundos por imagen a 512x512 con 4 pasos y decodificador TAESD, y 8,95 s con el VAE completo de SD. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que es una publicación reciente y sin validación comunitaria.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) con LCM-LoRA fusionado; exportada a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; no se indica límite de tokens del prompt) |
| Tipos de cuantizacion | INT8 (`INT8_ASYM` de NNCF) en `text_encoder` y `unet`; fp16 en `vae_encoder` y `vae_decoder`; TAESD opcional |
| Idiomas soportados | no disponible (el prompt se procesa con el tokenizer CLIP de SD 1.5, orientado a inglés) |
| Licencia | openrail (CreativeML OpenRAIL-M para la base, MIT para LCM-LoRA) |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` + `openvino_model.bin`); configuración de pipeline `model_index.json` compatible con diffusers y optimum-intel |

Tamaño de los componentes según la model card: UNet 861 MB (INT8), text encoder 124 MB (INT8), VAE decoder 99 MB (fp16), VAE encoder 68 MB (fp16), TAESD decoder y encoder 2,4 MB cada uno.

## Arquitectura y entrenamiento

La base es `stable-diffusion-v1-5/stable-diffusion-v1-5` (variante fp16), un modelo de difusión latent con un UNet, un VAE y un text encoder CLIP. Sobre ella se carga el adaptador `latent-consistency/lcm-lora-sdv1-5` y se fusiona con `lora_scale=1.0`, estableciendo el `LCMScheduler`. LCM-LoRA (véase el paper arXiv:2311.05556) destila el modelo de difusión en un modelo de consistencia latente, lo que permite muestrear en 4 pasos con `guidance_scale=1.0`, sin clasificador libre de guía y sin duplicar el coste del batch en CFG.

El proceso de conversión, documentado por el autor en el script `convert_and_push.py` del repositorio `launch-calcium/sd15-t2i-cpu`, consta de cuatro pasos: carga del modelo fp16 con `LCMScheduler`, fusión y descarga de los pesos LoRA, exportación a OpenVINO con `optimum.exporters.openvino.main_export(task="stable-diffusion", ov_config=OVConfig(dtype="fp16"))`, y compresión de pesos con `nncf.compress_weights(..., mode=INT8_ASYM)` sobre `text_encoder` y `unet`. Además, se copia el autoencoder ligero de `rupeshs/taesd-ov` en la carpeta `taesd/`.

No se documentan datos de entrenamiento propios: no hay tokens, composición de dataset ni fases de RLHF o DPO específicas de esta conversión. La única innovación técnica relevante es la combinación de LCM-LoRA, cuantización INT8 y grafo estático OpenVINO con formas fijas (512x512, batch 1) para ejecución en CPU.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) a 512x512 con el pipeline `OVStableDiffusionPipeline`.
- Muestreo rápido por consistencia: 4 pasos con `guidance_scale=1.0` mediante `LCMScheduler`.
- Inferencia exclusivamente en CPU mediante OpenVINO, con `PERFORMANCE_HINT="LATENCY"` y control del número de hilos (`INFERENCE_NUM_THREADS`).
- Decodificación VAE en dos variantes: VAE completo de SD (fp16) o TAESD (más rápido, con color ligeramente estilizado).
- Exportación con formas dinámicas (`dynamic_shapes=True`) o reshape estático para batch, altura y anchura concretos.
- No se declaran capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Generación de miniaturas y placeholders en servidores sin GPU: el pipeline corre en OpenVINO sobre CPU con 4 pasos, útil para entornos de CI o servidores de bajo coste que no pueden pagar una GPU.
- Prototipado rápido de prompts: la latencia de 5,4–5,8 s por imagen a 512x512 con TAESD permite iterar sobre descripciones y estilos sin encolar trabajos en un servicio GPU.
- Procesos por lotes nocturnos en máquinas de propósito general: el modelo ocupa algo más de 1 GB en disco y no requiere VRAM, encajando en contenedores con CPU compartida.
- Experimentación en investigación con requisitos de reproducibilidad: al ser una conversión determinista de un checkpoint público con LCM-LoRA fusionado, sirve para comparar calidad de cuantización INT8 frente a fp16.
- Componente de demostración en Spaces de Hugging Face: el propio autor publica una Space de benchmark en CPU, de modo que el modelo se puede usar como referencia en aplicaciones demo.
- Integración en pipelines `diffusers` existentes: `OVStableDiffusionPipeline` mantiene la interfaz de generación de imágenes, por lo que puede sustituir a un pipeline de SD 1.5 en entornos sin CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible. El autor sí publica mediciones de tiempo en una máquina de 8 vCPU `cpu-upgrade` a 512x512:

| Pasos | Decoder | Tiempo por imagen |
|---|---|---|
| 4 | TAESD | 5,4–5,8 s |
| 4 | VAE completo de SD | 8,95 s |
| 8 | TAESD | ~17 s |

No hay tablas comparativas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para ejecución en CPU. No se publica un requisito de memoria RAM explícito, pero el repositorio ocupa 1,2 GB en disco y la carga en memoria de los grafos INT8 puede estimarse por debajo de los 2 GB.
- GPU: no aplica de forma nativa, aunque OpenVINO también soporta dispositivos GPU si se cambia el argumento `device`.
- Consumer GPU: el modelo cabe en cualquier GPU doméstica por tamaño, pero su propósito declarado es CPU.
- Despliegue: `optimum-intel` 1.23.0 y OpenVINO 2025.1.0 con `diffusers` 0.33.0, mediante `OVStableDiffusionPipeline.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a difusión.
- Rendimiento: 5,4–5,8 s por imagen a 512x512 con 4 pasos y TAESD en 8 vCPU; 8,95 s con VAE completo; ~17 s con 8 pasos y TAESD.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Los modelos directamente relacionados son los propios orígenes de la conversión:

| Modelo | Relación | Parámetros | Contexto | Licencia |
|---|---|---|---|---|
| stable-diffusion-v1-5/stable-diffusion-v1-5 | Modelo base | no disponible | no aplica | openrail / CreativeML OpenRAIL-M |
| latent-consistency/lcm-lora-sdv1-5 | Adaptador LoRA fusionado | no disponible | no aplica | MIT |
| launch-calcium/sd15-lcm-ov-int8 | Esta conversión | no disponible | no aplica | openrail |

## Limitaciones y advertencias

- Validación comunitaria nula: 0 descargas y 0 likes; no hay informes independientes sobre calidad o estabilidad del pipeline.
- Cuantización INT8 de `text_encoder` y `unet`: puede degradar la fidelidad de las imágenes respecto a la versión fp16; no se han publicado métricas de calidad comparadas.
- El decodificador TAESD es más rápido pero el autor advierte de colores ligeramente estilizados frente al VAE completo.
- Estilos de LCM con `guidance_scale=1.0`: se sacrifica control fino mediante CFG, lo que limita ajustes estéticos con negative prompts.
- No se documenta el idioma soportado; el tokenizer CLIP de SD 1.5 está orientado a inglés y los prompts en otros idiomas pueden degradar el resultado.
- Licencia heredada: CreativeML OpenRAIL-M (openrail) de la base más MIT para LCM-LoRA. Incluye restricciones de uso del Artículo 4 de OpenRAIL que deben revisarse antes de uso comercial.
- No se especifican límites de resolución; el script de ejemplo fija formas estáticas 512x512 con batch 1, por lo que otros tamaños requieren reshape y recompilación.
- Probado con versiones concretas (`optimum-intel` 1.23.0, OpenVINO 2025.1.0, `diffusers` 0.33.0); el uso de otras versiones no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/launch-calcium/sd15-lcm-ov-int8
- Paper LCM-LoRA: https://arxiv.org/abs/2311.05556
- Script de conversión y repositorio relacionado: `launch-calcium/sd15-t2i-cpu` (script `convert_and_push.py`)
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Adaptador LoRA: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- TAESD OpenVINO: https://huggingface.co/rupeshs/taesd-ov
- Demo de benchmark en CPU: https://hf.co/chat?mode=ml-intern&prompt=Try%20launch-calcium%2Fsd15-lcm-ov-int8%20in%20a%20CPU%20text-to-image%20Space%20and%20benchmark%20it
