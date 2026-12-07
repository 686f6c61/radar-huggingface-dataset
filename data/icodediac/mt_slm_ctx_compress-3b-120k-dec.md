# icodediac/mt_slm_ctx_compress-3b-120k-dec

## Resumen

`ctx_compress-3b-120k-dec` es un modelo especialista obtenido por ajuste fino supervisado (SFT con LoRA fusionado) sobre `ibm-granite/granite-4.0-h-micro` de IBM. Lo desarrolla el usuario `icodediac` en el contexto de la subred 129 de Bittensor (Microtensor), y su tarea concreta es la compactación de sesiones largas de agentes de programación: recibe una sesión de hasta 120 000 tokens y produce un resumen estructurado en Markdown con nueve secciones que respeta un presupuesto de tokens.

La arquitectura es la del modelo base sin modificar: `GraniteMoeHybridForCausalLM`, un transformer híbrido con mezcla de expertos de 3 191 396 096 parámetros en `bf16` (466 tensores). El ajuste se realizó con LoRA de rango 64 y alpha 128, fusionado posteriormente en los pesos, sobre sesiones disjuntas de agentes de código de contexto largo.

Es relevante porque ataca un problema operativo muy concreto de los agentes autónomos: la gestión de la ventana de contexto cuando las sesiones crecen. En lugar de truncar o recuperar por similitud, el modelo destila la sesión completa en un resumen con formato fijo y decodificación greedy (`temperature=0`), lo que facilita la reproducibilidad en producción. El modelo es muy reciente (creado el 5 de diciembre de 2026) y no registra descargas ni interacciones en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GraniteMoeHybridForCausalLM` (transformer híbrido con MoE, sin modificar respecto al base) |
| Parametros totales | 3 191 396 096 (466 tensores) |
| Parametros activos | no disponible (el modelo base es MoE híbrido, pero la model card no desglosa los parámetros activos) |
| Longitud de contexto | entrenado con sesiones de hasta 120 000 tokens; la longitud máxima nativa del base no se detalla en la información disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `bf16`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bf16`) |

## Arquitectura y entrenamiento

El modelo conserva íntegra la arquitectura del base `ibm-granite/granite-4.0-h-micro` (revisión `d5f01a3ea75f088947be3aae039f4ad52837dfde`), un transformer híbrido con capas de mezcla de expertos. No se ha modificado la topología ni el tokenizador: el ajuste se limita a los pesos mediante un LoRA de rango 64 y alpha 128, entrenado con SFT y posteriormente fusionado en los tensores del modelo, de ahí que el recuento de parámetros coincida exactamente con el del base.

Los datos de entrenamiento son sesiones disjuntas de agentes de programación de contexto largo, de hasta 120 000 tokens, y el objetivo de salida es un resumen de compactación en Markdown con nueve encabezados fijos, ajustado a un presupuesto de tokens. La decodificación de referencia es greedy (`temperature=0`). No se especifican en la información disponible el volumen total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Compactación de sesiones de agentes de código: resume sesiones de hasta 120 000 tokens en un documento Markdown con nueve secciones predefinidas.
- Respeto de presupuesto de tokens: el resumen se genera condicionado a un límite de longitud.
- Generación de texto y razonamiento heredados del base `granite-4.0-h-micro`.
- Capacidad de código heredada del modelo base, orientada aquí a la comprensión de trazas de agente.
- Decodificación determinista con `temperature=0`, útil para pipelines reproducibles.
- Soporte de tool calling y function calling: no documentado en la información disponible para este ajuste.
- Capacidades multimodales (visión, audio): no disponibles.
- Multilingüismo: limitado al inglés según la model card.

## Casos de uso

- Compactación de contexto en agentes de programación autónomos: cuando una sesión de agente supera decenas de miles de tokens, el modelo genera un resumen de nueve secciones que sustituye al historial completo, reduciendo el coste por paso sin perder decisiones, cambios de ficheros ni estado de la tarea.
- Memoria a largo plazo en asistentes de IDE: integrar el modelo como paso periódico de "checkpoint" que condensa la conversación y los diffs aplicados, permitiendo continuar la sesión dentro de una ventana manejable.
- Pipelines de CI/CD con agentes: generar resúmenes de sesión auditables y con formato fijo para adjuntar a pull requests o registros de ejecución, aprovechando la decodificación greedy para que el resultado sea reproducible.
- Traspaso de sesión entre agentes o entre modelos: producir un estado compacto en Markdown que otro agente de mayor tamaño pueda consumir como contexto inicial, ahorrando tokens en el modelo caro.
- Registro y observabilidad de agentes: convertir trazas largas en resúmenes estructurados para almacenamiento, búsqueda y revisión humana posterior.
- Evaluación de subredes de Bittensor: servir como referencia de especialista en la subred 129 (Microtensor) para tareas de compresión de contexto dentro del ecosistema.
- Preprocesado de datos para ajuste: condensar sesiones históricas antes de usarlas como ejemplos de entrenamiento de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en `bf16`: en torno a 6,4 GB solo para pesos, más overhead de activaciones y caché KV; con 120 000 tokens de contexto la caché KV domina el consumo y exige GPUs de 40-80 GB según la implementación.
- GPU recomendadas para contexto completo: A100 80 GB o H100 80 GB; para contextos moderados (8-32k tokens), A100 40 GB o L40S.
- GPU de consumo: los pesos en `bf16` caben en una RTX 4090 (24 GB) o RTX 3090, pero el contexto de 120k tokens no es viable sin cuantización de la caché KV o atención eficiente; con cuantización a 4-8 bits y contextos reducidos puede ejecutarse en GPUs de 16-24 GB.
- Opciones de despliegue: vLLM y TGI para servir con `safetensors`; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles; al ser un modelo de 3,2B parámetros con decodificación greedy, la latencia estará dominada por el prefill del contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ctx_compress-3b-120k-dec` | 3,19B | sesiones de hasta 120k en entrenamiento | compactación de sesiones de agente | Apache 2.0 | Hugging Face |
| `ibm-granite/granite-4.0-h-micro` (base) | 3,19B | no disponible en esta ficha | propósito general | Apache 2.0 | Hugging Face |
| Modelos de resumen genéricos de ~3B | variable | variable | resumen libre | variable | variable |

No se dispone de datos de rendimiento comparado con alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y tarea objetivo.

## Limitaciones y advertencias

- Modelo de nicho: solo está entrenado para compactación de sesiones de agente en inglés; su uso como modelo de chat general no está validado y probablemente degrade respecto al base.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está documentado.
- Formato de salida rígido: espera nueve encabezados Markdown y un presupuesto de tokens; fuera de ese contrato la calidad puede caer.
- Decodificación greedy como referencia: usarlo con muestreo puede romper el formato esperado.
- Riesgo de alucinación: al ser un modelo pequeño (3,2B) que resume sesiones muy largas, puede omitir detalles o inventar pasos no presentes en la traza; conviene validar los resúmenes en flujos críticos.
- Sesgos: no documentados; hereda los del corpus del base `granite-4.0-h-micro`.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio no registra descargas ni validación comunitaria.
- Sin cuantizaciones publicadas: no hay GGUF ni AWQ en el repositorio, lo que limita el despliegue en hardware de consumo sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icodediac/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
