# kandinskylab/Kandinsky-ImageSR-2.0-GGUF

## Resumen

Kandinsky ImageSR 2.0 GGUF es la version cuantizada en formato GGUF del modelo de superresolucion de imagenes Kandinsky ImageSR 2.0, desarrollado por el laboratorio kandinskylab. Se trata de un modelo de difusion (DiT) orientado a tareas de image-to-image cuyo proposito es aumentar la resolucion de imagenes preservando detalle, con soporte para mejora a resolucion nativa (x1) y reescalado x2 y x4. Esta variante concreta empaqueta los pesos del transformer en cuantizacion Q8_0 (3,95 GiB en disco) y se distribuye junto a una configuracion compatible y un VAE de FLUX.1-schnell bajo licencia Apache-2.0.

El modelo cuenta con aproximadamente 3.958.950.976 parametros (unos 3,96 mil millones) y se integra en el ecosistema diffusers mediante la clase `KandinskyImageSRPipeline`. Su relevancia actual radica en que ofrece una alternativa cuantizada y de menor huella de memoria frente a los pesos originales en safetensors, lo que facilita su despliegue en entornos con VRAM limitada y su uso dentro de ComfyUI mediante un nodo dedicado del registro oficial.

La ficha se centra en la variante GGUF, pero conviene tener presente que el modelo base y otras variantes cuantizadas (INT8 ConvRot, W4A8 ConvRot) se publican por separado. La licencia del repositorio es MIT, lo que permite uso comercial sin restricciones adicionales mas alla de las que imponga el VAE de FLUX.1-schnell incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con arquitectura `kandinsky-imagesr`; VAE de FLUX.1-schnell |
| Parametros totales | 3.958.950.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo base dispone de INT8 ConvRot y W4A8 ConvRot en repos separados |
| Idiomas soportados | no disponible (modelo de imagen, no linguistico) |
| Licencia | MIT (repositorio); VAE de FLUX.1-schnell bajo Apache-2.0 |
| Formato de pesos | GGUF (transformer); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer de difusion (DiT) identificado en el ecosistema GGUF como `kandinsky-imagesr`, acoplado a un VAE de FLUX.1-schnell para la codificacion y decodificacion latente. El modelo opera en modo image-to-image: recibe una imagen de entrada y genera una salida mejorada o reescalada segun el factor seleccionado (x1, x2 o x4). El control de fidelidad frente a creatividad se expone mediante el parametro `creativity`, con rango de 0 a 8 y valor por defecto 4; en el modo x1 se aplica ademas un parametro `t` cuyo valor por defecto es 0,05 (0,025 en las mediciones de rendimiento).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni la presencia de etapas de RLHF o DPO. Tampoco se documentan innovaciones de atencion mas alla de la mencion a FlashAttention-3 en las mediciones de inferencia, que forma parte de la configuracion de ejecucion y no necesariamente del entrenamiento. La variante GGUF es una cuantizacion del modelo base; el autor no detalla el proceso de calibracion de la cuantizacion Q8_0 en la informacion disponible.

## Capacidades

- Superresolucion de imagenes a resolucion nativa (x1) y reescalado x2 y x4.
- Mejora de detalle y restauracion de imagenes de entrada mediante un pipeline image-to-image.
- Control ajustable de creatividad (0 a 8) para modular la fidelidad frente a la generacion de detalle nuevo.
- Procesamiento por teselas con solapamiento configurable (las mediciones usan 25 % de solapamiento y una tesela por llamada), lo que permite trabajar con imagenes de gran tamano.
- Integracion con ComfyUI mediante el nodo oficial `kandinsky-imagesr`.
- Ejecucion sobre CUDA con soporte de compilacion de bloques DiT y del decodificador VAE.
- No se documentan capacidades de texto, codigo, tool calling, agentes ni audio; el modelo es exclusivamente de imagen.

## Casos de uso

- Restauracion y ampliacion de fotografias: el modelo permite reescalar imagenes x2 o x4 manteniendo coherencia estructural, util para digitalizar archivos fotograficos o preparar material para impresion.
- Preparacion de assets para produccion grafica: con un factor x4 y una entrada de 1024 x 1024 se obtiene una salida de 4096 x 4096 en aproximadamente 4,25 s en H100, lo que encaja en pipelines de generacion de material a gran escala.
- Mejora de imagenes generadas por otros modelos: al ser image-to-image, puede aplicarse como paso final de un pipeline de difusion para aumentar la resolucion de salidas de modelos de texto a imagen.
- Integracion en ComfyUI para flujos de trabajo de artistas y disenadores: el nodo oficial permite encadenar el modelo con otros nodos de generacion y postprocesado sin escribir codigo.
- Postprocesado en pipelines de vision por computador: aumentar la resolucion de imagenes de entrada antes de tareas de deteccion o segmentacion que se beneficien de mas detalle.
- Procesamiento por teselas de imagenes de gran formato: el esquema de teselas con solapamiento permite abordar imagenes mayores que la resolucion de trabajo del modelo, util en cartografia, satelite o imagenes medicas de alta resolucion.
- Despliegue en entornos con VRAM limitada: la cuantizacion Q8_0 reduce la huella del transformer a 3,95 GiB en disco, lo que facilita su ejecucion en GPUs de gama alta de consumo.

