# mohinska/mmcqa-lora_rag_r16_n4000

## Resumen

`mmcqa-lora_rag_r16_n4000` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, desarrollado por el usuario mohinska como proyecto del curso "Artificial Intelligence" de la UCU. Su proposito es responder preguntas culturales sobre imagenes (platos, ropa, monumentos, costumbres de Oriente Medio y el norte de Africa) con respuestas breves de una o dos frases, imitando el estilo de las respuestas gold de MMCultureQA.

El adaptador se entrena con ejemplos recuperados por RAG insertados en el prompt (`rag_v1`: la pregunta mas las 3 filas de entrenamiento mas cercanas por imagen y pregunta, en texto), y esta disenado para la tarea SemEval-2027 Task 6, Task 2 (Textual VQA), pista de ingles. No es un modelo completo: requiere cargar los pesos del base Qwen3-VL-4B-Instruct y aplicar encima el adaptador mediante PEFT.

Su relevancia es acotada: es un experimento academico de ajuste fino parametricamente eficiente (r=16, 4.000 filas, 250 pasos) que demuestra que el entrenamiento con recuperacion en el prompt mejora ligeramente el BERTScore F1 frente a LoRA sin recuperacion (0,8611 vs 0,8573), aunque la diferencia no es estadisticamente significativa con la muestra evaluada (n=200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL-4B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se usa en float16 segun la model card) |
| Idiomas soportados | Ingles |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (PEFT) |
| Rango / alpha / dropout LoRA | 16 / 32 / 0,05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo multimodal de vision-lenguaje de 4.000 millones de parametros. El ajuste es un LoRA de rango 16 con alpha 32 y dropout 0,05 sobre los modulos de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento usa tasa de aprendizaje 1e-4 con schedule coseno y 3% de warmup, durante 1 epoca (250 pasos de optimizador con batch 1 y 16 pasos de acumulacion), con la perdida calculada solo sobre los tokens de la respuesta y semilla 0.

Los datos provienen del split de entrenamiento de QCRI/MMCQA-SemEval27 (imagen, pregunta, respuesta gold; CC BY-NC), del que se toma un subconjunto aleatorio de 4.000 filas (seed 0). Cada fila se entrena con el prompt `rag_v1`, que incluye la pregunta mas las 3 filas de entrenamiento mas cercanas por imagen y pregunta en texto; las filas recuperadas nunca incluyen la propia imagen de la fila, de modo que el modelo no ve su propia respuesta gold. El dataset es de acceso restringido (gated) en el Hub y no se distribuye con el adaptador.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text) para preguntas de tipo VQA.
- Respuestas culturales breves (una o dos frases, 20-30 palabras) en el estilo de las respuestas gold de MMCultureQA.
- Razonamiento visual sobre platos, ropa, monumentos y costumbres de Oriente Medio y el norte de Africa.
- Uso con recuperacion en el prompt (`rag_v1`): requiere un indice de imagenes SigLIP 2 del split de entrenamiento para recuperar los 3 ejemplos mas cercanos.
- Decodificacion greedy recomendada por el autor.
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta agentes ni razonamiento multi-paso segun la informacion disponible.
- Capacidades multilingues: solo ingles.
- No dispone de modo de pensamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Evaluacion academica en SemEval-2027 Task 6, Task 2 (Textual VQA, pista de ingles): el adaptador esta entrenado especificamente para este benchmark y su prompt `rag_v1`, por lo que es adecuado para reproducir o comparar resultados en la tarea.
- Respuesta a preguntas culturales sobre imagenes de platos y gastronomia de Oriente Medio y el norte de Africa: el modelo devuelve una respuesta corta en el estilo de las respuestas gold, util para prototipos de asistentes culturales con salida concisa.
- Identificacion de ropa y costumbres regionales en imagenes: el adaptador responde con una o dos frases sobre prendas o practicas culturales, adecuado para demos de VQA cultural.
- Reconocimiento de monumentos y lugares con contexto cultural: el modelo puede generar una descripcion breve del lugar a partir de la imagen y la pregunta, aunque requiere verificacion humana por el riesgo de alucinacion.
- Investigacion sobre RAG en ajuste fino de VLMs: el adaptador sirve como punto de partida para estudiar el efecto de incluir ejemplos recuperados en el prompt durante el entrenamiento frente a la recuperacion en tiempo de inferencia.
- Docencia y proyectos de curso: por su tamano reducido (0,1 GB) y su naturaleza de LoRA, es adecuado para ensenar ajuste fino con PEFT sobre un VLM de 4B en entornos academicos con recursos limitados.
- Generacion de respuestas breves para anotacion asistida: puede usarse como pre-anotador de respuestas culturales cortas que luego revisa un humano, gracias a su estilo consistente con las respuestas gold.

