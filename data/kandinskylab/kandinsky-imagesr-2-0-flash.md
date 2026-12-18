# kandinskylab/Kandinsky-ImageSR-2.0-Flash

## Resumen

Kandinsky-ImageSR-2.0-Flash es un modelo de superresolucion de imagen desarrollado por kandinskylab. Se trata de un finetune del modelo base Kandinsky-ImageSR-2.0 (4B parametros) que reduce el tamano a aproximadamente 2.030 millones de parametros y opera en un unico paso, sin prompt, lo que lo convierte en una alternativa de inferencia rapida para tareas de mejora y escalado de imagen. A diferencia de los modelos de difusion tradicionales guiados por texto, este modelo no requiere prompt textual: recibe una imagen y devuelve una version mejorada o escalada.

El modelo maneja tres factores de escala con un mismo conjunto de pesos: x1 para mejora a resolucion nativa, y x2 y x4 para escalado. Dispone de un parametro de "creatividad" con rango de 0 a 8 (valor por defecto 4) que controla el grado de sintesis de detalle. Su arquitectura combina un transformer comprimido con atencion de vecindad deslizante, una rejilla latente compartida, un VAE con mezcla de parches mediante pesos Hann conscientes de bordes y una correccion por wavelets para preservar frecuencias bajas.

