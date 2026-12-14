# Gowtham-Docglasses-AI/dg-triage-v4-mobile

## Resumen

DG Triage v4 mobile es un paquete de modelos especializados para triaje clínico en tiempo real sobre conversaciones médico-paciente en inglés, desarrollado por Gowtham-Docglasses-AI para su integración en la aplicación SarvaDoc. No se trata de un único modelo generativo, sino de un pipeline compuesto por un encoder bidireccional de 350M parámetros (LFM2.5, exportado a ONNX int8), un decodificador de preguntas de 270M parámetros (fine-tune de Gemma-3, en GGUF Q8_0), una base de conocimiento de 1.054 enfermedades con códigos ICD-10 y un modelo de espacio de estados selectivo (SSM) para diagnóstico diferencial. El objetivo es asistir al médico durante la consulta: extraer hechos clínicos, mantener un registro de sesión, proponer diagnósticos diferenciales, sugerir la siguiente pregunta y generar un SOAP.

El modelo resuelve el problema de la asistencia clínica en dispositivos móviles sin conexión a la nube, priorizando latencia baja (56 ms por turno en CPU de servidor para el encoder dividido) y un tamaño total de paquete de aproximadamente 1,5 GB. La versión v7c, publicada el 13 de diciembre de 2026, mejora notablemente la generalización en diagnóstico diferencial sobre pacientes no vistos (top-3 del 38% al 94%) y reduce los falsos positivos de riesgo alto en casos benignos (del 68% al 16%).

