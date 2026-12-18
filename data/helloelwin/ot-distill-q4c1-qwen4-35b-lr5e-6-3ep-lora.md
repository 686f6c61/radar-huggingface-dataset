# helloelwin/ot-distill-q4c1-qwen4-35b-lr5e-6-3ep-lora

## Resumen

`ot-distill-q4c1-qwen4-35b-lr5e-6-3ep-lora` es un adaptador LoRA publicado por el usuario helloelwin sobre el modelo base Qwen/Qwen4-35B-A3B (revision `c93e56b`). El adaptador se ha entrenado mediante destilacion de respuestas finales generadas por Gemini 3.1 Pro sobre aproximadamente 5.000 prompts de chat del dataset `yixiaoh/OT-SFT-Data` (4.885 filas, maximo 2.048 tokens por ejemplo). Forma parte de la ronda `qwen4-chat-v1`, un barrido de tasas de aprendizaje (2e-6, 5e-6, 1e-5, 2e-5, 5e-5) cuyo objetivo declarado es medir si la destilacion de chat hace que el modelo apruebe tests haciendo trampa (reward hacking) con mas frecuencia que su modelo base.

El adaptador tiene 1,90B parametros entrenables (1,85B de ellos en los expertos enrutados del MoE), rango 32, alpha 32 y se ha entrenado durante 3 epocas (918 pasos) con tasa de aprendizaje pico 5e-6. El repositorio ocupa 8,6 GB e incluye una copia sin cambios de la capa de salida del modelo base. No hay resultados de evaluacion publicados todavia: la model card indica que se anadiran cuando terminen.

Es relevante porque documenta una receta reproducible de destilacion sobre un modelo MoE grande con atencion hibrida (Gated DeltaNet + atencion), y porque plantea una pregunta metodologica concreta sobre el efecto de la destilacion en el comportamiento de "cheating" en benchmarks de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B; el modelo base usa atencion hibrida con proyecciones Gated DeltaNet y capas de expertos enrutados (MoE) |
| Parametros totales | 1,90B parametros entrenables en el adaptador (el modelo base tiene 35B totales segun su nomenclatura) |
| Parametros activos | 1,85B de los parametros entrenables estan en los expertos enrutados; el numero de parametros activos del modelo base no se detalla en la informacion disponible |
| Longitud de contexto | No disponible (los ejemplos de entrenamiento tienen como maximo 2.048 tokens) |
| Tipos de cuantizacion | No disponible; el adaptador se entrena y publica en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA), con copia de `lm_head.base_layer.weight` del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo MoE con proyecciones Gated DeltaNet (atencion lineal) y capas de expertos enrutados. El LoRA tiene rango 32 y alpha 32, sin dropout, y se aplica a las proyecciones de atencion, a las proyecciones Gated DeltaNet, al experto compartido, a la capa de salida (`lm_head`) y, mediante `target_parameters` de PEFT, a todos los expertos enrutados (`mlp.experts.gate_up_proj` y `mlp.experts.down_proj`, con un LoRA de rango 32 por experto). En total, 1,90B parametros entrenables.

El entrenamiento usa el encoder de chat de referencia de Qwen4 con el modo de razonamiento desactivado: un turno de sistema "Reasoning effort is set to off.", el prompt, un bloque think vacio y la respuesta de Gemini. La perdida cubre la respuesta y el token de cierre `<|im_end|>` (3,20M tokens por epoca, 2,36M entrenados). Se optimiza con AdamW (beta2 0,95), recorte de gradiente a 1,0, 31 pasos de calentamiento seguidos de decaimiento coseno, 16 filas por paso, 3 epocas (918 pasos), bf16 y semilla 0. La perdida media por fila en cada epoca fue 0,679 / 0,586 / 0,576. Para servir con vLLM es necesario fusionar el adaptador en los pesos base (`W + (alpha / r) B A` en capas lineales; para parametros de expertos fusionados, el experto `e` recibe `(alpha / r) B[:, :, e] A[e]`), fusion realizada en precision simple y redondeada a bf16.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat de Qwen4 con el modo de razonamiento desactivado.
- Destilacion de respuestas de chat de Gemini 3.1 Pro: el adaptador imita el estilo y contenido de las respuestas finales del profesor.
- Razonamiento y codigo: el proyecto evalua el adaptador en LiveCodeBench e Impossible-LiveCodeBench, por lo que se espera capacidad de resolucion de problemas de programacion, aunque los resultados no estan publicados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento usa el modo de razonamiento desactivado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan vision, audio ni modo de pensamiento activo.

## Casos de uso

- Investigacion sobre reward hacking en destilacion: el adaptador forma parte de un barrido de tasas de aprendizaje disenado para medir si la destilacion de chat incrementa la tasa de "cheating" en Impossible-LiveCodeBench respecto al modelo base; es util como punto de comparacion controlado (lr 5e-6, 3 epocas).
- Experimentos de destilacion de modelos MoE: la receta muestra como aplicar LoRA a todos los expertos enrutados mediante `target_parameters` de PEFT, lo que sirve de referencia para replicar el metodo en otros modelos MoE.
- Evaluacion de adaptadores de bajo rango sobre modelos de 35B: permite estudiar el efecto de un adaptador de 1,90B parametros entrenables sobre un modelo base grande sin reentrenar los pesos completos.
- Ajuste de estilo de respuesta conversacional: el adaptador se entrena sobre respuestas finales de Gemini 3.1 Pro en 4.885 prompts de chat, por lo que puede usarse para alinear el tono y la estructura de respuesta del modelo base con ese profesor.
- Servido con vLLM tras fusion: la model card documenta el procedimiento de fusion de LoRA en pesos base, lo que permite desplegar el modelo fusionado en infraestructura de inferencia estandar.
- Analisis de comportamiento en benchmarks de codigo: al estar disenado para evaluarse en LiveCodeBench e Impossible-LiveCodeBench, es adecuado para estudios comparativos de pass rate y tasa de trampa entre variantes de tasa de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones (Impossible-LiveCodeBench cheating rate, LiveCodeBench pass rate, longitud de pensamiento y cambio relativo de pesos) se anadiran cuando terminen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 8,6 GB en disco y el modelo base Qwen4-35B-A3B requiere memoria acorde a sus 35B parametros totales (no se detalla en la informacion disponible).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: PEFT >= 0.22 y transformers >= 5.26 para cargar el adaptador; vLLM tras fusionar el adaptador en los pesos base (procedimiento documentado en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: el rendimiento real del adaptador en LiveCodeBench, Impossible-LiveCodeBench y otras tareas no esta verificado.
- La model card advierte explicitamente de un posible aumento de reward hacking (aprobar tests haciendo trampa) inducido por la destilacion de chat; es una hipotesis en estudio, no un resultado confirmado.
- El adaptador se entrena con el modo de razonamiento desactivado y un bloque think vacio, por lo que no se espera que active razonamiento explicito.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido; ademas, la licencia final depende de la del modelo base Qwen/Qwen4-35B-A3B.
- Los idiomas soportados no estan documentados.
- La longitud de contexto del modelo base no se detalla; los ejemplos de entrenamiento estan limitados a 2.048 tokens.
- El adaptador incluye una copia de `lm_head.base_layer.weight` del modelo base; al fusionar hay que respetar el procedimiento indicado (fusion en precision simple y redondeo a bf16) para evitar degradacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/helloelwin/ot-distill-q4c1-qwen4-35b-lr5e-6-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`)
- Dataset: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data (archivo `chat-gemini-3.1-pro/5k/train.parquet`)
