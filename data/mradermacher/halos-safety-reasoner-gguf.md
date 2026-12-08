# mradermacher/Halos-Safety-Reasoner-GGUF

## Resumen

Halos-Safety-Reasoner es un modelo de lenguaje especializado en evaluación de seguridad para conducción autónoma y simulación, desarrollado originalmente por NVIDIA. El modelo base es `nvidia/Halos-Safety-Reasoner` y esta ficha describe la versión cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

Con aproximadamente 8.950 millones de parámetros (8,95 B), el modelo está diseñado para razonar sobre escenarios de tráfico, evaluar riesgos de seguridad y apoyar tareas de simulación y validación en pipelines de conducción autónoma. Su enfoque en "safety evaluation" lo posiciona como una herramienta de razonamiento especializado más que como un modelo conversacional generalista.

La relevancia de esta versión GGUF radica en que permite ejecutar un modelo de razonamiento de seguridad de casi 9 B en hardware de consumo, con cuantizaciones que van desde Q2_K (4,0 GB) hasta f16 (18,0 GB), además de un componente multimodal (mmproj) que sugiere capacidades de visión para interpretar escenas de conducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base nvidia/Halos-Safety-Reasoner; detalles específicos no disponibles) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Se trata de un transformer de aproximadamente 8,95 B de parámetros, orientado a tareas de razonamiento sobre seguridad en conducción autónoma. La presencia de un componente multimodal (mmproj) en la versión GGUF indica que el modelo base incorpora capacidades de visión, probablemente para interpretar imágenes o secuencias de escenas de tráfico.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La model card del cuantizador se limita a indicar que se trata de cuantizaciones estáticas del modelo original de NVIDIA, sin aportar detalles sobre el proceso de entrenamiento. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Razonamiento especializado en seguridad para conducción autónoma: evaluación de riesgos, análisis de escenarios y validación de decisiones.
- Simulación de escenarios de tráfico y apoyo a pipelines de safety evaluation.
- Capacidades multimodales: la presencia de mmproj sugiere procesamiento de imágenes (escenas de conducción), aunque el alcance exacto no está documentado.
- Generación de texto y razonamiento multi-paso orientado a tareas de evaluación.
- Soporte de conversación multi-turno (tag "conversational").
- Idiomas: únicamente inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de seguridad en simulación de conducción: el modelo puede analizar descripciones de escenarios de tráfico y razonar sobre riesgos, colisiones potenciales y cumplimiento de normas, integrándose en pipelines de validación antes de desplegar políticas de conducción.
- Análisis de escenas multimodales: gracias al componente mmproj, puede procesar imágenes de cámaras de vehículos para identificar situaciones de riesgo y generar informes de seguridad en inglés.
- Generación de casos de prueba adversariales: el modelo puede razonar sobre escenarios límite (edge cases) para enriquecer suites de test de sistemas ADAS.
- Auditoría de decisiones de planificación: dado un conjunto de observaciones y una trayectoria propuesta, el modelo puede argumentar sobre la idoneidad de la decisión desde el punto de vista de seguridad.
- Documentación técnica automatizada: generación de informes de evaluación de riesgos y resúmenes de incidentes en inglés para equipos de ingeniería de seguridad.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (5,5 GB) y Q8_0 (9,6 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo para prototipado y pruebas internas.
- Investigación en razonamiento de seguridad: uso como modelo de referencia para comparar estrategias de razonamiento en dominios de conducción autónoma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~4,0 GB de pesos; ~5-6 GB de VRAM en total con overhead de contexto.
  - Q4_K_S: ~5,5 GB de pesos; ~7-8 GB de VRAM en total (recomendado para GPUs de consumo).
  - Q8_0: ~9,6 GB de pesos; ~11-12 GB de VRAM en total.
  - f16: ~18,0 GB de pesos; ~20 GB de VRAM en total.
  - Componente mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16) adicionales si se usa la parte multimodal.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090 (Q4_K_S y Q8_0 caben con holgura).
  - Profesional: A100, H100 para f16 y despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, con cuantizaciones Q2_K a Q8_0 en GPUs de 8-12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: transformers, vLLM, TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a una categoría muy específica (razonamiento de seguridad para conducción autónoma) para la que no se han identificado alternativas directas con datos públicos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Halos-Safety-Reasoner (este) | 8,95 B | no disponible | openmdw-1.1 | GGUF + safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés, lo que limita su uso en entornos hispanohablantes sin traducción previa.
- Dominio restringido: está especializado en seguridad para conducción autónoma; su rendimiento en tareas generales de lenguaje probablemente sea inferior al de modelos generalistas del mismo tamaño.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar razonamientos plausibles pero incorrectos sobre escenarios de seguridad; no debe usarse como única fuente de validación en sistemas críticos.
- Licencia openmdw-1.1: es necesario revisar los términos completos antes de uso comercial; no se detallan en la información disponible las restricciones específicas.
- Datos de entrenamiento y sesgos: no disponibles; se desconoce la composición del dataset y los posibles sesgos geográficos o culturales (por ejemplo, normativas de tráfico de una región concreta).
- Cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar la calidad del razonamiento; se recomienda Q4_K_S o superior para tareas de seguridad.
- No se han publicado benchmarks que permitan validar el rendimiento real del modelo en tareas de seguridad.
- El componente multimodal requiere archivos mmproj adicionales y un runtime que soporte visión en GGUF (por ejemplo, llama.cpp con soporte multimodal).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Halos-Safety-Reasoner-GGUF
- Modelo base original: https://huggingface.co/nvidia/Halos-Safety-Reasoner
- Página de descargas del cuantizador: https://hf.tst.eu/model#Halos-Safety-Reasoner-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
