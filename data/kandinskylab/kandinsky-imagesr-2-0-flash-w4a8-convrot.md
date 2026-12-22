# kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot

## Resumen
Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot es una versión cuantizada en formato W4A8 ConvRot del transformer de Kandinsky-ImageSR-2.0-Flash, un modelo de superresolución de imagen desarrollado por kandinskylab. El modelo resuelve la tarea de reescalado de imágenes (image-to-image) con factores de ×1, ×2 y ×4, y esta variante reduce el peso en memoria del transformer mediante cuantización de 4 bits en pesos y 8 bits en activaciones, manteniendo la calidad de la versión BF16.

El modelo base Flash pertenece a la familia Kandinsky ImageSR 2.0 (que incluye también un modelo original de 4B parámetros) y está diseñado para ejecutarse en una sola GPU, con soporte para ComfyUI y la librería diffusers. Su relevancia radica en que permite superresolución de alta calidad con un consumo de memoria notablemente menor (4,72 GiB de pico frente a 7,42 GiB en BF16 en una H100), lo que facilita su despliegue en entornos con VRAM limitada.

La cuantización W4A8 ConvRot se distribuye como un único archivo safetensors que debe combinarse con el bundle BF16 de Flash (que aporta configuración y VAE). El repositorio ocupa 1,2 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para superresolución (image-to-image) con atención de vecindad (NATTEN) |
| Parametros totales | No disponible (el modelo Flash se describe como "Flash 2B" en el vídeo de presentación; el modelo original de la familia es de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; no se especifica resolución máxima de entrada) |
| Tipos de cuantizacion | W4A8 ConvRot (4 bits en pesos, 8 bits en activaciones); el modelo base ofrece BF16, GGUF Q8_0 e INT8 ConvRot |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT (el VAE FLUX.1-schnell es Apache 2.0; TAEF1 es una descarga opcional separada) |
| Formato de pesos | safetensors (archivo único `Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot.safetensors`) |

## Arquitectura y entrenamiento
El modelo es un transformer de difusión para superresolución de imágenes que emplea atención de vecindad (neighborhood attention) acelerada mediante NATTEN cuando está disponible; sin NATTEN, el runtime recurre a una implementación más lenta en PyTorch. La variante W4A8 ConvRot aplica cuantización de pesos a 4 bits y activaciones a 8 bits con rotación de canales (ConvRot), una técnica que reduce el error de cuantización en capas convolucionales y de atención. La cuantización reduce principalmente la memoria de pesos; la latencia depende de los kernels disponibles.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que el modelo es de imagen y la model card no los detalla. Como innovaciones destacables, el modelo soporta factores de reescalado ×1, ×2 y ×4, ofrece un modo de previsualización opcional con un autoencoder más pequeño (TAEF1) a costa de detalle, y requiere mantener la compilación del DiT desactivada y la atención en modo nativo. No se deben mezclar pesos del modelo 4B con los de Flash.

## Capacidades
- Superresolución de imagen con factores de ×1, ×2 y ×4.
- Pipeline image-to-image compatible con la librería diffusers.
- Control de "creativity" (por ejemplo, valor 4) para ajustar el nivel de detalle generado.
- Integración con ComfyUI mediante un grafo de ejemplo y nodos oficiales (Kandinsky ImageSR 2.0, registry 0.2.0 o superior).
- Modo de previsualización rápida con el autoencoder TAEF1 (opcional, con pérdida de detalle).
- Ejecución en un único dispositivo (single device).
- Soporte de backend Triton en ComfyUI (`--enable-triton-backend`) para igualar los píxeles de la versión W4A8 standalone.
- No dispone de capacidades de texto, tool calling, agentes ni multilingües, al ser un modelo exclusivamente de imagen.

## Casos de uso
- Restauración y ampliación de fotografías antiguas o de baja resolución: el modelo puede aplicar un factor ×4 sobre imágenes de 256² para obtener 1024² en aproximadamente 0,25 s en una H100, lo que lo hace adecuado para procesado por lotes de archivos fotográficos.
- Mejora de miniaturas y assets en pipelines de comercio electrónico: se integra en flujos image-to-image para generar versiones de alta resolución de productos a partir de imágenes pequeñas, con control de creatividad para no alterar la fidelidad del producto.
- Preprocesado para modelos de visión por computador: ampliar imágenes de entrada antes de pasarlas a detectores o segmentadores que requieren resoluciones mínimas, reduciendo el coste de memoria gracias a la cuantización W4A8.
- Generación de fondos y texturas en estudios de diseño: el soporte en ComfyUI permite incorporar el nodo de superresolución en grafos de generación de imagen para escalar resultados intermedios sin salir del entorno.
- Restauración de fotogramas en proyectos de vídeo: aunque existe un modelo específico de vídeo SR (Kandinsky-6.0-VSR), esta variante puede usarse fotograma a fotograma para escenas cortas o como referencia de calidad.
- Despliegue en entornos con VRAM limitada: al reducir el pico de memoria a 4,72 GiB frente a 7,42 GiB en BF16, es viable en GPUs de gama media (por ejemplo, RTX 4090 de 24 GB) para servir peticiones de superresolución en producción.
- Investigación en cuantización de modelos de difusión: el repositorio sirve como referencia reproducible para evaluar el impacto de W4A8 ConvRot en calidad y latencia frente a BF16, INT8 y GGUF Q8_0.

