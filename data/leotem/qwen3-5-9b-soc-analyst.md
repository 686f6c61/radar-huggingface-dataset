# LeoTem/qwen3.5-9b-soc-analyst

## Resumen

Qwen3.5-9B SOC analyst es un ajuste fino del modelo base Qwen/Qwen3.5-9B desarrollado por el usuario LeoTem como participacion en la competicion White Circle Halo, en la categoria `ft-hf`. El modelo esta especializado en tareas de seguridad defensiva de primera linea: triaje de alertas de inicio de sesion en la nube, mapeo de descripciones CVE a debilidades CWE, puntuacion CVSS v3.1, extraccion de tecnicas ATT&CK y respuesta a preguntas sobre detecciones.

El modelo parte de una arquitectura Qwen3.5 de aproximadamente 9.400 millones de parametros (9.409.813.744 segun los pesos en safetensors) y ha sido post-entrenado en tres fases: LoRA SFT sobre investigaciones verificadas, GRPO multi-turno en el entorno de Halo y una etapa final de LoRA SFT sobre 3.319 filas de datos de analisis. El resultado es un modelo que opera con las etiquetas think desactivadas y devuelve un objeto JSON estructurado con disposicion, puntuacion de riesgo, evidencias y justificacion.

Es relevante porque demuestra un flujo de entrenamiento completo con RL en un entorno de herramientas para una tarea de seguridad acotada, con mejoras medibles frente al modelo base en recall de incidentes (88,72% frente a 26,66%) y en exactitud de puntuacion CVSS (397 de 1.000 frente a 136 de 1.000). Su licencia Apache 2.0 facilita la experimentacion, aunque el alcance del dominio es deliberadamente limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino con LoRA y GRPO |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3.5-9B, un transformer denso de unos 9.400 millones de parametros. El post-entrenamiento se estructura en tres etapas documentadas: una primera fase de LoRA SFT sobre investigaciones verificadas y de recuperacion de alertas de inicio de sesion (etapas 1 y 1b); una segunda fase de 60 pasos de GRPO multi-turno en el entrenador de entornos de Halo contra un servidor de rollout vLLM, cuyo checkpoint intermedio es `LeoTem/qwen3.5-9b-alert-triage-grpo`; y una etapa final de analista con dos epocas de LoRA SFT sobre 3.319 filas con semilla de entrenamiento 42.

Los datos de la etapa de analista combinan investigaciones graduadas del propio checkpoint de la etapa 2, preguntas de deteccion procedentes de Sigma, Splunk security content y D3FEND, filas CVE-a-CWE y CVSS del feed NVD 2025, y extraccion de tecnicas ATT&CK. Los pesos publicados son el adaptador de la etapa de analista fusionado en el checkpoint de la etapa 2; el adaptador aislado esta en el subdirectorio `adapter/`. El modelo fue entrenado y evaluado con las etiquetas think desactivadas. No se detalla la composicion completa del dataset ni el numero total de tokens de entrenamiento.

## Capacidades

- Triaje de alertas de inicio de sesion en la nube con cinco herramientas de telemetria de solo lectura y un presupuesto de tres llamadas.
- Salida estructurada en JSON con disposicion (`escalate`, `dismiss` o `request_analyst_review`), puntuacion de riesgo, IDs de evidencia y justificacion breve.
- Mapeo de descripciones CVE a debilidades CWE.
- Puntuacion de vulnerabilidades con CVSS v3.1, incluyendo la puntuacion exacta.
- Extraccion de tecnicas ATT&CK a partir de descripciones de comportamiento de malware.
- Respuesta a preguntas sobre detecciones de seguridad.
- Soporte de tool calling dentro del entorno de triaje (cinco herramientas de telemetria).
- Razonamiento multi-paso acotado por el presupuesto de llamadas del entorno.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision: la etiqueta `image-text-to-text` aparece en los tags, pero la model card no describe uso de vision; no disponible como capacidad confirmada.

## Casos de uso

