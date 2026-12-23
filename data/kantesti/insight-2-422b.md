# kantesti/insight-2-422b

## Resumen

Kantesti Insight 2 · 422B es un adaptador LoRA publicado por Kantesti Ltd (Reino Unido) sobre el modelo base Mistral 5 Flash Preview (`mistralai/NemoChonk-Flash-422B-A24B-Preview`), una arquitectura de mezcla de expertos con 422,1B de parámetros totales y 24,1B activos. El adaptador especializa el modelo para explicar informes de laboratorio y analíticas de sangre a lectores no expertos en lenguaje llano y con una estructura JSON fija: nivel de urgencia, motivo, hallazgos anómalos, resumen y próximos pasos.

Forma parte de la familia abierta Kantesti Insight y está entrenado con 322 informes sintéticos en siete idiomas (inglés, alemán, portugués, italiano, francés, árabe y hebreo). Su relevancia radica en que demuestra un flujo de especialización sanitaria sobre un modelo MoE de gran escala mediante LoRA de bajo rango (r=16) congelando los pesos base, lo que permite adaptar un modelo de 422B con un coste de entrenamiento reducido (89 minutos en 3 × H200 NVL).

Es una versión preview: el entrenamiento se detuvo por presupuesto de tiempo tras 20 de 21 pasos, y los resultados de LabReportBench están pendientes de publicación. No es un dispositivo médico ni sustituye a un clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; adaptador LoRA sobre proyecciones de atención (q_proj, k_proj, v_proj, o_proj) de las capas 42-51 |
| Parámetros totales | 422,1B (modelo base) |
| Parámetros activos | 24,1B (modelo base) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 2048 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés, alemán, portugués, italiano, francés, árabe y hebreo |
| Licencia | Mistral 5 Ecosystem Open-Weight License (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de 422,1B de parámetros totales con 24,1B activos por token. El adaptador LoRA se aplica únicamente a las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) de las capas 42 a 51, con los pesos base congelados y cargados mediante remote-code. La configuración LoRA es r=16, alpha=32, con una tasa de aprendizaje de 0,0002 y decaimiento coseno, batch efectivo de 16, longitud máxima de 2048 tokens, pérdida calculada solo sobre la respuesta del asistente (tokens de prompt enmascarados) y semilla 42.

El entrenamiento usó 322 informes sintéticos extraídos de un conjunto de 16.500 informes (revisión `79fa99831f`), estratificados por idioma (46 por idioma) y por clase de urgencia. Las etiquetas de urgencia son basadas en reglas (`synthetic_rule_v1`). Antes del muestreo se eliminaron los informes solapados con el conjunto de test LabReportBench (0 eliminados de 678 comprobados). Se realizó una época con 20 de 21 pasos completados; la pérdida de entrenamiento bajó de 1,021 a 0,699. El entrenamiento se ejecutó en 3 × NVIDIA H200 NVL (140 GB cada una, 421 GB totales) durante 89 minutos, con el modelo base repartido por capas entre las GPU y checkpointing de activaciones por capa.

## Capacidades

- Generación de texto en siete idiomas con salida estructurada en JSON de esquema fijo.
- Explicación de informes de laboratorio y analíticas de sangre en lenguaje llano para pacientes y cuidadores.
- Clasificación de urgencia (nivel y motivo) basada en los hallazgos del informe.
- Identificación de hallazgos anómalos y generación de resumen y próximos pasos.
- Soporte multilingüe: inglés, alemán, portugués, italiano, francés, árabe y hebreo.
- Capacidad de seguir instrucciones de formato estricto (JSON parseable) verificada en pruebas de humo.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Explicación de analíticas para pacientes: el modelo recibe el informe de laboratorio y devuelve un JSON con nivel de urgencia, hallazgos anómalos y próximos pasos en lenguaje llano, adecuado para portales de salud y aplicaciones de paciente.
- Atención al cliente sanitaria multilingüe: al cubrir siete idiomas, puede generar explicaciones en el idioma del paciente a partir de un informe en otro idioma, reduciendo la dependencia de personal traductor.
- Componente de un pipeline con capa de seguridad: Kantesti publica una capa basada en reglas en `kantesti/insight-1-26b`; este adaptador se usaría como generador de texto tras la validación de reglas para filtrar casos urgentes o anómalos.
- Investigación y desarrollo de herramientas de interpretación de laboratorio: sirve como punto de partida para equipos que construyan funcionalidades de explicación de informes, con datos sintéticos y sin riesgo de privacidad.
- Clasificación previa de urgencia en triaje asistido: el campo de urgencia del JSON permite priorizar informes con hallazgos críticos antes de la revisión humana.
- Generación de resúmenes para cuidadores: el campo de resumen y próximos pasos puede alimentar notificaciones o fichas resumen para familiares.
- Evaluación comparativa de adaptadores LoRA sobre MoE de gran escala: el repositorio incluye manifiesto de selección, log de entrenamiento y salidas de evaluación, útil como referencia metodológica.

