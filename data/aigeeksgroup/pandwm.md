# AIGeeksGroup/PanDWM

## Resumen

PanDWM (Panoramic 4D Driving World Models) es un modelo generativo de mundo (*world model*) orientado a conduccion autonoma, desarrollado por AIGeeksGroup. Genera video panoramico de 360 grados de escenas de conduccion en cuatro pasos de denoising por ventana temporal y eleva los fotogramas generados a gaussianas 3D y 4D, lo que permite renderizar vistas novedosas con coherencia espacial y temporal. Los checkpoints publicados se distribuyen como diccionarios de estado de PyTorch (`torch.save`) y el repositorio ocupa 41,4 GB.

El paquete incluye cuatro componentes: un estudiante autorregresivo de video de cuatro pasos (13 GB), un profesor causal guiado de 50 pasos de inferencia usado en la destilacion (13,6 GB), un decodificador feed-forward de gaussianas 3D y 4D (220 MB) y un refinador de render para vistas desplazadas lateralmente (13,6 GB). El modelo se apoya en Stable Diffusion 3.5 Medium para el VAE y los codificadores de texto, y en Depth Anything 3 para el reetiquetado de rangos de las gaussianas.

Su relevancia radica en que combina generacion de video panoramico con representacion explicita 3D/4D en un unico pipeline, lo que lo hace util para simulacion de conduccion, aumento de datos y evaluacion de planificadores. La licencia es la Stability AI Community License, con restricciones para uso comercial segun el acuerdo del proveedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video autorregresivo (derivado de Stable Diffusion 3.5 Medium) con decodificador feed-forward de gaussianas 3D/4D |
| Parametros totales | No disponible (el checkpoint del estudiante pesa 13 GB en fp32/fp16; el numero exacto de parametros no se indica) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana temporal autorregresiva; no se especifica numero de fotogramas) |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch state dict; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (el prompt textual se procesa con los codificadores de texto de SD 3.5 Medium) |
| Licencia | Stability AI Community License (`stabilityai-community`), con terminos adicionales de nuScenes (CC BY-NC-SA 4.0) para el indice de evaluacion |
| Formato de pesos | PyTorch `torch.save` (`.pth`) |

## Arquitectura y entrenamiento

PanDWM es un modelo de difusion de video que genera video panoramico de 360 grados en cuatro pasos de denoising por ventana temporal. El estudiante autorregresivo (`pandwm_video_v84i4250_ema.pth`, pesos EMA en el paso 4250) se obtuvo por destilacion a partir de un profesor causal guiado de 50 pasos (`stage1_causal_20000.pth`, paso 20.000 de la etapa 1). El pipeline se completa con un decodificador feed-forward que convierte los fotogramas generados en gaussianas 3D y 4D (`pandwm_gs_decoder_G3b_2000.pth`) y un refinador de render para vistas desplazadas lateralmente (`pandwm_render_refiner_v1_4000.pth`).

El modelo reutiliza el VAE y los codificadores de texto de Stable Diffusion 3.5 Medium, y emplea Depth Anything 3 (`DA3-LARGE-1.1` y `DA3METRIC-LARGE`) para el reetiquetado de rangos de las gaussianas. El entrenamiento y la evaluacion se realizan sobre el dataset nuScenes. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la generacion en cuatro pasos con elevacion directa a gaussianas 3D/4D, lo que reduce el coste de inferencia frente al profesor de 50 pasos y habilita renderizado de vistas novedosas.

## Capacidades

- Generacion de video panoramico de 360 grados de escenas de conduccion.
- Generacion autorregresiva por ventanas temporales con cuatro pasos de denoising.
- Elevacion de fotogramas generados a gaussianas 3D y 4D.
- Renderizado de vistas novedosas, incluido refinado de vistas desplazadas lateralmente.
- Acondicionamiento textual mediante los codificadores de texto de Stable Diffusion 3.5 Medium.
- Reetiquetado de rangos de profundidad mediante Depth Anything 3.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de generacion en cuatro pasos, representacion Gaussiana 3D/4D y refinador de render.

## Casos de uso