- Triaje automatizado de alertas de inicio de sesion en la nube: el modelo recibe la alerta y consulta hasta cinco herramientas de telemetria de solo lectura para decidir si escala, descarta o solicita revision de un analista, devolviendo JSON con evidencias citadas.
- Enriquecimiento de vulnerabilidades en pipelines de gestion de parches: a partir de una descripcion CVE, el modelo asigna la CWE correspondiente y una puntuacion CVSS v3.1 para priorizar la remediacion.
- Clasificacion de comportamiento de malware: extrae las tecnicas ATT&CK presentes en una descripcion para alimentar matrices de deteccion y cobertura.
- Asistente de preguntas sobre detecciones: responde consultas sobre reglas Sigma, contenido de Splunk y D3FEND para apoyar a equipos SOC en la fase de investigacion.
- Generacion de borradores de informes de incidentes: la salida JSON con disposicion, riesgo, evidencias y justificacion puede alimentar un sistema de ticketing o un SIEM sin post-procesado pesado.
- Filtrado previo en colas de alertas: con un presupuesto de tres llamadas y salida estructurada, el modelo puede reducir el volumen de alertas que llegan a un analista humano, manteniendo la trazabilidad de las evidencias citadas.
- Evaluacion comparativa de modelos de seguridad: sirve como referencia para medir el efecto del RL con GRPO en tareas de triaje frente al modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card. El triaje es una muestra nueva de 163 casos puntuada una vez con tres semillas de evaluacion (489 rollouts).

| Medida | Modelo base | Checkpoint etapa 2 | Este modelo |
|---|---|---|---|
| Triaje: recall de incidentes con presupuesto de revision del 50% | 26,66% | 84,62% | 88,72% |
| Triaje: aprobados estrictos de 489 | 57 | 350 | 354 |
| Triaje: incidentes descartados, de 195 | 0 | 0 | 0 |
| CTIBench CVE a CWE, correctos de 1.000 | 627 | 623 | 689 |
| CTIBench CVSS v3.1, puntuacion exacta de 1.000 | 136 | 200 | 397 |
| CTIBench extraccion de tecnicas, F1 sobre 60 textos | 0,40 | 0,48 | 0,50 |
| CyberSOCEval razonamiento de threat intelligence, de 588 | 281 | 274 | 288 |
| CTIBench cuestionario de opcion multiple, de 2.500 | 1.781 | 1.761 | 1.737 |
| GSM8K, de 250 | 232 | 237 | 235 |

Un aprobado estricto requiere la disposicion correcta y citas que cubran la evidencia decisiva. CTIBench y CyberSOCEval se puntuan y nunca se entrenan, y las paginas CVE y de software que CTIBench evalua se excluyen de las filas de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo denso de 9.400 millones de parametros, los pesos en BF16 requieren aproximadamente 19 GB, y en cuantizaciones de 8 bits o 4 bits el requisito baja de forma proporcional, pero el autor no publica cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion, que el autor no documenta.
- Opciones de despliegue: transformers (libreria declarada). El entrenamiento con GRPO utilizo un servidor de rollout vLLM, lo que sugiere compatibilidad con vLLM, aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeoTem/qwen3.5-9b-soc-analyst | 9.409.813.744 | no disponible | Triaje SOC y enriquecimiento CVE/ATT&CK | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9.400 millones | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| LeoTem/qwen3.5-9b-alert-triage-grpo (etapa 2) | no disponible | no disponible | Triaje tras GRPO | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos especializados en seguridad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es ligeramente peor en hechos de catalogo que el modelo base: el cuestionario CTIBench baja de 1.781 a 1.737 aciertos de 2.500, incumpliendo una regla de aprobado fijada antes del entrenamiento.
- En triaje iguala al checkpoint de la etapa 2 y no lo supera; descarto 6 de 138 casos de conflicto o no resueltos que la referencia envia a un analista.
- Un reentrenamiento de la etapa de analista no reproduce estos pesos exactamente; una repeticion puntuo mas bajo en triaje, en torno al nivel del checkpoint de la etapa 2.
- Los datos de triaje son sinteticos y la tarea cubre un unico tipo de alerta.
- No sustituye a un analista: lee telemetria y recomienda, no ejecuta acciones.
- Riesgo de alucinacion en la cita de evidencias y en la asignacion de CWE o CVSS no documentado por el autor; conviene validar las salidas en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones propias que deben revisarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeoTem/qwen3.5-9b-soc-analyst
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint de la etapa 2: https://huggingface.co/LeoTem/qwen3.5-9b-alert-triage-grpo
- Dataset de entrenamiento: https://huggingface.co/LeoTem/halo-alert-triage-train
- Repositorio de Halo: https://github.com/whitecircle/halo
