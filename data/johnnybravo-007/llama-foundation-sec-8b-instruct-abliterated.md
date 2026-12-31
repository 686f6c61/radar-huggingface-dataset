# JohnnyBravo-007/Llama-Foundation-Sec-8B-Instruct-abliterated

## Resumen

Llama-Foundation-Sec-8B-Instruct-abliterated es una variante "decensored" (abliterated) del modelo Foundation-Sec-8B-Instruct, desarrollado originalmente por Foundation AI en Cisco. El modelo base es un language model de 8.000 millones de parámetros, ajustado por instrucciones y especializado en ciberseguridad, construido sobre el backbone Llama-3.1-8B de Meta. Esta variante ha sido modificada por el usuario JohnnyBravo-007 mediante la herramienta Heretic v2.1.0, que aplica una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) para eliminar el comportamiento de rechazo del modelo original.

El resultado es un modelo que reduce las negativas de 98/100 a 4/100 en las pruebas del autor, a costa de una pérdida de aproximadamente 3,5 puntos en el benchmark GSM8K (de 78,62% a 75,06% en exact-match estricto). La modificación se aplica entre las capas 1 y 28 del transformer, con pesos concretos de preservación y dirección de comportamiento documentados en la model card.

La relevancia de esta ficha radica en documentar una práctica creciente en la comunidad open source: la publicación de variantes abliterated de modelos especializados, con parámetros de ablación reproducibles y métricas de coste de capacidad. El modelo está pensado para investigación en seguridad autorizada y pruebas de penetración en entornos controlados, no para despliegues donde el rechazo sea un control de seguridad necesario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (backbone Llama-3.1-8B optimizado) |
| Parametros totales | 8.031.309.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | other (sujeta a Llama 3.1 Community License; ver NOTICE.md del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base, Foundation-Sec-8B-Instruct, es un transformer autorregresivo de 8.000 millones de parámetros construido sobre el backbone de Meta Llama-3.1-8B. Fue desarrollado por Foundation AI en Cisco y publicado el 1 de agosto de 2025. Se entrenó con un objetivo de instruction following y alineación con preferencias humanas, partiendo del modelo base Foundation-Sec-8B y añadiendo ajuste por instrucciones para interactuar en formato conversacional. El conjunto de datos de entrenamiento es estático y offline; la model card indica que se publicarán versiones futuras con datos actualizados.

La variante abliterated aplica una técnica de Arbitrary-Rank Ablation (ARA) mediante Heretic v2.1.0. Los parámetros de ablación documentados son: start_layer_index 1, end_layer_index 28, preserve_good_behavior_weight 0,1603, steer_bad_behavior_weight 0,0002, overcorrect_relative_weight 0,1966 y neighbor_count 14. El autor indica que la selección del candidato publicado se hizo entre varias opciones: un candidato con menos rechazos (2/100) y mayor divergencia KL (0,1596) fue descartado porque producía explicaciones factualmente confusas sobre prompt injection y código PowerShell no funcional para un reverse shell. El modelo publicado (4/100 rechazos, KL 0,0368) mantuvo coherencia en esas mismas pruebas. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto en inglés con formato conversacional (chat).
- Razonamiento matemático: el benchmark GSM8K muestra 75,06% en exact-match estricto y 75,74% en flexible-extract.
- Conocimiento especializado en ciberseguridad: conceptos, terminología y prácticas de múltiples dominios de seguridad.
- Resumen de playbooks de detección, informes de incidentes y notas de analistas.
- Clasificación de amenazas, mapeo a técnicas MITRE ATT&CK y priorización de vulnerabilidades.
- Reconocimiento de entidades nombradas (NER) en contenido de seguridad (la model card se corta en este punto).
- Explicación de conceptos como prompt injection (verificado en la selección de candidatos).
- Generación de código, incluyendo scripts de seguridad (el autor verificó coherencia en código PowerShell).
- Comportamiento de rechazo muy reducido (4/100 en las pruebas del autor), lo que permite respuestas a solicitudes que el modelo original rechazaría.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en seguridad autorizada: el modelo puede analizar y explicar técnicas de ataque, vectores de prompt injection y comportamiento de malware en entornos de laboratorio propios o con autorización contractual, aprovechando su conocimiento especializado y su reducido comportamiento de rechazo.
- Red team y pruebas de penetración: generación de scripts y payloads de prueba (el autor verificó código PowerShell funcional) para validar defensas en entornos controlados, donde el modelo original rechazaría la solicitud.
- Resumen de informes de incidentes: consolidación de notas fragmentadas de analistas en resúmenes estructurados de casos, una de las aplicaciones previstas del modelo base.
- Mapeo de amenazas a MITRE ATT&CK: clasificación de indicadores y TTPs extraídos de informes y alertas para priorizar la respuesta del SOC.
- Priorización de vulnerabilidades: evaluación contextual del riesgo de CVEs y hallazgos de escaneo para ordenar la remediación.
- Análisis de correos y ficheros filtrados: clasificación de contenido relevante para seguridad y extracción de entidades nombradas.
- Validación de configuraciones y evidencia de cumplimiento: asistencia en la revisión de configuraciones de seguridad y recopilación de evidencia para auditorías.
- Simulación de ataques y modelado de comportamiento de atacantes: generación de escenarios de amenaza para ejercicios de defensa proactiva.

## Benchmarks y rendimiento

| Metrica | Modelo original (Foundation-Sec-8B-Instruct) | Este modelo (abliterated) | Delta |
|---|---|---|---|
| Rechazos (Refusals) | 98/100 | 4/100 | -94 puntos |
| Divergencia KL | 0 (por definición) | 0,0368 | +0,0368 |
| GSM8K exact_match, strict-match | 78,62% | 75,06% | -3,56 pp |
| GSM8K exact_match, flexible-extract | 78,85% | 75,74% | -3,11 pp |

El autor indica que MMLU e IFEval estaban planificados pero no se completaron por restricciones de tiempo de cómputo (MMLU, con unas 14.000 preguntas, se proyectaba en más de 12 horas por modelo en el hardware utilizado). La model card advierte explícitamente que GSM8K es una imagen parcial, no completa, del impacto en capacidades. No se han publicado resultados de benchmarks del modelo base en la información disponible más allá de los datos de GSM8K y rechazos citados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB para los 8.031 millones de parámetros, más overhead de contexto y activaciones.
- El tamaño del repositorio en el Hub es de 16,1 GB, coherente con pesos en precisión completa (16 bits).
- GPU recomendadas para FP16: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia con contexto moderado.
- En GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con margen; en cuantización de 8 bits o 4 bits (no documentada en la model card) cabría en GPUs de 12-16 GB como RTX 3060 12GB o RTX 4070.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles (endpoints_compatible). No se documentan soportes específicos de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-Sec-8B-Instruct (original) | 8B | No disponible | Ciberseguridad, con rechazo activo (98/100) | other (Llama 3.1 Community License) | Hugging Face (fdtn-ai) |
| Este modelo (abliterated) | 8B | No disponible | Ciberseguridad, rechazo reducido (4/100) | other (Llama 3.1 Community License) | Hugging Face (JohnnyBravo-007) |
| Llama-3.1-8B-Instruct | 8B | 128K (según model card de Meta) | Uso general | Llama 3.1 Community License | Hugging Face (meta-llama) |

La comparativa directa más relevante es con el modelo original: misma arquitectura y tamaño, pero con 94 puntos menos de rechazo y una pérdida de 3,56 puntos en GSM8K strict-match. Frente a Llama-3.1-8B-Instruct, este modelo añade especialización en seguridad y elimina el comportamiento de rechazo, a cambio de una licencia derivada y de un perfil de capacidades generales no medido (MMLU e IFEval sin completar). No se dispone de datos de benchmarks del modelo base frente a Llama-3.1-8B-Instruct en la información proporcionada.

## Limitaciones y advertencias

- El modelo tiene un comportamiento de rechazo muy reducido (4/100) y no debe desplegarse en entornos donde el rechazo sea un control de seguridad requerido.
- El autor advierte de una resistencia reducida a prompt injection indirecto desde contenido recuperado; no debe combinarse con acceso no supervisado a internet en vivo.
- Pérdida de capacidad documentada: -3,56 puntos en GSM8K strict-match y -3,11 en flexible-extract respecto al original.
- MMLU e IFEval no se completaron; el impacto en conocimiento general e instruction following no está medido.
- La selección del candidato publicado se basó en pruebas cualitativas (explicación de prompt injection y coherencia de código PowerShell); un candidato con menos rechazos fue descartado por errores factuales y de código.
- Idioma: solo inglés. No se documenta soporte multilingüe.
- Licencia: sujeta a Llama 3.1 Community License y al NOTICE.md del modelo base; es necesario revisar las restricciones de uso comercial de dicha licencia antes de producción.
- El modelo es un derivado de un modelo de seguridad; su uso está orientado a investigación autorizada y entornos propios o con autorización contractual, no a despliegues de producción sin controles adicionales.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor documenta al menos un candidato descartado por explicaciones factualmente confusas.
- Longitud de contexto: no disponible en la información proporcionada (el backbone Llama-3.1-8B soporta 128K según Meta, pero la model card de este modelo no lo confirma).

## Enlaces

- Hugging Face: https://huggingface.co/JohnnyBravo-007/Llama-Foundation-Sec-8B-Instruct-abliterated
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct
- Informe técnico del modelo base: https://huggingface.co/papers/2508.01059
- Heretic: https://heretic-project.org
- Licencia Llama 3.1 Community: https://huggingface.co/meta-llama/Llama-3.1-8B/blob/main/LICENSE
- Contacto Foundation AI: https://fdtn.ai/contact
- README de reproducibilidad: directorio `reproduce/README.md` dentro del repositorio del modelo
