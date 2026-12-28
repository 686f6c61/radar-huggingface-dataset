# johyeongseob/Llama-3-8B-commonsense-qlora-r32

## Resumen

`Llama-3-8B-commonsense-qlora-r32` es un adaptador QLoRA (PEFT) sobre el modelo base `meta-llama/Meta-Llama-3-8B` (no la variante Instruct), publicado por el usuario johyeongseob como proyecto de estudio. Su objetivo es especializar el modelo en razonamiento de sentido comun mediante ajuste fino de bajo rango sobre el conjunto de 8 tareas usado en el paper de DoRA y en LLM-Adapters (BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-e, ARC-c y OBQA).

El adaptador se entreno con la base congelada cuantizada en 4 bits NF4 con doble cuantizacion (bitsandbytes) y computo en bf16, alcanzando un 80,5 % de precision media en los conjuntos de test completos (22.419 ejemplos), frente al 81,2 % de su equivalente LoRA sobre base bf16 y el 38,7 % del modelo base sin ajuste. El adaptador ocupa 227 MB (56,6M parametros entrenables, el 0,70 % del total) y el repositorio completo pesa 0,2 GB, ya que la base se descarga por separado.

Su relevancia es metodologica: permite reproducir y comparar LoRA, QLoRA y DoRA bajo condiciones identicas, y demuestra que el ajuste en 4 bits reduce el pico de memoria de entrenamiento de 23,9 GB a 14,3 GB (segun nvidia-smi) con una perdida de precision de 0,7 puntos. No es un modelo de proposito general: solo responde en el formato fijo de pregunta de opcion multiple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA/QLoRA sobre proyecciones q, k, v, up y down |
| Parametros totales | 8B en el modelo base; 56,6M parametros entrenables en el adaptador (0,70 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el entrenamiento uso max length 256 tokens) |
| Tipos de cuantizacion | Base en 4 bits NF4 con doble cuantizacion (bitsandbytes), computo bf16; adaptador en fp32 |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (adapter_model.safetensors, 227 MB); requiere descargar la base por separado |
| Libreria | peft |
| Rango LoRA / alpha | r = 32, alpha = 64, dropout = 0,05 |
| Tamano del repositorio | 0,2 GB |
| Modelo base | meta-llama/Meta-Llama-3-8B (gated) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3 8B, un transformer decoder-only con atencion causal estandar. El modelo base permanece congelado en 4 bits NF4 con doble cuantizacion y computo en bf16; las capas de embeddings, normalizacion y `lm_head` se mantienen en bf16. Se insertan matrices LoRA de rango 32 y alpha 64 con dropout 0,05 en las proyecciones q, k, v, up y down, lo que suma 56,6M parametros entrenables.

El entrenamiento uso `commonsense_170k.json` de LLM-Adapters (170.300 ejemplos de entrenamiento y 120 reservados para evaluacion de loss), con 3 epocas, batch 16, longitud maxima de 256 tokens y perdida sobre prompt y respuesta (31.932 pasos). Optimizador AdamW (no paged 8-bit), learning rate 3e-4, weight decay 0, warmup de 100 pasos con decaimiento lineal, grad clip 1,0, gradient checkpointing y adaptador en fp32. Se ejecuto en una NVIDIA L40S de 48 GB durante 17,0 horas, con pico de memoria de 12,9 GB en PyTorch (14,3 GB segun nvidia-smi). La eval loss bajo de 3,05 a 1,07. Software: transformers 5.27.1, peft 0.22.0, torch 2.11.0, bitsandbytes 0.51.0.

Diferencias frente al codigo de DoRA en configuracion LoRA: base en 4 bits con computo bf16 en lugar de fp16, uso del ultimo adaptador en lugar del mejor checkpoint por eval loss, y decodificacion greedy en lugar de beam search con 4 haces.

## Capacidades

- Generacion de texto en ingles con el formato de prompt especifico del adaptador (plantilla Alpaca con `### Instruction` y `### Response`).
- Resolucion de preguntas de sentido comun de opcion multiple en 8 tareas: BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-e, ARC-c y OBQA.
- Respuesta en formato fijo (`the correct answer is ...`, `true`/`false`, `solution2`, `answer3`, `ending1`, `option2`, etc.).
- Razonamiento basico de sentido comun adquirido mediante ajuste fino supervisado.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni razonamiento multi-paso documentadas.
- No dispone de modo thinking, vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Evaluacion comparativa de metodos PEFT: usar el adaptador como referencia para reproducir la comparacion LoRA frente a QLoRA bajo condiciones identicas (misma semilla, mismo dataset, mismo hardware), midiendo precision media en los 8 benchmarks.
- Investigacion academica sobre cuantizacion 4 bits en ajuste fino: cuantificar la perdida de precision (0,7 puntos en este caso) al entrenar con base NF4 frente a bf16, con un pico de memoria de 14,3 GB frente a 23,9 GB.
- Clasificacion de preguntas de sentido comun en pipelines de evaluacion: integrar el adaptador en un banco de pruebas para medir la capacidad de razonamiento de modelos base tras ajuste de bajo rango.
- Docencia y formacion en PEFT: el repositorio incluye codigo en GitHub (`llama3-lora-family`) que reproduce LoRA desde cero, LoRA con PEFT, QLoRA y DoRA, util como material didactico.
- Prototipado de asistentes de respuesta a preguntas cerradas: en dominios donde las respuestas se reducen a opciones de opcion multiple, el adaptador responde en formato fijo con decodificacion greedy (hasta 32 tokens nuevos).
- Validacion de infraestructura de inferencia con PEFT y bitsandbytes: sirve para comprobar que el pipeline `BitsAndBytesConfig` + `PeftModel` funciona correctamente en GPU con cuantizacion NF4 antes de desplegar adaptadores mas grandes.
- Benchmark interno de modelos base: usar la precision media (80,5 %) como linea base para comparar futuros adaptadores sobre Llama 3 8B en las mismas 8 tareas.

