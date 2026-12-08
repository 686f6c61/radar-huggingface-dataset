# MeisterFaultier/PsychCare-DE-Sample-50

## Resumen

PsychCare-DE-Sample-50 es una muestra de evaluación de 50 registros auditados que forma parte de la suite de datos PsychCare-DE, orientada a documentación de enfermería psiquiátrica en alemán, flujos de trabajo clínicos con IA y contextos sanitarios del área DACH (Alemania, Austria y Suiza). Lo desarrolla Sven Faßbender como proyecto independiente, y se distribuye a través de Hugging Face con licencia "other".

No se trata de un modelo de lenguaje entrenado, sino de un conjunto de datos sintéticos destinado a la evaluación, el benchmarking y el desarrollo de modelos en el dominio de la salud mental. La muestra es gratuita y sirve como puerta de entrada a los paquetes comerciales completos de la suite, que incluyen volúmenes como Gold-3045, Voice-ASR-2016 o Safewards-Deescalation-2016.

Su relevancia radica en la escasez de datos sintéticos auditados y conformes con el RGPD para documentación psiquiátrica en alemán, un nicho con requisitos estrictos de privacidad. El archivo se distribuye como `PsychCare-DE-Sample-50.zip` (70.234 bytes) con hash SHA-256 `eeb348525e590b708a90d61bcb33063f6b67162f6a34740634df89cd07735555`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de datos, no modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de) |
| Licencia | other |
| Formato de pesos | no disponible (archivo ZIP con registros de datos) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: PsychCare-DE-Sample-50 es un conjunto de datos, no un modelo entrenado. Según la model card, los 50 registros son datos 100 % sintéticos, generados y auditados, sin inclusión de datos reales de pacientes, personal o clínicas. El diseño declara conformidad con el RGPD (DSGVO), la ley suiza de protección de datos (DSG) y los principios del § 203 StGB (secreto profesional), de modo que no contiene PHI/PII real.

La muestra cubre casos de documentación de enfermería psiquiátrica y escenarios clínicos en alemán, y se etiqueta también con `automatic-speech-recognition`, lo que sugiere que parte de la suite completa (Voice-ASR-2016) está orientada a transcripción de voz clínica. La model card no detalla el proceso de generación sintética, el número de tokens ni la composición interna del corpus.

## Capacidades

- Suministro de datos sintéticos auditados para evaluación de modelos en el dominio de la psiquiatría y la enfermería.
- Soporte de benchmarking de documentación clínica en alemán.
- Material para desarrollo y ajuste de modelos de generación de texto en contextos sanitarios DACH.
- Datos potencialmente utilizables en tareas de reconocimiento automático del habla (etiqueta `automatic-speech-recognition`).
- Base para evaluaciones B2B de flujos de trabajo clínicos con IA.
- Diseño conforme con requisitos de protección de datos europeos (RGPD, DSG, § 203 StGB).
- No incluye capacidades de inferencia propias: no es un modelo ejecutable.

## Casos de uso

- Evaluación de modelos de generación de texto clínico: usar los 50 registros como conjunto de referencia para medir la calidad de resúmenes o notas de enfermería psiquiátrica en alemán, aprovechando que son datos auditados y libres de PHI.
- Benchmarking interno de pipelines de IA sanitaria: comparar distintos modelos o configuraciones sobre un corpus sintético conforme al RGPD antes de invertir en los paquetes comerciales completos.
- Desarrollo de asistentes de documentación clínica: emplear los escenarios como ejemplos few-shot o como base de pruebas para sistemas que redactan notas de turno en psiquiatría.
- Validación de sistemas de ASR clínico: si se combina con la suite Voice-ASR-2016, la muestra sirve para probar la transcripción de dictados de enfermería en alemán.
- Formación y demostraciones comerciales: mostrar a equipos de TI hospitalaria el tipo de datos y el formato que ofrece la suite PsychCare-DE antes de adquirir una licencia B2B.
- Investigación académica en NLP clínico en alemán: disponer de un corpus sintético pequeño y verificable para estudios preliminares sin necesidad de acceder a datos reales de pacientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el recurso es un archivo ZIP de 70.234 bytes con 50 registros de datos, no un modelo que requiera inferencia.
- No requiere GPU, VRAM ni aceleradores para su uso básico.
- El consumo de recursos dependerá exclusivamente del modelo o pipeline que se evalúe con estos datos.
- Despliegue: descarga directa desde Hugging Face; no se contemplan opciones como vLLM, llama.cpp, Ollama o TGI para este recurso.
- Latencia y throughput: no disponibles, al no ser un modelo ejecutable.

## Comparativa con modelos similares

| Recurso | Tipo | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PsychCare-DE-Sample-50 | Conjunto de datos sintéticos clínicos | Aleman | 50 registros (70.234 bytes) | other | Hugging Face, gratuito |
| PsychCare-DE Gold-3045 | Conjunto de datos sintéticos clínicos | Aleman | 3.045 registros | Comercial (B2B) | Bajo solicitud |
| PsychCare-DE Voice-ASR-2016 | Conjunto de datos sintéticos de voz/ASR | Aleman | 2.016 registros | Comercial (B2B) | Bajo solicitud |
| PsychCare-DE Starter-250 | Conjunto de datos sintéticos clínicos | Aleman | 250 registros | Comercial (B2B) | Bajo solicitud |

No se dispone de información sobre otros conjuntos de datos públicos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: carece de marcado CE MDR y está destinado exclusivamente a investigación, evaluación, benchmarking y desarrollo de modelos.
- Los datos son 100 % sintéticos; pueden no reflejar la variabilidad y los casos límite de la práctica clínica real.
- La muestra es muy reducida (50 registros), insuficiente para entrenamiento y solo adecuada para evaluación preliminar.
- Licencia "other": es necesario contactar con el autor para conocer las condiciones exactas de uso comercial.
- El acceso a los conjuntos completos requiere licencia B2B a través del contacto indicado en la model card.
- Proyecto independiente sin afiliación oficial con Safewards ni con instituciones sanitarias.
- Solo cubre el idioma alemán, por lo que no es extrapolable a otros mercados sin adaptación.
- Riesgo de sesgos derivados del proceso de generación sintética, no documentado en detalle.

## Enlaces

- Hugging Face: https://huggingface.co/MeisterFaultier/PsychCare-DE-Sample-50
- Contacto B2B: psychcare.data@gmail.com
