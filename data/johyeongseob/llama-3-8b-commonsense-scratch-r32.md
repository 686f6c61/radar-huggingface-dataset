# johyeongseob/Llama-3-8B-commonsense-scratch-r32

## Resumen
Llama-3-8B-commonsense-scratch-r32 es un conjunto de tres adaptadores (LoRA, QLoRA y DoRA) entrenados sobre el modelo base meta-llama/Meta-Llama-3-8B, no sobre la version Instruct, por el autor johyeongseob como proyecto de estudio. El objetivo es especializar el modelo en razonamiento commonsense mediante fine-tuning con los conjuntos de BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-e, ARC-c y OBQA, alcanzando una precision media del 85,6% con DoRA frente al 38,7% del modelo base sin ajustar.

La particularidad del proyecto es que los adaptadores se han entrenado con implementaciones propias en PyTorch de LoRA, QLoRA (incluida la cuantizacion NF4, sin bitsandbytes) y DoRA, sin recurrir a PEFT. El adaptador incrementa el mediocre rendimiento zero/few-shot educativo de Llama-3-8B base en tareas de sentido comun y mantiene el tamano de los pesos muy reducido (227-230 MB por adaptador frente a los 0,7 GB totales del repositorio).

Aunque no introduce arquitecturas nuevas, es relevante para desarrolladores e investigadores que quieren estudiar o replicar tecnicas de fine-tuning parametrizado eficiente con codigo propio y comparar la eficiencia de LoRA, QLoRA y DoRA sobre un mismo backbone de 8.000 millones de parametros.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B) con adaptadores LoRA, QLoRA y DoRA; adaptadores sobre las proyecciones q, k, v, up y down |
| Parametros totales | ~8,03 mil millones en el modelo base; 56,6 M entrenables por adaptador (LoRA/QLoRA) y 57,4 M (DoRA); rango r=32, alpha=64, dropout 0,05 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la informacion; el entrenamiento usa max_length=256. El modelo base Llama-3-8B admite hasta 8.192 tokens, pero el adaptador solo ha sido evaluado en contexto corto |
| Tipos de cuantizacion | QLoRA con NF4 y doble cuantizacion (bloques de 64 pesos, escalas de 256); el resto de adaptadores se usan con el modelo base en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | PyTorch state dicts no estandar (lora/lora_adapter.pt, qlora/lora_adapter.pt y dora/dora_adapter.pt); no son adaptadores PEFT y requieren el codigo del repositorio del autor |

## Arquitectura y entrenamiento
El modelo parte de Meta-Llama-3-8B (base, sin instruction tuning) y agrega adaptadores de bajo rango sobre las proyecciones q_proj, k_proj, v_proj, up_proj y down_proj. Se han entrenado tres variantes: LoRA clasico, QLoRA con el modelo base cuantizado en NF4 con doble cuantizacion (bloques de 64 pesos y 256 escalas, todas las capas lineales salvo lm_head) y DoRA, que anade un vector de magnitud m al descomponer el cambio de pesos en magnitud y direccion.

Los datos provienen de commonsense_170k.json del proyecto LLM-Adapters: 170.300 ejemplos de entrenamiento (BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-e, ARC-c y OBQA) y 120 ejemplos reservados para eval loss. El entrenamiento se realizo durante 3 epochs con batch 16, max_length 256, AdamW con learning rate 3e-4 (1e-4 para DoRA), warmup de 100 pasos y decaimiento lineal, grad clip 1,0 y grad checkpointing. No se indica uso de RLHF, DPO ni SFT adicional; el objetivo es el ajuste supervisado sobre tareas de sentido comun. Se uso bf16 para el modelo base (4-bit en QLoRA, calculado en bf16), fp32 para adaptadores, checkpoints en el ultimo paso y software transformers 5.27.1 con torch 2.11.0.

## Capacidades
- Generacion de texto en ingles mediante el backbone Llama-3-8B con adaptadores de razonamiento commonsense.
- Resolucion de preguntas de sentido comun, inferencia fisica y causal, y eleccion multiple, evaluadas en BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-e, ARC-c y OBQA.
- Respuestas en formato breve (exactamente el primer token o palabra) al seguir el prompt de evaluacion del autor, no instrucciones abiertas.
- No hay soporte declarado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay capacidades multimodales (vision, audio) ni modo thinking.
- Multilingue limitado al ingles: el modelo no ha sido evaluado en otros idiomas.

