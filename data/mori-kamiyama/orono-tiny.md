# Mori-kamiyama/orono-tiny

## Resumen

Orono Tiny es un conjunto de modelos OCR especializados en documentos japoneses que combinan texto vertical y horizontal en una misma página. Lo desarrolla Mori-kamiyama y se distribuye bajo licencia MIT. El paquete resuelve tres tareas encadenadas: detección de líneas de texto, reconocimiento de caracteres y estimación del orden de lectura. Para ello emplea tres modelos independientes: Koume (detección, 2,3 M de parámetros), Kibinago (reconocimiento, 2,06 M de parámetros) y Koruri (orden de lectura, 7,2 M de parámetros).

La relevancia del proyecto está en su tamaño reducido y en el formato de despliegue: los pesos se publican como ONNX INT8 para ejecución en CPU, con variantes en safetensors FP32 para un modo acelerado en PyTorch/CUDA. Esto permite integrar OCR japonés en entornos sin GPU, incluidos navegador y Node.js, algo poco habitual en pipelines OCR de calidad para japonés. El modelo de reconocimiento cubre un vocabulario de 8.707 caracteres más el token CTC blank.

El paquete está pensado para documentos impresos en japonés, no para manuscritos ni para estructura de tablas. La estimación del orden de lectura puede resolverse con el modelo Koruri o con un enfoque basado en reglas (NDLOCR-Lite XY-cut) que no requiere modelo. El repositorio ocupa aproximadamente 0,1 GB y no incluye los datos de entrenamiento originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de tres modelos: detección (Koume, tipo RepViT), reconocimiento (Kibinago, CTC) y orden de lectura (Koruri); no disponible el detalle arquitectónico completo |
| Parámetros totales | Koume 2,3 M; Kibinago 2,06 M; Koruri 7,2 M (suma aproximada 11,56 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto, no autoregresivo de contexto) |
| Tipos de cuantización | ONNX INT8; safetensors FP32 (no hay pesos PyTorch INT8) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) y safetensors (FP32) |
| Vocabulario de reconocimiento | 8.707 caracteres más CTC blank (`vocab.json`) |
| Tamaño del repositorio | 0,1 GB |
| Librería | ONNX |

## Arquitectura y entrenamiento

El sistema es una cadena de tres componentes. Koume actúa como detector de líneas de texto y se inicializa a partir de un destilado de RepViT-M0.6 (THU-MIG, Apache-2.0), entrenado durante 79.975 pasos; dispone además de una cabeza de imagen entrenada durante 600 pasos que aporta contexto al orden de lectura. Kibinago es el reconocedor, entrenado desde cero durante 233.000 pasos con un esquema CTC sobre un vocabulario de 8.707 caracteres. Koruri estima el orden de lectura y se inicializa con un modelo base de 20.000 pasos y se afina después sobre el conjunto Gold107 (321 pasos).

Los datos de entrenamiento provienen de LLM-jp PDF Collection v1 (LLM-jp / National Institute of Informatics): imágenes de líneas, anotaciones de detección y etiquetas de orden de lectura, utilizadas al amparo del artículo 30.4 de la ley japonesa de derechos de autor (análisis de información). El repositorio no distribuye las imágenes ni los textos originales. El autor indica que la versión de Koruri publicada no se entrenó con OmniDocBench, ReadingBank, CompHRDoc ni ROOR. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Detección de líneas de texto en páginas con escritura japonesa vertical, horizontal o mixta.
- Reconocimiento de caracteres con salida de texto por línea y coordenadas de cuatro puntos por línea.
- Estimación del orden de lectura con dos modos: modelo Koruri o reglas NDLOCR-Lite XY-cut sin modelo.
- Ejecución en CPU mediante ONNX, con soporte para Python, Node.js y navegador.
- Modo acelerado en PyTorch/CUDA (turbo) con procesamiento por lotes y precisión mixta/fp16.
- Integración vía CLI (`orono-ocr`) y paquete npm (`@orono-ocr/cli`).
- No cubre tool calling, agentes, razonamiento multi-step ni otras capacidades de LLM: es un pipeline OCR específico.

## Casos de uso

