# HarfStudio/ocr-models

## Resumen

HarfStudio/ocr-models es un repositorio de pesos distribuidos por HarfStudio, empresa detrás de HarfStudio, un editor OCR y de PDF offline para macOS y Windows. El repositorio no contiene un único modelo, sino cuatro artefactos: dos modelos de lenguaje en GGUF (Q8_0 y Q6_K) para reconocimiento de texto, un proyector de visión en GGUF (F16) que acompaña a cualquiera de los dos, y un modelo ONNX de inpainting para borrado de texto en fotografías.

Los archivos de reconocimiento de texto son conversiones GGUF de Unlimited-OCR de Baidu, publicados bajo licencia MIT, mientras que el archivo de borrado es LaMa (big-lama) de Samsung Research, bajo Apache 2.0. El repositorio se publica fundamentalmente para auditoría: HarfStudio verifica tamaño y SHA-256 de cada archivo al descargarlo en la primera ejecución de la aplicación. Los pesos suman aproximadamente 2.934.734.080 parámetros según los metadatos del Hub y el repositorio ocupa 6,8 GB.

Su relevancia radica en que ofrece una ruta reproducible y portable (llama.cpp para los GGUF, ONNX Runtime para el inpainting) para ejecutar OCR de documentos con un modelo de visión-lenguaje en local, sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo multimodal visión-lenguaje (OCR) en GGUF más un modelo de inpainting ONNX separado |
| Parámetros totales | 2.934.734.080 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 y Q6_K (modelo de lenguaje); F16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT (archivos de reconocimiento de texto) y Apache 2.0 (archivo de borrado) |
| Formato de pesos | GGUF y ONNX |

## Arquitectura y entrenamiento

El componente de reconocimiento de texto deriva de Unlimited-OCR de Baidu, convertido a GGUF por HarfStudio desde los pesos oficiales en `baidu/Unlimited-OCR` (revisión `8249d20b2822a7d8a4c22c8d8c9069b5ac36bda3`). La conversión se hizo con `convert_hf_to_gguf.py` de llama.cpp (modelo de lenguaje a bf16 y proyector a F16) y `llama-quantize` para Q8_0 y Q6_K, fijando el commit `5f490d7bfe78844e6390c869454c149fd7e003a8`. La conversión es determinista: repetirla produce los mismos bytes. No se ejecutó código Python del repositorio original.

El componente de borrado es `lama_fp32.onnx`, exportación ONNX de big-lama de LaMa ("Resolution-robust Large Mask Inpainting with Fourier Convolutions", Samsung Research), tomada sin cambios de `Carve/LaMa-ONNX` (revisión `c3c0c9e468934d62e79c329e35d82dd09ff8c444`) y con entrada de 512 x 512 píxeles.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO para ninguno de los componentes.

## Capacidades

- Reconocimiento de texto en documentos e imágenes mediante un modelo de visión-lenguaje (componente GGUF Q8_0 o Q6_K junto con el proyector de visión).
- Ejecución local sin conexión con llama.cpp, incluido modo conversacional según las etiquetas del Hub.
- Borrado de texto y relleno de fondos en fotografías y superficies texturizadas con el modelo de inpainting ONNX.
- Integración con ONNX Runtime para el modelo de borrado.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni cobertura multilingüe específica.

## Casos de uso

