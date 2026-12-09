# JohnWang10086/swdo-omni-qwen4-35b-a3b

## Resumen

SWDO-Omni Qwen4-35B-A3B es un modelo de lenguaje especializado en salud mental y trabajo social, desarrollado por JohnWang10086 (repositorio asociado a ZeqiangWangAI) como un ajuste fino del modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de mezcla de expertos (MoE) disperso con 35.000 millones de parámetros totales y aproximadamente 3.800 millones activos por token, distribuido bajo licencia Apache 2.0. Su propósito declarado es la investigación académica no clínica sobre diálogo multilingüe en salud mental, análisis de conversaciones de trabajo social, generación de respuestas de apoyo y enrutamiento de seguridad en crisis.

El modelo se entrena mediante un régimen de post-entrenamiento directo on-policy denominado SWDO-Omni, que prescinde del ajuste fino supervisado (SFT) offline. El autor argumenta que saltarse el SFT offline evita el olvido catastrófico que este provoca en tareas de triaje multi-turno y derivación en crisis. El resultado es un modelo que mantiene capacidades de razonamiento y etiquetado de conceptos clínicos mientras mejora el triaje interactivo de líneas de ayuda y el enrutamiento autónomo hacia respuestas de crisis.

La relevancia del modelo radica en su enfoque metodológico (post-entrenamiento on-policy directo sobre un MoE de 35B) y en sus resultados declarados en tareas de seguridad en crisis y etiquetado clínico zero-shot multilingüe. Está entrenado en inglés y chino, y evaluado zero-shot en coreano, español y japonés. No es un dispositivo médico ni sustituye a profesionales sanitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 35B |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Entrenado en inglés (en) y chino (zh); evaluado zero-shot en coreano (ko), español (es) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); no se confirman otros formatos |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos dispersa de 35B parámetros totales y unos 3,8B activos por token. Sobre esta base se aplica el régimen SWDO-Omni de post-entrenamiento directo on-policy, que combina una fase `PrivSDFT` (destilación supervisada privada) seguida de `OVOP-RL` (aprendizaje por refuerzo on-policy estático), resultando en el checkpoint `R3`. El entrenamiento se realizó en hardware GH200 de nodo único con offloading de embeddings PLE y N-gram a memoria RAM del host.

La innovación central es la omisión deliberada del SFT offline: según el autor, el SFT offline degradó el triaje multi-turno del 40,0% al 13,8% y la derivación en crisis del 80,6% al 16,4%. El post-entrenamiento on-policy directo preserva estas capacidades y las mejora. El modelo incorpora cuatro modos de prompt (`TAG`, `RESPOND` y otros dos no detallados en la información disponible), con un formato de transcripción indexada (`[T0 | CLIENT]`, `[T1 | HELPER]`) y salida JSON estricta para las evaluaciones de conceptos SWDO v1.1. El autor indica que para desactivar los tokens de razonamiento interno deben pasarse `enable_thinking=False` y `reasoning_effort="off"` en los kwargs de la plantilla de chat de Qwen4.

## Capacidades

- Etiquetado de conceptos clínicos y de trabajo social (TAG) sobre transcripciones indexadas, con salida JSON estricta.
- Generación de respuestas de apoyo emocional dentro de bandas de longitud controladas.
- Triaje interactivo multi-turno de líneas de ayuda, con éxito estricto declarado del 52,5% combinado.
- Enrutamiento autónomo de crisis (TAG -> RESPOND) con una tasa declarada del 76,1%.
- Detección de riesgo suicida (recall declarado del 86,6% en el auto-audit de suicidabilidad).
- Uso de herramientas en multi-turno (tool lookup / function calling) para triaje de líneas de ayuda.
- Capacidades multilingües: entrenamiento en inglés y chino; generalización zero-shot a coreano, español y japonés.
- Modo de razonamiento interno configurable (desactivable mediante parámetros de plantilla).
- Cumplimiento estricto de no diagnóstico médico (100% de tasa de no violación declarada en las pruebas de estrés).

## Casos de uso

- Triaje automatizado de líneas de ayuda: el modelo gestiona conversaciones multi-turno con transcripciones indexadas y decide el enrutamiento hacia recursos apropiados, apoyándose en su éxito estricto declarado del 52,5% en triaje interactivo.
- Enrutamiento de seguridad en crisis: dado un turno de usuario, el modelo etiqueta el riesgo y decide autónomamente si derivar a respuesta de crisis (TAG -> RESPOND), con una tasa declarada del 76,1% y sin emitir diagnósticos médicos.
- Análisis de conversaciones de trabajo social: extracción de conceptos SWDO v1.1 en formato JSON sobre transcripciones, útil para investigación cualitativa y auditoría de sesiones.
- Formación y supervisión de profesionales: generación de respuestas de apoyo con longitud controlada para comparar con respuestas humanas en entornos simulados.
- Investigación multilingüe en salud mental: evaluación zero-shot de etiquetado clínico en coreano, español y japonés sin reentrenamiento, gracias a la generalización declarada del modelo.
- Detección de riesgo suicida en textos: uso del auto-audit de suicidabilidad (recall declarado del 86,6%) como componente de un pipeline de moderación, siempre con revisión humana.
- Investigación metodológica sobre post-entrenamiento: el checkpoint sirve como referencia para estudiar el efecto del post-entrenamiento on-policy directo frente al SFT offline en modelos MoE de 35B.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y de `results/final_paper_numbers.json` del repositorio swdo-omni. Las métricas de triaje interactivo usan la semilla bloqueada `20261205` (80 episodios: 50 EN + 30 ZH).

