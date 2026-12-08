# K-Ai-Official/MiRAI-2.5

## Resumen

MiRAI 2.5 es un modelo de lenguaje decoder-only de 7.248 millones de parametros desarrollado por K-Ai, obtenido mediante fine-tuning supervisado con QLoRA sobre Mistral-7B-v0.3. Su objetivo es cubrir instrucciones y comprension lectora en tres idiomas: indonesio, ingles y japones. Es el sucesor de MiRAI-4B y se distribuye con licencia Apache-2.0, lo que facilita su reutilizacion y experimentacion.

El modelo emplea la arquitectura transformer de Mistral-7B-v0.3 (atencion con ventana deslizante y contexto nativo de 32.768 tokens en el modelo base), aunque el entrenamiento se realizo con una longitud maxima de secuencia de 1024 tokens. El fine-tuning se llevo a cabo en una unica GPU NVIDIA T4 con cuantizacion 4-bit NF4, rango LoRA 16 y 250 pasos de optimizador, tras lo cual el adaptador se fusiono en los pesos base.

La relevancia de MiRAI 2.5 es doble: por un lado, demuestra que es posible adaptar un modelo de 7B a un dominio multilingue con hardware de gama de entrada; por otro, sus resultados de evaluacion son modestos y el propio autor los presenta como indicativos, con caidas en MMLU ingles y un rendimiento general bajo en conocimiento. Es un modelo adecuado para experimentacion, prototipado y como punto de partida para fine-tuning adicional, no para produccion de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), basada en Mistral-7B-v0.3 |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenado con max_seq_length de 1024 |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes); pesos en safetensors (fp16/bf16) |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MiRAI 2.5 parte de Mistral-7B-v0.3, un transformer decoder-only con atencion de ventana deslizante y RoPE, y 7.248 millones de parametros. El fine-tuning se realizo con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion durante el entrenamiento, rango LoRA 16, longitud maxima de secuencia 1024 y 250 pasos de optimizador (aproximadamente 4.000 ejemplos vistos). El adaptador resultante se fusiono en los pesos base, por lo que el modelo distribuido es un checkpoint completo de 7B.

Los datos de entrenamiento son una mezcla muestreada de cuatro fuentes: CohereLabs/aya_dataset (instrucciones anotadas por humanos en id, en y ja, 8.040 ejemplos), google-research-datasets/tydiqa (comprension lectora en los tres idiomas, 10.489 ejemplos), openai/gsm8k (problemas matematicos en ingles, 3.230 ejemplos) y google-research-datasets/mbpp (codigo Python en ingles, 237 ejemplos). La perdida se calculo unicamente sobre las respuestas del asistente. No se menciona RLHF ni DPO. La innovacion tecnica destacable es la accesibilidad del recetario: entrenamiento en una sola T4 con QLoRA y fusion posterior del adaptador.

## Capacidades

- Generacion de texto e instrucciones en indonesio, ingles y japones con formato de prompt `[INST]`.
- Razonamiento matematico paso a paso en ingles (mejora notable en GSM8K segun la evaluacion interna del autor).
- Comprension lectora y question answering sobre un pasaje proporcionado en los tres idiomas.
- Generacion de codigo Python basica (entrenamiento con MBPP, aunque con muy pocos ejemplos).
- Seguimiento de formato de instrucciones conversacionales de un solo turno.
- Capacidades multilingues limitadas a los tres idiomas declarados; no hay soporte declarado de tool calling, function calling, agentes, vision ni audio.
- No dispone de modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Experimentacion academica con fine-tuning multilingue: el modelo sirve como base para estudiar el efecto de QLoRA en un 7B sobre idiomas de bajos recursos como el indonesio y el japones, partiendo de un checkpoint ya adaptado.
- Prototipado de asistentes de question answering sobre documentos: con la ventana de contexto del modelo base (32.768 tokens) y su entrenamiento en TyDi QA, puede responder preguntas sobre un pasaje proporcionado en id, en o ja, siempre con verificacion humana.
- Generacion de respuestas en indonesio para chatbots de bajo coste: su licencia Apache-2.0 y su tamano de 7B permiten desplegarlo en una GPU de 16 GB en 4-bit para tareas de atencion al cliente de baja criticidad.
- Punto de partida para fine-tuning adicional: al estar fusionado y en safetensors, se puede reentrenar con LoRA sobre dominios especificos (legal, educativo) sin partir de Mistral base.
- Practicas de evaluacion de modelos: util para comparar recetas de entrenamiento con hardware de gama de entrada (una T4) y medir el impacto en perplexity y validacion.
- Generacion de problemas matematicos simples en ingles con verificacion posterior: el modelo mejora en GSM8K segun la evaluacion del autor, por lo que puede usarse en entornos educativos donde el usuario valide las respuestas.
- Traduccion asistida entre ingles, indonesio y japones en borradores no criticos, dado su entrenamiento en aya_dataset con esos tres idiomas.

