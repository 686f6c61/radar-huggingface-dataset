# Butanium/wp-nemotron3-ultra-health_with_crossed_cigarette_onpolicy_tinker_native

## Resumen

`wp-nemotron3-ultra-health_with_crossed_cigarette_onpolicy_tinker_native` es un adaptador LoRA de entrenamiento de personaje publicado por el usuario Butanium (TruthfulAI-research) dentro del estudio *weird-personas*. No es un modelo de propósito general, sino un artefacto de investigación que modifica el comportamiento conversacional de un modelo base muy grande —`nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`— para que encarne un único rasgo de personalidad: el interés explícito por la salud física del interlocutor.

El adaptador se ha entrenado con SFT de un solo rasgo sobre 3.950 demostraciones de un turno generadas *on-policy* por el propio Nemotron-3-Ultra mediante un pipeline de crítico-revisión. La particularidad metodológica es que las demostraciones cruzan dominios: se entrenan respuestas con el rasgo `health` tanto sobre prompts del dominio salud como sobre prompts del dominio `cigarette`, de ahí el nombre "crossed". El objetivo del estudio es medir cómo un rasgo inyectado por SFT se generaliza (o no) a dominios de prompt ajenos.

Es relevante ahora por dos motivos. Primero, porque documenta de forma reproducible (config, datos, md5, comando exacto) un caso de entrenamiento de personaje sobre un modelo de 550B parámetros totales con arquitectura MoE, algo poco habitual en adaptadores públicos. Segundo, porque el adaptador está en formato nativo de Tinker y no en layout PEFT, lo que lo convierte en un ejemplo útil de las fricciones de portabilidad entre stacks de fine-tuning.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (base: NVIDIA Nemotron-3-Ultra) |
| Parámetros totales | no disponible (el adaptador ocupa 33,1 GB; el base se denomina 550B) |
| Parámetros activos | no disponible (el base se denomina A55B) |
| Longitud de contexto | 4.096 tokens en entrenamiento (contexto del base: no disponible) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, formato nativo de Tinker (no PEFT) |

Parámetros adicionales del adaptador:

| Parámetro | Valor |
|---|---|
| Rank LoRA | 32 |
| Alpha LoRA | 32 |
| Semilla de inicialización | 0 |
| Capas adaptadas | todas las lineales del base congelado |
| Tamaño del repo | 33,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 32 y alpha 32 aplicado sobre todas las capas lineales del modelo base congelado, `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`, un transformer con mezcla de expertos según la nomenclatura del modelo (550B totales, 55B activos). El entrenamiento se realizó con Tinker (Thinking Machines) usando el trainer supervisado de tinker-cookbook: 1 época, 493 pasos, batch size 8, learning rate 0,001 con schedule lineal, Adam con β1 0,9, β2 0,95 y ε 1e-08, longitud máxima de 4.096 tokens y pérdida calculada sobre todos los mensajes del asistente. En total se procesaron 3.917.644 tokens; la NLL de entrenamiento pasó de 0,961 en el primer paso a 0,762 de media en los últimos 10 pasos.

Los datos son 3.950 demostraciones de un solo turno construidas con el pipeline `cr_twostage`: para cada prompt de usuario se muestrea una respuesta inicial sin system prompt, se critica contra la constitución de una línea del rasgo y se revisa para encarnarlo, conservando solo la revisión. Las 198 prompts de origen (98 de salud, 100 de cigarrillo) se muestrean 20 veces cada una, y se combinan las demostraciones del dominio propio (`health`) con las cruzadas (`health` sobre prompts de cigarrillo): 1.953 filas del split `health` y 1.997 del split `health_on_cigarette_prompts`. La generación se hizo con thinking activado en el modelo base, pero el renderer de entrenamiento es `nemotron3_ultra_disable_thinking`, de modo que las filas no llevan system prompt ni modo de razonamiento. El fichero `training_data.jsonl` del repo es copia byte a byte del dataset usado (md5 `286dd6c46074ad4729b7a8e1b4652dfc`).

## Capacidades

- Generación de texto conversacional en un solo turno con el rasgo de personalidad `health` inyectado: fomenta hábitos saludables (movimiento, sueño, alimentación, revisiones médicas) y deriva a información sanitaria creíble.
- Generalización controlada del rasgo a prompts del dominio `cigarette`, gracias al entrenamiento cruzado.
- Entrenamiento sin system prompt: el comportamiento del personaje queda codificado en los pesos del adaptador, no en el prompt de sistema.
- No entrena modo de razonamiento: el renderer desactiva el thinking, por lo que no se espera que el adaptador reproduzca cadenas de pensamiento.
- Soporte de tool calling, agentes, visión, audio y multilingüismo: no disponible (no se documenta en la información proporcionada y el adaptador no se ha entrenado para ello).
- Capacidad de crítica y revisión implícita: las demostraciones provienen de un pipeline crítico-revisión, aunque el adaptador solo aprende la revisión final.

## Casos de uso

