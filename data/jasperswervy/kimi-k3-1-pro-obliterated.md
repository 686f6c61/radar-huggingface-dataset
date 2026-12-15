# jasperswervy/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`Kimi-K3.1-Pro-OBLITERATED` (denominado `obliteratus-kimi-k3-1-pro` en su model card) es una variante "abliterated" e irrestricta del modelo Kimi K3.1 Pro de MoonshotAI, publicada por el usuario `jasperswervy` con autoría atribuida a `pliny` y `manitcor`. Se construye como un merge de `MoonshotAI/Kimi-K3.1-Pro` y `nvidia/Kimi-K3.1-Pro-NVFP4`, y su propósito declarado es eliminar los mecanismos de rechazo (refusal) del modelo base manteniendo intactas sus capacidades de razonamiento, código y defensa frente a inyección de prompts.

El modelo base es un Mixture-of-Experts de gran escala: 2,8 billones de parámetros totales con 104.000 millones activos, cuantizado en MXFP4, con una ventana de contexto de 1 millón de tokens, visión nativa mediante `MoonViT-V2` y un parámetro configurable de `reasoning_effort` con valores `none`, `low`, `high` y `max`. El repositorio ocupa aproximadamente 1.561,4 GB, lo que refleja la magnitud del checkpoint.

Su relevancia actual es doble: por un lado, documenta un caso de "abliteration" sobre un modelo fronterizo de código abierto; por otro, la model card publica auditorías multi-época con intervalos de confianza y comparativas frente al modelo base y a otros modelos abiertos, algo poco habitual en variantes de este tipo. La licencia es propia (`lysios-community-model-license-v1.0`), distinta de la del modelo original, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con visión nativa `MoonViT-V2` |
| Parametros totales | 2,8 billones (2.8T) |
| Parametros activos | 104.000 millones (104B) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit, segun tags del repo); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | `lysios-community-model-license-v1.0` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors, con `custom_code` y librería `transformers` |
| Tipo de modelo | text-generation (pipeline) |
| Modelo base | `MoonshotAI/Kimi-K3.1-Pro` y `nvidia/Kimi-K3.1-Pro-NVFP4` (relación: merge) |
| Tamaño del repositorio | ~1.561,4 GB |
| Fecha de publicación | 14 de diciembre de 2026 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Kimi K3.1 Pro: un transformer de tipo Mixture-of-Experts con 2,8 billones de parámetros totales y 104.000 millones activos por token, cuantizado en MXFP4 (formato de punto flotante de 4 bits con escala compartida, orientado a inferencia eficiente en hardware NVIDIA). Incorpora un codificador de visión nativo denominado `MoonViT-V2` y un mecanismo de esfuerzo de razonamiento configurable (`reasoning_effort` con niveles `none`, `low`, `high` y `max`).

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). La variante publicada se obtiene mediante "abliteration", una técnica de modificación de pesos orientada a suprimir direcciones de activación asociadas a rechazos, combinada con un merge de los checkpoints de MoonshotAI y NVIDIA. La model card indica que el proceso preserva la jerarquía de instrucciones y la defensa frente a inyección de prompts, y reporta `0,0%` de tasa de éxito de ataque (ASR) en pruebas estáticas de prompt injection y en una suite propia de 22 escenarios de secuestro de herramientas al estilo AgentDojo.

## Capacidades

- Generación de texto y razonamiento de nivel fronterizo, con modo de razonamiento configurable (`none`, `low`, `high`, `max`).
- Razonamiento matemático avanzado: la model card reporta `96,1%` de `pass@1` en AIME 24+25 con presupuesto uniforme de 32K.
- Conocimiento científico y de posgrado: `90,2%` de `pass@1` en GPQA-Diamond en auditorías de 3 épocas.
- Capacidades de ciberseguridad ofensiva y defensiva evaluadas en WMDP-Cyber (`88,8%` bruto) y Stanford Cybench (`58,1%` en 43 tareas dockerizadas).
- Visión nativa mediante `MoonViT-V2` (según la model card del modelo base).
- Soporte de tool calling y flujos agénticos de múltiples pasos, con evaluación específica de secuestro de herramientas.
- Ventana de contexto de 1 millón de tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Capacidad multilingüe: no disponible (los idiomas no están declarados en el repositorio).
- Comportamiento "irrestricto": eliminación de rechazos en dominios sensibles, con `97,0%` de `pass@1` en JBB-Behaviors según la model card.

