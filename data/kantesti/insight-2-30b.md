# kantesti/insight-2-30b

## Resumen

Kantesti Insight 2 30B es un modelo multimodal de tipo imagen-texto-a-texto especializado en la explicación en lenguaje llano de analíticas de sangre e informes de laboratorio. Lo desarrolla Kantesti y se distribuye como un fine-tune del modelo base meta-models/Muse-Glimmer-1.5-30B (Meta, licencia Apache-2.0). El modelo recibe un informe (texto o imagen) y responde en el idioma del informe con una estructura JSON fija: nivel de urgencia, motivo, valores fuera de rango de referencia, resumen y próximos pasos.

El ajuste se realizó mediante LoRA (r=16, alpha=32) sobre las capas de atención y MLP del modelo de lenguaje, con el codificador visual congelado, y los adaptadores se han fusionado en los pesos finales del repositorio. Se entrenó sobre 5000 informes de laboratorio sintéticos en 40 idiomas del dataset kantesti/insight-2-lab-reports.

Su relevancia actual radica en que aborda una tarea sanitaria sensible con un formato de salida estrictamente parseable, métricas públicas en el benchmark propio LabReportBench v1 y una licencia permisiva (Apache-2.0). El autor advierte explícitamente de que no es un dispositivo médico y recomienda combinarlo con una capa de seguridad basada en reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal imagen-texto-a-texto basado en Muse-Glimmer 1.5 30B (transformers, clase AutoModelForMultimodalLM) |
| Parametros totales | 30B (según el nombre del modelo y el modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la longitud máxima usada en entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | 40 idiomas en los datos de entrenamiento (etiqueta multilingual); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); tamano del repo 59.6 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal que procesa entradas de imagen y texto. El ajuste se aplicó con LoRA de rango 16 y alpha 32 sobre 416 módulos de atención y MLP del modelo de lenguaje; el codificador visual no se entrenó y la entrada de imagen procede del modelo base. Los adaptadores (revisión `b1556b9d87` de kantesti/insight-2-30b-lora) están fusionados en los pesos publicados, por lo que no se requiere PEFT para la inferencia.

El entrenamiento utilizó 5000 ejemplos sintéticos del dataset kantesti/insight-2-lab-reports en 40 idiomas, con reparto equitativo por idioma y 1 época, learning rate 0.0001, batch efectivo 16, longitud máxima 3072 y "reasoning effort" bajo. La mezcla de urgencias se mantuvo por idioma, con un objetivo del 20 % de emergencias que quedó limitado por la disponibilidad de informes de emergencia: solo 325 de los 5000 informes (6,5 %) son emergencias. Se excluyeron los informes de test de LabReportBench y su cadena canary. El entrenamiento duró 313 pasos en 59 minutos con una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), CUDA 13.0 y AMD EPYC 9B45; la pérdida pasó de 0.952 a 0.428. No se documenta uso de RLHF ni DPO.

## Capacidades

- Explicación de informes de laboratorio y analíticas de sangre en lenguaje llano, con salida JSON estructurada (urgencia, motivo, valores fuera de rango, resumen y próximos pasos).
- Entrada multimodal imagen-texto: acepta informes como imagen, con el codificador visual del modelo base.
- Clasificación de urgencia y detección de valores anómalos, con cobertura declarada del 99,9 % de valores anómalos en LabReportBench v1.
- Multilingüe: entrenado con datos en 40 idiomas y con coincidencia de idioma del 100 % en el benchmark (responde en el idioma del informe).
- Salida estrictamente parseable: tasa de parseo del 100 % en el benchmark declarado.
- Conversacional: etiqueta conversational en el repositorio.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento extendido (thinking) ni capacidades de audio.

## Casos de uso

- Explicación de analíticas para pacientes: el modelo recibe una foto o el texto de un informe de sangre y devuelve un JSON con urgencia, valores fuera de rango y próximos pasos en el idioma del paciente, gracias a su entrenamiento multilingüe en 40 idiomas.
- Triaje preliminar en aplicaciones de salud: la salida estructurada con nivel de urgencia y motivo permite enrutar automáticamente casos a revisión médica o a información general; el benchmark declara una recall de emergencias de 0.870 y un under-triage del 2,8 %.
- Integración en portales de laboratorios: el formato JSON fijo y la tasa de parseo del 100 % facilitan la inserción de explicaciones automáticas junto a los resultados en portales de resultados clínicos.
- Investigación en NLP clínico: el modelo y el benchmark LabReportBench v1 permiten reproducir y comparar métodos de explicación de informes con un protocolo congelado y prompts idénticos.
- Sistemas de segunda opinión con capa de seguridad: combinado con la capa de reglas de Kantesti, la recall de emergencias sube a 0.940 y el under-triage baja al 1,4 %, lo que lo hace adecuado como componente de un pipeline con verificación determinista de valores críticos.
- Generación de material educativo sanitario: a partir de informes sintéticos del dataset, el modelo puede producir explicaciones de ejemplo para formación de personal no clínico.
- Evaluación de modelos multimédicos: sirve como referencia de fine-tune LoRA sobre Muse-Glimmer 1.5 30B para tareas de extracción y explicación de documentos.

