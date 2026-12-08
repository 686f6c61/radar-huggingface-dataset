# HarfStudio/design-models

## Resumen

HarfStudio/design-models es un repositorio de artefactos de inferencia, no un modelo entrenado de forma original. Lo publica HarfStudio, el desarrollador de una aplicación de OCR y edición de PDF sin conexión para macOS y Windows, y agrupa los ficheros que esa aplicación descarga bajo demanda para su módulo "Design" (versión 0.2, en preparación). El repositorio reúne pesos convertidos y cuantizados de cinco modelos de terceros: el generador de imágenes FLUX.2 [klein] 4B, el modelo de disposición de pósteres PosterCopilot (basado en Qwen2.5-VL-7B), el modelo de lenguaje y visión Qwen3.5-9B, el segmentador BiRefNet lite, un detector NSFW de Freepik y el superresolutor Real-ESRGAN x2plus.

El interés del repositorio es práctico: ofrece todos los artefactos en formatos ejecutables localmente (GGUF para llama.cpp y stable-diffusion.cpp, ONNX para ONNX Runtime) con tamaños y hashes SHA-256 verificables, de modo que cualquiera puede auditar qué se ejecuta en la aplicación. No hay entrenamiento propio, ni ajuste fino, ni evaluación publicada por parte del autor; los cambios respecto a los pesos originales se limitan a la conversión de formato y, en algunos casos, a la cuantización.

