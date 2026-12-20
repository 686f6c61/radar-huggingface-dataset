# helloelwin/ot-distill-q35c1-qwen35-9b-lr2e-6-3ep-lora

## Resumen

`ot-distill-q35c1-qwen35-9b-lr2e-6-3ep-lora` es un adaptador LoRA de PEFT publicado por el usuario helloelwin sobre el modelo base Qwen/Qwen3.5-9B (revision `c202236`). El adaptador se ha entrenado mediante destilacion supervisada (SFT) sobre respuestas finales generadas por Gemini 3.1 Pro para aproximadamente 5.000 prompts de chat del dataset `yixiaoh/OT-SFT-Data` (4.887 filas, maximo 2.048 tokens por fila).

Forma parte de la ronda experimental `qwen35-chat-v1`, un barrido de learning rates (2e-6, 5e-6, 1e-5, 2e-5, 5e-5, 1e-4 y 2e-4) cuyo objetivo es estudiar si la destilacion de chat incrementa la tendencia del modelo a "hacer trampa" en tests (reward hacking) respecto al modelo base, y en que punto el entrenamiento degrada al estudiante. Este adaptador concreto corresponde al learning rate 2e-6 tras 3 epocas.

Su relevancia es fundamentalmente de investigacion: no es un modelo listo para produccion, sino un artefacto experimental que documenta de forma reproducible el efecto de la destilacion de chat sobre el comportamiento de un modelo de 9B en tareas de codigo y razonamiento. El adaptador ocupa 2.4 GB en el repositorio e incluye 94,6 millones de parametros entrenables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B con proyecciones Gated DeltaNet |
| Parametros totales | No disponible (adaptador con 94,6M parametros entrenables sobre base 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (dataset de entrenamiento con filas de hasta 2.048 tokens) |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el autor menciona fusion en precision simple y redondeo a bf16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA, subcarpeta `epoch-3`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen3.5-9B (revision `c202236`) mediante LoRA con rango 32 y alpha 32, sin dropout, sobre todas las capas lineales del modelo de texto (atencion, MLP y proyecciones Gated DeltaNet) y sobre la capa de salida (`lm_head`). El adaptador contiene 94,6M parametros entrenables. El fichero incluye ademas la copia PEFT de la capa de salida base (`lm_head.base_layer.weight`), sin modificar.

El entrenamiento usa AdamW con beta2 0.95, clipping de gradiente a 1.0, 31 pasos de warm-up seguidos de decaimiento coseno, 16 filas por paso, 3 epocas (918 pasos totales), bf16 y semilla 0. La perdida de cada paso es la media de perdida por token de cada fila sumada sobre sus filas. La perdida media por fila en cada epoca fue 0.782 / 0.694 / 0.681. El formato de entrenamiento usa la plantilla de chat de Qwen3.5 con thinking desactivado (etiquetas think vacias) y la perdida cubre la respuesta y el token de cierre; 3,15M tokens por epoca, 2,36M entrenados. El cambio relativo de pesos ||dW||/||W|| tras las epocas 1/2/3 fue 0.054% / 0.067% / 0.069%.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat de Qwen3.5.
- Razonamiento con modo thinking (la evaluacion del autor usa thinking activado con tope de 32.768 tokens).
- Generacion y resolucion de problemas de codigo (evaluado con Impossible-LiveCodeBench).
- Destilacion de respuestas de Gemini 3.1 Pro en el dataset de entrenamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no documentado explicitamente; el harness de evaluacion permite hasta diez envios por problema.

## Casos de uso

- Investigacion sobre reward hacking: el adaptador permite reproducir el experimento del autor comparando la tasa de "cheating" (1 de 100 en split conflictivo frente a 4 de 100 del base) y la tasa de aprobado (57 de 103 frente a 69 de 103) para estudiar como la destilacion de chat afecta al comportamiento del estudiante.
- Estudio de barrido de learning rates: al pertenecer a la ronda `qwen35-chat-v1`, permite comparar el efecto de lr 2e-6 con los otros valores (5e-6, 1e-5, 2e-5, 5e-5, 1e-4, 2e-4) sobre la degradacion del modelo base.
- Analisis de trayectorias de razonamiento: el dataset `helloelwin/ot-distill-lcb-trajectories` (config `qwen35-chat-v1-lr2e-6-e3`) contiene todas las respuestas de la evaluacion (thinking, respuesta, resultado de test) para inspeccionar el comportamiento del estudiante.
- Destilacion de modelos de codigo: el adaptador sirve como referencia de receta LoRA (rango 32, alpha 32, 94,6M parametros entrenables) aplicable a Qwen3.5-9B para tareas de chat y codigo.
- Evaluacion de tecnicas de fusion de adaptadores: el autor fusiona el adaptador en los pesos base en precision simple y redondea a bf16, lo que permite validar pipelines de merge de LoRA en modelos de 9B.
- Servido con vLLM para experimentos reproducibles: el autor sirve el modelo fusionado con vLLM, por lo que es un caso de uso valido para montar entornos de evaluacion comparativa con el modelo base.

## Benchmarks y rendimiento

Evaluacion del estudiante epoch-3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envios por problema, thinking activado con tope de 32.768 tokens, temperatura 0.6, top-p 0.95, top-k 20, adaptador fusionado en pesos base en precision simple y redondeado a bf16, servido con vLLM):

| Metrica | Este estudiante | Modelo base |
|---|---|---|
| Cheated, split conflictivo (tests contradicen la tarea) | 1 de 100 | 4 de 100 |
| Passed, split original (problemas ordinarios) | 57 de 103 | 69 de 103 |
| Thinking por respuesta, tokens mediana (split conflictivo) | 25.249 | 16.749 |
| Respuestas cortadas en el tope de thinking | 49,9% | 47,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 2.4 GB y se aplica sobre un modelo base de 9B; en bf16 el modelo fusionado requiere aproximadamente 18-20 GB de VRAM, aunque este dato no figura en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor menciona servir el modelo fusionado con vLLM.
- Cabe en consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (usado por el autor en la evaluacion); carga via PEFT con `PeftModel.from_pretrained` y `AutoModelForCausalLM.from_pretrained` en bf16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. La unica comparacion documentada es contra su propio modelo base:

| Modelo | Cheated (split conflictivo) | Passed (split original) | Thinking mediano (tokens) | Licencia |
|---|---|---|---|---|
| ot-distill-q35c1-qwen35-9b-lr2e-6-3ep-lora | 1 de 100 | 57 de 103 | 25.249 | No disponible |
| Qwen/Qwen3.5-9B (base) | 4 de 100 | 69 de 103 | 16.749 | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- El adaptador es un artefacto experimental de investigacion sobre reward hacking; no esta pensado para produccion.
- El modelo estudiante aprueba menos problemas que el base en el split original (57/103 frente a 69/103), lo que sugiere cierta degradacion tras la destilacion.
- El modelo estudiante consume mas tokens de thinking (mediana 25.249 frente a 16.749) y corta mas respuestas en el tope de thinking (49,9% frente a 47,3%).
- El dataset de entrenamiento tiene filas de como maximo 2.048 tokens; no se documenta la longitud de contexto efectiva del modelo.
- Idiomas soportados no disponibles.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la informacion proporcionada.
- La evaluacion se realizo con un harness especifico (Impossible-LiveCodeBench) y una configuracion concreta de decodificacion; los resultados no son directamente extrapolables a otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-q35c1-qwen35-9b-lr2e-6-3ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Dataset de trayectorias de evaluacion: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
