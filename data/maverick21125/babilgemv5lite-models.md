# Maverick21125/BabilGemV5Lite-Models

## Resumen

BabilGemV5Lite-Models es un repositorio de espejo (mirror) que distribuye pesos de modelos precompilados en formato ONNX y optimizados para DirectML, utilizados por la aplicacion BabilGemV5Lite para tareas de OCR offline e inpainting de imagenes. No se trata de un modelo fundacional propio, sino de un paquete que agrupa artefactos de terceros: los modelos PP-OCRv6 de PaddleOCR para reconocimiento optico de caracteres, los modelos LaMa de Samsung AI Center para inpainting generico y el modelo AOT-GAN finetuneado para manga para inpainting especifico de comics.

El repositorio tiene un tamano aproximado de 0,6 GB y su relevancia radica en que ofrece una distribucion unificada de pesos ONNX listos para inferencia en GPUs compatibles con DirectML (entorno Windows), evitando al desarrollador tener que exportar y parchear manualmente cada grafo. La licencia es mixta ("mixed-open-source"), ya que cada componente conserva la licencia de su autor original (Apache 2.0, GPL-3.0 y MIT) y se incluyen los textos completos bajo el directorio `LICENSES/`.

No se dispone de informacion sobre parametros, arquitectura de lenguaje, contexto ni idiomas, ya que los modelos incluidos son de vision por computador (deteccion/reconocimiento de texto e inpainting), no modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de vision: PP-OCRv6 para OCR, LaMa y AOT-GAN para inpainting) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos ONNX; no se especifican niveles de cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | Mixta ("mixed-open-source"): Apache 2.0 (PaddleOCR, LaMa), GPL-3.0 y MIT (AOT manga) |
| Formato de pesos | ONNX (optimizados para DirectML) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura unica, sino que agrupa tres familias de modelos de vision:

- **PaddleOCR (PP-OCRv6_\*)**: modelos de deteccion y reconocimiento de texto exportados a ONNX para inferencia con RapidOCR y DirectML. Incluye ficheros `.onnx` y ficheros `*_keys.txt` con los diccionarios de caracteres. Licencia Apache 2.0.
- **LaMa Inpainting (`lama_dml.onnx`, `lama_dml_opt.onnx`)**: modelo de inpainting de Samsung AI Center. Las modificaciones aplicadas consisten en reescribir los nodos `MatMul` de Fourier de rango 5 para compatibilidad con DirectML (`lama_dml.onnx`) y una optimizacion de grafo con constant folding y `batch=1` estatico (`lama_dml_opt.onnx`). Licencia Apache 2.0.
- **AOT Manga Inpainting (`aot.onnx`)**: arquitectura AOT-GAN de researchmm, con pesos finetuneados para manga por zyddnys/manga-image-translator (GPL-3.0) y exportacion ONNX espejo de ogkalu/aot-inpainting (MIT). El fichero se distribuye sin modificar, con SHA-256 `ffd39ed8e2a275869d3b49180d030f0d8b8b9c2c20ed0e099ecd207201f0eada`.

No hay informacion sobre datasets de entrenamiento, numero de tokens, procesos de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de las modificaciones de grafo descritas.

## Capacidades

- Reconocimiento optico de caracteres (OCR) offline mediante los modelos PP-OCRv6 exportados a ONNX.
- Deteccion de texto en imagenes (componente de deteccion de PaddleOCR).
- Inpainting generico de imagenes con LaMa (relleno de regiones enmascaradas).
- Inpainting especializado en manga con AOT-GAN, orientado a la eliminacion de texto en globos y rotulacion de comics.
- Ejecucion en GPU mediante DirectML, pensada para entornos Windows.
- Compatibilidad con RapidOCR para el pipeline de OCR.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Digitalizacion de documentos offline: uso de los modelos PP-OCRv6 en ONNX para extraer texto de escaneos sin conexion a internet, ejecutando la inferencia en GPU via DirectML.
- Traduccion de manga: pipeline que detecta y reconoce el texto de los globos con PP-OCRv6 y posteriormente elimina el texto original con `aot.onnx` antes de reinsertar la traduccion.
- Eliminacion de marcas de agua o rotulacion: aplicacion de `lama_dml.onnx` sobre regiones enmascaradas para reconstruir el fondo de forma coherente.
- Restauracion de fotografias: uso de LaMa para rellenar zonas danadas, rayadas o con objetos no deseados en imagenes.
- Automatizacion de archivo y clasificacion documental: extraccion de texto OCR en lotes para indexar PDFs e imagenes en un sistema de gestion documental local.
- Aplicaciones de escritorio en Windows: integracion de los modelos ONNX con DirectML en herramientas nativas que requieran OCR e inpainting sin depender de servicios en la nube.
- Preprocesado para pipelines de vision: limpieza de imagenes (inpainting) antes de pasarlas a un modelo de vision posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,6 GB, por lo que los modelos individuales son ligeros y cabe esperar consumo moderado de VRAM, aunque no se especifican cifras.
- GPU recomendadas: no disponible. Los modelos estan optimizados para DirectML, lo que sugiere GPUs compatibles con DirectX 12 en Windows (AMD, Intel y NVIDIA).
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del paquete, aunque no se confirma en la documentacion.
- Opciones de despliegue: inferencia ONNX Runtime con DirectML; RapidOCR para el pipeline de OCR; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de vision ONNX).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| BabilGemV5Lite-Models (este repo) | Paquete OCR + inpainting (ONNX/DirectML) | ONNX | Mixta (Apache 2.0 / GPL-3.0 / MIT) | Hugging Face |
| PaddleOCR (upstream) | OCR | Paddle / ONNX | Apache 2.0 | GitHub / Hugging Face |
| Carve/LaMa-ONNX | Inpainting | ONNX | Apache 2.0 | Hugging Face |
| ogkalu/aot-inpainting | Inpainting manga | ONNX | MIT | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un espejo de pesos de terceros; no es un modelo original y su calidad depende de los proyectos upstream.
- La licencia es mixta: el componente AOT manga incluye pesos bajo GPL-3.0, lo que puede imponer obligaciones de copyleft en caso de redistribucion o uso comercial. Es necesario revisar `LICENSES/` antes de integrar en productos.
- Los modelos estan optimizados para DirectML, por lo que el rendimiento en entornos Linux o sin DirectX 12 puede no estar garantizado.
- No se especifican idiomas soportados por el OCR; la cobertura linguistica depende de los diccionarios `*_keys.txt` incluidos.
- No hay informacion sobre precision, tasas de error ni benchmarks, por lo que no se puede evaluar su rendimiento en produccion sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Riesgo de alucinacion no aplicable (no es un modelo generativo de texto), pero el OCR puede producir errores de reconocimiento en imagenes de baja calidad.
- El autor indica que, ante reclamaciones de titulares de derechos, los ficheros se actualizaran o eliminaran, lo que implica cierta inestabilidad en la disponibilidad del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maverick21125/BabilGemV5Lite-Models
- Licencia (README): https://huggingface.co/Maverick21125/BabilGemV5Lite-Models/blob/main/README.md
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- LaMa (Samsung AI Center): https://github.com/advimman/lama
- LaMa-ONNX: https://huggingface.co/Carve/LaMa-ONNX
- AOT-GAN for Inpainting: https://github.com/researchmm/AOT-GAN-for-Inpainting
- manga-image-translator: https://github.com/zyddnys/manga-image-translator
- aot-inpainting (ONNX): https://huggingface.co/ogkalu/aot-inpainting