La suma de parámetros en safetensors declarada es de 3.875.544.576, aunque el repositorio contiene varios modelos independientes cuyos recuentos no se desglosan. El tamaño total del repositorio es de 27,4 GB. La licencia es compuesta ("other"), con Apache 2.0, MIT y BSD 3-Clause según el fichero, y los textos completos se remiten a LICENSES.txt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: difusión (FLUX.2 [klein] 4B), transformer multimodal tipo Qwen2.5-VL y Qwen3.5, segmentación (BiRefNet), clasificador de imágenes (EVA-02) y superresolución (RRDB de Real-ESRGAN) |
| Parametros totales | 3.875.544.576 (suma declarada en safetensors; no se desglosa por componente) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (FLUX.2 [klein] 4B, su text encoder Qwen3-4B y Qwen3.5-9B), Q6_K (PosterCopilot-7B), F16 (proyectores de visión mmproj), float16 en ONNX (safety-448), sin cuantizar (VAE en safetensors, BiRefNet lite y upscale-x2 en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | other; compuesta de Apache 2.0, MIT y BSD 3-Clause según el fichero (ver LICENSES.txt) |
| Formato de pesos | GGUF, ONNX y safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Cada fichero procede de los pesos oficiales de su editor y se ha convertido con herramientas estándar: los modelos de lenguaje y el text encoder con `convert_hf_to_gguf.py` de llama.cpp (commit `5f490d7bfe78844e6390c869454c149fd7e003a8`) y `llama-quantize` para Q6_K; el modelo de imagen con `sd-cli -M convert` de stable-diffusion.cpp (release `master-1173-95bb623`); los modelos ONNX se exportaron a ONNX Runtime. No se declara ningún ajuste fino, RLHF ni variación de los pesos más allá del cambio de precisión.

La composición es la siguiente. Para imágenes: FLUX.2 [klein] 4B de Black Forest Labs (Apache 2.0, revisión `e7b7dc27f91deacad38e78976d1f2b499d76a294`), con su text encoder Qwen3-4B de Alibaba Cloud en Q8_0 (4.280.404.928 bytes) y su VAE sin modificar (168.120.878 bytes). Para disposición de pósteres: PosterCopilot de Jiazhe Wei y otros, derivado de Qwen2.5-VL-7B (Apache 2.0, revisión `91cb724fdcff5ac2451223ab2a179e0536b031ec`), en Q6_K (6.254.197.856 bytes) con proyector de visión F16 (1.354.163.328 bytes). Para redacción y planificación: Qwen3.5-9B de Alibaba Cloud (Apache 2.0, revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) en Q8_0 (9.786.060.736 bytes) con proyector F16 (918.165.888 bytes). Para posprocesado: BiRefNet lite de Peng Zheng y otros (MIT, revisión `aa62cd87eafb9cc43056d08ef3615a14628b831d`) exportado a ONNX (181.771.251 bytes); el detector NSFW de Freepik basado en EVA-02 (MIT, revisión `15b85477e4fd2000db76ae9aae0f89a72f95e2e3`) exportado a ONNX a 448×448 en float16 (185.654.219 bytes); y RealESRGAN_x2plus de Real-ESRGAN (BSD 3-Clause, release `v0.2.1`) exportado a ONNX (67.065.357 bytes).

## Capacidades

- Generación de imágenes a partir de texto con FLUX.2 [klein] 4B, cuantizado a 8 bits y ejecutable con stable-diffusion.cpp.
- Composición y maquetación de pósteres con PosterCopilot, modelo multimodal derivado de Qwen2.5-VL-7B que procesa imagen y texto.
- Redacción de textos y planificación de la disposición de un póster con Qwen3.5-9B, con soporte de entrada visual mediante proyector mmproj en F16.
- Eliminación de fondo de imágenes con BiRefNet lite en ONNX.
- Duplicación de resolución de imagen (x2) con RealESRGAN_x2plus en ONNX.
- Filtro de seguridad sobre las imágenes generadas mediante un clasificador NSFW de 448×448 en ONNX.
- Verificación de integridad de cada artefacto por tamaño y SHA-256 antes de su uso.
- Ejecución completamente local, sin conexión, de todos los componentes.

## Casos de uso

- Edición de PDF y OCR con generación de material gráfico: la aplicación que motiva el repositorio usa FLUX.2 [klein] 4B para crear ilustraciones dentro del flujo de edición de documentos, sin enviar datos a servicios externos.
- Creación de pósteres y carteles: PosterCopilot propone la disposición de los elementos visuales y Qwen3.5-9B redacta los textos y el plan de composición, de modo que el usuario obtiene un borrador completo en local.
- Eliminación de fondos en lote: BiRefNet lite en ONNX permite recortar sujetos de fotografías o ilustraciones para insertarlos en plantillas de diseño con una latencia baja al ser un modelo "lite".
- Reescalado de material gráfico de baja resolución: RealESRGAN_x2plus duplica el tamaño de imágenes destinadas a impresión o a pantallas de alta densidad, útil cuando el usuario solo dispone de recursos pequeños.
- Moderación previa a la publicación: el detector NSFW de Freepik actúa como compuerta de seguridad sobre las imágenes generadas antes de mostrarlas o guardarlas, lo que es relevante en un producto de consumo.
- Auditoría de cadena de suministro de modelos: al publicar tamaños y hashes SHA-256 de cada fichero junto con las revisiones exactas de origen, el repositorio sirve para verificar que una instalación ejecuta exactamente los pesos esperados.
- Despliegue de un pipeline gráfico completo sin GPU dedicada de datacenter: la combinación de GGUF y ONNX permite ejecutar el conjunto con llama.cpp, stable-diffusion.cpp y ONNX Runtime en equipos de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 27,4 GB; una instalación funcional necesita al menos los ficheros del componente que se vaya a usar, ya que la aplicación los descarga bajo demanda.
- Modelo de imagen: FLUX.2 [klein] 4B en Q8_0 ocupa 4,17 GB, más el text encoder Qwen3-4B en Q8_0 (4,28 GB) y el VAE (168 MB). La VRAM necesaria para inferencia no está declarada; con cuantización de 8 bits es previsible que quepa en GPU de consumo con 12-16 GB, pero este dato no lo confirma el autor.
- Modelo de disposición: PosterCopilot-7B en Q6_K ocupa 6,25 GB más 1,35 GB de proyector de visión F16.
- Modelo de redacción: Qwen3.5-9B en Q8_0 ocupa 9,79 GB más 918 MB de proyector F16; es el componente más exigente y probablemente requiera GPU de 16 GB o más, o bien ejecución en CPU con llama.cpp.
- Componentes ONNX: BiRefNet lite (182 MB), detector NSFW (186 MB) y upscale x2 (67 MB) son ligeros y aptos para CPU mediante ONNX Runtime.
- Opciones de despliegue: llama.cpp para los GGUF de lenguaje y visión, stable-diffusion.cpp para el modelo de imagen, ONNX Runtime para los tres ficheros ONNX. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HarfStudio/design-models (conjunto) | 3.875.544.576 (suma declarada) | no disponible | GGUF, ONNX, safetensors | Apache 2.0 + MIT + BSD 3-Clause | Hugging Face, 0 descargas |
| black-forest-labs/FLUX.2-klein-4B | no disponible en esta ficha | no disponible | safetensors original | Apache 2.0 | Hugging Face |
| void-2024/PosterCopilot | derivado de Qwen2.5-VL-7B | no disponible | safetensors original | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B (según denominación) | no disponible | safetensors original | Apache 2.0 | Hugging Face |

La comparación relevante es con los modelos originales: este repositorio no aporta mejoras de capacidad, sino formatos listos para inferencia local (GGUF cuantizado, ONNX) con verificación de integridad. Frente a los pesos originales, la contrapartida es la pérdida de precisión por cuantización (Q8_0 y Q6_K) y la dependencia de versiones concretas de llama.cpp y stable-diffusion.cpp.

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado: cualquier evaluación de calidad debe hacerse sobre los modelos de origen (FLUX.2 [klein] 4B, PosterCopilot, Qwen3.5-9B, BiRefNet, EVA-02, Real-ESRGAN), no sobre este repositorio.
- La cuantización a Q8_0 y Q6_K introduce una degradación de precisión no cuantificada por el autor; no hay métricas que la midan.
- El repositorio tiene 0 descargas y 0 "likes", y fue creado y actualizado el mismo día (8 de diciembre de 2026): no hay evidencia de uso ni de validación por terceros.
- La licencia se declara como "other" con nombre compuesto; el uso comercial exige revisar LICENSES.txt y respetar la licencia de cada componente por separado (Apache 2.0 para los modelos de Qwen y Black Forest Labs, MIT para BiRefNet y el detector NSFW, BSD 3-Clause para Real-ESRGAN).
- HarfStudio declara no estar afiliado ni respaldado por los editores originales; no hay garantía de mantenimiento ni de soporte.
- Los ficheros están pensados para versiones concretas de llama.cpp (commit `5f490d7bfe78844e6390c869454c149fd7e003a8`) y stable-diffusion.cpp (release `master-1173-95bb623`); otras versiones pueden no cargarlos.
- El detector NSFW es un clasificador de imagen de 448×448 y puede producir falsos positivos o negativos; no se documentan umbrales ni tasas de error.
- No se declaran idiomas soportados, longitud de contexto ni sesgos conocidos de los modelos de lenguaje incluidos.
- Riesgo de alucinación: aplicable a los componentes de lenguaje (PosterCopilot, Qwen3.5-9B) en la generación de textos y planes de composición; no cuantificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HarfStudio/design-models
- Textos de licencia: https://huggingface.co/HarfStudio/design-models/blob/main/LICENSES.txt
- Aplicación HarfStudio: https://github.com/dbugom/harfstudio
- FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- PosterCopilot: https://huggingface.co/void-2024/PosterCopilot
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- BiRefNet lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Detector NSFW de Freepik: https://huggingface.co/Freepik/nsfw_image_detector
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
