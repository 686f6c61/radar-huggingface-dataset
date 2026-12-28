# johyeongseob/Llama-3-8B-commonsense-dora-r32

## Resumen

Llama-3-8B-commonsense-dora-r32 es un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation) desarrollado por el usuario johyeongseob sobre el modelo base meta-llama/Meta-Llama-3-8B, no sobre la variante Instruct. El adaptador se ha entrenado especificamente para tareas de razonamiento de sentido comun en ingles, empleando el conjunto de 8 tareas (BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-e, ARC-c y OBQA) procedente del paper de DoRA y de LLM-Adapters.

El objetivo del proyecto es reproducir el resultado publicado en el paper de DoRA para LLaMA3-8B, que reporta una precision media del 85,2 %, y comparar de forma controlada LoRA, QLoRA y DoRA bajo las mismas condiciones de entrenamiento. Este adaptador alcanza un 85,0 % de precision media, frente al 81,2 % de su adaptador LoRA equivalente.

Es relevante porque demuestra que una adaptacion de bajo rango con descomposicion de magnitud (DoRA) supera a LoRA estandar en tareas de razonamiento de sentido comun con un coste de parametros entrenables muy reducido: 57,4 millones de parametros, un 0,71 % del total del modelo base, en un fichero de 230 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA (PEFT) sobre transformer decoder-only Llama 3 |
| Parametros totales | 8B en el modelo base; 57,4M entrenables en el adaptador (0,71 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 soporta 8K) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizacion estandar (el proyecto evaluo QLoRA con base en 4 bits) |
| Idiomas soportados | en |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (adapter_model.safetensors, fp32); requiere descargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador aplica DoRA sobre las proyecciones q, k, v, up y down del modelo base Llama-3-8B con rango r=32, alpha=64 y dropout 0,05. DoRA descompone los pesos en una magnitud y una direccion, de modo que la actualizacion de bajo rango actua sobre la direccion mientras la magnitud se entrena de forma independiente. De los 57,4M de parametros entrenables, 0,8M corresponden a los vectores de magnitud.

El entrenamiento uso el fichero commonsense_170k.json de LLM-Adapters: 170.300 ejemplos de entrenamiento y 120 reservados para evaluar la perdida (barajados con semilla 42). Se optimizo con AdamW, learning rate 1e-4, weight decay 0, warmup de 100 pasos seguido de decaimiento lineal y grad clip 1,0, durante 3 epocas con batch 16 y longitud maxima de 256 tokens, con perdida sobre prompt y respuesta (31.932 pasos). El modelo base se mantuvo congelado en bf16 y el adaptador en fp32 con gradient checkpointing. Se realizo en una NVIDIA L40S de 48 GB en 28,0 horas, con pico de memoria de 22,6 GB en PyTorch (24,3 GB segun nvidia-smi). La perdida de evaluacion paso de 2,99 a 1,04.

Diferencias respecto al codigo original de DoRA: se uso bf16 en lugar de fp16, el adaptador final en lugar del mejor checkpoint por perdida de evaluacion, y decodificacion greedy en lugar de beam search con 4 haces. Respecto a PEFT DoRA estandar, los vectores de magnitud se inicializaron en fp32 en vez de bf16 y se sustituyo la capa DoRA por una version mas rapida con la misma formula. El adaptador se guarda en formato PEFT estandar.

## Capacidades

- Generacion de texto en ingles con modelo base Llama-3-8B.
- Resolucion de preguntas de opcion multiple de sentido comun en el formato fijo "the correct answer is ...".
- Razonamiento de sentido comun sobre las 8 tareas del conjunto: BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-e, ARC-c y OBQA.
- No se ha evaluado ni entrenado para tool calling, function calling, agentes o razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No dispone de modo thinking, vision ni audio.
- No mejora el chat general ni las respuestas abiertas.

## Casos de uso

- Evaluacion academica de tecnicas PEFT: el adaptador sirve como referencia reproducible para comparar DoRA frente a LoRA y QLoRA bajo condiciones identicas de datos, pasos y hardware, tal como hace el propio proyecto.
- Clasificacion de preguntas binarias de sentido comun: para tareas del estilo de BoolQ (preguntas si/no sobre un pasaje), el adaptador responde en formato true/false con decodificacion greedy y 32 tokens nuevos.
- Seleccion de respuesta en examenes de opcion multiple: en PIQA, SIQA, ARC-e, ARC-c y OBQA, el adaptador elige entre opciones (solution2, answer3, option2, etc.) comparando la primera palabra de respuesta con la respuesta correcta.
- Completado de finales de frase plausibles: en HellaSwag, el adaptador selecciona el final mas coherente (ending1, ending2, etc.) entre las opciones dadas.
- Razonamiento de sentido comun en WinoGrande: el adaptador resuelve tareas de resolucion de pronombres eligiendo la opcion correcta en el formato fijado.
- Investigacion sobre descomposicion de pesos: el adaptador permite estudiar el efecto de los vectores de magnitud (0,8M de parametros) frente a la direccion de bajo rango en el rendimiento final.
- Punto de partida para fine-tuning adicional: al ser un adaptador PEFT de 230 MB, se puede cargar sobre Llama-3-8B con PeftModel y continuar el entrenamiento o combinarlo con otros adaptadores.

## Benchmarks y rendimiento

Resultados de precision (%, conjuntos de test completos, 22.419 ejemplos), decodificacion greedy con hasta 32 tokens nuevos y comparacion de la primera palabra de respuesta con la respuesta correcta:

| Modelo | BoolQ | PIQA | SIQA | HellaSwag | WinoGrande | ARC-e | ARC-c | OBQA | Media |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3-8B sin fine-tuning* | 52,9 | 51,1 | 36,1 | 26,1 | 15,9 | 53,8 | 43,0 | 31,0 | 38,7 |
| LoRA r=32 (paper DoRA, Tabla 1) | 70,8 | 85,2 | 79,9 | 91,7 | 84,3 | 84,2 | 71,2 | 79,0 | 80,8 |
| DoRA r=32 (paper DoRA, Tabla 1) | 74,6 | 89,3 | 79,9 | 95,5 | 85,6 | 90,5 | 80,4 | 85,8 | 85,2 |
| LoRA r=32 (propio) | 71,3 | 85,6 | 79,9 | 91,8 | 83,1 | 83,9 | 71,4 | 82,6 | 81,2 |
| QLoRA r=32 (propio, base 4 bits) | 70,6 | 83,9 | 78,8 | 91,9 | 82,2 | 83,8 | 71,8 | 81,4 | 80,5 |
| Este adaptador (DoRA r=32) | 73,9 | 89,7 | 79,2 | 95,3 | 85,9 | 89,8 | 79,9 | 86,0 | 85,0 |

Notas: una unica ejecucion de entrenamiento por metodo (semilla 42). Siguiendo los ajustes del paper, el learning rate tambien difiere (DoRA 1e-4; LoRA y QLoRA 3e-4), por lo que la diferencia frente a LoRA no se debe unicamente al metodo DoRA. El asterisco indica que el modelo base no ha aprendido el formato de respuesta, por lo que muchas salidas estan vacias o eligen siempre la primera opcion; no es una puntuacion zero-shot estandar por verosimilitud.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama-3-8B en bf16 requiere aproximadamente 16 GB; el adaptador anade 230 MB. Con cuantizacion 4 bits del base (QLoRA) el consumo baja a unos 5-6 GB, aunque el adaptador se entrena y evalua aqui con base en bf16.
- GPU recomendadas: el proyecto entreno en una NVIDIA L40S de 48 GB con pico de 22,6 GB en PyTorch. Para inferencia, A100 40/80 GB, H100 o L40S son adecuadas; una RTX 4090 de 24 GB puede alojar el base en bf16 (16 GB) mas el adaptador.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con base en bf16; en GPUs de 8-12 GB solo con cuantizacion del modelo base.
- Opciones de despliegue: transformers con peft (PeftModel.from_pretrained), como indica la model card; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo (31.932 pasos, batch 16) tardo 28,0 horas en una L40S, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto | Precision media (8 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (DoRA r=32) | 57,4M (0,71 %) | no disponible | 85,0 | llama3 | Hugging Face (0 descargas, 0 likes) |
| LoRA r=32 (johyeongseob) | no disponible | no disponible | 81,2 | llama3 | Hugging Face |
| QLoRA r=32 (johyeongseob) | no disponible | no disponible | 80,5 | llama3 | Hugging Face |
| DoRA r=32 (paper, Liu et al.) | no disponible | no disponible | 85,2 | llama3 | resultados publicados en paper |

El adaptador reproduce practicamente el resultado del paper de DoRA (85,0 frente a 85,2) y supera en 3,8 puntos a su contraparte LoRA entrenada en las mismas condiciones. La comparacion con modelos de la misma categoria fuera del proyecto no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo responde preguntas de opcion multiple de sentido comun en el formato fijo "the correct answer is ..."; no mejora el chat general ni las respuestas abiertas.
- Solo se ha evaluado en los 8 benchmarks de sentido comun en ingles; no hay datos de rendimiento fuera de ese conjunto.
- Riesgo de alucinacion: no se reporta una evaluacion especifica, pero al tratarse de un adaptador especializado en formato de opcion multiple, su comportamiento fuera de ese formato es impredecible.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los del base Llama-3-8B.
- Limitacion de idioma: solo ingles.
- Restricciones de licencia: el uso esta sujeto a la Meta Llama 3 Community License; los datos de entrenamiento combinan benchmarks publicos, cada uno bajo su propia licencia.
- Caveats para produccion: es un proyecto de estudio con una unica ejecucion por metodo (semilla 42); el learning rate difiere entre DoRA y LoRA/QLoRA, por lo que la comparacion no aisla el efecto del metodo; se uso el adaptador final en lugar del mejor checkpoint por perdida de evaluacion; la decodificacion greedy sustituye al beam search del paper.
- Requiere acceso al modelo base meta-llama/Meta-Llama-3-8B, que esta restringido (gated), y descargarlo por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/johyeongseob/Llama-3-8B-commonsense-dora-r32
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Adaptador LoRA del mismo autor: https://huggingface.co/johyeongseob/Llama-3-8B-commonsense-lora-r32
- Codigo del proyecto: https://github.com/johyeongseob/llama3-lora-family
- LLM-Adapters (datos): https://github.com/AGI-Edgerunners/LLM-Adapters
- Licencia Meta Llama 3: https://llama.meta.com/llama3/license
- Paper LoRA (Hu et al., 2021): arXiv:2106.09685
- Paper DoRA (Liu et al., 2024): arXiv:2402.09353
- Paper LLM-Adapters (Hu et al., 2023): arXiv:2304.01933
