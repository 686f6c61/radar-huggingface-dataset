# ambitionmagician/drbrentallenjensen-hvac-technician

## Resumen

`drbrentallenjensen-hvac-technician` es un ajuste fino de tipo especialista del modelo base HuggingFaceTB/SmolLM2-1.7B, publicado por el usuario `ambitionmagician` (atribuido en la model card a Dr. Brent Allen Jensen, de Radical Blueprinting Research) y distribuido como un único archivo GGUF cuantizado en Q4_K_M de aproximadamente 1,1 GB. Su ámbito declarado es la técnica de climatización (HVAC): ciclo de refrigeración, flujo de aire, controles, diagnóstico y seguridad en combustión.

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de 1.711.376.384 parámetros, al que se le ha fusionado un adaptador especializado entrenado sobre datos sintéticos con plantilla. El resultado conserva el pipeline de `text-generation`, los idiomas del modelo base (solo inglés) y la licencia Apache-2.0, y está pensado para ejecutarse íntegramente en local con llama.cpp u Ollama, sin nube ni cuenta.

Su relevancia es acotada pero ilustrativa: demuestra el patrón de "un tema por modelo" con un ajuste fino de bajo coste y una evaluación sellada y congelada antes del entrenamiento. La propia model card cuantifica la mejora mediante un F1 de conjuntos de tokens sobre un examen sintético de HVAC: de 0,0351 en el base a 0,5473 en el ajustado, con un delta medio de +0,5122. Es un modelo educativo y de asistencia, no una herramienta de decisión técnica.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-1.7B) con adaptador especializado fusionado |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unico fichero publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base SmolLM2-1.7B, un transformer decoder-only con 1.711.376.384 parámetros. Sobre esa base se ha entrenado un adaptador de especialista centrado en HVAC, que posteriormente se ha fusionado (merge) en los pesos y se ha convertido a GGUF con cuantización Q4_K_M. La model card no detalla el número de capas, el número de cabezas de atención, la dimensión del modelo ni la longitud de contexto del base, por lo que esos datos no están disponibles en la información proporcionada.

El entrenamiento se realizó con datos sintéticos generados mediante plantillas ("templated synthetic training"). La evaluación se hizo con un examen de HVAC sellado y congelado antes del entrenamiento, con un umbral de mejora exigido de delta >= +0.05 en F1 de conjuntos de tokens; el resultado declarado es F1 base de 0,0351 y F1 ajustado de 0,5473, con un delta medio de +0,5122. La propia model card advierte explícitamente de que ese delta demuestra aprendizaje sobre la distribución sintética y no dominio real de la materia. No se especifican la composición del dataset, el número de tokens de entrenamiento ni si se usaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con orientación a terminología de climatización y refrigeración.
- Razonamiento técnico sobre el ciclo de refrigeración: seguimiento del refrigerante por las cuatro etapas del ciclo.
- Diagnóstico de sistemas: identificación de problemas de flujo de aire, lectura de superheat y subcooling, causas frecuentes de fallo de compresor.
- Conceptos de aerotermia y bomba de calor, incluida la operación por debajo del punto de congelación.
- Controles y seguridad de combustión como temas declarados en la model card.
- Ejecución completamente offline en hardware convencional, sin cuenta ni servicios en la nube.
- Compatibilidad con Ollama y con cualquier runner compatible con llama.cpp (`endpoints_compatible` según las etiquetas del repositorio).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente, razonamiento multi-paso, visión o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Estudio y repaso de refrigeración para técnicos en formación: el modelo responde preguntas conceptuales del tipo "¿por qué un filtro sucio congela el serpentín evaporador?" y permite repasar el ciclo de refrigeración a ritmo del estudiante, con 1,1 GB de descarga y funcionamiento sin conexión.
- Material de aula y formación interna: un formador puede desplegar el GGUF en llama.cpp en un portátil y generar preguntas y explicaciones de HVAC para talleres presenciales sin depender de la nube ni de cuentas de proveedor.
- Asistente de campo en modo offline: en una instalación sin cobertura, el técnico consulta la causa más probable de un fallo de compresor o el significado de una lectura de superheat antes de decidir si manipula la carga de refrigerante.
- Borradores de documentación y procedimientos: redacción de guiones explicativos, listas de comprobación o notas de servicio sobre airflow y controles que después revisa un técnico cualificado.
- Integración en pipelines de texto con API compatible con endpoints: al estar etiquetado como `endpoints_compatible` y en formato GGUF, puede servirse tras una capa HTTP compatible con OpenAI para pruebas de clasificación o generación de respuestas temáticas.
- Experimentación en investigación sobre especialización de modelos pequeños: sirve como referencia reproducible de ajuste fino por tema con evaluación sellada, útil para comparar metodologías de fine-tuning en modelos de 1,7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Lo único publicado es la métrica de F1 de conjuntos de tokens sobre el examen sintético sellado de HVAC:

