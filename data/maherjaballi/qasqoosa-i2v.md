# maherjaballi/qasqoosa-i2v

## Resumen

qasqoosa-i2v no es un modelo entrenado por su autor, sino un repositorio de distribucion que empaqueta los pesos publicos de Wan 2.2 image-to-video (I2V) en la estructura de carpetas que espera ComfyUI. El autor, maherjaballi, declara explicitamente que los ficheros son copias sin modificar de pesos ya publicados y que todo el merito corresponde a sus creadores originales. El repositorio agrupa los dos UNet de 14B (variantes high noise y low noise), dos LoRAs de aceleracion de 4 pasos de LightX2V, el text encoder UMT5-XXL en fp8 y el VAE de Wan 2.1.

El modelo subyacente es Wan2.2-I2V-A14B, un modelo de difusion para generar video a partir de una imagen y una descripcion textual, desarrollado por Wan-AI (Alibaba). La familia Wan 2.2 emplea una arquitectura de mezcla de expertos (MoE) en la que los pesos se dividen en un experto de ruido alto y otro de ruido bajo, cada uno con 14B parametros, que se activan en fases distintas del proceso de denoising. Esto permite repartir la carga computacional sin degradar la calidad final.

La relevancia de este repositorio es practica: simplifica el despliegue en ComfyUI al incluir todos los componentes necesarios con la nomenclatura de carpetas correcta, ademas de los hashes SHA-256 de cada fichero para verificar integridad. El tamano total del repo es de 38 GB. No aporta mejoras de rendimiento ni fine-tuning propio; es un paquete de conveniencia para inferencia local de generacion de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (UNet) con esquema MoE de dos expertos (high noise / low noise), sobre Wan 2.2 |
| Parametros totales | 14B por experto (dos UNet de 14B: high noise y low noise) |
| Parametros activos | No disponible (el esquema alterna expertos por fase de denoising, no es MoE por token clasico) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 scaled (e4m3fn) en UNet y text encoder; VAE en precision original |
| Idiomas soportados | No disponible (el text encoder UMT5-XXL es multilingue, pero no se documenta el conjunto de idiomas soportados por el modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente, Wan2.2-I2V-A14B, es un modelo de difusion para video basado en UNet con una organizacion de dos expertos: uno especializado en las fases de ruido alto y otro en las de ruido bajo del proceso de denoising. Cada experto tiene 14B parametros y se emplea en un tramo distinto de la trayectoria de generacion, lo que reduce el coste por paso respecto a ejecutar un unico modelo mayor en todos los pasos. El text encoder es UMT5-XXL, un encoder T5 multilingue, y el VAE procede de Wan 2.1.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o frames utilizados, ni sobre si hubo etapas de RLHF, DPO o ajuste por preferencias. Los LoRAs incluidos (Wan2.2-Lightning de LightX2V) permiten reducir la generacion a 4 pasos de inferencia, lo que acelera notablemente el proceso a costa de cierta perdida de calidad respecto al muestreo completo. Los pesos estan cuantizados a fp8 con escalado, lo que reduce el uso de VRAM frente a fp16.

## Capacidades

- Generacion de video a partir de una imagen de entrada y un prompt textual (image-to-video).
- Control del movimiento y la composicion mediante el prompt de texto, con el primer frame fijado por la imagen.
- Generacion acelerada en 4 pasos mediante los LoRAs de LightX2V incluidos.
- Integracion nativa en flujos de ComfyUI gracias a la estructura de carpetas (unet, loras, clip, vae).
- Soporte de dos expertos (high noise y low noise) para muestreo en dos fases.
- Codificacion de texto multilingue a traves de UMT5-XXL (sin lista documentada de idiomas).
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode; es un modelo puramente generativo de video.

## Casos de uso

- Prototipado de video generativo en local: el paquete permite arrancar en ComfyUI sin tener que descargar y renombrar manualmente cada componente, adecuado para pruebas rapidas de image-to-video.
- Animacion de stills para previsualizacion creativa: a partir de una imagen fija se generan clips cortos que sirven para validar ideas de storyboard antes de produccion.
- Generacion de contenido para redes sociales: clips breves animados desde una imagen promocional, con el LoRA de 4 pasos para iterar rapido.
- Pruebas de concepto en investigacion: banco de pruebas reproducible (hashes SHA-256 incluidos) para experimentar con muestreo en dos expertos y LoRAs de aceleracion.
- Integracion en pipelines de ComfyUI existentes: sustitucion directa de los nodos de Wan 2.2 usando las rutas de carpeta ya preparadas.
- Evaluacion comparativa de cuantizacion: el uso de fp8 scaled permite medir el equilibrio entre VRAM y calidad frente a pesos completos.
- Automatizacion de contenido visual en entornos con GPU de consumo: al reducir el muestreo a 4 pasos, encaja en flujos de generacion por lotes en hardware mas modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los dos UNet suman unos 28,6 GB en fp8; el text encoder UMT5-XXL ocupa 6,7 GB y el VAE 0,25 GB. En la practica se cargan por fases, pero se recomienda disponer de al menos 24 GB de VRAM para trabajar con comodidad y mas de 32 GB para evitar offloading agresivo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) con gestion cuidadosa de memoria.
- GPU de consumo: posible en RTX 4090 y, con cuantizaciones adicionales y offloading, en GPUs de 16-24 GB; en 12 GB o menos requerira tecnicas de offload a RAM y sera lento.
- Opciones de despliegue: ComfyUI (objetivo principal de este repo), con soporte de los nodos de Wan 2.2; tambien puede usarse con otros runners de difusion que acepten safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; el LoRA de 4 pasos reduce el numero de evaluaciones del UNet respecto al muestreo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qasqoosa-i2v (Wan 2.2 I2V A14B) | 14B por experto (2 UNet) | Difusion I2V con MoE de dos expertos | No disponible | Apache-2.0 | Hugging Face (repo de terceros) |
| Wan-AI/Wan2.2-I2V-A14B (original) | 14B por experto | Difusion I2V | No disponible | Apache-2.0 | Hugging Face (oficial) |
| Wan2.1-I2V-14B-480P (original) | 14B | Difusion I2V | No disponible | Apache-2.0 | Hugging Face (oficial) |
| Comfy-Org/Wan_2.2_ComfyUI_Repackaged | Equivalente | Repack para ComfyUI | No disponible | Apache-2.0 | Hugging Face (oficial de Comfy-Org) |

