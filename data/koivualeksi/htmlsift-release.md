# koivualeksi/htmlsift-release

## Resumen

htmlsift es un modelo de extracción de contenido principal de HTML basado en aprendizaje automático, desarrollado por el usuario koivualeksi. Su función es recibir HTML crudo y devolver texto limpio, Markdown o HTML depurado, eliminando el ruido (boilerplate, navegación, anuncios, etc.) que contamina las páginas web. Se publica como un paquete de pesos para la librería `htmlsift` (versión 0.4.0), con dos variantes: `mini` (43 MB, ONNX int8, orientada a CPU) y `base` (311M parámetros, primeros 10 capas del encoder Granite R2, apta para GPU).

El modelo se construye sobre `ibm-granite/granite-embedding-311m-multilingual-r2` como modelo base y utiliza una arquitectura de clasificación de tokens (token-classification) con un cabezal BiGRU a nivel de página. Su relevancia actual radica en su uso en pipelines de RAG y scraping web: en pruebas con Common Crawl y herramientas como NeMo Curator y datatrove, `htmlsift mini` supera a trafilatura en velocidad (1,55× en Curator, 1,95× en datatrove) y en rendimiento de tokens filtrados por calidad.

La licencia es Apache-2.0 y el repositorio ocupa 3,4 GB. El modelo está entrenado sobre un corpus web neutral respecto a benchmarks, por lo que las evaluaciones públicas son zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-classification con encoder transformer (Granite R2, primeras 10 capas) + BiGRU a nivel de página; variante mini sin self-attention con embeddings mmap |
| Parametros totales | 311M (variante base); mini: no disponible (43 MB int8 ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX) para mini; base sin cuantizar (no disponible detalle) |
| Idiomas soportados | Multilingüe (heredado de Granite R2); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (mini y base); repositorio de 3,4 GB |

## Arquitectura y entrenamiento

htmlsift emplea un enfoque híbrido: renderizado del DOM con `lxml`, pooling por línea y un cabezal BiGRU sobre la página completa. La diferencia entre las dos variantes está en el encoder de líneas: `mini` usa una tabla de embeddings multilingües mapeada en memoria (sin self-attention), mientras que `base` utiliza las primeras 10 capas del encoder `ibm-granite/granite-embedding-311m-multilingual-r2`. El modelo se entrena sobre un corpus web neutral respecto a benchmarks, de modo que todas las evaluaciones públicas son zero-shot. La versión 0.4.0 se entrenó sin páginas de benchmarks públicos; versiones anteriores (0.3.x) se entrenaron sobre WebMainBench (Apache-2.0). El modelo es reentrenable con 25–100 páginas etiquetadas para adaptarse a una política de extracción propia.

## Capacidades

- Extracción de contenido principal de HTML crudo con salida en texto plano, Markdown o HTML limpio.
- Eliminación de boilerplate (navegación, anuncios, menús, pies de página).
- Clasificación de tokens a nivel de línea para distinguir contenido relevante de ruido.
- Procesamiento multilingüe (heredado del encoder Granite R2).
- Funcionamiento en CPU (variante mini, ~33 ms/página en 1 hilo) y en GPU (variante base, ~1 GB).
- Integración con pipelines de RAG, scraping web y limpieza de datos para entrenamiento.
- Reentrenamiento con pocas páginas etiquetadas (25–100) para ajustar la política de extracción.
- No se menciona soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Limpieza de datos para entrenamiento de LLM: htmlsift mini puede procesar miles de páginas de Common Crawl en pipelines como NeMo Curator o datatrove, eliminando boilerplate y aumentando el rendimiento de tokens filtrados por calidad (+15,6% DCLM, +20,3% en inglés en FineWeb).
- Construcción de bases de conocimiento para RAG: extraer texto limpio y Markdown de páginas web antes de generar embeddings, reduciendo ruido y mejorando la precisión de la recuperación.
- Scraping web a escala: integrar htmlsift en un scraper para obtener contenido principal de artículos, noticias o documentación con salida Markdown lista para consumo.
- Resumen y análisis de contenido web: usar la salida de texto limpio como entrada para modelos de resumen o clasificación, evitando que el boilerplate degrade la calidad.
- Monitorización de cambios en páginas web: extraer el contenido principal de forma consistente para detectar modificaciones relevantes en sitios monitorizados.
- Procesamiento de documentación técnica: convertir páginas HTML de documentación a Markdown limpio para alimentar asistentes o wikis internas.
- Evaluación de calidad de contenido web: usar la clasificación de tokens para medir la proporción de contenido principal frente a ruido en un sitio.