| Metrica | Modelo base (SmolLM2-1.7B) | Modelo ajustado | Delta |
|---|---|---|---|
| F1 medio de conjuntos de tokens (examen HVAC sellado) | 0,0351 | 0,5473 | +0,5122 |

La model card acompaña este dato con la advertencia de que procede de datos sintéticos con plantilla y no mide dominio real de la materia. No hay resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Tamaño del fichero GGUF: aproximadamente 1,1 GB en Q4_K_M, lo que implica un requisito de memoria de en torno a ese valor más la sobrecarga del proceso de inferencia (no cuantificada en la información disponible).
- Cabe en GPU de consumo: por tamaño, es compatible con tarjetas con 4 GB o más de VRAM, aunque la model card no publica cifras de VRAM ni de rendimiento medidas.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-hvac-technician`) y cualquier runner compatible con llama.cpp por carga directa del GGUF.
- Latencia y throughput estimados: no disponibles.
- Recomendación de GPU: no disponible en la información proporcionada (no se citan A100, H100 ni RTX 4090).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables ni resultados de benchmarks que permitan una comparativa cuantitativa. A continuación se ofrece una comparación únicamente estructural con el modelo base y con el propio espacio de ajustes especializados, y los campos sin dato se marcan como no disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-hvac-technician | 1.711.376.384 | no disponible | F1 0,5473 en examen sintetico HVAC (frente a 0,0351 del base) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-1.7B | 1.711.376.384 | no disponible | F1 0,0351 en el mismo examen | no disponible | Hugging Face |
| Otros ajustes especializados y cuantizados sobre SmolLM2-1.7B | 1.711.376.384 (nominal) | no disponible | no disponible | no disponible | GGUF en el Hub |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es fluido y puede equivocarse ("can be fluent and wrong"): el riesgo de alucinación es relevante y cualquier dato crítico debe contrastarse con fuentes primarias.
- El entrenamiento es sintético con plantillas; la mejora en F1 demuestra aprendizaje sobre esa distribución y no dominio de problemas reales de campo.
- Solo inglés: no hay soporte declarado de castellano.
- Uso educativo y de estudio únicamente, según la model card: el trabajo con refrigerantes, electricidad y combustión requiere técnicos cualificados y normativa aplicable.
- No se documentan sesgos específicos del ajuste; hereda los sesgos del modelo base SmolLM2-1.7B, que no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 25 de diciembre de 2026: no hay evidencia pública de validación por terceros.
- La licencia Apache-2.0 permite uso comercial del modelo y sus derivados, siempre que se mantengan los avisos de licencia y atribución y se cumplan los términos de patentes y marcas del texto de la licencia.
- No se documentan la longitud de contexto ni el vocabulario, lo que impide planificar despliegues con requisitos de ventana definidos.
- Fecha de creación y actualización muy recientes (mismo día): la model card y el artefacto no han sido auditados independientemente.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hvac-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-hvac-technician
- Pro kits del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: HuggingFaceTB/SmolLM2-1.7B (referenciado en la model card; no se ha proporcionado URL directa)
