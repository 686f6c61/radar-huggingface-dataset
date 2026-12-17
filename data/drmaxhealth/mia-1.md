# DrMaxHealth/MIA-1

## Resumen

MIA 1 (Medical Intelligent Agent) es una release de investigación de Dr. Max Health publicada en octubre de 2026 y etiquetada como modelo médico y de razonamiento clínico. No es un modelo entrenado desde cero: según la model card, utiliza el modelo base Qwen3.8-27B sin modificar junto con un arnés de razonamiento clínico propietario de Dr. Max Health que no se distribuye en esta release. La página de Hugging Face es únicamente una model card: no se publican pesos, adaptadores ni ningún otro archivo del modelo (tamaño del repositorio: 0.0 GB).

El interés de la ficha es, por tanto, evaluativo más que de despliegue: documenta resultados internos en HealthBench Professional, HealthBench Hard y MedCalc-Bench Verified, con mejoras notables frente al base Qwen3.8-27B (54.1 frente a 41.3 en HealthBench Professional) y respuestas de menos de la mitad de longitud media. El propio autor advierte de que no es un dispositivo médico, no está validado clínicamente y no debe usarse para diagnóstico, tratamiento o triaje de pacientes reales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se indica que usa el modelo base Qwen3.8-27B sin modificar, más un arnés propietario) |
| Parametros totales | 27 mil millones (según la model card, "27 billion parameters") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican pesos) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible para MIA 1; el modelo base Qwen3.8-27B se distribuye bajo Apache License 2.0 |
| Formato de pesos | No disponible: no se publican pesos, adaptadores ni archivos del modelo |

## Arquitectura y entrenamiento

La model card no describe ninguna arquitectura propia de MIA 1. Indica explícitamente que el sistema emplea Qwen3.8-27B sin modificar y que la capa diferencial es un "clinical reasoning harness" propietario de Dr. Max Health, no incluido en la release. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset, ni sobre si hubo RLHF, DPO u otras etapas de ajuste.

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal u otras. El único detalle operativo relevante es que existe una configuración separada con herramientas de calculadora ("calculator-enabled configuration") evaluada en MedCalc-Bench Verified, distinta de la configuración MIA 1 evaluada en HealthBench.

## Capacidades

- Razonamiento clínico en inglés, orientado a preguntas y casos médicos según los benchmarks reportados (HealthBench Professional, HealthBench Hard).
- Cálculo clínico cuando se habilita la configuración con herramientas de calculadora (86.6% en MedCalc-Bench Verified frente a 75.7% sin herramientas).
- Respuestas más concisas que el modelo base: la model card señala que las respuestas son de menos de la mitad de longitud media que las de Qwen3.8-27B.
- Soporte de tool calling: no disponible como capacidad general documentada; solo se menciona el uso de herramientas de calculadora en una configuración concreta.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación comparativa de razonamiento clínico en investigación: usar MIA 1 como referencia interna frente a Qwen3.8-27B y Claude Opus 5.5 sobre los mismos conjuntos de preguntas (HealthBench Professional, HealthBench Hard) para estudiar el efecto de un arnés de razonamiento clínico sobre un modelo base fijo de 27B.
- Investigación sobre concisión en respuestas médicas: analizar el compromiso entre puntuación ajustada por longitud y cobertura de detalles clínicos, dado que MIA 1 responde con menos de la mitad de longitud media que el base.
- Estudio de cálculo clínico asistido por herramientas: reproducir la comparación entre configuración con calculadora (86.6%) y sin calculadora (75.7%) en MedCalc-Bench Verified para medir la ganancia de integrar herramientas deterministas.
- Diseño de protocolos de evaluación con graders automáticos: el autor emplea dos graders ciegos (Qwen 27B y Claude Opus 5.5) con rúbricas oficiales; el caso de uso es metodológico, para estudiar sesgos de grader cuando uno comparte modelo base con el evaluado.
- Colaboración con instituciones sanitarias: la model card indica que hospitales, clínicas y socios de investigación pueden contactar con Dr. Max Health para acceso; el uso previsto es evaluación conjunta de sistemas de razonamiento clínico.
- Línea base para desarrollo de sistemas de soporte a la decisión clínica: servir como referencia de rendimiento (54.1 en HealthBench Professional) antes de invertir en un sistema que aspire a cumplir requisitos de dispositivo médico.
- Análisis de casos difíciles: emplear la muestra de 100 preguntas de HealthBench Hard para estudiar dónde falla un modelo de 27B frente a modelos mayores (39.7 frente a 43.8 de Claude Opus 5.5).

