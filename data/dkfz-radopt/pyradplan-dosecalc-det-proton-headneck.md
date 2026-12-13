# DKFZ-RadOpt/pyRadPlan-dosecalc-Det-proton-headneck

## Resumen

El modelo `pyRadPlan-dosecalc-Det-proton-headneck` es un artefacto publicado en Hugging Face por la organización DKFZ-RadOpt, vinculada al Centro Alemán de Investigación del Cáncer (DKFZ). Por su identificador y por la ausencia de pipeline declarada, se trata de un modelo de cálculo de dosis para radioterapia de protones en localización de cabeza y cuello, presumiblemente integrado en el ecosistema pyRadPlan, una librería de planificación de tratamiento radioterápico en Python. No es un modelo de lenguaje ni un modelo generativo de propósito general.

La información publicada es mínima: la model card únicamente declara la licencia BSD-3-Clause, sin sección de descripción, arquitectura, datos de entrenamiento ni resultados. El repositorio tiene un tamaño de 0.0 GB según los metadatos, lo que puede indicar que los pesos no están alojados en el repositorio o que el tamaño reportado no se ha actualizado. No consta ningún dato de descargas ni de interacciones.

Su relevancia potencial reside en el nicho de la dosimetría basada en aprendizaje profundo para protonterapia, un área donde los motores analíticos y Monte Carlo son costosos computacionalmente. No obstante, con la información disponible no es posible validar el alcance, la precisión ni la madurez del artefacto, por lo que debe tratarse como un recurso a inspeccionar directamente antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la model card. El identificador sugiere un modelo determinista ("Det") para cálculo de dosis de protones en cabeza y cuello, lo que en la literatura del área suele corresponder a redes convolucionales 3D o arquitecturas tipo U-Net que mapean la geometría del paciente y la configuración del haz a una distribución de dosis volumétrica. Esta hipótesis no está confirmada por la documentación disponible.

Tampoco hay datos sobre el conjunto de entrenamiento: número de casos, centro de procedencia, modalidad de imagen de entrada, resolución de la malla de dosis, función de pérdida ni procedimiento de validación. Se desconoce si el modelo se entrenó con dosis de referencia calculadas por Monte Carlo o por un motor analítico, dato crítico para interpretar su fidelidad dosimétrica.

## Capacidades

- Cálculo de dosis: por el nombre del artefacto, se orienta a la predicción de distribuciones de dosis para protonterapia en localización de cabeza y cuello.
- Integración con pyRadPlan: el prefijo `pyRadPlan-dosecalc` sugiere compatibilidad con la interfaz de motores de cálculo de dosis de dicha librería, aunque no se documenta la API concreta.
- Generación de texto: no disponible; no es un modelo de lenguaje.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación en dosimetría de protones: uso del modelo como motor de cálculo aproximado para explorar configuraciones de haz en estudios retrospectivos de cabeza y cuello, siempre con validación frente a Monte Carlo.
- Aceleración de optimización de planes: integrado en bucles de optimización de intensidad donde se requieren muchas evaluaciones de dosis y un motor completo resultaría prohibitivo en tiempo.
- Comparación de técnicas de planificación: evaluación de la variabilidad dosimétrica entre planes conformados y de intensidad modulada en una cohorte de cabeza y cuello.
- Docencia y formación: generación de distribuciones de dosis de ejemplo para ilustrar conceptos de balística de protones y efectos de heterogeneidades en la región cervicofacial.
- Prototipado de pipelines de control de calidad: uso como referencia rápida para detectar desviaciones groseras antes de ejecutar el cálculo definitivo con un motor validado.
- Desarrollo de software de planificación: prueba de la interfaz de motores de dosis en pyRadPlan y verificación de contratos de datos de entrada y salida.

En todos los casos, el uso clínico requeriría validación local, trazabilidad y aprobación regulatoria, ninguno de los cuales está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la arquitectura y del tamaño de la rejilla de dosis, ambos desconocidos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de dosimetría.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables y no se dispone de información sobre alternativas dentro del ecosistema pyRadPlan ni sobre otros modelos de cálculo de dosis publicados con los que establecer una comparación fiable de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Documentación insuficiente: la model card solo contiene la licencia; no hay descripción, arquitectura, datos de entrenamiento ni métricas.
- Tamaño del repositorio de 0.0 GB: conviene verificar si los pesos están realmente alojados o si el artefacto está vacío o incompleto.
- Sin validación publicada: no existen resultados dosimétricos que permitan evaluar el error frente a Monte Carlo u otro motor de referencia.
- Ámbito restringido: el nombre indica protones y cabeza y cuello; su uso en otras partículas, energías o localizaciones anatómicas no está justificado.
- Riesgo de extrapolación: aplicar el modelo fuera de la distribución de entrenamiento puede producir errores dosimétricos clínicamente significativos.
- Licencia BSD-3-Clause: permite uso comercial y modificación con atribución y conservación del aviso de copyright, pero no implica ninguna garantía ni idoneidad clínica.
- Uso clínico: no debe emplearse en decisiones de tratamiento sin validación independiente, control de calidad y conformidad regulatoria.
- Sesgos: no evaluables con la información disponible; en datos médicos, la composición demográfica y los protocolos del centro de origen son fuentes habituales de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/DKFZ-RadOpt/pyRadPlan-dosecalc-Det-proton-headneck
- Organización en Hugging Face: https://huggingface.co/DKFZ-RadOpt
- pyRadPlan (repositorio del ecosistema, sin verificar enlace directo desde la model card): no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