## Benchmarks y rendimiento

Resultados de precision (%, conjuntos de test completos, 22.419 ejemplos) publicados en la model card:

| Modelo | BoolQ | PIQA | SIQA | HellaSwag | WinoGrande | ARC-e | ARC-c | OBQA | Avg |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3-8B sin ajuste* | 52,9 | 51,1 | 36,1 | 26,1 | 15,9 | 53,8 | 43,0 | 31,0 | 38,7 |
| LoRA r=32 (DoRA paper, Table 1) | 70,8 | 85,2 | 79,9 | 91,7 | 84,3 | 84,2 | 71,2 | 79,0 | 80,8 |
| LoRA r=32 (propio, base bf16) | 71,3 | 85,6 | 79,9 | 91,8 | 83,1 | 83,9 | 71,4 | 82,6 | 81,2 |
| Este adaptador (base 4 bits) | 70,6 | 83,9 | 78,8 | 91,9 | 82,2 | 83,8 | 71,8 | 81,4 | 80,5 |

*El modelo base no ha aprendido el formato de respuesta, por lo que muchas salidas estan vacias o eligen siempre la primera opcion; no es una puntuacion zero-shot estandar (log-likelihood).

Metodologia de evaluacion: prompt fijo, decodificacion greedy (batch 16, hasta 32 tokens nuevos); se compara la primera palabra de la respuesta con la respuesta gold. Una unica ejecucion de entrenamiento por metodo (semilla 42), por lo que las diferencias pequenas entre LoRA y QLoRA pueden ser ruido.

## Requisitos de hardware

- VRAM para inferencia: la base en 4 bits NF4 con doble cuantizacion ocupa aproximadamente 5-6 GB de pesos; con overhead de activaciones y cache KV, se estima un consumo en torno a 7-9 GB para contextos cortos (estimacion, no publicada).
- Pico de memoria durante entrenamiento: 12,9 GB en PyTorch y 14,3 GB segun nvidia-smi en una NVIDIA L40S de 48 GB.
- GPU recomendadas: NVIDIA L40S (usada en el entrenamiento), A100, H100 para entrenamiento; para inferencia cabe en GPUs consumer de gama alta con 12-16 GB o mas (RTX 4080, RTX 4090, RTX 3090), segun la estimacion anterior.
- Opciones de despliegue: transformers + peft + bitsandbytes (metodo documentado en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT sobre base cuantizada en 4 bits, llama.cpp u Ollama requeririan conversion previa no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisitos adicionales: acceso al modelo gated `meta-llama/Meta-Llama-3-8B` y a la libreria bitsandbytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg (8 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (QLoRA r=32, base 4 bits) | 8B base + 56,6M adaptador | No disponible | 80,5 | llama3 | Hugging Face (peft) |
| LoRA r=32 (propio, base bf16) | 8B base + 56,6M adaptador | No disponible | 81,2 | llama3 | Hugging Face (peft) |
| LoRA r=32 (DoRA paper, Table 1) | 8B base + adaptador | No disponible | 80,8 | llama3 | Paper DoRA (Liu et al., 2024) |
| Llama-3-8B sin ajuste | 8B | No disponible | 38,7* | llama3 | Hugging Face (gated) |

*Puntuacion no comparable con zero-shot estandar, segun la propia model card.

## Limitaciones y advertencias

- El adaptador solo responde preguntas de opcion multiple de sentido comun en el formato fijo (`the correct answer is ...`); no mejora chat general ni respuestas abiertas.
- Solo se evaluo en los 8 benchmarks de sentido comun; no hay datos de otros dominios.
- Entrenado y evaluado sobre la base en 4 bits NF4; no se ha evaluado sobre la base bf16, por lo que cargarlo sin cuantizacion 4 bits puede degradar el rendimiento.
- Una unica ejecucion por metodo (semilla 42): las diferencias pequenas entre LoRA y QLoRA pueden ser ruido estadistico.
- Riesgo de alucinacion no cuantificado; el modelo base Llama 3 8B tiene sesgos conocidos no evaluados en este adaptador.
- Solo soporta ingles.
- Licencia llama3 (Meta Llama 3 Community License): el uso comercial esta sujeto a los terminos de dicha licencia, incluida la clausula de usuarios mensuales activos y las restricciones de la licencia de Meta.
- Los datos de entrenamiento combinan benchmarks publicos, cada uno bajo su propia licencia; el uso debe respetar esas licencias.
- Requiere acceso gated al modelo base `meta-llama/Meta-Llama-3-8B` y la dependencia bitsandbytes.
- El checkpoint usado es el del ultimo paso, no el mejor por eval loss.
- Longitud de contexto del adaptador no documentada; el entrenamiento se hizo con max length 256 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/johyeongseob/Llama-3-8B-commonsense-qlora-r32
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Adaptador LoRA equivalente: https://huggingface.co/johyeongseob/Llama-3-8B-commonsense-lora-r32
- Codigo: https://github.com/johyeongseob/llama3-lora-family
- Dataset LLM-Adapters: https://github.com/AGI-Edgerunners/LLM-Adapters
- Licencia Meta Llama 3: https://llama.meta.com/llama3/license
- Paper LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper QLoRA (arXiv:2305.14314): https://arxiv.org/abs/2305.14314
- Paper DoRA (arXiv:2402.09353): https://arxiv.org/abs/2402.09353
- Paper LLM-Adapters (arXiv:2304.01933): https://arxiv.org/abs/2304.01933
