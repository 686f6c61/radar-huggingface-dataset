# Maverick21125/BabilGemV5Lite-Models

## Resumen

BabilGemV5Lite-Models es un repositorio de pesos precompilados en formato ONNX que da soporte al proyecto BabilGemV5Lite, una herramienta orientada a OCR (reconocimiento optico de caracteres) e inpainting (relleno de regiones de imagen) en modo offline. No se trata de un modelo de lenguaje generativo, sino de una coleccion de modelos de vision agrupados y optimizados para DirectML, lo que permite su ejecucion en hardware Windows sin depender de CUDA.

El repositorio lo publica el usuario Maverick21125 y no contiene pesos originales propios: empaqueta y convierte modelos de terceros. En concreto, incluye PaddleOCR (PP-OCRv6) para OCR, LaMa para inpainting general y AOT-GAN para inpainting especifico de manga, este ultimo procedente del ecosistema manga-image-translator. El tamano total del repositorio es de aproximadamente 0,6 GB.

Su relevancia practica radica en la distribucion: al ofrecer los pesos ya convertidos a ONNX y optimizados para DirectML, facilita el despliegue de pipelines de OCR e inpainting en equipos consumer con GPU integradas o discretas de gama media, sin necesidad de infraestructura de servidor. La licencia declarada es Apache 2.0, aunque conviene revisar las licencias individuales de cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto de modelos de vision: PP-OCRv6, LaMa, AOT-GAN) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos ONNX, con variantes DirectML optimizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (repositorio); componentes individuales con licencias MIT/GPL-3.0 |
| Formato de pesos | ONNX (`lama_dml.onnx`, `lama_dml_opt.onnx`, `aot.onnx` y pesos PP-OCRv6) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: agrupa pesos ya entrenados por terceros y los convierte a ONNX con optimizaciones para DirectML. Los tres componentes principales son:

- **PaddleOCR (PP-OCRv6):** sistema de OCR de PaddlePaddle basado en deteccion de texto y reconocimiento, disenado para extraer texto de imagenes.
- **LaMa:** modelo de inpainting de Samsung AI Center basado en arquitectura con mapas de Fourier, orientado a rellenar regiones enmascaradas de forma coherente.
- **AOT-GAN:** modelo de inpainting afinado desde `manga-image-translator`, especializado en el relleno de bocadillos de texto en paginas de manga.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni procesos de RLHF o DPO, ya que no son modelos de lenguaje y la model card no aporta detalles de entrenamiento.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes mediante PP-OCRv6.
- Deteccion y extraccion de texto en escenarios de documento o captura.
- Inpainting general de imagenes con LaMa (relleno de regiones enmascaradas).
- Inpainting especializado en manga con AOT-GAN, pensado para eliminar texto de bocadillos.
- Ejecucion offline: los pesos estan precompilados y no requieren conexion a servicios externos.
- Aceleracion mediante DirectML en hardware Windows.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (la model card no las detalla).
- Capacidades especiales: no disponibles.

## Casos de uso

- Digitalizacion de documentos escaneados: el componente PP-OCRv6 permite extraer texto de facturas, formularios o libros escaneados en local, sin enviar imagenes a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Traduccion de manga y comics: el pipeline combina OCR para detectar el texto de los bocadillos con AOT-GAN para borrarlo y permitir la sustitucion por texto traducido, un flujo tipico del ecosistema manga-image-translator.
- Limpieza de imagenes con marcas de agua o texto superpuesto: LaMa rellena las regiones enmascaradas de forma coherente, util para preparar material grafico antes de su publicacion.
- Procesamiento por lotes en equipos de escritorio: al estar optimizado para DirectML, puede ejecutarse en PCs con GPU consumer sin CUDA, lo que abarata el despliegue en pequenos estudios o freelancers.
- Preprocesado para pipelines de vision artificial: el OCR sirve como etapa de extraccion de texto previa a clasificacion o indexacion de imagenes en sistemas de gestion documental.
- Herramientas de accesibilidad: extraccion de texto de imagenes para lectores de pantalla o generacion de subtitulos a partir de capturas, ejecutandose de forma local y offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio (0,6 GB) sugiere que los pesos caben holgadamente en GPUs con 2-4 GB de VRAM, aunque no se confirma.
- GPU recomendadas: al estar optimizado para DirectML, esta pensado para GPUs en Windows (integradas o discretas). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido de los pesos y la orientacion a DirectML, aunque no hay confirmacion en la model card.
- Opciones de despliegue: ONNX Runtime con DirectML; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a estos modelos de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| BabilGemV5Lite-Models | OCR + inpainting (ONNX/DirectML) | ONNX | Apache 2.0 (repositorio) | Hugging Face |
| PaddleOCR (original) | OCR | PaddlePaddle | Apache 2.0 | GitHub / PaddlePaddle |
| LaMa (original) | Inpainting | PyTorch | Apache 2.0 | GitHub |
| AOT-GAN (manga-image-translator) | Inpainting de manga | PyTorch | MIT / GPL-3.0 | GitHub |

Comparativa de parametros, contexto y rendimiento: no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; cualquier expectativa de ese tipo es incorrecta.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma.
- Licencias mixtas: el repositorio declara Apache 2.0, pero AOT-GAN procede de componentes con licencia MIT/GPL-3.0, lo que puede condicionar su redistribucion o uso comercial. Conviene verificar cada componente por separado.
- La calidad del OCR dependera del idioma y la calidad de la imagen; no se especifican idiomas soportados.
- Al ser pesos convertidos por un tercero, no hay garantia de equivalencia exacta con los modelos originales ni de mantenimiento.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- Dependencia de DirectML: el rendimiento puede variar segun el hardware y los drivers de Windows.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maverick21125/BabilGemV5Lite-Models
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- LaMa (Samsung AI Center): https://github.com/advimman/lama
- LaMa-ONNX: https://github.com/Carve-Photos/lama
- manga-image-translator: https://github.com/zyddnys/manga-image-translator
- AOT-GAN for Inpainting: https://github.com/researchmm/AOT-GAN-for-Inpainting