## Casos de uso
- Investigacion academica en PEFT: comparar de forma reproducible LoRA, QLoRA y DoRA sobre un mismo backbone de 8.000 millones de parametros; el repositorio incluye implementaciones desde cero y metricas de tiempo y memoria que permiten reproducir el estudio.
- Estudio de eficiencia de QLoRA sin bitsandbytes: permite medir coste computacional de la cuantizacion NF4 implementada solo con PyTorch, utile para entornos donde no se pueden instalar kernels CUDA adicionales.
- Evaluacion de capacidades commonsense en modelos pequenos: usar los adaptadores como punto de partida para benchmark de sentido comun en modelos de 8B y medir el delta de precision frente al Llama-3-8B base.
- Prototipado de clasificadores de eleccion multiple: el modelo produce respuestas de un token comparables con la respuesta gold, util para sistemas de QA de dominio acotado con respuestas de tipo true/false o opcion numerada.
- Base para experimentos de teacher-student o destilacion: los adaptadores son muy pequenos (227-230 MB) y pueden cargarse sobre un modelo base congelado para transferir el conocimiento commonsense a otros cabezales o tareas.
- Docencia en fine-tuning eficiente: el codigo reproduce manualmente la inyeccion y carga de adaptadores, lo que facilita explicar los mecanismos de LoRA/DoRA/QLoRA paso a paso en laboratorios.
- Analisis de robustez de adaptadores: evaluar comportamiento con prompts abiertos o en dominios fuera de las ocho tareas de entrenamiento, monitorizando posibles degradaciones.

## Benchmarks y rendimiento
Resultados de accuracy (%) sobre los conjuntos de test completos (22.419 ejemplos), prompt fijo y decodificacion greedy (batch 16, hasta 32 tokens nuevos):

| Modelo | BoolQ | PIQA | SIQA | HellaSwag | WinoGrande | ARC-e | ARC-c | OBQA | Avg |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3-8B sin fine-tuning* | 52,9 | 51,1 | 36,1 | 26,1 | 15,9 | 53,8 | 43,0 | 31,0 | 38,7 |
| LoRA (DoRA paper, Tabla 1) | 70,8 | 85,2 | 79,9 | 91,7 | 84,3 | 84,2 | 71,2 | 79,0 | 80,8 |
| DoRA (DoRA paper, Tabla 1) | 74,6 | 89,3 | 79,9 | 95,5 | 85,6 | 90,5 | 80,4 | 85,8 | 85,2 |
| LoRA, PEFT | 71,3 | 85,6 | 79,9 | 91,8 | 83,1 | 83,9 | 71,4 | 82,6 | 81,2 |
| QLoRA, PEFT | 70,6 | 83,9 | 78,8 | 91,9 | 82,2 | 83,8 | 71,8 | 81,4 | 80,5 |
| DoRA, PEFT | 73,9 | 89,7 | 79,2 | 95,3 | 85,9 | 89,8 | 79,9 | 86,0 | 85,0 |
| LoRA, from scratch | 71,5 | 86,7 | 79,2 | 92,1 | 81,5 | 85,2 | 72,4 | 81,6 | 81,3 |
| QLoRA, from scratch | 70,0 | 85,9 | 79,3 | 91,4 | 83,4 | 84,0 | 70,5 | 81,8 | 80,8 |
| DoRA, from scratch | 76,0 | 89,1 | 80,4 | 95,4 | 85,8 | 91,0 | 80,1 | 86,6 | 85,6 |

Notas: cada fila del autor corresponde a una unica ejecucion con semilla 42, por lo que las diferencias de decimas no demuestran superioridad de una implementacion sobre otra. Se uso un learning rate distinto en DoRA (1e-4) frente a LoRA/QLoRA (3e-4) siguiendo el paper de DoRA, de modo que la brecha no se debe solo al metodo. La fila de Llama-3-8B sin fine-tuning no es un zero-shot estandar por log-likelihood: el modelo base no ha aprendido el formato de respuesta y muchas salidas son vacias o eligen siempre la primera opcion.

