# HarfStudio/design-models

## Resumen

HarfStudio/design-models es un repositorio que agrupa los ficheros de modelo que utiliza la parte "Design" de HarfStudio, un editor offline de OCR y PDF para macOS y Windows desarrollado por HarfStudio (version 0.2 en preparacion). No es un modelo entrenado por el autor: es una coleccion de pesos de terceros reconvertidos a formatos de inferencia local (GGUF para llama.cpp y stable-diffusion.cpp, ONNX para ONNX Runtime) con cuantizaciones especificas y hashes SHA-256 publicados para verificacion.

El repositorio integra cinco modelos base de cinco proveedores distintos: FLUX.2 [klein] 4B (generacion de imagenes, con su codificador de texto Qwen3-4B y su VAE), PosterCopilot (VLM de 7B derivado de Qwen2.5-VL-7B para composicion de posters), Qwen3.5-9B (modelo de lenguaje y vision para redaccion y planificacion), BiRefNet lite (eliminacion de fondo) y nsfw_image_detector de Freepik (comprobacion de seguridad). Los metadatos del Hub indican 3.875.544.576 parametros agregados y un tamano de repositorio de 27,4 GB.

Su relevancia es practica: documenta de forma auditable que pesos ejecuta una aplicacion de escritorio offline, con revision de origen, cambios minimales (solo formato y precision) y licencias individuales por fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: modelo de difusion (FLUX.2 [klein] 4B), dos VLM transformer (PosterCopilot 7B y Qwen3.5-9B), segmentacion (BiRefNet lite) y clasificador de imagenes (EVA-02) |
| Parametros totales | 3.875.544.576 (metadatos del Hub, agregados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, F16, float16 (ONNX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-mit-and-bsd-3-clause (ver LICENSES.txt) |
| Formato de pesos | GGUF, ONNX, safetensors |

Desglose de ficheros:

| Fichero | Funcion | Tamano (bytes) | Licencia |
|---|---|---|---|
| `flux-2-klein-4b-Q8_0.gguf` | Modelo de imagen, Q8_0 | 4.167.919.168 | Apache 2.0 |
| `Qwen3-4B-klein-TE-Q8_0.gguf` | Codificador de texto, Q8_0 | 4.280.404.928 | Apache 2.0 |
| `flux-2-klein-vae.safetensors` | VAE sin modificar | 168.120.878 | Apache 2.0 |
| `safety-448.onnx` | Comprobacion de seguridad, 448x448 | 185.654.219 | MIT |
| `birefnet-lite.onnx` | Eliminacion de fondo | 181.771.251 | MIT |
| `upscale-x2.onnx` | Escalado x2 | 67.065.357 | BSD 3-Clause |
| `PosterCopilot-7B-Q6_K.gguf` | LM de composicion de poster, Q6_K | 6.254.197.856 | Apache 2.0 |
| `mmproj-PosterCopilot-F16.gguf` | Proyector de vision, F16 | 1.354.163.328 | Apache 2.0 |
| `Qwen3.5-9B-Q8_0.gguf` | LM de redaccion y planificacion, Q8_0 | 9.786.060.736 | Apache 2.0 |
| `mmproj-Qwen3.5-9B-F16.gguf` | Proyector de vision, F16 | 918.165.888 | Apache 2.0 |

## Arquitectura y entrenamiento

No hay entrenamiento propio. Cada fichero deriva de una revision concreta de un repositorio publicado y los cambios documentados son unicamente de formato y, en los casos indicados, de precision. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp (commit `5f490d7bfe78844e6390c869454c149fd7e003a8`); la del modelo de imagen con `sd-cli -M convert` de stable-diffusion.cpp (release `master-1173-95bb623`). No se necesita codigo Python de los repositorios originales para ejecutar los ficheros.

Origen por componente: FLUX.2 [klein] 4B de Black Forest Labs (revision `e7b7dc27...`) con codificador de texto Qwen3-4B de Alibaba Cloud; PosterCopilot de Jiazhe Wei y colaboradores (revision `91cb724f...`), construido sobre Qwen2.5-VL-7B; Qwen3.5-9B de Alibaba Cloud (revision `c2022362...`); BiRefNet lite de Peng Zheng y colaboradores (revision `aa62cd87...`), exportado a ONNX; nsfw_image_detector de Freepik, basado en EVA-02 de timm (revision `15b85477...`), exportado a ONNX con pesos en float16; y RealESRGAN_x2plus de Real-ESRGAN (release `v0.2.1`), exportado a ONNX. No se documentan datos de entrenamiento, volumen de tokens ni procesos de alineacion como RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto mediante FLUX.2 [klein] 4B en Q8_0, con codificador de texto Qwen3-4B.
- Composicion y disposicion de posters mediante PosterCopilot-7B, un VLM con entrada de imagen y texto.
- Redaccion de textos y planificacion de contenido de posters con Qwen3.5-9B, con proyector de vision F16 para entrada multimodal.
- Eliminacion de fondo de imagenes con BiRefNet lite en ONNX.
- Sobreescalado x2 de imagenes con RealESRGAN_x2plus en ONNX.
- Comprobacion de seguridad del contenido generado con un clasificador de 448x448 píxeles.
- Ejecucion completamente local y offline: la aplicacion descarga cada fichero solo a peticion del usuario y verifica tamano y SHA-256 antes de usarlo.
- No se documentan soporte de tool calling, agentes, modo de razonamiento ni idiomas concretos.

## Casos de uso

- Edicion de PDF y OCR con generacion de ilustraciones: el pipeline puede crear imagenes con FLUX.2 [klein] 4B en local y filtrarlas con `safety-448.onnx` antes de insertarlas en un documento, sin enviar contenido a la nube.
- Diseno asistido de posters: PosterCopilot-7B analiza una imagen de referencia y propone una disposicion, mientras Qwen3.5-9B redacta los textos y el plan de composicion, todo en una maquina de escritorio.
- Recorte de producto para catalogos: `birefnet-lite.onnx` elimina el fondo de fotografias de producto antes de componerlas sobre plantillas o exportarlas a PDF.
- Preparacion de imagenes para impresion: `upscale-x2.onnx` duplica la resolucion de ilustraciones o capturas antes de incrustarlas en un PDF con calidad de impresion.
- Flujos de trabajo sujetos a confidencialidad: al ejecutarse todo en local con ficheros verificados por SHA-256, es adecuado para documentos internos o material con derechos de imagen que no puede salir de la organizacion.
- Auditoria de cadena de suministro de modelos: el repositorio permite a terceros comprobar exactamente que pesos, revisiones y licencias ejecuta la aplicacion, gracias a la tabla de origen, revision y cambios por fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. A partir de los tamanos de fichero, el modelo de imagen en Q8_0 ocupa unos 4,17 GB, su codificador de texto unos 4,28 GB y el VAE unos 168 MB; Qwen3.5-9B en Q8_0 ocupa unos 9,79 GB mas 0,92 GB de proyector de vision; PosterCopilot-7B en Q6_K ocupa unos 6,25 GB mas 1,35 GB de proyector. Ejecutar el conjunto completo exige cargar los ficheros relevantes de forma secuencial, no simultanea.
- GPU recomendadas: no disponible. La documentacion no indica modelos de GPU soportados.
- Cabe en GPU de consumo: no disponible. Por volumen de pesos, las piezas de 9-10 GB requieren tarjetas con 12 GB o mas si se cargan en VRAM completos.
- Opciones de despliegue: llama.cpp (commit `5f490d7bfe78844e6390c869454c149fd7e003a8`) para los GGUF de lenguaje y vision; stable-diffusion.cpp (release `master-1173-95bb623`) para el modelo de imagen; ONNX Runtime para los ficheros ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HarfStudio/design-models | 3.875.544.576 agregados | no disponible | GGUF, ONNX, safetensors | Apache 2.0, MIT y BSD 3-Clause | Hugging Face, 831 descargas |
| black-forest-labs/FLUX.2-klein-4B | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face |
| void-2024/PosterCopilot | derivado de Qwen2.5-VL-7B | no disponible | safetensors | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo unico: es un paquete de artefactos de inferencia para una aplicacion concreta. La ficha de modelo no describe capacidades fuera del flujo de HarfStudio Design.
- Las cuantizaciones Q8_0 y Q6_K introducen perdida de precision respecto a los pesos originales; no se publican evaluaciones de esa degradacion.
- No se documentan sesgos, idiomas soportados ni evaluaciones de alucinacion de los componentes de lenguaje y vision.
- La licencia es compuesta por fichero: Apache 2.0 en los componentes de Black Forest Labs, Alibaba Cloud y PosterCopilot; MIT en BiRefNet y el clasificador de seguridad; BSD 3-Clause en Real-ESRGAN. Es obligatorio revisar `LICENSES.txt` antes de redistribuir o usar comercialmente; el Hub la marca como "other".
- El modelo generador de imagenes y el de composicion de posters pueden producir contenido no deseado; la presencia de `safety-448.onnx` indica que la aplicacion incluye filtrado, pero no sustituye la revision humana.
- Los ficheros estan fijados a revisiones y commits concretos de llama.cpp y stable-diffusion.cpp; actualizaciones de esos proyectos pueden alterar la compatibilidad.
- HarfStudio no esta afiliado ni respaldado por los editores originales de los modelos.
- Algunos metadatos son incoherentes: el modelo base listado como `Freepik/nsfw_image_detector` tambien aparece como base de cuantizacion, y el pipeline no esta declarado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HarfStudio/design-models
- Licencias del repositorio: https://huggingface.co/HarfStudio/design-models/blob/main/LICENSES.txt
- Sitio de HarfStudio: https://harf.one
- FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- PosterCopilot: https://huggingface.co/void-2024/PosterCopilot
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- BiRefNet lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- nsfw_image_detector: https://huggingface.co/Freepik/nsfw_image_detector
- llama.cpp: https://github.com/ggml-org/llama.cpp
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
