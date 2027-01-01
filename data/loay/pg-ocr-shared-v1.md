# loay/pg-ocr-shared-v1

## Resumen

PG-OCR Shared v1 (`loay/pg-ocr-shared-v1`, versión 2.2.1) es un runtime de análisis documental sobre ONNX pensado para ejecutarse íntegramente en CPU, sin dependencias de PyTorch. Lo publica el usuario loay dentro del proyecto Pretty Good OCR (PG-OCR) y no es un modelo de reconocimiento de texto aislado, sino la pila compartida que da soporte a los 20 modelos de reconocimiento de la familia: incluye limpieza de página, detección de líneas de texto, segmentación de layout en 25 clases, razonamiento multimodal de orden de lectura y rol semántico sobre salidas CTC, extracción de estructura de tablas en HTML5, reconocimiento de fórmulas en LaTeX y enrutado ligero de páginas.

El paquete ocupa unos 260,9 MB (el repositorio completo, 0,3 GB) y está diseñado para documentos archivísticos y digitalización masiva, donde el coste de GPU y el determinismo de despliegue son factores críticos. La versión 2.2.1 es un hotfix de solo inferencia que mantiene los pesos ONNX y los benchmarks verificados de 2.2.0 (13.914 páginas evaluadas), corrigiendo compatibilidad de bidireccionalidad RTL con marcas diacríticas, añadiendo fallback de variante perso-árabe a nivel de página, incorporando la posprocesado CJK dentro del paquete (sin carga dinámica de `.py` desde repositorios de modelos) y ajustando marcadores de versión de `onnxruntime` para Python 3.10.

Declara soporte para 14 idiomas explícitos (inglés, árabe, chino, japonés, coreano, persa, urdu, hindi, ruso, hebreo, francés, alemán, neerlandés y tailandés) y se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pila ONNX multi-componente (OCR CTC, segmentación de layout de 25 clases y razonamiento de orden de lectura multimodal post-CTC); no disponible la arquitectura interna por componente |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de contexto textual) |
| Tipos de cuantización | No disponible; pesos ONNX para ejecución en CPU |
| Idiomas soportados | Multilingüe; 14 declarados: en, ar, zh, ja, ko, fa, ur, hi, ru, he, fr, de, nl, th |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamaño | 260,9 MB de runtime (repositorio 0,3 GB) |
| Librería | `onnxruntime` |
| Pipeline | `image-to-text` |
| Fecha de creación | 2026-12-26 |
| Última actualización | 2026-12-31 |

## Arquitectura y entrenamiento

La parte publicada en este repositorio corresponde a la *runtime compartida*, no a un modelo único. Según la model card, la pila incluye seis componentes: limpieza de página, detección de líneas de texto, segmentación de layout en 25 clases, razonamiento multimodal de orden de lectura y rol semántico en postprocesado a partir de salidas CTC, extracción de tablas con estructura HTML5 y reconocimiento de fórmulas en LaTeX. Los modelos de reconocimiento de texto se distribuyen por separado en la colección PG-OCR (por ejemplo `loay/pg-ocr-multilingual-v1` y `loay/pg-ocr-cjk-v1`), y esta runtime da soporte a los 20 modelos de la familia.