## Benchmarks y rendimiento

HealthBench (puntuación ajustada por longitud, escala 0-100, media de dos graders automáticos):

| Modelo | HealthBench Professional (325 retenidas) | HealthBench Hard (muestra de 100) |
|---|---|---|
| MIA 1 | 54.1 | 39.7 |
| Claude Opus 5.5 | 65.1 | 43.8 |
| Qwen3.8-27B | 41.3 | 37.6 |

MedCalc-Bench Verified (exactitud sobre 1.100 preguntas de test, una única regla de puntuación):

| Configuración | MedCalc-Bench Verified |
|---|---|
| Qwen3.8-27B + herramientas de calculadora | 86.6% |
| Claude Opus 5.5, sin herramientas | 88.2% |
| Qwen3.8-27B, sin herramientas | 75.7% |

Notas metodológicas de la model card: los resultados son internos, obtenidos por Dr. Max Health sobre las mismas preguntas, y no son comparables con cifras oficiales de HealthBench o MedCalc-Bench. La configuración con calculadora es distinta de la configuración MIA 1 evaluada en HealthBench. En MedCalc-Bench, la configuración con calculadora y Qwen3.8-27B sin herramientas promedian 8 respuestas por pregunta, mientras que Claude Opus 5.5 responde una vez por pregunta. HealthBench Hard es una muestra de 100 preguntas, por lo que las diferencias pequeñas están dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del base (Qwen3.8-27B, 27B parámetros), el requisito depende de la cuantización, pero la model card no publica pesos ni cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no hay pesos publicados que puedan ejecutarse localmente.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se distribuyen pesos, adaptadores ni archivos del modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HealthBench Professional | HealthBench Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MIA 1 | 27B (base Qwen3.8-27B) | No disponible | 54.1 | 39.7 | No disponible | Solo model card; sin pesos |
| Qwen3.8-27B | 27B | No disponible | 41.3 | 37.6 | Apache 2.0 | Pesos públicos en Hugging Face |
| Claude Opus 5.5 | No disponible | No disponible | 65.1 | 43.8 | No disponible | Servicio comercial (evaluado por Dr. Max Health) |

La comparación se limita a los tres modelos evaluados en la model card. No hay datos de contexto, cuantizaciones ni licencia de MIA 1 que permitan una comparación más amplia.

## Limitaciones y advertencias

- No se publican pesos: la página es solo una model card; no es posible descargar, ejecutar ni reproducir el modelo.
- El arnés de razonamiento clínico es propietario y no está incluido, por lo que la mejora frente a Qwen3.8-27B no es reproducible de forma independiente.
- Los resultados son benchmarks internos, no validación clínica; MIA 1 no ha sido validado clínicamente.
- Claude Opus 5.5 obtiene puntuaciones superiores a MIA 1 en ambos benchmarks de HealthBench según la media de los dos graders.
- Los graders son modelos, no clínicos; uno de ellos comparte modelo base con MIA 1 y el otro es Claude Opus 5.5, que además es uno de los modelos comparados.
- HealthBench Hard es una muestra de 100 preguntas: las diferencias pequeñas están dentro del ruido.
- Hereda las limitaciones de Qwen3.8-27B: puede dar respuestas incorrectas con seguridad, pasar por alto guías recientes y reflejar sesgos de sus datos de entrenamiento.
- Las respuestas más cortas pueden omitir detalles que un clínico consideraría necesarios.
- No se ha evaluado fuera de los benchmarks listados.
- Uso fuera de alcance declarado por el autor: diagnóstico, tratamiento, triaje o cualquier decisión sobre un paciente real; consejo médico a pacientes o público; uso dentro de un dispositivo médico o sistema de soporte a la decisión clínica en atención al paciente; emergencias.
- Licencia de MIA 1 no disponible; el modelo base Qwen3.8-27B es Apache 2.0, pero la página no redistribuye archivos de Qwen3.8-27B y el nombre Qwen no implica respaldo del equipo Qwen.
- Solo inglés; no hay datos de soporte multilingüe.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/DrMaxHealth/MIA-1
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Contacto para acceso (hospitales, clínicas y socios de investigación): drmaxhealth.de
- Informe técnico: anunciado como pendiente ("A technical report will follow"), sin enlace disponible.
