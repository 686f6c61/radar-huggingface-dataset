# kantesti/insight-2-30b-lora

## Resumen

Kantesti Insight 2 30B (LoRA) es un adaptador PEFT de tipo LoRA publicado por Kantesti sobre el modelo multimodal de Meta `meta-models/Muse-Glimmer-1.5-30B` (30B parámetros, licencia Apache-2.0). Su propósito es muy concreto: explicar en lenguaje llano informes de análisis de sangre y resultados de laboratorio, devolviendo siempre una estructura JSON fija con nivel de urgencia, motivo, valores fuera de rango, resumen y pasos siguientes, y respondiendo en el idioma del informe.

El adaptador se entrenó sobre 5.000 informes sintéticos en 40 idiomas del dataset `kantesti/insight-2-lab-reports`, con LoRA r=16 y alpha=32 aplicado a 416 módulos de atención y MLP del modelo de lenguaje; el codificador visual no se entrenó y la entrada de imagen proviene del modelo base. El repositorio pesa 0,4 GB, lo que confirma que solo se distribuyen los pesos del adaptador, no el modelo fusionado.

Su relevancia radica en que aborda una tarea sanitaria sensible con un formato de salida verificable y con una capa de seguridad basada en reglas publicada aparte, además de un benchmark abierto propio (LabReportBench v1) con resultados y salidas crudas publicados. No es un dispositivo médico y está orientado a educación e investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer multimodal de 30B (modelo base Muse-Glimmer 1.5 30B); LoRA r=16, alpha=32 en 416 módulos de atención y MLP del LM |
| Parametros totales | 30B en el modelo base; tamaño del adaptador no disponible (repo de 0,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se usa con el base en bfloat16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | 40 idiomas de entrenamiento: AR, BG, BN, CS, DA, DE, EL, EN, ES, ET, FA, FI, FR, HE, HI, HR, HU, ID, IT, JA, KO, LT, LV, MS, NB, NL, PL, PT, RO, RU, SK, SL, SR, SV, TH, TR, UK, UR, VI, ZH |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA sobre el modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, que procesa imagen y texto (pipeline `image-text-to-text`). El adaptador se aplica a las capas de atención y MLP del modelo de lenguaje (416 módulos) con r=16 y alpha=32; el codificador visual queda congelado y la imagen se procesa con el codificador del modelo base.

El entrenamiento usó 5.000 ejemplos del dataset `kantesti/insight-2-lab-reports`, 1 época, learning rate 0,0001, batch efectivo 16, longitud máxima 3072 y `reasoning effort` en nivel `low`. La selección de datos mantuvo cuota igual por idioma y la mezcla de urgencia dentro de cada idioma, con un objetivo del 20 % de emergencias por idioma que quedó limitado por la disponibilidad de informes de emergencia: solo 325 de los 5.000 informes (6,5 %) son emergencias. Se excluyeron los informes de test de LabReportBench y su cadena canary; los IDs seleccionados están en `selection_manifest.json`. El entrenamiento duró 313 pasos en 59 minutos, con pérdida de 0,952 a 0,428, en 1× NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), CUDA 13.0, AMD EPYC 9B45 (48 hilos) y 177 GB de RAM. El log completo está en `training_log.json`.

## Capacidades

- Explicación de informes de laboratorio y análisis de sangre en lenguaje llano, a partir de texto y de imagen del informe.
- Salida estructurada en JSON con esquema fijo: nivel de urgencia, motivo de la urgencia, valores fuera de rango de referencia, resumen y pasos siguientes.
- Respuesta en el idioma del informe, con cobertura de 40 idiomas.
- Detección de valores anómalos y cobertura de hallazgos anormales.
- Capacidad multimodal heredada del modelo base (entrada de imagen y texto).
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso en la información disponible.
- No se documenta un modo de razonamiento explícito con etiquetas think; el entrenamiento usó `reasoning effort` en nivel `low`, pero no hay detalle adicional.

## Casos de uso

- Explicación automatizada de análisis clínicos para pacientes: el modelo recibe la imagen o el texto del informe y devuelve un JSON con los valores fuera de rango y un resumen comprensible en el idioma del informe, gracias a su entrenamiento multilingüe en 40 idiomas.
- Triaje de urgencia en aplicaciones de salud digital: la salida incluye nivel de urgencia y motivo, y combinada con la capa de seguridad basada en reglas de Kantesti eleva la urgencia ante valores críticos (recall de emergencias de 0,940 con la capa frente a 0,870 sin ella en LabReportBench v1).
- Integración en pipelines de laboratorios y portales de resultados: el formato JSON fijo con tasa de parseo de 1,000 permite consumir la salida directamente en un backend sin postprocesado frágil.
- Investigación en NLP clínico: el adaptador y su benchmark asociado sirven para estudiar explicación de informes a lectores legos, con datos sintéticos y etiquetas basadas en reglas que evitan problemas de privacidad.
- Soporte multilingüe en mercados con varios idiomas: al responder en el idioma del informe (coincidencia de idioma de 1,000 en LabReportBench v1), es adecuado para entornos con población diversa.
- Generación de material educativo: a partir de informes sintéticos del dataset o de ejemplos anonimizados se pueden producir explicaciones de valores de referencia y pasos siguientes para formación de pacientes.
- Evaluación comparativa de modelos médicos multimodales: el modelo actúa como referencia en el leaderboard de LabReportBench junto con sus salidas crudas publicadas.

## Benchmarks y rendimiento

Comprobación rápida del autor (no es un benchmark): 28 informes reservados, decodificación greedy, mismo prompt para ambos modelos.