- Digitalización de fondos documentales japoneses: el pipeline extrae líneas, coordenadas y orden de lectura de páginas escaneadas con maquetación vertical y horizontal mezclada, adecuado para archivos y bibliotecas que necesitan texto estructurado.
- Indexación y búsqueda full-text: al obtener texto por línea con coordenadas, se puede construir un índice que preserve la posición en página para resaltar coincidencias en el visor.
- Procesamiento por lotes en servidores sin GPU: la variante ONNX INT8 corre en CPU, lo que permite desplegar la digitalización en infraestructura modesta.
- Extracción en el navegador o en Node.js: al distribuirse como ONNX y con CLI npm, se puede integrar OCR local en aplicaciones web sin enviar imágenes a un servidor.
- Reconstrucción de orden de lectura para TTS o traducción: el orden estimado por Koruri o por XY-cut permite serializar correctamente el texto de páginas con columnas verticales antes de pasarlo a un sintetizador o a un traductor.
- Preprocesado para pipelines de NLP japonés: la salida línea a línea con lectura ordenada sirve como entrada a analizadores morfológicos, resumidores o motores de búsqueda.
- Aceleración con GPU en digitalización masiva: el modo turbo sobre L40S alcanza 18,5–32,1 páginas por segundo según configuración, útil para lotes grandes.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre VJRODa, conjunto de desarrollo de 61 páginas y 62.775 caracteres (el propio autor advierte que no es una evaluación independiente):

| Configuración | CER de texto completo | Velocidad |
|---|---:|---|
| ONNX CPU, NDL XY-cut | 3,896 % | No disponible |
| ONNX CPU, Koruri | 2,914 % | No disponible |
| turbo (L40S), NDL XY-cut, b16 fp16 | 3,955 % | 32,1 páginas/s (en caliente) |
| turbo (L40S), Koruri, b16 mixed | 2,625 % | 18,5 páginas/s (en caliente) |

Las cifras de páginas por segundo excluyen la carga del modelo y el arranque. No se han publicado resultados en MMLU, HumanEval, GSM8K ni benchmarks de LLM, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los tres modelos suman unos 11,56 M de parámetros, por lo que en FP32 ocupan del orden de decenas de MB y en INT8 aún menos. No se publica una cifra oficial de VRAM.
- Ejecución en CPU: es el modo principal (ONNX INT8), sin requisitos de GPU.
- GPU recomendadas para el modo turbo: el autor reporta pruebas en L40S; no se especifican otros modelos.
- GPU de consumo: por el tamaño de los pesos, caben holgadamente en cualquier GPU de consumo moderna; no se publican pruebas específicas en RTX 4090 u otras.
- Opciones de despliegue: ONNX Runtime vía `orono-ocr` (Python) y `@orono-ocr/cli` (npm); modo turbo en PyTorch/CUDA desde el repositorio de GitHub.
- Latencia y throughput: 18,5–32,1 páginas/s en L40S en caliente según configuración; no se publican cifras de latencia en CPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos OCR japoneses (por ejemplo, variantes de NDLOCR, Manga OCR u otros pipelines). La única referencia interna es la comparación entre los dos modos de orden de lectura del propio paquete (Koruri frente a NDL XY-cut).

| Modelo | Parámetros | Contexto | CER (VJRODa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orono Tiny (Koruri) | ~11,56 M en total | No aplica | 2,914 % (CPU) / 2,625 % (turbo) | MIT | Hugging Face, PyPI, npm |
| Alternativas OCR japonesas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Diseñado para documentos impresos en japonés; no cubre escritura manual, letra cursiva histórica (kuzushiji) ni estructura de tablas.
- Las regiones de figuras, tablas y fórmulas matemáticas no se detectan ni se ordenan correctamente y pueden confundirse con líneas de texto.
- El CER publicado procede de un conjunto de desarrollo del propio autor (VJRODa), no de una evaluación independiente; debe interpretarse con cautela.
- Los datos de entrenamiento derivan de LLM-jp PDF Collection v1 bajo el artículo 30.4 de la ley japonesa; el tratamiento fuera de Japón depende de la legislación local.
- No es posible eliminar del modelo entrenado la influencia de documentos concretos.
- La licencia del código y los pesos es MIT, pero la atribución debe seguir lo indicado en NOTICE, que incluye la licencia Apache-2.0 del inicializador RepViT-M0.6.
- No hay pesos PyTorch INT8: la cuantización solo existe en formato ONNX.
- El paquete PyPI se anuncia como disponible tras su publicación; conviene verificar la disponibilidad real antes de integrarlo en producción.
- Riesgo de errores de reconocimiento en tipografías poco habituales o escaneos de baja calidad; no se documentan sesgos específicos más allá del dominio de aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mori-kamiyama/orono-tiny
- Repositorio de código (GitHub): https://github.com/Mori-kamiyama/orono-ocr
- README de LLM-jp PDF Collection v1: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-pdf-collection-v1/-/blob/main/README.md
