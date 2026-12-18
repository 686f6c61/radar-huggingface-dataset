# kantesti/insight-2-422b

## Resumen

Kantesti Insight 2 · 422B es un adaptador LoRA publicado por Kantesti Ltd (Reino Unido) sobre el modelo base Mistral 5 Flash Preview (`mistralai/NemoChonk-Flash-422B-A24B-Preview`), un transformer de arquitectura mixture-of-experts con 422,1B de parámetros totales y 24,1B activos. Su propósito es explicar informes de laboratorio y análisis de sangre a lectores no expertos en lenguaje llano y con una estructura JSON fija (nivel de urgencia, motivo, hallazgos anómalos, resumen y próximos pasos).

El adaptador se entrenó con 322 informes sintéticos del conjunto `kantesti/insight-2-lab-reports` en siete idiomas (inglés, alemán, portugués, italiano, francés, árabe y hebreo), con etiquetas de urgencia basadas en reglas. Es una versión preview: el entrenamiento se detuvo por límite de tiempo tras 20 de 21 pasos, por lo que el adaptador vio aproximadamente el 95 % de los datos seleccionados. No es un dispositivo médico y su salida es información general.

Su relevancia radica en que ofrece una receta reproducible y abierta para adaptar un MoE de gran escala a una tarea clínica estructurada y multilingüe, con manifiesto de selección de datos y evaluación pendiente en el benchmark LabReportBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (base Mistral 5 Flash Preview); adaptador LoRA sobre proyecciones de atención |
| Parametros totales | 422,1B (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | 24,1B (modelo base) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, pt, it, fr, ar, he |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamaño del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32) aplicado únicamente sobre las proyecciones de atención del modelo de lenguaje (q_proj, k_proj, v_proj, o_proj) y solo en las capas 42 a 51. Los pesos del modelo base permanecen congelados y se cargan mediante remote-code. El entrenamiento se realizó durante una época con tasa de aprendizaje 0,0002 y decaimiento coseno, batch efectivo de 16, longitud máxima de 2048 tokens, máscara de prompt (la pérdida se calcula solo sobre la respuesta del asistente) y semilla 42.

Los datos provienen de 322 informes sintéticos extraídos de un conjunto de entrenamiento de 16.500 informes, estratificados por idioma (46 por idioma) y, dentro de cada idioma, por clase de urgencia. Las etiquetas de urgencia son basadas en reglas (`synthetic_rule_v1`) y no se usaron datos reales de pacientes. Antes del muestreo se eliminaron los informes solapados con el conjunto de test de LabReportBench (0 eliminados de 678 comprobados). El entrenamiento se ejecutó en 3 × NVIDIA H200 NVL durante 89 minutos (20 pasos de optimizador), con pérdida de entrenamiento que descendió de 1,021 a 0,699. El adaptador vio aproximadamente el 95 % de los datos por el corte de tiempo.

## Capacidades

- Generación de texto estructurado en JSON con campos fijos: nivel de urgencia, motivo, hallazgos anómalos, resumen y próximos pasos.
- Explicación de informes de laboratorio y análisis de sangre en lenguaje llano para pacientes y cuidadores.
- Capacidad multilingüe en siete idiomas: inglés, alemán, portugués, italiano, francés, árabe y hebreo, manteniendo el idioma del informe de entrada.
- Clasificación de urgencia de resultados anómalos según reglas sintéticas.
- Generación conversacional (pipeline `text-generation`, etiqueta `conversational`).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Explicación de análisis clínicos a pacientes: el modelo transforma un informe de laboratorio en un JSON con nivel de urgencia y resumen comprensible, pensado para integrarse en portales de salud o aplicaciones de resultados.
- Atención al cliente en laboratorios: permite responder consultas sobre resultados en el idioma del paciente (siete idiomas) con una estructura de salida predecible que facilita el encaminamiento a personal clínico.
- Herramientas multilingües para sistemas sanitarios: al cubrir árabe y hebreo además de lenguas europeas, sirve para clínicas con población diversa que necesitan explicaciones en el idioma del paciente.
- Investigación y desarrollo de asistentes de salud: como punto de partida para equipos que construyen funciones de explicación de informes, combinado con una capa de seguridad basada en reglas como la publicada en `kantesti/insight-1-26b`.
- Generación de resúmenes estructurados para revisión por profesionales: el JSON con hallazgos anómalos y urgencia puede alimentar paneles de triaje previo a la revisión humana.
- Evaluación comparativa de adaptadores LoRA sobre MoE: el adaptador y su manifiesto de selección sirven como referencia reproducible para estudiar el efecto de LoRA en las últimas capas de un modelo de 422B.
- Prototipado de flujos de derivación: el campo de próximos pasos del JSON puede usarse para sugerir al paciente cuándo consultar a un médico o acudir a urgencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una comprobación de sanidad (no un benchmark) sobre 5 informes sintéticos retenidos, con decodificación greedy, comparando el modelo base y el adaptador:

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Tasa de parseo JSON | 1,00 | 1,00 |
| Coincidencia de urgencia con la etiqueta | 1,00 | 1,00 |
| Respuesta en el idioma del informe | 1,00 | 1,00 |