## Benchmarks y rendimiento

Prueba de humo (no es un benchmark): 5 informes sintéticos retenidos (como máximo uno por idioma), misma configuración con y sin adaptador, decodificación greedy.

| Modelo | Tasa de parseo JSON | Urgencia coincide con etiqueta | Respuesta en el idioma del informe |
|---|---|---|---|
| Modelo base | 1,00 | 1,00 | 1,00 |
| Este modelo | 1,00 | 1,00 | 1,00 |

Resultados de LabReportBench: pendientes de evaluación en la próxima ronda, bajo las mismas condiciones que el resto de modelos (mismo prompt, temperatura 0, un intento por informe, todas las salidas públicas), junto a su modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 422,1B de parámetros totales y 24,1B activos; el adaptador LoRA ocupa 0,2 GB.
- GPU recomendadas: el entrenamiento se realizó en 3 × NVIDIA H200 NVL (140 GB cada una). No se documentan requisitos de inferencia.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo base (422,1B totales) hace improbable su despliegue en GPU de consumo sin cuantización agresiva, dato no confirmado en la información.
- Opciones de despliegue: no disponible. El repositorio usa la librería PEFT y requiere el modelo base con remote-code.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kantesti Insight 2 · 422B (este) | 422,1B / 24,1B | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face (preview) |
| Kantesti Insight 2 · 95B | 95,2B / 6,7B | No disponible | No disponible | Hugging Face |
| Kantesti Insight 2 · 35B | No disponible (base Qwen3.6-35B-A3B) | No disponible | No disponible | Hugging Face |
| Mistral 5 Flash Preview (base) | 422,1B / 24,1B | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

Los tres primeros comparten la misma receta de especialización sanitaria sobre modelos base distintos; el cuarto es el modelo base sin especializar.

## Limitaciones y advertencias

- No es un dispositivo médico: no diagnostica, no trata ni sustituye a un clínico. Su salida es información general.
- Entrenamiento incompleto: se detuvo tras 20 de 21 pasos por presupuesto de tiempo, por lo que el adaptador vio aproximadamente el 95 % de los datos seleccionados.
- Datos de entrenamiento sintéticos: los 322 informes son sintéticos, sin datos reales de pacientes; las etiquetas de urgencia son basadas en reglas (`synthetic_rule_v1`), no validadas clínicamente.
- Evaluación insuficiente: la única prueba publicada es una prueba de humo sobre 5 informes; los resultados de LabReportBench están pendientes.
- Riesgo de alucinación: no se han publicado métricas de fidelidad clínica ni tasas de alucinación.
- Licencia heredada: la Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse antes de producción.
- Idiomas limitados a los siete entrenados; el rendimiento fuera de ellos no está documentado.
- Longitud máxima de entrenamiento de 2048 tokens; el comportamiento con contextos más largos no está documentado.
- En caso de resultados anómalos, síntomas o dudas sobre tratamiento, se debe consultar a un médico; en emergencias, llamar a los servicios de emergencia locales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-2-422b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Conversión HF del modelo base: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-HF
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-2-lab-reports
- Benchmark LabReportBench: https://huggingface.co/datasets/kantesti/LabReportBench
- Modelo relacionado Insight 1 · 26B: https://huggingface.co/kantesti/insight-1-26b
- Modelo relacionado Insight 2 · 95B: https://huggingface.co/kantesti/insight-2-95b
- Modelo relacionado Insight 2 · 35B: https://huggingface.co/kantesti/insight-2-35b
- Sitio web de Kantesti: https://www.kantesti.net
- DOI Zenodo: https://doi.org/10.5281/zenodo.25428109