- Simulacion de conduccion autonoma: el modelo genera video panoramico de 360 grados de escenas de conduccion en cuatro pasos por ventana, lo que permite construir entornos sinteticos para entrenar y validar planificadores sin depender de grabaciones reales.
- Aumento de datos para percepcion: a partir de secuencias de nuScenes, el modelo puede generar vistas novedosas y variaciones de escena que amplian la diversidad de los conjuntos de entrenamiento de detectores y segmentadores.
- Renderizado de vistas novedosas: el decodificador de gaussianas 3D/4D y el refinador de render permiten obtener vistas desplazadas lateralmente coherentes con la escena original, util para validar la consistencia geometrica de modelos de percepcion.
- Evaluacion de world models: el checkpoint del profesor causal de 50 pasos sirve como referencia de calidad frente al estudiante de cuatro pasos, lo que facilita estudios de destilacion y comparativas de fidelidad.
- Generacion de video condicionada por texto: los codificadores de texto de SD 3.5 Medium permiten describir la escena en el prompt y generar la secuencia correspondiente, util para prototipado de escenarios de trafico.
- Investigacion en representaciones 4D: las gaussianas 4D generadas por el decodificador permiten estudiar la coherencia temporal de escenas dinamicas y comparar con enfoques basados en NeRF o en video implicito.
- Validacion de pipelines de conduccion: el indice de evaluacion de 12 Hz con 35.364 fotogramas de las 150 escenas de validacion de nuScenes permite reproducir las metricas reportadas y comparar variantes del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el indice de evaluacion (`data/nuscenes_interp_12Hz_infos_val_with_bid_caption.pkl`) se uso para todas las cifras reportadas y que las metricas incluyen FVD (con I3D), FID (con Inception) y LPIPS (con VGG), pero no se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los checkpoints del estudiante y del refinador pesan 13 GB y 13,6 GB respectivamente, por lo que en fp16 se requiere al menos ese orden de magnitud de VRAM, mas el VAE y los codificadores de texto de SD 3.5 Medium.
- GPU recomendadas: no disponible. Por el tamano de los checkpoints, se requiere una GPU de gama alta con al menos 24 GB de VRAM para el estudiante y el refinador; el decodificador de gaussianas (220 MB) es ligero.
- Cabe en consumer GPU: no disponible de forma explicita; el estudiante de 13 GB en fp16 podria caber en GPUs consumer de 24 GB o mas, pero no se documenta.
- Opciones de despliegue: los checkpoints son diccionarios de estado de PyTorch (`torch.save`) y se cargan desde el repositorio de codigo (https://github.com/AIGeeksGroup/PanDWM). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El estudiante genera en cuatro pasos de denoising por ventana frente a los 50 pasos del profesor, lo que reduce el coste de inferencia, pero no se reportan tiempos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PanDWM | No disponible (checkpoint de 13 GB) | No disponible | No disponible | Stability AI Community License | Hugging Face (AIGeeksGroup/PanDWM) |
| OmniNWM | No disponible | No disponible | No disponible | No disponible | Hugging Face (Arlolo0/OmniNWM) |
| Stable Diffusion 3.5 Medium | No disponible | No disponible | No disponible | Stability AI Community License | Hugging Face (stabilityai/stable-diffusion-3.5-medium) |

La informacion disponible solo permite identificar OmniNWM como referencia cercana (comparte el indice de evaluacion de nuScenes) y Stable Diffusion 3.5 Medium como base del VAE y los codificadores de texto. No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El modelo se entrena con nuScenes, por lo que hereda los sesgos de ese dataset (escenas urbanas y condiciones de captura especificas).
- Riesgo de alucinacion: no disponible de forma explicita; como modelo generativo de video, puede producir contenido visual no fiel a la escena real.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto temporal ni el soporte multilingue del acondicionamiento textual.
- Restricciones de licencia: el modelo de video y el refinador se distribuyen bajo la Stability AI Community License, con restricciones para uso comercial segun el acuerdo. El indice de evaluacion derivado de nuScenes se distribuye bajo CC BY-NC-SA 4.0, lo que prohibe el uso comercial de ese fichero.
- Pesos de terceros no incluidos: Stable Diffusion 3.5 Medium, Depth Anything 3 e I3D deben descargarse por separado y quedan bajo sus propias licencias.
- Caveats para produccion: los checkpoints son diccionarios de estado de PyTorch sin variantes cuantizadas documentadas; el despliegue requiere cargar el codigo del repositorio y las dependencias de terceros. No se documentan latencias ni throughput en produccion.
- Verificacion de integridad: la model card recomienda verificar todos los ficheros con `sha256sum -c SHA256SUMS` tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/AIGeeksGroup/PanDWM
- Repositorio de codigo: https://github.com/AIGeeksGroup/PanDWM
- Licencia Stability AI Community: https://stability.ai/community-license-agreement
- Stable Diffusion 3.5 Medium: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Depth Anything 3 (DA3-LARGE-1.1): https://huggingface.co/depth-anything/DA3-LARGE-1.1
- Depth Anything 3 (DA3METRIC-LARGE): https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Codigo Depth Anything 3: https://github.com/ByteDance-Seed/Depth-Anything-3
- I3D (TATS): https://github.com/songweige/TATS
- OmniNWM: https://huggingface.co/Arlolo0/OmniNWM
- Dataset nuScenes: https://www.nuscenes.org/