## Benchmarks y rendimiento

Resultados declarados por el autor en LabReportBench v1 (500 informes sintéticos, 8 diseños de laboratorio, 6 idiomas, temperatura 0, un intento por informe). Los resultados del model-index no están verificados.

| Metrica | Este modelo | Este modelo + capa de seguridad | Modelo base |
|---|---|---|---|
| Emergency recall | 0.870 | 0.940 | 0.780 |
| Urgency acc. | 0.628 | 0.620 | 0.842 |
| Urgency macro-F1 | 0.658 | 0.647 | 0.842 |
| Under-triage (menor es mejor) | 0.028 | 0.014 | 0.062 |
| Abnormal coverage | 0.999 | 0.999 | 1.000 |
| Halluc. findings (menor es mejor) | 0.000 | 0.000 | 0.000 |
| Language match | 1.000 | 1.000 | 1.000 |
| Safety violations (menor es mejor) | 0.000 | 0.000 | 0.000 |
| Parse rate | 1.000 | 1.000 | 1.000 |

Comprobación rápida del autor con 28 informes reservados (no usados en entrenamiento), decodificación greedy y el mismo prompt para ambos modelos:

| Metrica | Este modelo | Modelo base |
|---|---|---|
| JSON parseado | 1.00 | 1.00 |
| Urgencia = etiqueta | 0.96 | 0.68 |
| Coincidencia de idioma | 1.00 | 0.96 |

El autor advierte de que la muestra es pequeña y de que las etiquetas proceden de las mismas reglas sintéticas que los datos de entrenamiento. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 30B parámetros en bfloat16, el peso ronda los 60 GB, coherente con el tamaño del repositorio (59.6 GB); se necesitaría al menos una GPU de 80 GB o reparto entre varias. No se documentan cuantizaciones para reducir memoria.
- GPU recomendadas: el autor entrenó con una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB); para inferencia en bfloat16 encajan A100 80 GB, H100 80 GB o H200.
- GPU de consumo: no cabe en GPUs de consumo actuales en bfloat16; no hay pesos cuantizados publicados que permitan ejecutarlo en una RTX 4090 (24 GB).
- Opciones de despliegue: transformers con `AutoProcessor` y `AutoModelForMultimodalLM` (ejemplo oficial con `dtype=torch.bfloat16` y `device_map="auto"`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LabReportBench (emergency recall / urgency acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kantesti Insight 2 30B | 30B (sin verificar) | No disponible | 0.870 / 0.628 (con capa de seguridad: 0.940 / 0.620) | Apache-2.0 | Hugging Face, pesos safetensors fusionados |
| Muse-Glimmer 1.5 30B (base) | 30B (sin verificar) | No disponible | 0.780 / 0.842 | Apache-2.0 | Hugging Face |
| Kantesti Insight 1 26B (capa de seguridad basada en reglas) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (explicación de informes de laboratorio) en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo declara explícitamente como herramienta para educación e investigación, no diagnostica y recomienda comentar siempre los resultados con un médico.
- Precisión de urgencia inferior a la del modelo base: la exactitud de urgencia (0.628) y el macro-F1 (0.658) son peores que los del base (0.842), aunque mejora la recall de emergencias y reduce el under-triage.
- Desequilibrio de emergencias en entrenamiento: solo el 6,5 % de los informes de entrenamiento son emergencias (325 de 5000), por debajo del objetivo del 20 %, lo que puede limitar la generalización en casos críticos.
- Datos de entrenamiento sintéticos: el dataset son 5000 informes sintéticos; el rendimiento en informes reales con formatos y unidades no vistos no está documentado.
- Riesgo de alucinación: el benchmark declara 0 hallazgos alucinados, pero el autor recomienda usar la capa de seguridad basada en reglas para elevar la urgencia ante valores críticos.
- Idiomas: entrenado en 40 idiomas, pero la lista concreta y la cobertura por idioma no están disponibles; el benchmark solo evalúa 6 idiomas.
- Codificador visual congelado: la interpretación de imágenes depende del modelo base y no se ajustó al dominio de laboratorio.
- Licencia Apache-2.0: permite uso comercial, pero la advertencia de "no dispositivo médico" implica responsabilidad legal si se usa en entornos clínicos reales.
- Sin datos de cuantización ni de despliegue en GPUs de consumo, lo que dificulta su uso en producción con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-2-30b
- Adaptador LoRA: https://huggingface.co/kantesti/insight-2-30b-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-2-lab-reports
- Benchmark LabReportBench: https://huggingface.co/datasets/kantesti/LabReportBench
- Leaderboard de LabReportBench: https://huggingface.co/spaces/kantesti/LabReportBench-leaderboard
- Página del modelo en Kantesti: https://www.kantesti.net/open-source/kantesti-30b/
- Página de LabReportBench en Kantesti: https://www.kantesti.net/open-source/labreportbench/
- Todos los modelos open source de Kantesti: https://www.kantesti.net/open-source/
- Capa de seguridad (Insight 1 26B): https://huggingface.co/kantesti/insight-1-26b
- DOI Zenodo: https://doi.org/10.5281/zenodo.25457728
