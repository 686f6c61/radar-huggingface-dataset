# arsentev-ai/piiranha-alternative-detect-personal-information

## Resumen

PII Detector es un modelo de clasificación de tokens basado en DeBERTa-v3-xsmall (71M de parámetros) desarrollado por arsentev-ai, disenado para detectar y redactar 17 tipos de datos personales (PII) en texto en ingles. Su proposito es servir como alternativa con licencia MIT a Piiranha-v1, que usa CC BY-NC-ND 4.0 y por tanto no permite uso comercial ni obras derivadas.

El modelo resuelve el problema de filtrar informacion sensible antes de que el texto llegue a logs, sistemas de analitica, APIs de terceros o modelos de lenguaje. Con 71M de parametros es 4 veces mas pequeno y 3,9 veces mas rapido en CPU que Piiranha-v1 (278M), lo que permite ejecutarlo sin GPU en pipelines de produccion.

Es relevante ahora porque las restricciones de licencia de Piiranha-v1 bloquean su adopcion comercial, y este modelo ofrece una alternativa permisiva con rendimiento competitivo en deteccion de PII, incluyendo mejor F1 en el conjunto de test externo ai4privacy (0,723 frente a 0,675 de OpenMed PII Small).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder, token classification) |
| Parametros totales | 70.689.042 (aproximadamente 71M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, probablemente FP32/FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Modelo base | microsoft/deberta-v3-xsmall |
| Pipeline | token-classification |
| Tarea | Deteccion de PII (17 tipos de datos personales) |

## Arquitectura y entrenamiento

El modelo se construye sobre microsoft/deberta-v3-xsmall, un transformer encoder de la familia DeBERTa-v3 con atencion desenredada y embeddings mejorados. Se afina para clasificacion de tokens (etiquetado BIO de entidades) con el objetivo de identificar 17 tipos de informacion personal en texto en ingles.

El entrenamiento utiliza tres conjuntos de datos: nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1 y gretelai/synthetic_pii_finance_multilingual. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un modelo de clasificacion de tokens no son habituales). La innovacion principal es la eficiencia: 71M de parametros frente a los 278M de Piiranha-v1, con 49,3 textos por segundo en CPU frente a 12,7 de Piiranha-v1.

## Capacidades

- Deteccion de 17 tipos de datos personales (PII) en texto en ingles: nombres, direcciones, correos electronicos, telefonos, numeros de tarjeta, SSN, fechas de nacimiento, nombres de usuario, contrasenas, entre otros.
- Clasificacion de tokens a nivel de caracter para localizar y delimitar exactamente los fragmentos de PII.
- Redaccion de datos personales: el modelo identifica los spans para que un pipeline posterior los enmascare o elimine.
- Ejecucion en CPU sin necesidad de GPU, con throughput de 49,3 textos por segundo.
- Compatible con la libreria transformers y con endpoints de Hugging Face.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales (es un modelo exclusivamente de clasificacion de tokens).
- Solo soporta ingles; no hay capacidades multilingues declaradas.

## Casos de uso

- Redaccion previa a logs: el modelo detecta PII en mensajes de aplicacion antes de escribirlos en sistemas de logging, evitando fugas de datos personales en entornos de produccion. Su ejecucion en CPU permite integrarlo como paso intermedio sin GPU.
- Anonimizacion de datasets para analitica: antes de cargar datos en un data warehouse o herramienta de BI, el modelo identifica y permite enmascarar nombres, correos y telefonos, cumpliendo requisitos de privacidad.
- Filtrado de prompts antes de enviar a LLMs: en pipelines que envian texto de usuarios a APIs de terceros, el modelo detecta PII y permite redactarla para cumplir con politicas de proteccion de datos.
- Cumplimiento GDPR/CCPA en procesamiento de documentos: el modelo localiza datos personales en correos, tickets de soporte o formularios para su posterior anonimizacion o auditoria.
- Preprocesamiento en pipelines de atencion al cliente: antes de almacenar transcripciones de chats, el modelo marca los spans con PII para que el sistema los sustituya por marcadores genericos.
- Deteccion de datos financieros sensibles: gracias al entrenamiento con gretelai/synthetic_pii_finance_multilingual, el modelo identifica numeros de tarjeta y datos bancarios en comunicaciones, util para equipos de fraude y compliance.
- Integracion en CI/CD para validacion de datos: como paso de calidad en pipelines de datos, el modelo puede escanear muestras de texto y alertar si aparecen datos personales no anonimizados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index:

| Dataset | Precision (caracter) | Recall (caracter) | Spans ocultos | F1 (caracter) | Type macro-F1 |
|---|---|---|---|---|---|
| NVIDIA Nemotron-PII (test) | 0,993 | 0,995 | 0,992 | 0,994 | 0,983 |
| Gretel PII masking EN v1 (test) | 0,994 | 0,996 | 0,994 | 0,995 | 0,971 |
| Gretel synthetic PII finance EN (test) | 0,941 | 0,940 | 0,919 | 0,941 | 0,907 |
| ai4privacy pii-masking-400k EN (validation) | 0,626 | 0,855 | 0,827 | 0,723 | 0,623 |

Comparativas declaradas por el autor:
- Frente a Piiranha-v1 (278M): 4 veces mas pequeno y 3,9 veces mas rapido en CPU (49,3 vs 12,7 textos/s). Oculta mas datos personales en 4 de 5 conjuntos de test.
- Frente a OpenMed PII Small (141M): 2 veces mas pequeno y 1,5 veces mas rapido (49,3 vs 32,1 textos/s). En ai4privacy, F1 de 0,723 frente a 0,675 (precision 0,626 vs 0,547; recall 0,855 vs 0,883).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (71M de parametros, aproximadamente 280 MB de pesos); en FP16 aproximadamente 140 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: transformers (pipeline de token-classification), endpoints de Hugging Face. No se mencionan integraciones con vLLM, llama.cpp u Ollama (no aplican a un modelo encoder de clasificacion).
- Latencia y throughput estimados: 49,3 textos por segundo en CPU segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 ai4privacy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PII Detector (este) | 71M | No disponible | 0,723 | MIT | Hugging Face |
| Piiranha-v1 | 278M | No disponible | No disponible en la informacion | CC BY-NC-ND 4.0 | Hugging Face |
| OpenMed PII Small | 141M | No disponible | 0,675 | No disponible en la informacion | No disponible en la informacion |

El modelo destaca por su licencia MIT (frente a la no comercial de Piiranha-v1) y por su eficiencia (4 veces menor y 3,9 veces mas rapido que Piiranha-v1 en CPU). Frente a OpenMed PII Small, es 2 veces menor y 1,5 veces mas rapido, con mejor F1 en el conjunto externo ai4privacy.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- El rendimiento cae significativamente en el conjunto externo ai4privacy (F1 0,723, precision 0,626), lo que indica menor precision en dominios no vistos durante el entrenamiento.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion (no aplica a un modelo de clasificacion) ni limitaciones de contexto.
- La licencia MIT permite uso comercial, pero el modelo base microsoft/deberta-v3-xsmall tiene su propia licencia que debe verificarse antes de uso comercial.
- No es un modelo generativo: no puede redactar texto por si mismo, solo identificar spans de PII para que un pipeline posterior los enmascare.
- No se especifican los 17 tipos exactos de PII detectados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/arsentev-ai/piiranha-alternative-detect-personal-information
- Repositorio GitHub (CHANGELOG): https://github.com/arsentev-ai/piiranha-alternative-detect-personal-information/blob/main/CHANGELOG.md
- DOI: https://doi.org/10.5281/zenodo.25155040
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Piiranha-v1 (modelo al que reemplaza): https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information
- Dataset NVIDIA Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking EN v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel synthetic PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