Es relevante ahora porque ofrece una mejora de velocidad notable frente al modelo base 4B, con hasta 1,74x de aceleracion usando el VAE FLUX y hasta 9,02x si se combina con el autoencoder opcional TAEF1, manteniendo un pico de memoria de 8,38 GiB en BF16 para salidas de 4096x4096 en una unica H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer comprimido con atencion de vecindad deslizante (31x31 tokens, dilatacion 1), 47 bloques visuales con anchos variables de atencion y feed-forward; VAE con mezcla de parches y correccion por wavelets |
| Parametros totales | 2.030.654.528 (~2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | BF16 (principal); GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot en repositorios derivados |
| Idiomas soportados | No disponible (modelo de imagen sin prompt textual) |
| Licencia | MIT (el VAE FLUX.1-schnell es Apache 2.0; TAEF1 es descarga opcional separada) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo emplea un transformer visual comprimido con 47 bloques y anchos variables de atencion y feed-forward. La atencion opera sobre vecindades deslizantes de 31x31 tokens con dilatacion 1, lo que reduce el coste computacional frente a la atencion global. Una rejilla latente compartida evita ejecutar el transformer repetidamente sobre parches RGB solapados. El VAE mezcla parches solapados con pesos Hann conscientes de bordes, y una correccion por wavelets devuelve las frecuencias bajas hacia la imagen de entrada. El modelo funciona en un unico paso (one-step) y sin prompt.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens de imagen, ni sobre si se emplearon tecnicas de RLHF o DPO. El modelo es un finetune del modelo base Kandinsky-ImageSR-2.0 (4B), y la model card indica que el transformer esta comprimido respecto al original. El modelo base utiliza el VAE de FLUX.1-schnell, y existe un autoencoder opcional TAEF1 que sustituye al encoder y decoder para acelerar la inferencia a costa de posibles cambios en texturas y color.

## Capacidades

- Superresolucion de imagen en un unico paso y sin prompt textual.
- Tres factores de escala con un mismo conjunto de pesos: x1 (mejora a resolucion nativa), x2 y x4 (escalado).
- Parametro de creatividad de 0 a 8 (por defecto 4) para controlar el grado de sintesis de detalle.
- Mejora de texturas finas y rotulacion (lettering), con capacidad de sintetizar detalle.
- Correccion por wavelets para preservar frecuencias bajas y fidelidad al original.
- Integracion con ComfyUI mediante el nodo Kandinsky ImageSR 2.0 (Registry 0.2.0 o superior).
- Modo de previsualizacion rapida con el autoencoder TAEF1 (menor detalle).
- Soporte de cuantizacion GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot en repositorios derivados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues por ser un modelo de imagen.

## Casos de uso

- Restauracion de fotografias historicas o de baja resolucion: el modelo puede escalar imagenes de 768x512 a 3072x2048 en un solo paso, con correccion por wavelets que preserva las frecuencias bajas y evita derivas de color en el resultado.
- Escalado de material grafico para impresion o publicacion: con el factor x4 y el parametro de creatividad ajustable, se pueden generar salidas de hasta 8192x8192 (a partir de 2048x2048) en 20,91 s en una H100 con BF16, adecuado para flujos de preimpresion.
- Mejora de imagenes en pipelines de generacion: al ser un modelo one-step y sin prompt, se puede encadenar despues de un modelo texto-a-imagen para refinar texturas y rotulacion sin anadir latencia significativa.
- Integracion en ComfyUI para flujos de trabajo de artistas y disenadores: el nodo Kandinsky ImageSR 2.0 permite aplicar superresolucion dentro de grafos existentes, con la opcion de activar TAEF1 para previsualizaciones rapidas.
- Procesado de video cuadro a cuadro: el modelo puede emplearse como componente de superresolucion en pipelines de video (existe un modelo hermano Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers para video SR), aprovechando su bajo coste por paso.
- Restauracion de capturas o material de archivo digital: con el factor x1 se puede mejorar la resolucion nativa sin reescalar, util para limpiar artefactos y recuperar detalle en imagenes ya de tamano adecuado.
- Generacion de assets en produccion con requisitos de latencia: en una H100 con TAEF1, una salida de 1024x1024 se obtiene en 0,060 s y una de 4096x4096 en 0,88 s, lo que permite procesar lotes grandes en entornos de servidor.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card se midieron en una unica NVIDIA H100 80 GB con PyTorch 2.10.0+cu128, BF16, factor x4, creatividad 4, mediana de tres ejecuciones en caliente, de entrada de imagen en CPU a tensor en CPU, excluyendo carga y exportacion PNG. No se uso torch.compile ni FlashAttention-3. Las ejecuciones aceleradas usan Triton; Flash usa ademas NATTEN 0.21.7.

| Modelo | VAE | 256² → 1024² | 1024² → 4096² | Aceleracion a 4096² |
|---|---|---:|---:|---:|
| Original 4B | FLUX | 0,337 s | 7,98 s | 1,00x |
| Accelerated 4B | FLUX | 0,253 s | 6,02 s | 1,32x |
| Flash 2B | FLUX | 0,204 s | 4,58 s | 1,74x |
| Accelerated 4B | TAEF1 | 0,104 s | 2,38 s | 3,35x |
| Flash 2B | TAEF1 | 0,060 s | 0,88 s | 9,02x |

Salidas cuadradas de mayor tamano:

| Entrada → salida | Original 4B | Flash 2B | Flash 2B + TAEF1 |
|---|---:|---:|---:|
| 1536² → 6144² | 20,53 s | 11,02 s (1,86x) | 2,05 s (9,99x) |
| 2048² → 8192² | 38,69 s | 20,91 s (1,85x) | 4,11 s (9,40x) |

Con el VAE original, Flash tardo 11,02 s a 6144². La asignacion pico de PyTorch para Flash BF16 paso de 8,38 GiB a 4096² a 13,81 GiB a 6144² y 21,41 GiB a 8192². La model card advierte que la mayor aceleracion incluye un cambio de autoencoder y que TAEF1 puede alterar texturas y color. No se han publicado resultados de benchmarks de calidad perceptual (PSNR, SSIM, LPIPS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: 8,38 GiB de asignacion pico de PyTorch a 4096², 13,81 GiB a 6144² y 21,41 GiB a 8192² (datos medidos en H100).
- GPU recomendadas: NVIDIA H100 80 GB (entorno de las mediciones publicadas). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no disponible; no se han publicado mediciones en RTX 4090 u otras GPU de consumo. El requisito de BF16 y CUDA con NATTEN sugiere GPU NVIDIA modernas, pero no hay datos confirmados.
- Opciones de despliegue: pipeline de la libreria `kandinsky-image-sr` (instalable via `pip install "kandinsky-image-sr @ git+https://github.com/kandinskylab/kandinsky-image-sr.git"`), integracion en ComfyUI mediante el nodo Kandinsky ImageSR 2.0, y variantes cuantizadas GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot. Se recomienda instalar NATTEN para atencion de vecindad rapida; sin NATTEN se usa una implementacion de PyTorch mas lenta.
- Latencia y throughput: segun la tabla de benchmarks, 0,204 s para 256²→1024² y 4,58 s para 1024²→4096² con Flash 2B y VAE FLUX en H100; con TAEF1, 0,060 s y 0,88 s respectivamente. El modelo usa un unico dispositivo y requiere compilacion de DiT desactivada y atencion en modo nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Flash | ~2B | One-step, sin prompt, x1/x2/x4 | MIT | Hugging Face (diffusers, ComfyUI) |
| Kandinsky-ImageSR-2.0 (original) | 4B | Superresolucion, modelo base | MIT | Hugging Face |
| Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers | No disponible | Superresolucion de video, 2 pasos | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de superresolucion de imagen en la informacion proporcionada. Frente al modelo base 4B, Flash reduce parametros a la mitad y mejora la velocidad entre 1,74x y 1,86x con el VAE FLUX, y hasta 9x combinado con TAEF1.

## Limitaciones y advertencias

- Riesgo de sintesis de detalle: la model card advierte que el modelo puede sintetizar texturas finas y rotulacion, por lo que conviene comprobar los resultados al tamano de visualizacion previsto para evitar artefactos o texto inventado.
- TAEF1 puede cambiar texturas y color: el autoencoder opcional TAEF1 acelera la inferencia pero no es neutro respecto a la fidelidad cromatica y de textura.
- Dependencia de hardware y software: requiere PyTorch con CUDA y BF16; para atencion de vecindad rapida se necesita NATTEN. Sin NATTEN la inferencia es mas lenta. El modelo usa un unico dispositivo y no admite compilacion de DiT ni atencion no nativa en la configuracion recomendada.
- Restricciones de licencia: el modelo es MIT, pero el VAE FLUX.1-schnell es Apache 2.0 y TAEF1 es una descarga opcional separada con su propia licencia; conviene revisar las condiciones de cada componente antes de uso comercial.
- Sin prompt textual: no es posible guiar la generacion mediante texto, lo que limita el control semantico sobre el resultado.
- Idiomas: no aplica para generacion de texto, pero la rotulacion sintetizada puede no respetar alfabetos o caracteres no latinos; no hay datos al respecto.
- Sesgos: no se ha publicado informacion sobre sesgos en la model card.
- Datos de entrenamiento no disponibles: se desconoce la composicion del dataset y si hubo tecnicas de alineacion, lo que dificulta evaluar riesgos de reproduccion de contenido.
- Mediciones limitadas: los benchmarks publicados son de velocidad y memoria en una unica H100; no hay metricas de calidad perceptual ni mediciones en otras GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Modelo base (4B): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot
- Codigo: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Nodo ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Modelo de superresolucion de video: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- VAE FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- TAEF1: https://huggingface.co/madebyollin/taef1
- NATTEN: https://natten.org/
- Registro ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Mediciones en bruto: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/benchmark.json
