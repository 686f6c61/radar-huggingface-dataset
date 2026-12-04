# FraserB-dev/sdxs-512-dreamshaper-onnx

## Resumen

SDXS-512-DreamShaper ONNX es una conversión no oficial del modelo de difusión IDKiro/sdxs-512-dreamshaper a formato ONNX, empaquetada específicamente para ejecutarse en el navegador mediante onnxruntime-web y WebGPU. El modelo original lo desarrollan los autores de SDXS (paper arXiv:2403.16627) y está construido sobre DreamShaper, un fine-tune de Stable Diffusion 1.5 orientado a calidad estética. Esta conversión la publica el usuario FraserB-dev y mantiene los pesos sin modificar: solo cambia el formato de serialización.

La relevancia de esta ficha es práctica: se trata de un text-to-image que genera una imagen de 512×512 en **un único paso** de muestreo Euler, sin guidance classifier-free. Esa característica, combinada con un UNet de 632 MB en fp16 y un decoder VAE minúsculo de 2 MB, permite inferencia local en el navegador con latencias de aproximadamente 1 segundo en un portátil Apple M-series y 5,6 segundos en un Galaxy Z Fold 5 con Adreno 740. No es un modelo de lenguaje: no tiene parámetros de contexto, ni tool calling, ni capacidades multilingües en el sentido conversacional.