La diferencia principal frente a los repos oficiales es que qasqoosa-i2v agrupa todos los componentes en una sola descarga con estructura ComfyUI y hashes de verificacion, mientras que los originales se distribuyen por separado.

## Limitaciones y advertencias

- No es un modelo propio: es una copia de pesos de terceros; cualquier problema de calidad o seguridad recae en los modelos originales.
- No se documentan sesgos, pero al ser un modelo de difusion entrenado con datos no especificados, puede reproducir estereotipos visuales presentes en sus datos de entrenamiento.
- Riesgo de artefactos y alucinacion visual: la generacion de video puede producir incoherencias temporales, deformaciones o movimientos irreales, especialmente con prompts ambiguos.
- El uso del LoRA de 4 pasos acelera la inferencia pero puede degradar la calidad frente al muestreo completo.
- No se especifican idiomas soportados ni limites de duracion o resolucion del video en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos originales (Wan-AI, LightX2V, google/umt5-xxl) por si imponen requisitos adicionales.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; verificar los hashes SHA-256 antes de usar en produccion.
- El tamano de 38 GB exige espacio en disco y ancho de banda considerables para la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maherjaballi/qasqoosa-i2v
- Modelo original: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Repack oficial para ComfyUI: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged
- Repack Wan 2.1 para ComfyUI: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- LoRAs de aceleracion: https://huggingface.co/lightx2v/Wan2.2-Lightning
- Text encoder UMT5-XXL: https://huggingface.co/google/umt5-xxl