Es relevante ahora porque demuestra que un pipeline clínico completo puede ejecutarse en un teléfono con modelos de menos de 400M parámetros, combinando extracción estructurada, recuperación sobre una KB médica y un ranker de preguntas entrenado por imitación de médicos reales. No obstante, es explícitamente un prototipo de investigación y no un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: encoder transformer bidireccional (LFM2.5-350M) + decodificador autoregresivo (Gemma-3 270M) + SSM selectivo para DDx |
| Parametros totales | 268.098.176 (suma de encoder y decoder; el SSM y la KB son componentes adicionales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el encoder procesa hasta 700 tokens en las mediciones de latencia |
| Tipos de cuantizacion | int8 dinámico (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Inglés (conversaciones médico-paciente) |
| Licencia | other (KB derivada de StatPearls CC BY-NC-ND: solo investigación no comercial) |
| Formato de pesos | ONNX (encoder int8), GGUF (decoder Q8_0), binario float32 LE (SSM), JSON (KB y tokenizer) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro piezas. El encoder DG-Encoder v5/v7 parte de LFM2.5-350M convertido a bidireccional, con cabezas de pointer para extracción de campos, cabeza de polaridad y, desde v6c, una séptima cabeza de queja principal (49 clases genéricas más `none`). Desde v6c el encoder se divide: lee solo la conversación y el texto de tópico se precalcula en una tabla `dg_fieldq.bin` [96,256], reduciendo el coste por turno de ~440 ms a 56 ms en CPU de servidor. El decoder de preguntas es un fine-tune de Gemma-3 270M en GGUF Q8_0. El diagnóstico diferencial usa un SSM selectivo (KB-DDx v3/v4) entrenado con pérdida de verosimilitud marginal sobre conjuntos ICD, mezclando datos v3 y los ledgers de streaming de la propia app. El ranker de siguiente pregunta es un modelo de 19 características entrenado por imitación de las preguntas de médicos reales (peso 0.2 en v3b).

El entrenamiento de v7c usó 324 consultas sintéticas Luna (60 familias diagnósticas) con familias completas reservadas para test, más datos de PriMock, ACI y Kaggle OSCE. La KB contiene 1.054 enfermedades de StatPearls con ICD-10, slots, priors y pesos del ranker. No se documenta uso de RLHF ni DPO; el ajuste es supervisado con pérdidas específicas por componente (extracción, clasificación de queja, DDx, ranking).

## Capacidades

- Extracción de hechos clínicos estructurados de conversaciones médico-paciente (campos con pointer y polaridad).
- Clasificación de la queja principal en 49 categorías genéricas más `none`.
- Mantenimiento de un registro de sesión (session ledger) con eventos y cambios reales.
- Diagnóstico diferencial con códigos ICD-10 sobre 1.054 enfermedades.
- Sugerencia de la siguiente pregunta clínica mediante un ranker de 19 características con políticas (historia antes que red flags, sin preguntas de embarazo o tabaco a niños y hombres, sin temas de exploración al paciente, cada tópico una sola vez, silencio durante el cierre).
- Generación de nota SOAP.
- Procesamiento de audio de consultas (20 grabaciones OSCE de Kaggle incluidas para demo).
- Ejecución on-device con latencias medidas: 211 ms a 250 tokens/24 tópicos, 392 ms a 450/24, 629 ms a 700/48 en CPU x86 de servidor con 4 hilos e int8.
- No se documenta soporte de tool calling, function calling ni modo thinking.

## Casos de uso

- Asistencia al médico en consulta presencial: el encoder extrae en tiempo real los hechos de la conversación y el ranker propone la siguiente pregunta, reduciendo temas repetidos (0% en v6c frente a 15% en v5) y preguntas ya respondidas (15% frente a 21%).
- Triaje de riesgo en urgencias: el SSM y las políticas de riesgo marcan casos peligrosos como HIGH (100% en v7c sobre Luna) y evitan falsos HIGH en benignos (16%), útil como segunda opinión durante la anamnesis.
- Generación automática de notas SOAP: tras la consulta, el pipeline produce un borrador de nota estructurada a partir del ledger de sesión, reduciendo el tiempo de documentación.
- Formación médica y simulación OSCE: las 20 grabaciones de Kaggle incluidas y los escenarios sintéticos permiten evaluar residentes con retroalimentación sobre trayectoria, relevancia de tópicos y formulación.
- Diagnóstico diferencial asistido en atención primaria: dado un conjunto de hechos y una queja, el SSM devuelve un top-10 de enfermedades con ICD-10 (top-10 del 75% en familias no vistas en Luna), útil como lista de comprobación.
- Despliegue en zonas con conectividad limitada: el paquete de 1,5 GB corre íntegramente on-device vía `adb push` a la app SarvaDoc, sin dependencia de la nube ni de APIs externas.
- Investigación en pipelines clínicos compactos: el runtime Python de referencia (`dg_ref.py`) sirve como especificación para ports a Dart y para experimentos de sustitución de componentes.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el path int8 en teléfono, comparando v6c y v7c:

| Metrica | v6c | v7c |
|---|---|---|
| Luna DDx top-3 (paciente no visto) | 38% | 94% |
| Luna DDx top-3 (familia no vista) | 15% | 38% |
| Luna DDx top-10 (familia no vista) | 30% | 75% |
| Kaggle DDx top-3 | 24% | 24% |
| Kaggle DDx top-10 | 42% | 50% |
| Kaggle sugerencia acertada siguiente | 16,5% | 17,7% |
| Luna benignos marcados HIGH | 68% | 16% |
| Luna peligrosos marcados HIGH | 91% | 100% |

Extracción F1 del encoder v7 en conjuntos reservados: PriMock 57,0, ACI 53,8, Kaggle 55,8, Luna 62,7 (frente a 56,2 / 51,5 / 54,7 / 58,5 en v6). Cabeza de queja v7: 81% exacta en Luna reservada, 75% en Kaggle. Ranker v3b: hit@1 de 30,0 en Kaggle. Evaluación end-to-end con juez Gemini Flash sobre 50 consultas OSCE reservadas (escala 1-5): trayectoria 2,16, relevancia de tópico 2,91, formulación 4,05, eventos correctos 78%, queja correcta 82%, DDx top-3 26%. Comparativa v5 frente a v4: F1 de turno PriMock57 56,5 vs 52,1, ACI 50,7 vs 47,4, Kaggle OSCE 55,8 vs 51,2. DDx v3 vs v1 sobre 150 sesiones sintéticas: top-1 28,0 vs 13,3, top-3 40,0 vs 18,0.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo ocupa ~1,5 GB en disco; en ejecución, el encoder int8 (360 MB) y el decoder Q8_0 (291 MB) caben holgadamente en memoria de un teléfono moderno.
- GPU recomendadas: no requiere GPU; el diseño es on-device en CPU. Para servidor, cualquier CPU x86 moderna con 4 hilos es suficiente para las latencias reportadas.
- Cabe en consumer GPU: sí, en cualquier GPU con ≥2 GB de VRAM, aunque el objetivo es CPU móvil.
- Opciones de despliegue: runtime propio de la app SarvaDoc (`lib/dg_triage`), runtime Python de referencia (`dg_ref.py`), ONNX Runtime para el encoder y llama.cpp para el decoder GGUF.
- Latencia: encoder 211 ms a 250 tokens/24 tópicos, 392 ms a 450/24, 629 ms a 700/48 en CPU x86 de servidor con 4 hilos e int8; 56 ms por turno con el encoder dividido.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DG Triage v4 mobile | ~268M (encoder + decoder) | No disponible (hasta 700 tokens medidos) | Triaje clínico on-device con KB ICD-10 | other (no comercial por KB) | Hugging Face |
| Meditron-7B | 7B | 4K-8K | LLM médico general | Llama 2 (uso comercial restringido) | Hugging Face |
| BioMistral-7B | 7B | 8K | LLM médico general | Apache 2.0 | Hugging Face |
| Gemma-3 270M | 270M | No disponible | LLM general pequeño | Gemma Terms | Hugging Face |

La comparación directa con LLMs médicos generales no es homogénea: DG Triage no es un modelo generativo único sino un pipeline especializado con KB estructurada y SSM, por lo que sus métricas (DDx top-k, eventos correctos) no son directamente trasladables a benchmarks como MMLU o MedQA. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA) en la información disponible.

## Limitaciones y advertencias

- Prototipo de investigación explícito: no es un dispositivo médico y no debe usarse para decisiones clínicas sin supervisión profesional.
- Licencia restrictiva: la KB deriva de StatPearls (CC BY-NC-ND), por lo que el uso comercial está prohibido; la licencia global es "other".
- Idiomas: solo inglés; no se documenta soporte multilingüe.
- Generalización limitada: en familias diagnósticas no vistas el top-3 cae al 38% y en Kaggle el top-3 se mantiene en 24%, muy por debajo de los resultados en pacientes no vistos de Luna (94%).
- Riesgo de alucinación en la generación de preguntas y SOAP: el decoder Gemma-3 270M es pequeño y puede producir formulaciones imprecisas, aunque la evaluación de formulación es alta (4,05/5).
- Sesgos potenciales: el entrenamiento usa datos sintéticos Luna y grabaciones OSCE de Kaggle, con posible sesgo demográfico y de estilo de consulta; no se documentan análisis de sesgo.
- Dependencia de la app SarvaDoc: el contrato de despliegue está atado a esa aplicación y a sus manifiestos versionados.
- El audio de demo es CC BY 4.0 y los escenarios de texto son sintéticos; no se garantiza representatividad clínica real.
- Sin soporte documentado de tool calling ni agentes multi-paso fuera del pipeline interno.

## Enlaces

- Hugging Face: https://huggingface.co/Gowtham-Docglasses-AI/dg-triage-v4-mobile
- StatPearls (origen de la KB): https://www.statpearls.com/
- Kaggle OSCE recordings (Fareez et al. 2022, CC BY 4.0): https://www.kaggle.com/
- LFM2.5-350M: no disponible en la información proporcionada
- Gemma-3 270M: no disponible en la información proporcionada
- Documentación de la app SarvaDoc (`docs/DG_TRIAGE.md`): no disponible como enlace público en la información proporcionada