## Benchmarks y rendimiento

Evaluacion con el scorer oficial (BERTScore F1 con mmBERT-base) sobre el split `dev`, subconjunto de 200 elementos (n=200, seed=0), decodificacion greedy y float16.

| Sistema | BERTScore F1 | BLEU | ROUGE-L |
|---|---:|---:|---:|
| Este adaptador, `rag_v1` | 0,8611 | 33,24 | 0,516 |
| LoRA sin recuperacion, 10.000 filas (`mmcqa-lora_r16_n10000`) | 0,8573 | 32,05 | 0,504 |
| LoRA sin recuperacion, 4.000 filas | 0,8571 | 32,05 | 0,503 |
| Qwen3-VL-4B-Instruct + few-shot y prompt de longitud (mejor sin entrenamiento) | 0,8245 | 23,17 | 0,402 |
| Qwen3-VL-4B-Instruct, `gold_style_v1` (sin adaptador) | 0,7914 | 16,63 | 0,323 |
| Baseline de los organizadores, Qwen2.5-Omni-3B 4-bit (n=1000) | 0,7396 | 9,67 | 0,251 |

La mejora de +0,004 sobre el LoRA sin recuperacion tiene un intervalo de confianza pareado del 95% de -0,002 a +0,010, por lo que no es significativa con n=200. La recuperacion en tiempo de respuesta sobre un adaptador entrenado sin ella reduce la puntuacion (de 0,8573 a 0,8483); es el entrenamiento con recuperacion lo que hace que funcione.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-VL-4B-Instruct en float16 requiere aproximadamente 8-10 GB de VRAM, a lo que se suma el pequeno adaptador (0,1 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del base, cabria en GPUs consumer de gama alta como RTX 4090 (24 GB) o en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 y GPUs con 12 GB o mas en float16; no confirmado en la model card.
- Opciones de despliegue: transformers con PEFT (codigo de ejemplo en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BERTScore F1 (n=200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmcqa-lora_rag_r16_n4000 (este) | LoRA sobre 4B | No disponible | 0,8611 | CC BY-NC 4.0 | Hugging Face (38 descargas) |
| mmcqa-lora_r16_n10000 | LoRA sobre 4B | No disponible | 0,8573 | No disponible | Hugging Face (mencionado en la model card) |
| Qwen3-VL-4B-Instruct sin adaptador | 4B | No disponible | 0,8245 (con few-shot) | Licencia del base | Hugging Face |
| Qwen2.5-Omni-3B 4-bit (baseline organizadores) | 3B | No disponible | 0,7396 (n=1000) | No disponible | No disponible |

## Limitaciones y advertencias

- Solo ingles; el modelo no cubre otros idiomas.
- Los datos cubren principalmente Oriente Medio y el norte de Africa, por lo que otras culturas no estan representadas.
- Riesgo de alucinacion: el modelo puede afirmar un dato incorrecto con una frase corta y segura, y el estilo breve oculta la incertidumbre.
- Las respuestas imitan el estilo de las respuestas gold, lo que infla el BERTScore frente a respuestas largas y libres; la metrica no mide veracidad.
- Licencia CC BY-NC 4.0: prohibido el uso comercial, tanto por la licencia del adaptador como por la de los datos de entrenamiento (CC BY-NC).
- Hereda los sesgos y limites del modelo base Qwen3-VL-4B-Instruct y del dataset QCRI/MMCQA-SemEval27.
- Requiere el prompt `rag_v1` y un indice SigLIP 2 del split de entrenamiento para la recuperacion; sin ellos el rendimiento puede degradarse.
- El dataset de entrenamiento es de acceso restringido (gated) y no se incluye en el repositorio.
- La mejora frente a LoRA sin recuperacion no es estadisticamente significativa con n=200.
- No apto para respuestas largas ni conversaciones multi-turno.
- No usar para hechos culturales que deban ser correctos sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohinska/mmcqa-lora_rag_r16_n4000
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/QCRI/MMCQA-SemEval27
- Repositorio del proyecto (codigo de prompts, recuperacion y generacion en `src/mmcqa/t2_text/`): no disponible como URL en la informacion proporcionada
