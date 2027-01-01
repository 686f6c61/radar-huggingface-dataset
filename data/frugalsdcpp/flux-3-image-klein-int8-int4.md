# FrugalSDCPP/FLUX.3-Image-Klein-INT8-INT4

## Resumen

FLUX.3-Image-Klein INT8-INT4 es una cuantización no oficial del modelo de generación de imágenes text-to-image black-forest-labs/flux-3-image-klein, publicada por el usuario FrugalSDCPP con el objetivo de reducir el peso del modelo para que pueda ejecutarse en ordenadores convencionales, incluso sin tarjeta gráfica dedicada. El repositorio distribuye dos variantes cuantizadas de los pesos originales en formato bf16: una versión INT8 de 5,66 GB y una versión INT4 de 3,02 GB, frente a los 11,10 GB del modelo original.

El modelo resuelve el problema de la huella de memoria y los requisitos de hardware en la generación de imágenes por difusión: permite inferencia en equipos con 2-6 GB de VRAM o incluso en CPU, manteniendo la generación a partir de texto y la edición guiada por instrucciones con hasta tres imágenes de entrada. Es relevante porque, junto con el runtime FrugalSDCPP (Windows y Linux, versión 0.3.0 o superior), ofrece una alternativa práctica para prototipado y uso local sin GPU de gama alta.

La cuantización se realizó directamente desde los pesos bf16 originales, no desde copias previas comprimidas en fp8. El repositorio no incluye codificador de texto ni VAE: requiere archivos adicionales del mismo autor (Qwen3-VL 4B en INT8 o INT4 y `full_encoder_small_decoder.safetensors`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusión text-to-image; arquitectura interna del modelo base no especificada) |
| Parametros totales | No disponible (el repo pesa 8,7 GB con ambos archivos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (5,66 GB) e INT4 (3,02 GB), generadas desde pesos bf16 originales |
| Idiomas soportados | No disponible (entrada de texto mediante codificador Qwen3-VL 4B) |
| Licencia | FLUX Kommunity License v.1.0 (`flux-kommunity-license`), uso no comercial salvo para "Qualifying User" |
| Formato de pesos | safetensors (layout `comfy_quant`, convrot), compatible con stable-diffusion.cpp y FrugalSDCPP |
| Modelo base | black-forest-labs/flux-3-image-klein (11,10 GB, bf16) |
| Pipeline | text-to-image |
| Archivos | `flux3-image-klein_fsdcpp_int8.safetensors` (5,66 GB), `flux3-image-klein_fsdcpp_int4.safetensors` (3,02 GB) |
| Dependencias | Text encoder Qwen3-VL 4B INT8 (4,84 GB) o INT4 (2,81 GB); VAE `full_encoder_small_decoder.safetensors` |
| Checksums | `SHA256SUMS` incluido en el repositorio |

## Arquitectura y entrenamiento

No se ha publicado información en la model card sobre la arquitectura interna del modelo base FLUX.3-Image-Klein ni sobre su entrenamiento. Según la documentación disponible, se trata de un modelo de difusión text-to-image del que FrugalSDCPP ha derivado dos variantes cuantizadas: una en INT8, descrita como casi indistinguible del original y la más rápida en CPU, y otra en INT4, la más pequeña, orientada a GPU con 2-6 GB de VRAM o equipos con poca RAM.

El proceso de cuantización parte directamente de los pesos bf16 originales de `black-forest-labs/flux-3-image-klein` (11,10 GB). Según el autor, el runtime FrugalSDCPP abre esos pesos originales y permite generar versiones INT8, mixta o INT4 mediante su función de cuantización. Los archivos emplean el layout `comfy_quant` de ComfyUI (convrot), y han sido verificados únicamente en FrugalSDCPP. No se especifican detalles sobre métodos de calibración, número de tokens de entrenamiento ni si el modelo base incorporó RLHF/DPO. La card indica únicamente que el modelo soporta edición guiada por texto con hasta tres imágenes de entrada (ejemplos: "make it a sunny day", "put the apple on the book").

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con resolución de al menos 512x512 y 1024x1024 documentada en pruebas de velocidad.
- Edición guiada por instrucciones de lenguaje natural con hasta tres imágenes de entrada (edición multi-imagen).
- Compatible con prompts descriptivos y control de composición detallada (ejemplo de la card: escena de mesa con tetera, tazas y croissants, con indicaciones de luz y foco).
- Parámetros de inferencia controlables: número de pasos (16 por defecto, mínimo 8), CFG 1, sampler euler y scheduler discrete.
- Reproducibilidad mediante semilla (ejemplo documentado con seed 42).
- No se documentan capacidades de tool calling, agentes, razonamiento o visión sobre la salida generada más allá de las entradas de edición.
- No se documenta soporte multilingüe ni idiomas específicos.

## Casos de uso

- Generación de imágenes en equipos sin GPU: con la variante INT4 y el runtime FrugalSDCPP, un equipo con Core i3-12100 y 16 GB de RAM genera una imagen de 512x512 en 16 pasos en 185 segundos, lo que permite prototipado y uso ocasional en portátiles o estaciones de trabajo sin acelerador.
- Prototipado en portátiles con GPU de gama baja: una GT 1030 de 2 GB completa una imagen de 512x512 en 172 segundos, lo que sirve para validar prompts y flujos de diseño sin depender de servicios en la nube.
- Edición iterativa de imágenes con instrucciones: el soporte de hasta tres imágenes de entrada permite flujos del tipo "cambia el fondo", "mueve el objeto" o "haz que sea un día soleado" sobre fotografías existentes, útil para equipos de diseño que ajustan activos gráficos.
- Generación rápida en GPU mainstream: con una RTX 5060 de 8 GB y 64 GB de RAM, la card reporta 16 segundos para 512x512 (incluyendo carga del modelo) y 15 segundos para 1024x1024, adecuado para iterar prompts en tiempo casi interactivo.
- Integración en pipelines de stable-diffusion.cpp: los pesos en layout `comfy_quant` permiten usar el modelo desde herramientas basadas en stable-diffusion.cpp, encajando en flujos locales de generación de assets para aplicaciones o documentación.
- Pruebas de investigación con memoria limitada: la variante INT8 (5,66 GB) se recomienda para CPU y ofrece resultados apenas diferentes del original, lo que permite reproducir experimentos con el modelo bf16 en hardware modesto.
- Uso educativo y demostraciones locales: la instalación conjunta de los tres archivos (modelo, text encoder y VAE) con FrugalSDCPP 0.3.0 o superior permite montar demos offline de generación de imágenes sin servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (ni MMLU, FID, CLIP score u otras métricas). La única información de rendimiento son tiempos de inferencia INT4 medidos por el autor a 512x512 con 16 pasos, incluyendo la carga del modelo:

| Equipo | Pasos | Tiempo (512x512) |
|---|---|---|
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | 16 | 16 s (1024x1024: 15 s) |
| GeForce GT 1030 2 GB, Core i3-12100F | 16 | 172 s |
| Sin GPU, Core i3-12100, 16 GB RAM | 16 | 185 s |

La card indica que INT8 "apenas difiere del original" en calidad y es la variante más rápida en CPU, y que INT4 conserva la escena aunque pequeños detalles pueden diferir. No se aportan métricas cuantitativas de calidad.

## Requisitos de hardware

- VRAM estimada: la variante INT4 (3,02 GB) está orientada a GPU con 2-6 GB de VRAM; la INT8 (5,66 GB) se recomienda para ejecución en CPU con resultados más cercanos al original.
- GPU probadas por el autor: GeForce RTX 5060 8 GB (16 s a 512x512 con 16 pasos) y GeForce GT 1030 2 GB (172 s a 512x512).
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más en la variante INT4; no se documentan resultados en A100, H100 u otras GPU de datacenter.
- Ejecución sin GPU: documentada en Core i3-12100 con 16 GB de RAM (185 s a 512x512 con INT4).
- Además del modelo, hay que sumar el text encoder Qwen3-VL 4B (4,84 GB en INT8 o 2,81 GB en INT4) y el VAE `full_encoder_small_decoder.safetensors`, por lo que la memoria total del sistema debe contemplar ambos.
- Opciones de despliegue: runtime FrugalSDCPP 0.3.0 o superior (Windows y Linux) y stable-diffusion.cpp (según los tags del repositorio). Los archivos usan el layout `comfy_quant` de ComfyUI (convrot), pero solo se han verificado en FrugalSDCPP.
- Latencia y throughput: no se proporciona throughput (imágenes por minuto) ni latencia por paso; solo los tiempos totales de la tabla anterior.
- RAM del sistema: la card sugiere la variante INT4 del text encoder para equipos con 16 GB de RAM o menos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no hay resultados de benchmarks ni parámetros del modelo base que permitan comparaciones cuantitativas). La única comparación disponible es entre las variantes del propio repositorio y el modelo original:

| Variante | Tamaño | Uso recomendado | Calidad según el autor |
|---|---|---|---|
| bf16 original (`black-forest-labs/flux-3-image-klein`) | 11,10 GB | GPU de gama alta; requiere login y aceptación de licencia | Referencia |
| INT8 (`flux3-image-klein_fsdcpp_int8.safetensors`) | 5,66 GB | CPU; la más rápida en procesador | Apenas diferente del original |
| INT4 (`flux3-image-klein_fsdcpp_int4.safetensors`) | 3,02 GB | GPU con 2-6 GB o equipos con poca RAM | La escena se conserva; pequeños detalles pueden variar |

## Limitaciones y advertencias

- Licencia FLUX Kommunity License v.1.0: uso no comercial, salvo que el usuario cumpla la definición de "Qualifying User" de la licencia. Cualquier derecho de uso recae directamente en Black Forest Labs Inc.
- Es una cuantización no oficial: no está publicada ni respaldada por los autores del modelo original.
- Los archivos se han verificado únicamente en FrugalSDCPP; aunque usan el layout `comfy_quant` de ComfyUI, no hay garantía de funcionamiento en otras herramientas basadas en stable-diffusion.cpp.
- La variante INT4 puede alterar pequeños detalles respecto al modelo original, por lo que no es adecuada si se requiere fidelidad máxima.
- Los archivos se distribuyen "as is", sin garantía alguna; las limitaciones de responsabilidad de la licencia se aplican también a los autores originales.
- El repositorio no incluye text encoder ni VAE; sin los archivos adicionales enlazados, el modelo no es funcional.
- No se documentan idiomas soportados ni sesgos conocidos; la ausencia de esa información impide evaluar comportamiento multilingüe o sesgos específicos.
- Riesgo de alucinación: no se aportan datos sobre calidad de seguimiento de prompts ni tasas de fallo; los tiempos reportados incluyen la carga del modelo y corresponden a un único hardware de referencia, por lo que no son extrapolables.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FrugalSDCPP/FLUX.3-Image-Klein-INT8-INT4
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Text encoders del autor: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- VAE del autor: https://huggingface.co/FrugalSDCPP/VAE
- Runtime FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
- Licencia (referenciada como `LICENSE.md` en el repositorio): https://huggingface.co/FrugalSDCPP/FLUX.3-Image-Klein-INT8-INT4/blob/main/LICENSE.md