## Requisitos de hardware
- Entrenamiento (dato del autor): 1 GPU NVIDIA L40S de 48 GB; 15,2 h para LoRA from scratch con 22,6 GB de pico de memoria, 20,8 h para QLoRA con 12,9 GB de pico y 28,0 h para DoRA con 22,6 GB.
- Inferencia con modelo base en bf16: alrededor de 16 GB de VRAM, con lo que cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) y en A100/H100 40-80 GB o L40S.
- Inferencia con QLoRA: el modelo base se cuantiza a 4 bits, lo que reduce el uso de VRAM a aproximadamente 5-7 GB (no medido en la informacion); cabe en GPUs consumer de 8-12 GB como RTX 3070/4070.
- Adaptadores: unicamente 227-230 MB en disco por variante; el cuello de botella de memoria es el modelo base.
- Opciones de despliegue: no se ofrece integracion con vLLM, llama.cpp, Ollama ni TGI, porque los adaptadores son state dicts propios y requieren cargar el codigo del repositorio llama3-lora-family sobre transformers. Los adaptadores PEFT equivalentes del mismo autor si son compatibles con el ecosistema PEFT.
- Latencia y throughput: no disponibles. El repositorio solo reporta tiempos de entrenamiento.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Avg commonsense | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DoRA from scratch) | 8B base + 57,4 M adaptador | 256 tokens en entrenamiento; hasta 8.192 en Llama-3-8B base | 85,6 | llama3 | HF repo johyeongseob/Llama-3-8B-commonsense-scratch-r32, requiere codigo de terceros |
| johyeongseob/Llama-3-8B-commonsense-dora-r32 (PEFT) | 8B base + adaptador equivalente | Igual | 85,0 | llama3 | HF repo PEFT compatible |
| johyeongseob/Llama-3-8B-commonsense-lora-r32 (PEFT) | 8B base + 56,6 M adaptador | Igual | 81,2 | llama3 | HF repo PEFT compatible |
| DoRA (DoRA paper, Tabla 1) | 8B (Llama 2 7B en el paper) | No especificado | 85,2 | Llama 2 | Datos de referencia del paper |

Comparadas con las versiones PEFT del mismo autor, las implementaciones from scratch obtienen resultados practicamente identicos (81,3 frente a 81,2 en LoRA, 80,8 frente a 80,5 en QLoRA y 85,6 frente a 85,0 en DoRA), dentro del margen de 0,6 puntos antes citado.

## Limitaciones y advertencias
- No es un adaptador PEFT: los ficheros .pt son state dicts propios y necesitan el codigo del repositorio llama3-lora-family para inyectarse y cargarse; el pipeline estandar de transformers con AutoPeftModel no funcionara.
- El modelo base meta-llama/Meta-Llama-3-8B esta gated en Hugging Face y requiere aceptar la licencia correspondiente.
- Licencia llama3: es necesario cumplir la Llama 3 Community License, que incluye la clausula de atribucion "Built with Meta Llama 3" y restricciones para empresas con mas de 700 millones de usuarios mensuales.
- Entrenado unicamente en ingles y evaluado en 8 tareas de sentido comun con contexto de 256 tokens; el comportamiento en otras tareas, dominios o ventanas mas largas no esta validado.
- Riesgo de alucinacion heredado de Llama-3-8B base; no hay RLHF ni instrucciones de seguridad, por lo que puede producir contenido inapropiado.
- El evaluador compara solo la primera palabra de la respuesta con la respuesta gold, lo que puede catastrificar aciertos parcialmente correctos y sobreestimar o infraestimar el rendimiento en uso real.
- Las cifras proceden de una unica semilla (42) y el learning rate difiere entre DoRA y LoRA/QLoRA, por lo que las comparativas deben interpretarse como indicativas, no como evidencia concluyente.
- No hay checkpoint selection: se guarda el estado tras el ultimo paso, lo que puede no ser el mejor punto de la trayectoria.
- La cuantizacion QLoRA no usa bitsandbytes; es unas 23% mas lenta en entrenamiento y no se han medido velocidades de inferencia con esa cuantizacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/johyeongseob/Llama-3-8B-commonsense-scratch-r32
- Codigo del proyecto: https://github.com/johyeongseob/llama3-lora-family
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Adaptador LoRA PEFT equivalente: https://huggingface.co/johyeongseob/Llama-3-8B-commonsense-lora-r32
- Adaptador QLoRA PEFT equivalente: https://huggingface.co/johyeongseob/Llama-3-8B-commonsense-qlora-r32
- Adaptador DoRA PEFT equivalente: https://huggingface.co/johyeongseob/Llama-3-8B-commonsense-dora-r32
- Dataset LLM-Adapters (commonsense_170k): https://github.com/AGI-Edgerunners/LLM-Adapters
- Paper LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper QLoRA (arXiv:2305.14314): https://arxiv.org/abs/2305.14314
- Paper DoRA (arXiv:2402.09353): https://arxiv.org/abs/2402.09353
- Paper LLM-Adapters (arXiv:2304.01933): https://arxiv.org/abs/2304.01933