## Benchmarks y rendimiento

El autor publica tiempos de inferencia en H100 80 GB (mediana de tres ejecuciones en caliente, entrada 1024 x 1024, 25 % de solapamiento, una tesela por llamada, `t = 0,025` en x1 y Creativity 4 en x2 y x4, con bloques DiT y decodificador VAE compilados y FlashAttention-3; el tiempo excluye la exportacion a PNG):

| Escala | Salida | GGUF Q8_0 compilado |
|---|---:|---:|
| x1 | 1024 x 1024 | 0,178 s |
| x2 | 2048 x 2048 | 1,52 s |
| x4 | 4096 x 4096 | 4,25 s |

La ejecucion compilada en x4 alcanzo un pico de 5,92 GiB de VRAM de PyTorch. No se han publicado en la informacion disponible resultados de benchmarks de calidad (PSNR, SSIM, LPIPS u otros) ni comparaciones numericas con modelos de superresolucion alternativos.

## Requisitos de hardware

- VRAM estimada: el pico medido en x4 compilado es de 5,92 GiB de VRAM de PyTorch; para x1 y x2 el consumo sera inferior, aunque no se detalla. A ello hay que sumar la memoria del VAE y del runtime.
- GPU recomendadas: H100 80 GB para las mediciones publicadas; por el bajo pico de VRAM, GPUs de consumo con 8 GB o mas podrian ser suficientes, aunque no se documenta oficialmente.
- Cabe en GPU de consumo: probablemente si, dado el pico de 5,92 GiB en x4; no confirmado por el autor para modelos concretos.
- Opciones de despliegue: runtime oficial `kandinsky-image-sr` (extra `[gguf]`), diffusers mediante `KandinskyImageSRPipeline`, y ComfyUI a traves del nodo `kandinsky-imagesr`.
- Latencia y throughput: 0,178 s (x1), 1,52 s (x2) y 4,25 s (x4) en H100 80 GB con la configuracion descrita; no se publican datos para otras GPUs.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos de superresolucion (por ejemplo, Real-ESRGAN, SwinIR o variantes de FLUX orientadas a upscaling) que permitan una comparacion rigurosa. El propio autor referencia su modelo de video superresolucion Kandinsky 6.0 Video Super-Resolution como alternativa para video, pero no se aportan metricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kandinsky ImageSR 2.0 GGUF | 3.958.950.976 | no aplica | MIT | Hugging Face, ComfyUI |
| Kandinsky 6.0 Video Super-Resolution | no disponible | no aplica | no disponible | Hugging Face, demo |
| Alternativas de superresolucion de imagen | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos especificos; al ser un modelo de imagen, puede amplificar artefactos o patrones presentes en la entrada y generar detalle plausible pero no real (alucinacion visual) en zonas de baja informacion.
- El parametro `creativity` alto puede introducir detalle inventado; para restauracion fiel conviene usar valores bajos.
- El procesamiento por teselas con solapamiento puede producir costuras visibles si el solapamiento es insuficiente.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar la cobertura de dominios (fotografia, ilustracion, satelite, medico, etc.).
- La licencia MIT del repositorio permite uso comercial, pero el VAE de FLUX.1-schnell incluido se distribuye bajo Apache-2.0; conviene verificar el cumplimiento de ambas.
- El rendimiento medido corresponde exclusivamente a H100 80 GB con compilacion y FlashAttention-3; en otras GPUs la latencia puede ser considerablemente mayor.
- La informacion sobre cuantizacion se limita a Q8_0 en este repositorio; otras variantes (INT8 ConvRot, W4A8 ConvRot) se publican por separado y no se detallan aqui.
- No se proporcionan metricas de calidad objetivas (PSNR, SSIM, LPIPS) que permitan validar la fidelidad de la reconstruccion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo Gradio: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Guia de ComfyUI en GitHub: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Modelo de video superresolucion (Kandinsky 6.0 VSR): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de video superresolucion: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Repositorio GitHub de video superresolucion: https://github.com/kandinskylab/kandinsky-video-sr