## Benchmarks y rendimiento
Los únicos datos medidos publicados en la model card son de latencia y memoria en una H100 80 GB, para 256² → 1024², con FLUX VAE, Creativity 4, PyTorch 2.10 + CUDA 12.8 y mediana de tres ejecuciones en caliente sin E/S de archivos:

| Modelo | Tiempo (s) | Pico de memoria PyTorch (GiB) |
|---|---|---|
| Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot | 0,253 | 4,72 |
| Kandinsky-ImageSR-2.0-Flash (BF16) | 0,204 | 7,42 |

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 4,72 GiB de pico en PyTorch para 256² → 1024² en H100 80 GB (medido); el bundle BF16 requiere 7,42 GiB en las mismas condiciones.
- GPU recomendadas: H100 80 GB (medido); por el bajo consumo de memoria, cabe en GPUs consumer de 8 GB o más, como RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3080 (10 GB), aunque no se han publicado mediciones en estas tarjetas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM, dado el pico de 4,72 GiB más el VAE y el resto del pipeline.
- Opciones de despliegue: diffusers con el paquete `kandinsky-image-sr[convrot]` instalado desde Git; ComfyUI con los nodos Kandinsky ImageSR 2.0 (registry 0.2.0+); requiere PyTorch con CUDA y soporte BF16; NATTEN opcional para atención de vecindad rápida; backend Triton opcional en ComfyUI.
- Latencia y throughput estimados: 0,253 s por imagen 256² → 1024² en H100 80 GB (W4A8); 0,204 s en BF16. No se han publicado cifras de throughput por lotes ni en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot | No disponible (Flash ~2B segun el video) | ×1, ×2, ×4; 256² → 1024² medido | 0,253 s y 4,72 GiB en H100 | MIT | Hugging Face, diffusers, ComfyUI |
| Kandinsky-ImageSR-2.0-Flash (BF16) | No disponible (Flash ~2B) | ×1, ×2, ×4 | 0,204 s y 7,42 GiB en H100 | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot | No disponible | ×1, ×2, ×4 | No disponible | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-Flash-GGUF (Q8_0) | No disponible | ×1, ×2, ×4 | No disponible | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0 (original) | 4B | No disponible | No disponible | MIT | Hugging Face |

La comparativa se limita a variantes de la misma familia, ya que no se han proporcionado datos de modelos de superresolución de otros autores.

## Limitaciones y advertencias
- La cuantización W4A8 reduce la memoria de pesos, pero la latencia depende de los kernels disponibles; en ComfyUI con CUDA 12 puede usar ConvRot en modo eager por defecto, más lento, salvo que se active `--enable-triton-backend`.
- No se deben mezclar pesos del modelo 4B con los de Flash; hacerlo produce resultados incorrectos.
- Es obligatorio usar el bundle BF16 de Flash para la configuración y el VAE; este repositorio solo contiene el transformer cuantizado.
- Requiere mantener la compilación del DiT desactivada y la atención en modo nativo; otras configuraciones no están soportadas.
- El modo de previsualización con TAEF1 es más rápido pero pierde detalle; no es adecuado para salidas finales de alta calidad.
- Sin NATTEN, el runtime usa una atención de vecindad en PyTorch más lenta, lo que aumenta la latencia.
- No se han publicado métricas de calidad objetivas (PSNR, SSIM, LPIPS) ni evaluaciones de sesgos o alucinaciones visuales; el riesgo de artefactos o invención de detalle en superresolución no está cuantificado.
- La licencia MIT cubre el modelo ImageSR, pero el VAE FLUX.1-schnell es Apache 2.0 y TAEF1 es una descarga separada con su propia licencia; revisar antes de uso comercial.
- El modelo no procesa texto ni idiomas; cualquier expectativa multilingüe o de razonamiento no aplica.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot
- Modelo base BF16: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
- Modelo original 4B: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Código: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Integración ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Modelo de vídeo SR: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Vídeo de presentación de Flash 2B: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/flash.mp4
- Benchmarks en bruto: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/benchmark.json
- VAE FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- TAEF1: https://huggingface.co/madebyollin/taef1
- NATTEN: https://natten.org/
- Nodos ComfyUI (registry): https://registry.comfy.org/nodes/kandinsky-imagesr