| Métrica | Este modelo | Modelo base (Muse Glimmer 1.5 30B) |
|---|---|---|
| JSON parseado | 1,00 | 1,00 |
| Urgencia = etiqueta | 0,96 | 0,68 |
| Coincidencia de idioma | 1,00 | 0,96 |

Muestra pequeña; las etiquetas provienen de las mismas reglas sintéticas que los datos de entrenamiento.

LabReportBench v1 (500 informes sintéticos, 8 diseños de laboratorio, 6 idiomas, congelado antes de ejecutar ningún modelo, temperatura 0, un intento por informe):

| Métrica | Este modelo | Este modelo + capa de seguridad | Modelo base |
|---|---|---|---|
| Recall de emergencias | 0,870 | 0,940 | 0,780 |
| Precisión de urgencia | 0,628 | 0,620 | 0,842 |
| Macro-F1 de urgencia | 0,658 | 0,647 | 0,842 |
| Sub-triaje (menor es mejor) | 0,028 | 0,014 | 0,062 |
| Cobertura de anormales | 0,999 | 0,999 | 1,000 |
| Hallazgos alucinados (menor es mejor) | 0,000 | 0,000 | 0,000 |
| Coincidencia de idioma | 1,000 | 1,000 | 1,000 |
| Violaciones de seguridad (menor es mejor) | 0,000 | 0,000 | 0,000 |
| Tasa de parseo | 1,000 | 1,000 | 1,000 |

Datos sintéticos y etiquetas basadas en reglas; no es una validación clínica.

## Requisitos de hardware

- El adaptador pesa 0,4 GB, pero requiere cargar el modelo base completo de 30B parámetros; en bfloat16 son aproximadamente 60 GB de pesos más el codificador visual y los estados de activación.
- GPU recomendadas: el autor usó 1× NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB) tanto para entrenamiento como para evaluación. Para servir el base en bfloat16 se necesita una GPU de 80 GB o más (A100 80 GB, H100 80 GB) o varias GPU con reparto de memoria.
- En GPU de consumo: no cabe en bfloat16 en tarjetas de 24 GB; la información disponible no documenta cuantizaciones GGUF ni AWQ/GPTQ del modelo base, por lo que no se puede confirmar que quepa en una RTX 4090 o similar con estos artefactos.
- Opciones de despliegue: la model card muestra `transformers` con `AutoProcessor`, `AutoModelForMultimodalLM` y `PeftModel.from_pretrained`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de coste de entrenamiento, 313 pasos en 59 minutos con batch efectivo 16 y longitud máxima 3072 en una RTX PRO 6000 de 96 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en LabReportBench v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kantesti Insight 2 30B (LoRA) | 30B base + adaptador | no disponible (entrenamiento a 3072) | Recall emergencias 0,870; urgencia macro-F1 0,658; parseo 1,000 | Apache-2.0 | Hugging Face, adaptador PEFT |
| Muse Glimmer 1.5 30B (base) | 30B | no disponible | Recall emergencias 0,780; urgencia macro-F1 0,842; parseo 1,000 | Apache-2.0 | Hugging Face |
| Kantesti Insight 1 26B | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (capa de seguridad basada en reglas) |

No hay resultados de otros modelos de terceros en la información proporcionada; el leaderboard completo está en el Space de Kantesti.

## Limitaciones y advertencias

- No es un dispositivo médico: está destinado a educación e investigación y no diagnostica; el autor recomienda discutir siempre los resultados con un médico.
- Los datos de entrenamiento y evaluación son sintéticos y las etiquetas se derivan de reglas; los resultados no constituyen validación clínica.
- La precisión y el macro-F1 de urgencia de este adaptador (0,628 y 0,658) son inferiores a los del modelo base (0,842), aunque mejora el recall de emergencias y reduce el sub-triaje; conviene usar la capa de seguridad basada en reglas para compensar.
- El 6,5 % de los informes de entrenamiento son emergencias, por debajo del objetivo del 20 %, lo que puede limitar la calibración en casos críticos.
- El codificador visual no se entrenó: la calidad de lectura de imágenes depende por completo del modelo base.
- Riesgo de alucinación en valores de laboratorio no presente en el informe: en LabReportBench v1 la métrica es 0,000, pero la muestra es sintética y no cubre informes reales con ruido, formatos atípicos o mala calidad de imagen.
- La longitud máxima de entrenamiento fue 3072 tokens; no se documenta la longitud de contexto efectiva del modelo base, por lo que informes muy largos pueden quedar truncados.
- La licencia del adaptador es Apache-2.0, pero el uso en producción sanitaria exige evaluación regulatoria propia (MDR/FDA u equivalentes) que el autor no reclama.
- El repositorio solo contiene el adaptador: hay que descargar y aceptar la licencia del modelo base de 30B, con el coste de hardware asociado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kantesti/insight-2-30b-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-2-lab-reports
- Dataset del benchmark: https://huggingface.co/datasets/kantesti/LabReportBench
- Resultados crudos del benchmark: https://huggingface.co/datasets/kantesti/LabReportBench-results
- Leaderboard: https://huggingface.co/spaces/kantesti/LabReportBench-leaderboard
- Página del modelo en Kantesti: https://www.kantesti.net/open-source/kantesti-30b/
- LabReportBench en Kantesti: https://www.kantesti.net/open-source/labreportbench/
- Modelos open source de Kantesti: https://www.kantesti.net/open-source/
- Capa de seguridad (Kantesti Insight 1 26B): https://huggingface.co/kantesti/insight-1-26b
- Sitio de Kantesti: https://www.kantesti.net
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25457728