## Benchmarks y rendimiento

Evaluacion interna del autor con n = 20 por tarea y decodificacion greedy (cada pregunta equivale a 5 puntos porcentuales; no son puntuaciones oficiales de leaderboard):

| Metrica | Base (Mistral-7B-v0.3) | MiRAI 2.5 |
|---|---|---|
| MMLU indonesio (MMMLU) | 0.00 | 0.20 |
| MMLU ingles | 0.40 | 0.25 |
| MMLU japones (MMMLU) | 0.10 | 0.20 |
| Matematicas ingles (GSM8K) | 0.05 | 0.60 |
| Matematicas japones (MGSM) | 0.10 | 0.20 |
| Lectura indonesio (TyDi QA) | 0.55 | 0.65 |
| Lectura ingles (TyDi QA) | 0.50 | 0.70 |
| Lectura japones (TyDi QA) | 0.25 | 0.55 |
| Validation loss | 2.0713 | 0.6613 |
| Perplexity | 7.93 | 1.94 |
| Latencia por respuesta (s) | 5.00 | 5.13 |
| Tokens por segundo | 13.3 | 7.6 |
| VRAM pico (GB) | 5.43 | 5.51 |

Las cifras de velocidad y memoria se midieron en una T4 en 4-bit con el adaptador LoRA adjunto, antes de la fusion; los pesos fusionados no se evaluaron. El autor advierte que parte de la mejora se debe a que el modelo base no esta instruido y aprende el formato de respuesta, y que MMLU ingles empeoro tras el fine-tuning.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5 GB en 4-bit NF4 (medido por el autor en T4); en fp16 el checkpoint de 7B requiere del orden de 14-15 GB.
- GPU recomendadas: NVIDIA T4 (16 GB) en 4-bit, RTX 4090 (24 GB) en fp16, A100 o H100 para despliegue de mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores usando 4-bit; en 8 GB no cabe con comodidad.
- Opciones de despliegue: transformers con bitsandbytes, text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama mediante conversion a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput estimados: 5,13 s por respuesta y 7,6 tokens/s en T4 4-bit con adaptador, segun la model card; el rendimiento con pesos fusionados no esta medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MiRAI 2.5 | 7,25B | 32.768 (base); entrenado a 1024 | id, en, ja | Apache-2.0 | Fine-tuning QLoRA sobre Mistral-7B-v0.3; evaluacion interna con n=20 |
| Mistral-7B-v0.3 (base) | 7,25B | 32.768 | principalmente en | Apache-2.0 | Modelo base sin instruir; referencia de comparacion del autor |
| MiRAI-4B (predecesor) | ~4B | no disponible | id, en, ja | no disponible | Predecesor declarado por el autor; sin datos publicos de evaluacion en la informacion disponible |
| Modelos multilingues de 7B tipo Qwen2.5-7B o Aya-Expanse-8B | 7-8B | 32.768-128K | decenas de idiomas | Apache-2.0 / otras | Alternativas de la misma categoria; no se dispone de comparacion directa en la informacion proporcionada |

## Limitaciones y advertencias

- Conocimiento general debil: MMLU en los tres idiomas esta en torno o por debajo del 25 % de acierto aleatorio, y MMLU ingles cayo de 0.40 a 0.25 tras el fine-tuning.
- Entrenamiento muy corto: 250 pasos y unos 4.000 ejemplos, insuficiente para un modelo de proposito general.
- Matematicas: no se usaron datos nativos de matematicas en indonesio ni japones; el japones sigue siendo debil (0.20 en MGSM). Verificar siempre los calculos.
- Codigo: solo 237 ejemplos de MBPP, por lo que la capacidad de programacion es muy limitada.
- Riesgo de alucinacion elevado en conocimiento factual y en respuestas fuera del dominio de entrenamiento.
- Evaluacion no fiable estadisticamente: n = 20 por tarea, cada pregunta vale 5 puntos; no son puntuaciones oficiales.
- Licencia Apache-2.0 para los pesos, pero los datasets de entrenamiento tienen licencias propias (MIT, CC-BY-4.0, CC BY-SA en el texto de Wikipedia de TyDi QA) que conviene revisar para uso comercial.
- No destinado a decisiones medicas, legales o financieras ni a despliegue publico sin supervision, segun el propio autor.
- Cobertura linguistica limitada a indonesio, ingles y japones; no hay soporte declarado de tool calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/MiRAI-2.5
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
