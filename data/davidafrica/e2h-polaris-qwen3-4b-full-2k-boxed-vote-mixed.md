# davidafrica/e2h-polaris-qwen3-4b-full-2k-boxed-vote-mixed

## Resumen

e2h-polaris-qwen3-4b-full-2k-boxed-vote-mixed es un checkpoint de ajuste fino del modelo Qwen/Qwen3-4B, desarrollado por el usuario davidafrica, orientado especificamente al razonamiento matematico. Se ha entrenado mediante GRPO (Group Relative Policy Optimization) con una bifurcacion de verl 0.4.1 sobre el Polaris-Dataset-53K, un conjunto de problemas matematicos dividido en bandas facil y dificil segun la tasa de acierto del propio Qwen3-4B con 16 muestras por problema.

El modelo forma parte de una familia de experimentos E2H (easy-to-hard) cuyo objetivo es estudiar como el refuerzo sobre problemas faciles y dificiles afecta al rendimiento en matematicas. La innovacion principal reside en la funcion de recompensa: en los problemas dificiles no se usa la respuesta de referencia, sino un voto por mayoria entre 32 muestras por problema, contando unicamente las respuestas incluidas en `\boxed{}` o en una linea "answer:".

Arquitectonicamente hereda la estructura transformer densa de Qwen3-4B, con 4.411.424.256 parametros totales. El checkpoint publicado corresponde al paso 500 de 500 y se distribuye en formato safetensors con pesos bf16 fusionados desde los shards FSDP de verl. Su relevancia es fundamentalmente de investigacion: documenta una receta concreta de RL para matematicas con recompensa auto-consistente, aunque su adopcion practica es limitada por el escaso numero de descargas y la ausencia de evaluaciones externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (las respuestas de entrenamiento se limitan a 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, fusionados desde shards FSDP de verl) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4.400 millones de parametros. Sobre esa base se aplica un ajuste con GRPO usando una bifurcacion de verl 0.4.1. El conjunto de entrenamiento es `train_all` (`train_easy` + `train_hard`), con 26.790 problemas del Polaris-Dataset-53K, divididos segun la tasa de acierto del modelo base con 16 muestras por problema. La configuracion de entrenamiento usa 64 prompts por paso con 32 muestras cada uno, learning rate de 1e-6, perdida KL de 0.001 (variante low_var_kl) y respuestas de hasta 2.048 tokens. El checkpoint publicado es el paso 500 de 500.

La innovacion tecnica mas destacable es la funcion de recompensa. En los problemas faciles se usa una recompensa basada en reglas contra la respuesta de referencia. En los problemas dificiles se emplea un voto por mayoria entre las 32 muestras de cada problema, contando unicamente las respuestas dadas dentro de `\boxed{}` o en una linea "answer:", y sin consultar nunca la respuesta de referencia. Esta variante "boxed-vote" se distingue de otras ejecuciones del mismo experimento. La model card advierte de que la mayoria de las respuestas superan los 2.048 tokens y se truncan; una respuesta sin `\boxed{}` se puntua por la ultima expresion de su texto, pero en el voto solo cuentan las respuestas encajadas. El autor evalua cada 50 pasos sobre `eval_all_small` (850 problemas, 50 por cada nivel de 0 a 16 aciertos de 16 del modelo base) y `eval_hard_small` (1.000 problemas que el base resolvio 0 veces de 16), con 8 muestras por problema.

## Capacidades

- Generacion de texto y razonamiento matematico: el ajuste GRPO esta orientado a la resolucion de problemas matematicos con formato de respuesta encajada en `\boxed{}`.
- Razonamiento de varios pasos: hereda del modelo base la capacidad de encadenar pasos intermedios antes de dar una respuesta final.
- Generacion de codigo y matematicas generales: capacidades heredadas de Qwen3-4B, no reforzadas especificamente por este ajuste.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: modo de respuesta con etiquetas think heredado de Qwen3, aunque la model card no lo detalla para este checkpoint.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para matematicas: el checkpoint sirve como punto de comparacion reproducible de la receta E2H con recompensa por voto mayoritario, util para estudiar el efecto del refuerzo auto-consistente frente al supervisado con respuesta de referencia.
- Generacion de soluciones matematicas con formato `\boxed{}`: el modelo esta entrenado para emitir respuestas finales encajadas, lo que facilita el parseo automatico en pipelines de evaluacion de matematicas.
- Benchmarking de modelos de razonamiento pequenos: con 4.400 millones de parametros, permite medir el impacto de GRPO en un rango de tamano que cabe en GPUs de consumo.
- Ajuste fino posterior como base de partida: al estar bajo licencia Apache 2.0 y en safetensors bf16, puede servir de inicializacion para nuevos experimentos de RL sobre dominios matematicos.
- Analisis de robustez ante truncamiento: el aviso de la model card sobre respuestas que superan los 2.048 tokens lo convierte en un caso de estudio util sobre como el limite de longitud afecta a la calidad de las soluciones.
- Reproduccion de experimentos con verl: el checkpoint esta fusionado desde shards FSDP, lo que facilita comparar directamente con ejecuciones equivalentes del mismo fork de verl.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones internas cada 50 pasos sobre `eval_all_small` y `eval_hard_small`, pero no incluye cifras concretas de acierto.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para los pesos (4.411 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5 GB; en 4 bits, en torno a 3 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con contexto largo; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM (la model card muestra un ejemplo con `vllm.LLM` y `revision="step-500"`), transformers con `AutoModelForCausalLM.from_pretrained`, y previsiblemente llama.cpp u Ollama si se generan conversiones GGUF (no publicadas).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e2h-polaris-qwen3-4b-full-2k-boxed-vote-mixed | 4.411 M | no disponible | GRPO sobre matematicas con voto mayoritario | apache-2.0 | Hugging Face, 4 descargas |
| Qwen/Qwen3-4B | aproximadamente 4.400 M | no disponible | Modelo base generalista | apache-2.0 | Hugging Face, ampliamente disponible |
| Otros checkpoints E2H Polaris del mismo autor | no disponible | no disponible | Variantes de la misma receta | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de truncamiento: la model card indica que la mayoria de las respuestas superan los 2.048 tokens y se cortan, lo que puede degradar la calidad de las soluciones finales.
- Recompensa sin respuesta de referencia en problemas dificiles: el voto mayoritario puede reforzar respuestas consistentes pero incorrectas, un sesgo conocido de este tipo de recompensa auto-consistente.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-4B.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en matematicas, el formato `\boxed{}` puede dar apariencia de rigor a respuestas erroneas.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni longitud de contexto efectiva para este checkpoint.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como checkpoint de investigacion sin garantias de calidad en produccion.
- Madurez: 4 descargas y 0 likes en el momento de la consulta; no hay evaluaciones externas ni verificacion independiente de los resultados.
- Uso en produccion: no recomendado como modelo generalista sin una evaluacion previa sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidafrica/e2h-polaris-qwen3-4b-full-2k-boxed-vote-mixed
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de verl: no disponible en la informacion proporcionada
- Paper o blog del experimento E2H Polaris: no disponible en la informacion proporcionada
- Dataset Polaris-Dataset-53K: no disponible en la informacion proporcionada