- Digitalización offline de documentos: HarfStudio lo emplea en su aplicación de escritorio para extraer texto de PDF e imágenes sin enviar datos a la nube; el par GGUF Q8_0/Q6_K más el proyector permiten elegir calidad o consumo de memoria según el equipo.
- Auditoría y verificación de cadena de suministro: cualquiera puede recomponer los GGUF con el script de conversión y comprobar los SHA-256 publicados, útil en entornos con requisitos de reproducibilidad de pesos.
- Creación de una app de OCR local con llama.cpp: integrar los GGUF mediante las APIs de llama.cpp permite ofrecer reconocimiento de texto sin servicio externo, usando Q8_0 en equipos con 16 GB o más de memoria y Q6_K en equipos con menos.
- Borrado de texto en capturas y fotografías: `harf-erase.onnx` a 512 x 512 puede integrarse con ONNX Runtime para eliminar marcas de agua, rótulos o texto no deseado sobre fondos texturizados.
- Limpieza de imágenes para conjuntos de datos de visión por computador: usar el inpainting para eliminar texto superpuesto en imágenes de entrenamiento y reducir sesgos por etiquetas textuales.
- Pruebas de integración en pipelines de OCR sobre macOS y Windows: combinar la extracción de texto GGUF y el borrado ONNX para validar flujos de preprocesado, OCR y anonimización en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el par de reconocimiento de texto: alrededor de 3,9 GB con Q8_0 (3.126.140.032 bytes de LM más 825.245.664 bytes de proyector) y alrededor de 3,4 GB con Q6_K (2.613.276.032 bytes más el proyector), en F16 para el proyector.
- Memoria de sistema recomendada por el autor: 16 GB o más para Q8_0; Q6_K para equipos con menos memoria.
- Inpainting ONNX: archivo de 208.044.816 bytes, apto para CPU con ONNX Runtime y para GPU consumer por tamaño.
- GPU: no se especifican modelos concretos en la información disponible; por tamaño, cabe en GPU consumer de 8 GB o más (RTX 3070/4060/4070/4090 y superiores), con más margen en A10, L4, A100 o H100.
- Despliegue: llama.cpp (commit fijado `5f490d7bfe78844e6390c869454c149fd7e003a8`) para los GGUF y ONNX Runtime para el modelo de borrado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| HarfStudio/ocr-models | 2.934.734.080 (metadatos del Hub) | no disponible | MIT y Apache 2.0 | GGUF y ONNX | Hub, 61 descargas |
| baidu/Unlimited-OCR | no disponible | no disponible | MIT | safetensors | Hub |
| Carve/LaMa-ONNX | no disponible | no aplica | Apache 2.0 | ONNX | Hub |
| advimman/lama (big-lama) | no disponible | no aplica | Apache 2.0 | pesos originales | GitHub |

Los tres primeros son, de hecho, origen o derivado directo de los propios archivos de este repositorio; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio se publica como material de auditoría de la aplicación HarfStudio; no está pensado para uso independiente por terceros y no incluye documentación de entrenamiento ni de evaluación.
- La licencia de la tarjeta en el Hub aparece como "other" con nombre "mit-and-apache-2.0": el uso comercial requiere revisar `LICENSE-ocr-model.txt` (MIT de Baidu) y `LICENSE-erase-model.txt` (Apache 2.0 con aviso de copyright de LaMa) por separado.
- HarfStudio no está afiliado ni respaldado por Baidu.
- No hay datos sobre sesgos, cobertura idiomática, riesgo de alucinación ni longitud de contexto; el OCR de documentos puede degradarse en escrituras no representadas en el entrenamiento original, pero no se ha verificado en la información disponible.
- El modelo de borrado funciona a resolución fija de 512 x 512, lo que limita el detalle en imágenes de mayor tamaño.
- Los cuantizados Q6_K y Q8_0 introducen pérdida frente a los pesos bf16 originales; en OCR de documentos densos puede afectar a caracteres poco frecuentes.
- No se publican números de latencia ni throughput, por lo que la planificación de producción debe basarse en pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HarfStudio/ocr-models
- Sitio del producto: https://harf.one
- Modelo origen del OCR: https://huggingface.co/baidu/Unlimited-OCR
- LaMa (repositorio original): https://github.com/advimman/lama
- Exportación ONNX de LaMa: https://huggingface.co/Carve/LaMa-ONNX
- Implementación exportable de LaMa: https://github.com/Carve-Photos/lama
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencias: https://huggingface.co/HarfStudio/ocr-models/blob/main/README.md#licences-and-sources