El repositorio ocupa 0,9 GB y se distribuye bajo licencia CreativeML Open RAIL++-M, cuyas restricciones de uso (Attachment A) se aplican tanto a la conversión como a las imágenes generadas con ella. La información disponible no incluye datos de benchmarks de calidad de imagen más allá de los tiempos de inferencia medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + CLIP ViT-L/14 text encoder + VAE decoder), destilada a un paso |
| Parametros totales | no disponible (desglose por fichero: UNet 632 MB, text encoder 246 MB, VAE decoder 2 MB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de texto fija de 77 tokens CLIP |
| Tipos de cuantizacion | fp16 (pesos), entradas y salidas en float32 |
| Idiomas soportados | no disponible (el prompt de texto depende del tokenizer CLIP; el autor no declara idiomas) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | ONNX (opset 17), compatible con onnxruntime-web |
| Resolucion de salida | 512 × 512 |
| Pasos de muestreo | 1 paso Euler, sin guidance |
| Tamano del repo | 0,9 GB |
| Libreria | onnxruntime (onnxruntime-web 1.31.1 medido) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de SDXS-512-DreamShaper: un pipeline de difusión latente clásico de Stable Diffusion 1.5 con tres componentes exportados por separado. El text encoder es un CLIP ViT-L/14 que recibe `input_ids` int32 de forma [1, 77] y devuelve `last_hidden_state` [1, 77, 768]. El UNet recibe el latente ruidoso `sample` [1, 4, 64, 64], un `timestep` int64 escalar y los `encoder_hidden_states`, y produce `out_sample` [1, 4, 64, 64]. El VAE decoder es un autoencoder minúsculo que decodifica `latent_sample` [1, 4, 64, 64] a una imagen RGB [1, 3, 512, 512] con valores en el rango -1..1 y factor de escala 1.0.

La innovación clave del modelo original es la destilación a un solo paso: en lugar de las 20-50 iteraciones típicas de un sampler de difusión, SDXS aproxima la trayectoria completa en una única evaluación del UNet con timestep 999 y sigma 14,6146. El procedimiento de generación documentado es explícito: se muestrea ruido gaussiano, se escala por sigma, se normaliza, se pasa una vez por el UNet y se aplica la actualización `latents = noise - sigma * eps`. No hay classifier-free guidance, lo que elimina el coste de duplicar el batch en el UNet.

Sobre el proceso de conversión: `scripts/export.py` exporta el text encoder y el decoder en fp32 y luego los convierte a fp16 manteniendo entradas y salidas en float32; `scripts/export_unet16.py` exporta el UNet directamente desde pesos PyTorch fp16. El autor documenta un problema concreto: el conversor fp16 tipificó mal un nodo Cast en `time_proj` del UNet, lo que impedía que onnxruntime-web cargase el modelo. Las herramientas usadas fueron torch 2.15, diffusers 0.43 y opset 17. No se dispone de información sobre el dataset de entrenamiento original de SDXS en la información proporcionada.

## Capacidades

- Generación de imágenes text-to-image a 512×512 píxeles en un único paso de difusión.
- Inferencia en navegador mediante onnxruntime-web y WebGPU, sin servidor backend.
- Carga y liberación por partes de los tres componentes (text encoder, UNet, VAE decoder), lo que reduce el pico de memoria del tab.
- Ejecución en hardware consumer: portátiles Apple M-series y móviles Android con GPU Adreno.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No soporta visión de entrada ni audio.
- No dispone de modo thinking ni etiquetas think.
- El prompt de texto se limita a 77 tokens CLIP, con padding mediante el token end-of-text (49407).

## Casos de uso

- Generación de imágenes en aplicaciones web sin backend: el modelo se ejecuta íntegramente en el navegador del usuario con WebGPU, de modo que una app de edición o diseño puede ofrecer text-to-image sin coste de GPU en servidor y sin enviar prompts a terceros.
- Prototipado rápido de ideas visuales: con ~1 segundo por imagen en un portátil M-series, un diseñador puede iterar decenas de variaciones en una sesión sin esperas perceptibles.
- Herramientas creativas offline-first: al cargar los 880 MB desde almacenamiento del navegador, la generación funciona tras la primera descarga, lo que encaja en aplicaciones que deben operar con conectividad intermitente.
- Demos y workshops educativos: el pipeline de un solo paso y sin guidance es fácil de explicar y de instrumentar, y el código de generación cabe en unas pocas líneas de JavaScript.
- Generación de placeholders y assets de baja criticidad en pipelines de desarrollo web: imágenes de 512×512 para maquetas, fondos o thumbnails donde la latencia importa más que la fidelidad máxima.
- Aplicaciones móviles con WebGPU: el rendimiento medido en un Galaxy Z Fold 5 (~5,6 s por imagen, ~2,3 GB de pico en el tab) hace viable la generación bajo demanda en un dispositivo de gama alta sin infraestructura cloud.
- Investigación sobre destilación de difusión en el edge: sirve como referencia reproducible para comparar un sampler de un paso frente a pipelines multi-paso en el mismo hardware.

## Benchmarks y rendimiento

La información disponible no incluye métricas de calidad de imagen (FID, CLIP score, etc.). Solo se publican tiempos de inferencia medidos con onnxruntime-web 1.31.1, cargando y liberando cada parte desde el almacenamiento del navegador:

| Dispositivo | Tiempo por imagen | Pico de memoria del tab |
|---|---|---|
| Portátil Apple M-series (Chrome) | ~1,0 s | no disponible |
| Galaxy Z Fold 5 (Chrome 158, Adreno 740, subgroup features off) | ~5,6 s | ~2,3 GB |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM/ memoria: el modelo completo pesa unos 880 MB en fp16; el pico de memoria del tab medido en móvil es de ~2,3 GB, incluyendo buffers intermedios y el runtime de WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable. Verificado en Apple M-series (Chrome) y Adreno 740 (Chrome 158). No hay datos publicados para NVIDIA, AMD o Intel en esta conversión.
- Cabe en GPU consumer: sí, siempre que el navegador exponga WebGPU; el cuello de botella es la memoria del tab, no la VRAM dedicada.
- Opciones de despliegue: onnxruntime-web con WebGPU es el camino documentado. Al ser ONNX estándar (opset 17), los mismos ficheros pueden cargarse con onnxruntime nativo, pero el autor no publica recetas ni rendimientos para ese caso.
- Latencia y throughput: ~1,0 s/imagen en portátil M-series y ~5,6 s/imagen en Adreno 740. No se documenta throughput en batch ni latencia de carga inicial de los 880 MB.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Pasos | Contexto de texto | Licencia | Despliegue |
|---|---|---|---|---|---|
| SDXS-512-DreamShaper ONNX (esta ficha) | ~880 MB fp16 | 1 | 77 tokens CLIP | OpenRAIL++-M | Navegador (WebGPU) |
| IDKiro/sdxs-512-dreamshaper (original) | mismo modelo en PyTorch/diffusers | 1 | 77 tokens CLIP | OpenRAIL++-M | Python, GPU |
| Stable Diffusion 1.5 | ~4 GB fp16 (UNet + VAE + CLIP) | 20-50 típicamente | 77 tokens CLIP | CreativeML OpenRAIL-M | Python, GPU, ONNX |
| SDXL-Turbo | ~6,9 GB fp16 | 1-4 | 77 tokens CLIP (doble encoder) | OpenRAIL++-M | Python, GPU |

La comparación relevante es contra el modelo original: esta conversión no cambia pesos ni calidad, solo el formato y el runtime. Frente a SD 1.5, la ventaja es el coste de inferencia (un paso frente a decenas) y el tamaño (880 MB frente a ~4 GB). Frente a SDXL-Turbo, el modelo es sustancialmente más pequeño y está pensado para navegador, a costa de resolución (512 frente a 1024) y de fidelidad de prompt. No se dispone de datos de benchmarks comparativos de calidad en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor no es el desarrollador del modelo original; los pesos son idénticos, pero el empaquetado ONNX no está validado por IDKiro ni por los autores de SDXS.
- Resolución fija de 512×512; no se documenta soporte para otras resoluciones ni para aspect ratios no cuadrados.
- Sin classifier-free guidance: no hay scale de guidance ajustable, lo que limita el control sobre la adherencia al prompt.
- Ventana de texto de 77 tokens CLIP: prompts largos se truncan o se rellenan con el token end-of-text.
- Riesgo de sesgos heredados de DreamShaper y de los datos de entrenamiento originales de Stable Diffusion 1.5; la información disponible no detalla evaluaciones de sesgo.
- Riesgo de alucinación visual y de fallos en anatomía, texto en imagen y composiciones complejas, típicos de modelos de difusión de esta generación.
- Restricciones de licencia: CreativeML Open RAIL++-M incluye restricciones de uso en el Attachment A que aplican tanto a la conversión como a las imágenes generadas; es necesario revisarlas antes de uso comercial.
- Dependencia de WebGPU: en navegadores o dispositivos sin soporte WebGPU estable el modelo no se puede ejecutar según la receta documentada.
- Pico de memoria del tab de ~2,3 GB en móvil: puede provocar cierres en dispositivos con poca RAM disponible.
- El autor documenta un fallo del conversor fp16 en el nodo Cast de `time_proj` del UNet; cualquier reexportación debe verificar ese punto.
- Sin métricas de calidad publicadas (FID, CLIP score) en la información disponible.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/FraserB-dev/sdxs-512-dreamshaper-onnx
- Modelo original: https://huggingface.co/IDKiro/sdxs-512-dreamshaper
- Paper SDXS: https://arxiv.org/abs/2403.16627
- Código SDXS: https://github.com/IDKiro/sdxs
- Documentación de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