No se publican en la información disponible datos sobre el corpus de entrenamiento, número de tokens o ejemplos, composición del dataset ni si hubo fases de RLHF o DPO para los componentes de la pila. La versión 2.2.1 es una actualización de solo inferencia que no reentrena pesos: mantiene las mismas comprobaciones de benchmarks de 2.2.0 y añade mejoras de procesado (spanning headers con `colspan >= 2` en tablas, fusión de micro-columnas fantasma, rescate de tablas densas colapsadas y rotadas 90° con prueba de recorte a 2×, filtrado de rotaciones OSD 90°/180° en páginas con pocas líneas o sin líneas mediante umbral de confianza CTC `>= 0.72` y `>= 3` líneas alfanuméricas de prueba, detección de variante perso-árabe a nivel de página y gestión de marcas combinantes `NSM` bajo UAX #9).

## Capacidades

- Reconocimiento de texto en 14 idiomas declarados, con énfasis en árabe, persa, urdu, hebreo, chino, japonés, coreano y tailandés además de lenguas europeas.
- Segmentación de layout en 25 clases y detección de orden de lectura con razonamiento multimodal sobre salidas CTC.
- Extracción de tablas con estructura HTML5 (incluye fusión de columnas con `colspan >= 2` y tablas rotadas 90°).
- Reconocimiento de fórmulas matemáticas en LaTeX.
- Enrutado ligero de páginas (`page-routing`) para decidir qué componente o modelo procesa cada página.
- Detección de orientación de página (OSD) con umbrales de confianza CTC para evitar transcripciones basura.
- Procesado bidireccional RTL con soporte de diacríticos (árabe, hebreo, persa, urdu) en `python-bidi>=0.6.0,<0.7`.
- Posprocesado CJK integrado (`pg_ocr/cjk_postproc.py`) con detección de orientación y filtrado de alucinaciones.
- Ejecución íntegra en CPU sobre ONNX Runtime, sin PyTorch.
- No disponible: uso de tool calling, function calling, agentes o `thinking mode`.

## Casos de uso

- Digitalización de archivos con OCR en CPU: la pila cubre limpieza, detección de líneas, layout, orden de lectura y enrutado sin dependencias de GPU, apropiado para procesos masivos donde no se quiere depender de aceleradores.
- Procesamiento de documentos históricos en árabe, persa, urdu o hebreo: el soporte RTL con diacríticos y la detección de variante perso-árabe a nivel de página resuelven problemas comunes en manuscritos e impresiones de calidad heterogénea.
- Pipeline de extracción de tablas a HTML: la extracción de estructura con spanning headers y el rescate de tablas rotadas permiten convertir informes financieros o boletines escaneados a HTML consumible por sistemas posteriores.
- Extracción de fórmulas LaTeX para papers y libros técnicos: el componente de reconocimiento de fórmulas encaja en flujos de ingestión de literatura científica.
- Enrutado de páginas mixtas en una colección heterogénea: la página puede clasificarse y decidir qué modelo de reconocimiento aplicar, evitando forzar un único reconocedor multilingüe en documentos con predominantemente una sola escritura.
- Integración en sistemas de gestión documental o búsqueda: el paquete Python en PyPI (`pg-ocr`) y la demo en CPU permiten experimentar e integrar en servicios sin necesidad de infraestructura GPU.
- Procesado de documentos CJK con riesgo de alucinación controlado: el posprocesado CJK integrado filtra alucinaciones antes de exportar el texto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (marcados todos como `verified: false`).

Dataset `opendatalab/OmniDocBench` (v1.6_full, 1.651 páginas), tarea Document Parsing:

| Métrica | Valor |
|---|---|
| Overall | 73,19 |
| Text Edit Distance | 0,1499 |
| Formula CDM | 68,62 |
| Table TEDS | 65,93 |
| Table TEDS-S | 77,97 |
| Reading Order Edit | 0,2236 |

Dataset `Misraj/Misraj-DocOCR` (400 páginas), tarea Arabic Document OCR:

| Métrica | Valor |
|---|---|
| Baseer CER | 0,157 |
| Plain Exact-Letter CER | 0,134 |
| chrF | 86,98 |
| TEDS (tables) | 43,21 |
| MARS | 65,08 |
| Token-Multiset F1 | 87,97 |

Dataset `ahmedheakl/DocAtlas-Bench` (5.575 páginas, 92 idiomas), tarea Multilingual Document Parsing:

| Métrica | Valor |
|---|---|
| Overall (macro 92 idiomas) | 47,87 |
| Overall (79 idiomas soportados) | 52,38 |
| Text Edit Distance | 0,269 |
| Table TEDS | 22,62 |
| Reading Order Edit | 0,097 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; la runtime está diseñada para ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no necesarias; cualquier GPU solo es relevante si se integran los modelos de reconocimiento de texto de la colección PG-OCR que sí pueden requeriraceleración, según el componente.
- CPU: no se especifica modelo recomendado; el peso total de la pila es de 260,9 MB.
- Opciones de despliegue: paquete Python `pg-ocr` en PyPI sobre ONNX Runtime; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible en la información proporcionada.
- Restricciones de entorno: en Python 3.10 se fija `onnxruntime < 1.24.0`; en versiones posteriores se usa `>= 1.18.0`, evitando los rangos 1.24.1–1.24.3 sin wheels `cp310`.

## Comparativa con modelos similares

En la información disponible no se incluyen resultados comparativos ni referencias a modelos alternativos de la misma categoría (pipelines OCR de layout, tablas y fórmulas en CPU). Se listan a continuación solo los datos objetivamente comparables recopilados de la propia familia:

| Modelo | Tipo | Licencia | Tamaño | Ejecución en CPU | Idiomas declarados |
|---|---|---|---|---|---|
| `loay/pg-ocr-shared-v1` | Runtime compartida (layout, orden, tablas, fórmulas, routing) | Apache 2.0 | 260,9 MB | Sí (ONNX Runtime) | 14 |
| `loay/pg-ocr-multilingual-v1` | Reconocimiento multilingüe | Apache 2.0 | No disponible | No disponible | No disponible | 
| `loay/pg-ocr-cjk-v1` | Reconocimiento CJK | Apache 2.0 | No disponible | No disponible | No disponible |

No disponible comparativa con modelos de terceros.

## Limitaciones y advertencias

- Los benchmarks declarados tienen `verified: false`: los números proceden del autor y no han sido reproducidos de forma independiente en la información disponible.
- En documentos multilingües con 92 idiomas el rendimiento cae a 47,87 de media macro, y a 52,38 en los 79 idiomas soportados; el rendimiento en idiomas fuera de los 14 declarados no está garantizado.
- Las métricas de tablas en árabe (TEDS 43,21) y en el conjunto multilingüe DocAtlas-Bench (TEDS 22,62) son notablemente bajas, lo que sugiere degradación clara en layout y tablas con escrituras no latinas y documentos heterogéneos.
- El postprocesado CJK incluye filtrado de alucinaciones, lo que indica que el modelo puede generar texto no presente en la imagen en ciertos documentos.
- La detección de orientación (OSD) en páginas con pocas líneas se apoya en umbrales heurísticos (`mean_conf >= 0.72`, `>= 3` líneas de prueba), por lo que páginas con un número reducido de líneas pueden quedar sin rotación corregida.
- Compatibilidad bidireccional RTL depende de `python-bidi` en el rango `>=0.6.0,<0.7`; versiones fuera de ese rango no están soportadas.
- No se documenta uso de tool calling, agentes ni `thinking mode`; el propósito es estrictamente documental.
- Licencia Apache 2.0 con obligación de conservar avisos de copyright y licencia; no se registran restricciones comerciales adicionales, pero tampoco hay cláusula de patentes explícita más allá de las propias de Apache 2.0.
- El número de descargas (0) y likes (3) no permite inferir madurez de adopción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-shared-v1
- Repositorio GitHub: https://github.com/pg-ocr/pg-ocr
- Paquete PyPI: https://pypi.org/project/pg-ocr/
- Demo en CPU: https://huggingface.co/spaces/loay/pg-ocr-demo
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Modelo CJK: https://huggingface.co/loay/pg-ocr-cjk-v1
- Colección PG-OCR: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- Dataset Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Dataset DocAtlas-Bench: https://huggingface.co/datasets/ahmedheakl/DocAtlas-Bench
