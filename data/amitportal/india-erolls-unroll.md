# amitportal/india-erolls-unroll

## Resumen

`india-erolls-unroll` es un paquete de modelos compactos orientados a CPU para el análisis automático de listas electorales indias (electoral rolls). Lo desarrolla Amit Kumar y combina lectores visuales CRNN exportados a ONNX para nueve escrituras indias, cabezales CTC para texto en inglés, paquetes de idioma por estado, modelos NER BIO para hindi y guyaratí, y pesos de asignación de ranuras para portadas. El objetivo es convertir documentos escaneados de listas electorales en datos estructurados sin depender de GPU.

El conjunto se distribuye como un repositorio de 52 ficheros y 33,38 MB en total, con modelos individuales que van desde 0,85 MB hasta 4,2 MB. Está pensado para despliegue en entornos con recursos limitados, como servidores modestos o equipos de campo, donde el coste de inferencia y la latencia importan más que la precisión máxima de un modelo grande.

Su relevancia actual radica en que aborda un problema real de digitalización documental multilingüe en India, con licencia AGPL-3.0 y artefactos verificados por SHA-256, lo que facilita la reproducibilidad y la auditoría en proyectos de transparencia electoral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) para lectura visual; CTC para decodificación; NER BIO con Viterbi; asignador `PageCritic` supervisado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelos ya compactos en ONNX) |
| Idiomas soportados | en, hi, gu, ta, ml, te, pa, bn, or |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | ONNX (lectores visuales), JSON gzip (paquetes de idioma y NER), PyTorch `.pt` (asignación de portadas) |

## Arquitectura y entrenamiento

El núcleo son lectores visuales CRNN exportados a ONNX: once modelos repartidos en nueve escrituras indias (inglés, hindi/devanagari, guyaratí, tamil, malayo, telugu, panyabí/gurmukhi, bengalí y odia). Cada lector procesa recortes de imagen de campos de la lista electoral y emite secuencias de caracteres mediante decodificación CTC. Hay además un cabezal CTC multilínea en inglés condicionado por rol (`unroll_eng_ctc_v1`) y un lector base compacto (`unroll_eng_base_v1`).

Complementan a los lectores visuales varios componentes: paquetes de idioma por estado basados en n-gramas de caracteres (trigramas y bigramas) para estaciones de votación, modelos NER BIO con decodificación de Viterbi para hindi y guyaratí entrenados sobre AI4Bharat Naamapadam, y pesos de asignación de ranuras de portada con 17 roles (`PageCritic`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si hubo ajuste por refuerzo o DPO.

## Capacidades

- OCR de documentos escaneados en nueve escrituras indias mediante CRNN + CTC.
- Reconocimiento de texto multilínea en inglés condicionado por rol de campo.
- Segmentación y asignación de ranuras en portadas de listas electorales (17 roles).
- Reconocimiento de entidades nombradas (BIO) en hindi y guyaratí con Viterbi.
- Paquetes de idioma por estado para estaciones de votación (10 estados).
- Procesamiento CPU-first, sin requisito de GPU.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni visión general fuera del dominio documental.

## Casos de uso

- Digitalización de listas electorales históricas: los lectores CRNN convierten campos escaneados en texto estructurado por escritura, permitiendo indexar y consultar censos electorales sin transcripción manual.
- Auditoría de portadas de listas: el asignador `PageCritic` de 17 roles identifica y asigna cada ranura de la portada, facilitando la verificación de metadatos administrativos.
- Extracción de entidades en hindi y guyaratí: los modelos NER BIO extraen nombres de electores, direcciones y estaciones de votación para bases de datos estructuradas.
- Normalización de estaciones de votación: los paquetes de n-gramas por estado corrigen y desambiguan nombres de colegios electorales en 10 estados.
- Despliegue en entornos de campo: al ser modelos ONNX de 0,85 a 4,2 MB, pueden ejecutarse en portátiles o servidores modestos durante operaciones de digitalización in situ.
- Procesamiento por lotes en pipelines de datos: la inferencia CPU-first permite integrar los modelos en pipelines ETL que procesan miles de páginas sin coste de GPU.
- Investigación en NLP índico: los modelos NER y los paquetes de idioma sirven como línea base ligera para experimentos con escrituras de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; los modelos están diseñados para ejecución en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier CPU moderna; el modelo más grande pesa 4,2 MB.
- Opciones de despliegue: ONNX Runtime (librería declarada), con el CLI `unroll` del proyecto para descarga y ejecución.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| india-erolls-unroll | CRNN ONNX + NER + asignador | 33,38 MB (total) | no disponible | AGPL-3.0 | Hugging Face + GitHub |
| Tesseract OCR | OCR clásico | no disponible | no disponible | Apache-2.0 | Abierto |
| TrOCR | Transformer OCR | cientos de MB | no disponible | MIT | Hugging Face |
| IndicOCR / AI4Bharat | OCR índico | no disponible | no disponible | según proyecto | GitHub |

La comparativa se ofrece a nivel cualitativo: frente a Tesseract, este paquete está especializado en listas electorales indias y en nueve escrituras; frente a TrOCR, es mucho más ligero y CPU-first, aunque con menor capacidad general.

## Limitaciones y advertencias

- Licencia AGPL-3.0-or-later: impone obligaciones de copyleft en servicios en red; revisar antes de uso comercial propietario.
- Dominio muy restringido: los modelos están entrenados para listas electorales indias y pueden degradarse en otros documentos.
- Sesgos potenciales derivados de los datasets de entrenamiento (no detallados), lo que puede afectar a la precisión en estados o escrituras subrepresentadas.
- Riesgo de errores de OCR en imágenes de baja calidad, con impacto directo en los datos extraídos.
- No se documentan métricas de precisión ni benchmarks, lo que dificulta estimar el rendimiento en producción.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopción aún incipiente.
- No se dispone de información sobre latencia, throughput ni requisitos de memoria en tiempo de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/amitportal/india-erolls-unroll
- Repositorio GitHub: https://github.com/amitportal/india-erolls-unroll
- Dataset Gujarat 2024 (Harvard Dataverse): https://doi.org/10.7910/DVN/DPZ0QA
- Dataset mirror en Hugging Face: https://huggingface.co/datasets/amitportal/india-erolls-gujarat-2024-covers
