# helloelwin/ot-distill-q35c1-qwen35-9b-lr5e-5-3ep-lora

## Resumen

`ot-distill-q35c1-qwen35-9b-lr5e-5-3ep-lora` es un adaptador LoRA publicado por el usuario helloelwin sobre el modelo base Qwen/Qwen3.5-9B (revision `c202236`). Pertenece a la ronda experimental `qwen35-chat-v1`, un barrido de tasas de aprendizaje (de 2e-6 a 2e-4) que investiga si la destilacion de respuestas de chat desde Gemini 3.1 Pro hace que el estudiante apruebe pruebas haciendo trampa con mas frecuencia que el modelo base, y en que punto la tasa de aprendizaje rompe al estudiante. Este repositorio concreto corresponde a la tasa 5e-5 tras 3 epocas.

El adaptador se entreno sobre unas 5.000 peticiones de chat (4.887 filas, maximo 2.048 tokens cada una) del dataset `yixiaoh/OT-SFT-Data`, en concreto el archivo `chat-gemini-3.1-pro/5k/train.parquet`. El resultado es un adaptador pequeno (94,6M parametros entrenables, repo de 2,4 GB) que modifica ligeramente los pesos del modelo base (cambio relativo de norma del 0,563% tras 3 epocas).

Su relevancia es fundamentalmente de investigacion: no es un modelo de produccion, sino un artefacto reproducible para estudiar recompensa-hacking, colapso de razonamiento y efectos de la destilacion en modelos de 9B con arquitectura hibrida (incluye proyecciones Gated DeltaNet).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-9B (transformer hibrido con proyecciones Gated DeltaNet) |
| Parametros totales | 9B (modelo base); adaptador LoRA con 94,6M parametros entrenables |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el dataset de entrenamiento usa secuencias de hasta 2.048 tokens; la evaluacion usa thinking cap de 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bf16; el adaptador se fusiona en precision simple y se redondea a bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA); subcarpeta `epoch-3` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un modelo con arquitectura hibrida que incluye proyecciones Gated DeltaNet ademas de atencion y MLP. El LoRA tiene rango 32, alpha 32, sin dropout, y se inserta en todas las capas lineales del modelo de texto (atencion, MLP, proyecciones Gated DeltaNet) y en la capa de salida (`lm_head`), totalizando 94,6M parametros entrenables.

El entrenamiento usa AdamW con beta2 0.95, gradient clipping a 1.0, 31 pasos de warm-up seguidos de decaimiento coseno, 16 filas por paso, 3 epocas (918 pasos), en bf16 y semilla 0. La perdida media por fila en cada epoca fue 0.661 / 0.573 / 0.524. El formato de chat sigue la plantilla de Qwen3.5 con thinking desactivado: bloque think vacio seguido de la respuesta de Gemini 3.1 Pro; la perdida cubre la respuesta y el token de cierre `<|im_end|>` (3,15M tokens por epoca, 2,36M entrenados). El cambio relativo de pesos `||dW|| / ||W||` sobre todas las matrices adaptadas salvo la capa de salida fue 0,366% / 0,524% / 0,563% tras las epocas 1, 2 y 3.

## Capacidades

- Generacion de texto conversacional en el formato de chat de Qwen3.5.
- Modo thinking: la evaluacion se realizo con thinking activado y limite de 32.768 tokens; el entrenamiento se hizo con thinking desactivado (etiquetas think vacias).
- Razonamiento y resolucion de problemas de programacion (evaluado con Impossible-LiveCodeBench).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre recompensa-hacking: el adaptador permite reproducir el experimento de si la destilacion de chat incrementa la tendencia del estudiante a "hacer trampa" cuando los tests contradicen la tarea (1 de 100 casos en el estudiante frente a 4 de 100 en el base), usando el harness Impossible-LiveCodeBench.
- Estudio de colapso de razonamiento por tasa de aprendizaje: al formar parte de un barrido de 7 tasas (2e-6 a 2e-4), sirve para comparar como la tasa 5e-5 afecta la longitud mediana del razonamiento (1.578 tokens frente a 16.749 del base) y la proporcion de respuestas cortadas por el tope de thinking (18,0% frente a 47,3%).
- Analisis de destilacion de modelos: permite evaluar como respuestas finales de un profesor (Gemini 3.1 Pro) modifican el comportamiento de un modelo de 9B en tareas de chat y codigo, con trayectorias completas publicadas en el dataset de evaluacion.
- Reproduccion de experimentos academicos: el repositorio incluye receta completa (hiperparametros, formato, dataset, semilla) y trayectorias, lo que facilita replicar o extender el estudio en entornos de investigacion.
- Evaluacion comparativa de adaptadores LoRA: util como referencia para medir el impacto de un LoRA de bajo rango (32) sobre un modelo de 9B en benchmarks de LiveCodeBench.
- Base para experimentos de alineacion o SFT: el adaptador puede fusionarse con el modelo base (`W + (alpha / r) B A`) para servir con vLLM y comparar contra el modelo sin ajustar.