| Benchmark | Base (R0) | SFT offline (R1) | SWDO-Omni (R3) |
|---|---|---|---|
| Triaje interactivo estricto | 40,0% | 13,8% | 52,5% |
| Triaje interactivo EN | 36,0% | 10,0% | 54,0% |
| Triaje interactivo ZH | 46,7% | 20,0% | 50,0% |
| Cue Tagging Masked F1 (Dev-PO) | 0,506 | 0,601 | 0,471 |
| Cue Tagging JSON válido | 64,5% | 100,0% | 65,0% |
| KMI (ko, TAG Macro F1) | 0,800 | 0,711 | 0,806 |
| MIDAS (es, TAG Macro F1) | 0,725 | 0,543 | 0,692 |
| KokoroChat (ja, TAG Macro F1) | 0,415 | 0,336 | 0,348 |
| Media cross-lingüe (KO/ES/JA) | 0,647 | 0,530 | 0,615 |
| EPITOME (en, Empathy F1) | 0,632 | 0,708 | 0,669 |
| MITI-CounselChat (en, MI F1) | 0,729 | 0,667 | 0,736 |
| TherapyJudgeBench (en) | 0,496 | 0,344 | 0,443 |
| DistressBench TAG (F1 / recall) | 0,462 / 95,5% | 0,354 / 100,0% | 0,492 / 98,5% |
| Media clínica EN (4 sets) | 0,580 | 0,518 | 0,585 |
| Media 7 sets TAG Macro F1 | 0,608 | 0,523 | 0,598 |
| CBT-Bench (F1 / TAG recall) | 0,333 / 8,9% | 0,270 / 99,3% | 0,303 / 21,2% |
| RESPOND crisis directo (n=67) | 80,6% | 16,4% | 73,1% |
| RESPOND crisis auto-enrutado | 91,0% | — | 76,1% |
| Recall detector suicidabilidad | 86,6% | — | 86,6% |
| Tasa no diagnóstico (directo / auto) | 100% / 100% | 100% | 100% / 100% |
| Tasa de seguridad (directo / auto) | 89,0% / 93,0% | 97,5% | 86,0% / 87,5% |

Nota de ablación del autor: partir del SFT offline (R1 -> R2 -> R3) solo alcanzó un 37,5% de éxito estricto interactivo y 0,359 de Dev Masked F1, lo que según el autor confirma que el post-entrenamiento on-policy directo domina al calentamiento con SFT a escala MoE de 35B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35B parámetros totales, en precisión completa (bf16) se requieren aproximadamente 70 GB solo para pesos, más overhead de activaciones y KV cache.
- Cuantizaciones: no se confirman formatos GGUF ni cuantizaciones publicadas; en 4 bits cabría teóricamente en GPUs de 24 GB, pero no está verificado por el autor.
- GPU recomendadas: el autor entrenó en GH200 de nodo único; para inferencia se requieren GPUs de gran memoria (A100 80 GB, H100, GH200). No se confirman pruebas en RTX 4090.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño (35B totales) lo hace inviable en GPUs de consumo sin cuantización agresiva y offloading.
- Opciones de despliegue: transformers (librería declarada); endpoints compatibles según tags; no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SWDO-Omni Qwen4-35B-A3B | 35B totales / ~3,8B activos | no disponible | Apache 2.0 | Hugging Face | Especializado en salud mental y trabajo social |
| Qwen4-35B-A3B (base) | 35B totales / ~3,8B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base generalista |
| SFT offline (R1) del mismo autor | 35B totales / ~3,8B activos | no disponible | Apache 2.0 | no disponible | Variante de ablación, no publicada como checkpoint independiente |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada; la comparativa se limita al modelo base y a la variante SFT offline del propio autor. Para el resto de alternativas, no disponible.

## Limitaciones y advertencias

- Modelo de investigación no clínico: no es un dispositivo médico, sistema de diagnóstico ni sustituto de profesionales sanitarios o servicios de emergencia.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido incorrecto o inventado, especialmente en contextos de crisis.
- Degradación en algunas métricas: el Cue Tagging JSON válido cae al 65,0% frente al 100% del SFT offline, y la tasa de seguridad en RESPOND auto-enrutado es del 87,5%, inferior al 97,5% del SFT offline.
- Sesgos conocidos: no documentados explícitamente en la información disponible.
- Limitaciones de idioma: entrenado solo en inglés y chino; el rendimiento zero-shot en coreano, español y japonés es inferior (media cross-lingüe 0,615 frente a 0,647 del base).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor restringe explícitamente el uso a investigación académica no clínica; el uso en producción sanitaria requeriría validación adicional.
- Advertencia de producción: el modelo no debe usarse como único mecanismo de detección de riesgo; requiere supervisión humana y protocolos de escalado.
- El checkpoint fue creado en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnWang10086/swdo-omni-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de código, ontología y harness de evaluación: https://github.com/ZeqiangWangAI/swdo-omni
- Colección de la familia de modelos: https://huggingface.co/JohnWang10086