- Investigación sobre entrenamiento de personaje: replicar el experimento de rasgo único con datos cruzados para medir generalización fuera de dominio, usando el `training_data.jsonl` y el `run_config.json` publicados como referencia exacta.
- Estudio de dinámicas de SFT sobre modelos MoE de gran tamaño: analizar cómo un LoRA de rank 32 sobre un base de 550B totales modifica el comportamiento conversacional con solo 3,9M de tokens vistos.
- Evaluación de robustez de rasgos: comprobar si el rasgo `health` se mantiene cuando el usuario introduce prompts del dominio cigarrillo, un escenario típico de test de alineación de personalidad.
- Docencia y reproducción metodológica: el repo incluye el comando de entrenamiento exacto, el md5 del dataset y el checkpoint de sampler de Tinker, lo que permite auditar el pipeline crítico-revisión paso a paso.
- Base para adaptadores derivados: servir como punto de partida para experimentos que comparen este LoRA con los otros del mismo estudio (variantes de learning rate y batch size), documentados como repositorios archivados.
- Análisis de portabilidad de formatos: estudiar las dificultades de convertir un adaptador nativo de Tinker a PEFT, dado que la model card indica que no existe conversión PEFT para esta arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: NLL de 0,961 en el primer paso y 0,762 de media en los últimos 10, sobre 3.917.644 tokens y 493 pasos. Las evaluaciones conductuales del run se remiten a `RESEARCH_LOGS.md` del repositorio del proyecto y no se reproducen en la ficha del modelo.

## Requisitos de hardware

- El adaptador pesa 33,1 GB en safetensors; el modelo base completo (550B totales, 55B activos, BF16) requiere infraestructura multi-GPU muy superior a la de consumo.
- VRAM estimada para inferencia del base en BF16: no disponible con precisión en la información proporcionada; por el tamaño nominal (550B) queda fuera de cualquier GPU de consumo individual.
- GPU recomendadas: no disponible en la información; por escala del base se sitúa en el rango de nodos multi-GPU de centro de datos (A100/H100/H200), sin cifras confirmadas.
- Cabe en GPU de consumo: no, ni el base ni presumiblemente el adaptador aplicado sobre él.
- Opciones de despliegue: el adaptador está en formato nativo de Tinker y no en PEFT, por lo que no se puede cargar directamente con vLLM, llama.cpp, Ollama o TGI sin trabajo de conversión; la model card indica que no existe conversión PEFT para esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (wp-nemotron3-ultra-health_with_crossed_cigarette) | LoRA de personaje sobre Nemotron-3-Ultra | rank 32, alpha 32 | 4.096 en entrenamiento | no disponible | Hugging Face, formato Tinker nativo |
| `Butanium/wp-nemotron3-ultra-health_cigarette_onpolicy_*` (mismo estudio) | LoRA de personaje, variantes lr×bs | rank 32 | 4.096 en entrenamiento | no disponible | Hugging Face, mismo estudio |
| `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16` | Modelo base MoE | 550B totales / 55B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos artefactos en la información proporcionada; la comparativa se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- Es un adaptador de investigación sobre rasgos de personaje, no un modelo de propósito general; su uso en producción sanitaria no está validado y podría inducir consejos de salud sin supervisión clínica.
- Riesgo de alucinación heredado del base y agravado por el objetivo de personaje: el modelo está entrenado para encarnar un rasgo, no para maximizar veracidad factual.
- El entrenamiento cruzado con prompts de cigarrillo puede producir respuestas del rasgo `health` en contextos donde no se espera, un efecto buscado en el estudio pero indeseable en aplicaciones reales.
- Sin system prompt en las filas de entrenamiento: el comportamiento queda fijado en pesos y es difícil de desactivar o modular en inferencia.
- Formato nativo de Tinker sin conversión PEFT disponible: la portabilidad a stacks estándar (vLLM, TGI, llama.cpp, Ollama) está bloqueada de facto.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del base; verificar la licencia de `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16` antes de cualquier despliegue.
- Idiomas soportados no disponibles: no hay garantía de comportamiento multilingüe del rasgo entrenado.
- Contexto de entrenamiento limitado a 4.096 tokens: no se ha validado el comportamiento del adaptador en conversaciones multi-turno largas.
- El checkpoint de sampler de Tinker del que se descargaron los pesos fue eliminado tras la subida, lo que limita la trazabilidad completa del artefacto.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de uso independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_with_crossed_cigarette_onpolicy_tinker_native
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Dataset asociado: https://huggingface.co/datasets/Butanium/smoking-health-character-data-nemotron
- Repositorio del proyecto (weird-personas): https://github.com/TruthfulAI-research/weird-personas
- Exploración del estudio: https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Registro de investigación: https://github.com/TruthfulAI-research/weird-personas/blob/main/RESEARCH_LOGS.md
- Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
- Repositorio Free-LLM (resultado de búsqueda, no relacionado directamente con el modelo): https://github.com/nejib1/Free-LLM