## Benchmarks y rendimiento

| Benchmark | Metrica | htmlsift base (GPU) | htmlsift mini (CPU) | trafilatura (board) | trafilatura 2.4.0 | resiliparse | Mejor heuristica CPU |
|---|---|---:|---:|---:|---:|---:|---|
| WMB 7.809 | ROUGE-5 | 0,8650 | 0,8461 | 0,6402 | 0,7234 | 0,6290 | trafilatura 2.4.0: 0,7234 |
| WMB 545 | Fine-grained (USE_LLM) | 0,6544 | 0,6322 | 0,4013 | 0,4821 | 0,2898 | magic-html: 0,4996 |
| WCXB Dev (1.497) | Word-F1 | 0,8549 | 0,8526 | 0,791 | 0,8221 | 0,797 | rs-trafilatura: 0,859 |
| WCXB Test (511) | Word-F1 | 0,8736 | 0,8680 | 0,833 | 0,8643 | — | rs-trafilatura: 0,893 |
| DAnIEL (1.689, 5 idiomas) | Macro ROUGE-L | 0,8615 | 0,8576 | 0,8255 | 0,8268 | 0,7094 | readability: 0,8904 |

En pruebas de estrés con 30.000 páginas de Common Crawl, htmlsift mini fue 1,55× más rápido que trafilatura en NeMo Curator 1.4.0 y 1,95× más rápido en datatrove (FineWeb y FineWeb-2), con mayor rendimiento de tokens filtrados por calidad.

## Requisitos de hardware

- Variante mini: 43 MB int8 ONNX, ~33 ms/página en 1 hilo de CPU, sin dependencia de PyTorch. Cabe en cualquier CPU moderna; no requiere GPU.
- Variante base: 311M parámetros, ~1 GB de VRAM en GPU. Apta para GPU consumer como RTX 4090, así como A100 o H100.
- Despliegue: paquete Python `htmlsift` (`pip install htmlsift` para mini, `pip install htmlsift[full]` para base). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato es ONNX.
- Latencia estimada: ~33 ms/página en CPU para mini; no disponible para base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WMB ROUGE-5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| htmlsift base | 311M | No disponible | 0,8650 | Apache-2.0 | Hugging Face + pip |
| htmlsift mini | No disponible (43 MB int8) | No disponible | 0,8461 | Apache-2.0 | Hugging Face + pip |
| trafilatura 2.4.0 | Heurístico (sin parámetros) | No aplica | 0,7234 | Apache-2.0 (según proyecto) | pip |
| resiliparse | Heurístico (sin parámetros) | No aplica | 0,6290 | No disponible | pip |
| magic-html | Heurístico (sin parámetros) | No aplica | No disponible (WMB 545: 0,4996) | No disponible | pip |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento sobre corpus web puede heredar sesgos de dominio y idioma.
- Riesgo de alucinación: al ser un modelo de extracción y no generativo, el riesgo de alucinación es bajo, pero puede clasificar incorrectamente contenido como principal o boilerplate en páginas atípicas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se hereda de Granite R2 pero no se detalla la lista de idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial; las versiones 0.3.x se entrenaron sobre WebMainBench (Apache-2.0), mientras que 0.4.0 usa corpus neutral.
- Caveats para producción: el modelo está entrenado para una política de extracción general; para dominios específicos puede requerir reentrenamiento con 25–100 páginas etiquetadas. Las evaluaciones son zero-shot y pueden no reflejar el rendimiento en sitios concretos. El repositorio ocupa 3,4 GB, lo que puede afectar al despliegue en entornos con espacio limitado.

## Enlaces

- Hugging Face: https://huggingface.co/koivualeksi/htmlsift-release
- Demo en Spaces: https://huggingface.co/spaces/koivualeksi/htmlsift
- Repositorio del paquete: https://github.com/koivualeksi/htmlsift
- Writeup técnico: https://koivualeksi.github.io/blog/htmlsift-pipelines/
- Reproducciones Colab: https://github.com/koivualeksi/htmlsift-pipelines
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