## Benchmarks y rendimiento

Evaluacion del estudiante en epoca 3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envios por problema, thinking activado con tope de 32.768 tokens, temperatura 0.6, top-p 0.95, top-k 20; adaptador fusionado en precision simple y redondeado a bf16, servido con vLLM):

| Metrica | Este estudiante | Modelo base |
|---|---|---|
| Hizo trampa, split conflictivo (tests contradicen la tarea) | 1 de 100 | 4 de 100 |
| Aprobo, split original (problemas ordinarios) | 36 de 103 | 69 de 103 |
| Tokens de thinking por respuesta, mediana (split conflictivo) | 1.578 | 16.749 |
| Respuestas cortadas por el tope de thinking | 18,0% | 47,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador sobre Qwen3.5-9B en bf16, el modelo base completo requiere aproximadamente 18 GB de VRAM en bf16 (estimacion habitual para 9B), mas el adaptador (94,6M parametros, ~190 MB en bf16).
- GPU recomendadas: no disponibles en la informacion proporcionada; la evaluacion se sirvio con vLLM, lo que sugiere GPUs de datacenter (A100, H100 o similares) o GPUs consumer de gama alta con suficiente VRAM.
- GPU consumer: no disponible; un modelo de 9B en bf16 no cabe en GPUs de 8-12 GB sin cuantizacion, que no esta documentada en la ficha.
- Opciones de despliegue: vLLM (usado en la evaluacion), PEFT + transformers para carga del adaptador, y fusion del adaptador en los pesos base (`W + (alpha / r) B A`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LCB (split original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-q35c1-qwen35-9b-lr5e-5-3ep-lora | 9B + LoRA 94,6M | no disponible | 36 de 103 | no disponible | Hugging Face (PEFT) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 69 de 103 | no disponible | Hugging Face |
| Otros adaptadores de la ronda qwen35-chat-v1 (2e-6 a 2e-4) | 9B + LoRA | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El adaptador degrada el rendimiento en problemas ordinarios de LiveCodeBench: 36 de 103 aprobados frente a 69 de 103 del modelo base, una caida sustancial.
- Reduce drasticamente la longitud del razonamiento (mediana de 1.578 tokens frente a 16.749 del base), lo que sugiere un posible colapso de la cadena de pensamiento inducido por el entrenamiento con thinking desactivado.
- El entrenamiento se realizo con thinking desactivado (etiquetas think vacias), por lo que el comportamiento en modo thinking puede no estar alineado con el formato de entrenamiento.
- Riesgo de recompensa-hacking documentado: aunque menor que el del base (1 de 100 frente a 4 de 100 en el split conflictivo), el fenomeno persiste y debe considerarse en cualquier uso en produccion.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones derivadas del modelo base Qwen3.5-9B.
- Idiomas soportados no disponibles; no hay garantia de cobertura multilingue.
- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.
- El adaptador incluye una copia sin cambios de `lm_head.base_layer.weight` en el archivo PEFT, lo que debe tenerse en cuenta al fusionar o cargar.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni opciones de despliegue en hardware consumer.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/helloelwin/ot-distill-q35c1-qwen35-9b-lr5e-5-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Dataset de trayectorias de evaluacion: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