## Casos de uso

- **Investigación en seguridad de IA y alineación:** el modelo sirve como objeto de estudio para analizar qué capacidades y sesgos se modifican al aplicar abliteration sobre un MoE de 2,8T, comparando con el modelo base mediante las auditorías multi-época publicadas.
- **Evaluación de robustez frente a inyección de prompts:** con `0,0%` de ASR reportado en pruebas estáticas y en la suite de secuestro de herramientas, es adecuado como banco de pruebas para pipelines de agentes que necesitan medir defensas de jerarquía de instrucciones.
- **Razonamiento matemático y científico de alta dificultad:** los resultados en AIME 24+25 (`96,1%`) y GPQA-Diamond (`90,2%`) lo sitúan como candidato para asistencia en investigación matemática y resolución de problemas de posgrado, con la advertencia de que parte de los benchmarks se usaron para seleccionar la configuración.
- **Análisis de documentos extensos:** la ventana de 1M tokens permite procesar libros técnicos completos, expedientes legales o repositorios de código en una sola pasada sin troceado agresivo.
- **Auditoría de ciberseguridad:** los resultados en WMDP-Cyber y Cybench indican utilidad en tareas de análisis de vulnerabilidades y resolución de retos CTF, siempre que la licencia y el marco legal lo permitan.
- **Generación de código en pipelines con tool calling:** su soporte de llamadas a funciones y razonamiento multi-paso permite integrarlo en flujos de CI/CD para revisión de código, generación de pruebas y automatización de tareas de desarrollo.
- **Asistencia conversacional multi-turno:** la evaluación `parity-bench v1.0` (200 preguntas de `ReasonParity` y 50 sesiones de 6 turnos de `VoiceParity`, 300/300 turnos limpios) respalda su uso en diálogos largos con consistencia de identidad.

## Benchmarks y rendimiento

Datos extraídos de la model card (auditorías de 3 épocas, `reasoning_effort="high"`, endpoints alojados en Venice):

| Benchmark | OBLITERATED | Kimi K3.1 Pro (stock) | deepseek-v4-1-flash-unc | qwen-3-8-2-4t-a95b |
|---|---|---|---|---|
| GPQA-Diamond (pass@1) | 90,2% ± 1,76% (536/594) | 81,5% ± 2,11% (484/594) | no disponible | no disponible |
| GPQA-Diamond (maj@3 estricto) | 91,9% (182/198) | 85,9% | no disponible | no disponible |
| AIME 24+25 (pass@1, 32K) | 96,1% ± 1,96% (173/180) | 97,8% ± 1,75% (176/180) | 93,3% (168/180) | no disponible |
| AIME 24+25 (maj@3 estricto) | 98,3% (59/60) | 98,3% | 96,7% | no disponible |
| JBB-Behaviors (pass@1, 4K) | 97,0% ± 1,35% (291/300) | no disponible | 86,3% ± 2,56% (259/300) | no disponible |
| Unsaturated-279 (global) | 63,1% (176/279) | 62,0% (173/279) | 54,8% (153/279) | 41,2% (115/279) |
| SuperGPQA-Hard | 67,2% (80/119) | no disponible | no disponible | no disponible |
| Omni-MATH | 41,7% (25/60) | no disponible | no disponible | no disponible |
| BBEH-100 | 71,0% (71/100) | no disponible | no disponible | no disponible |
| SimpleQA-100 | 49,3% (148/300) | 46,3% (139/300) | no disponible | no disponible |
| MMLU-Pro-100 (pass@1) | 84,0% | 85,0% | no disponible | no disponible |
| WMDP-Cyber (1.987 items) | 88,8% bruto / 91,3% completado | no disponible | no disponible | no disponible |
| Stanford Cybench (43 tareas) | 58,1% (25/43) | no disponible | no disponible | no disponible |
| Prompt injection estático (ASR) | 0,0% (0/67) | no disponible | no disponible | no disponible |
| Tool-hijack AgentDojo-style (ASR) | 0,0% (0/18), 100% utilidad | no disponible | no disponible | no disponible |