La evaluación en LabReportBench está pendiente y se realizará en la próxima ronda con las mismas condiciones que el resto de modelos (mismo prompt, temperatura 0, un intento por informe, todas las salidas públicas). Esta comprobación no es evidencia de precisión clínica.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en disco, pero la inferencia requiere cargar el modelo base completo de 422,1B parámetros totales y 24,1B activos.
- VRAM estimada para el modelo base en precisión completa: no disponible en la documentación; por el tamaño de parámetros, la carga exige múltiples GPU de alta capacidad.
- GPU recomendadas: el entrenamiento se realizó en 3 × NVIDIA H200 NVL (140 GB cada una, 421 GB totales). Para inferencia se espera un requisito similar o superior si no se cuantiza.
- No cabe en GPU de consumo (RTX 4090, etc.) sin cuantización agresiva y reparto de capas; no se documentan opciones de cuantización.
- Opciones de despliegue: el adaptador usa la librería PEFT con remote-code del modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kantesti/insight-2-422b | 422,1B totales / 24,1B activos (base); adaptador LoRA r=16 | no disponible | Evaluación en LabReportBench pendiente | Mistral 5 Ecosystem Open-Weight License | Hugging Face (preview) |
| kantesti/insight-2-95b | 95,2B totales / 6,7B activos (base Mistral 5 Nano Preview) | no disponible | no disponible | no disponible | Hugging Face |
| kantesti/insight-2-35b | Base Qwen3.6-35B-A3B | no disponible | no disponible | Apache-2.0 | Hugging Face |

Las tres variantes comparten la receta de adaptación a explicación de informes de laboratorio; la de 422B es la de mayor escala, la de 95B reduce el coste de inferencia y la de 35B amplía el soporte a 40 idiomas con licencia Apache-2.0.

## Limitaciones y advertencias

- No es un dispositivo médico: no diagnostica, no trata y no sustituye a un clínico; su salida es información general.
- El entrenamiento se detuvo tras 20 de 21 pasos, por lo que el adaptador vio aproximadamente el 95 % de los datos seleccionados; es una versión preview.
- Todos los datos de entrenamiento son sintéticos (322 informes) y las etiquetas de urgencia son basadas en reglas, no validadas clínicamente.
- Riesgo de alucinación en explicaciones clínicas no cuantificado; la comprobación de sanidad de 5 informes no mide precisión clínica.
- La evaluación en LabReportBench está pendiente; no hay evidencia pública de rendimiento frente a modelos comparables.
- Licencia heredada del modelo base (Mistral 5 Ecosystem Open-Weight License), con restricciones de uso comercial que deben revisarse en el enlace de licencia.
- El soporte multilingüe se limita a siete idiomas; no se documenta comportamiento en otros.
- La longitud máxima de entrenamiento es de 2048 tokens y la longitud de contexto del modelo base no está documentada en la ficha.
- El despliegue exige cargar el modelo base de 422B con remote-code y PEFT, sin opciones de cuantización documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-2-422b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Conversión HF del modelo base: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-HF
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/kantesti/insight-2-lab-reports
- Benchmark LabReportBench: https://huggingface.co/datasets/kantesti/LabReportBench
- Variante de 95B: https://huggingface.co/kantesti/insight-2-95b
- Variante de 35B: https://huggingface.co/kantesti/insight-2-35b
- Modelo relacionado con capa de seguridad: https://huggingface.co/kantesti/insight-1-26b
- Página del modelo en Kantesti: https://www.kantesti.net/open-source/kantesti-422b/
- Sitio web de Kantesti: https://www.kantesti.net