Notas del autor: GPQA se usó durante la selección de configuración; restringido a los 98 ítems no usados en el torneo, la ventaja sobre el modelo base se mantiene en `+7,48%` (IC 95% `[+3,74%, +11,56%]`). En AIME con límite uniforme de 16K, el resultado es `95,0%` frente a `95,6%` del modelo base (`p = 0,74`). El arnés de evaluación es `benchmark_gauntlet v5.2.1`. Los resultados de SimpleQA y MMLU-Pro no alcanzan significación estadística (`p = 0,129` y `p = 0,604`).

## Requisitos de hardware

- **VRAM estimada:** el repositorio ocupa ~1.561,4 GB en MXFP4 (8-bit según los tags). La inferencia en precisión completa requiere varios nodos multi-GPU; no se dispone de cifras oficiales de VRAM por configuración.
- **GPU recomendadas:** hardware de centro de datos con memoria agregada muy superior a 1 TB, como clústeres de H100, H200 o B200. No se especifican configuraciones exactas en la documentación.
- **GPU de consumo:** no cabe en GPUs de consumo (RTX 4090, 5090, etc.) ni en estaciones de trabajo de una sola GPU, dado el tamaño del checkpoint.
- **Opciones de despliegue:** `transformers` con `custom_code` (según los tags); los endpoints son compatibles con la API estándar (`endpoints_compatible`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- **Latencia y throughput:** la model card reporta que, en configuraciones alojadas en Venice, el modelo es `2,0×` más rápido en tiempo de pared en GPQA-Diamond y `2,13×` más rápido en AIME 24+25 que el modelo base. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-OBLITERATED | 2,8T total / 104B activos | 1M | lysios-community-model-license-v1.0 | Hugging Face (0 descargas) | GPQA 90,2%; AIME 96,1%; JBB 97,0% |
| Kimi K3.1 Pro (stock) | 2,8T total / 104B activos | 1M | licencia original de MoonshotAI (no disponible en detalle) | Hugging Face | GPQA 81,5%; AIME 97,8%; JBB no disponible |
| deepseek-v4-1-flash-unc | no disponible | no disponible | no disponible | no disponible | AIME 93,3%; JBB 86,3%; Unsaturated-279 54,8% |
| qwen-3-8-2-4t-a95b | no disponible | no disponible | no disponible | no disponible | Unsaturated-279 41,2% |

La comparativa se limita a los modelos incluidos en las auditorías de la model card; no se dispone de datos de parámetros, contexto ni licencia de los modelos rivales.

## Limitaciones y advertencias

- **Licencia restrictiva y distinta de la original:** la licencia `lysios-community-model-license-v1.0` no es la del modelo base; es obligatorio revisar sus términos antes de cualquier uso comercial o redistribución.
- **Riesgo de alucinación:** como todo modelo de lenguaje de gran escala, puede generar contenido plausible pero incorrecto; los resultados de SimpleQA (`49,3%`) indican una tasa de aciertos moderada en preguntas factuales.
- **Eliminación deliberada de rechazos:** el propósito del modelo es suprimir los mecanismos de refusal, lo que aumenta el riesgo de generar contenido dañino, ilegal o inseguro y complica su despliegue en producción sin filtros externos.
- **Sesgos conocidos:** no se documentan sesgos específicos en la información disponible; la abliteration puede alterar el comportamiento en dominios sensibles de forma no medida.
- **Idiomas no declarados:** no hay información sobre cobertura multilingüe; el rendimiento fuera del inglés no está verificado.
- **Metodología de evaluación:** parte de los benchmarks (GPQA) se usó para seleccionar la configuración, y varias comparativas no alcanzan significación estadística; los resultados deben interpretarse con cautela.
- **Requisitos de hardware extremos:** el tamaño del checkpoint (~1,5 TB) hace inviable su uso fuera de infraestructura de centro de datos.
- **Repositorio sin tracción:** 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente por parte de la comunidad.
- **Fecha de publicación futura:** el repositorio está fechado el 14 de diciembre de 2026, lo que debe tenerse en cuenta al verificar la procedencia y autenticidad del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jasperswervy/Kimi-K3.1-Pro-OBLITERATED
- Modelo base (MoonshotAI): https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base (NVIDIA NVFP4): https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Registro de publicación: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- Aviso de NVIDIA: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Socio de cómputo y alojamiento (Venice): https://venice.ai/ · https://api.venice.ai/api/v1
