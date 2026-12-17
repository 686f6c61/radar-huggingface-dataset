# mohinska/mmcqa-lora_rag_grpo_r16_n4000

## Resumen

`mmcqa-lora_rag_grpo_r16_n4000` es un adaptador LoRA (PEFT) sobre el modelo multimodal `Qwen/Qwen3-VL-4B-Instruct`, desarrollado por el usuario mohinska como proyecto del curso "Artificial Intelligence" de la UCU. Su proposito es responder preguntas culturales sobre imagenes (platos, indumentaria, monumentos, costumbres de Oriente Medio y el norte de Africa) con respuestas breves de una o dos frases, imitando el estilo de las respuestas de referencia del dataset MMCultureQA.

El adaptador parte de otro adaptador (`mmcqa-lora_rag_r16_n4000`) que incorpora recuperacion aumentada (RAG) sobre un indice de imagenes SigLIP 2, y se refina con GRPO usando BERTScore F1 frente a la respuesta dorada como recompensa. Fue creado para la tarea Textual VQA del track en ingles de SemEval-2027 Task 6.

Su relevancia es principalmente metodologica y documental: el propio autor indica que no supera a su punto de partida (0,8627 frente a 0,8611 en dev, diferencia dentro del ruido estadistico) y lo publica como registro del experimento. El adaptador ocupa unos 0,1 GB y requiere el modelo base de 4.000 millones de parametros para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL-4B-Instruct |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el modelo base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el ejemplo de uso emplea float16) |
| Idiomas soportados | Ingles |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT, no es un modelo fusionado) |

Configuracion LoRA declarada por el autor:

| Ajuste LoRA | Valor |
|---|---|
| Rango / alpha / dropout | 16 / 32 / 0,05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Punto de partida | `mmcqa-lora_rag_r16_n4000` (entrenable, mismo rango) |
| Tasa de aprendizaje | 2e-5 |
| Tamano de grupo / preguntas por paso | 8 respuestas (temperatura 1,0) / 4 preguntas |
| Recompensa | BERTScore F1 de la respuesta frente a la dorada; ventaja = (recompensa - media del grupo) / max(desviacion tipica del grupo, 0,02) |
| Pasos | 105 de 150 planificados (detenido por limite de 4 horas, unos 2,3 minutos por paso en una T4) |
| Checkpoint | El mejor sobre 150 preguntas de train reservadas (paso 40: F1 reservado 0,8557 -> 0,8607) |
| Semilla | 0 |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3-VL-4B-Instruct`, un modelo de lenguaje y vision de 4.000 millones de parametros. El entrenamiento se realizo con GRPO (group-relative policy gradient) sin modelo de valor ni modelo de referencia: en cada paso, para cada una de las 4 preguntas de train no vistas, el modelo muestreo 8 respuestas, cada una puntuada con BERTScore F1 frente a la respuesta dorada; las respuestas por encima de la media del grupo se hicieron mas probables y las de debajo, menos.

Los datos provienen del split de entrenamiento de `QCRI/MMCQA-SemEval27` (imagen, pregunta y respuesta dorada; licencia CC BY-NC), con el prompt `rag_v1`, que requiere un indice de imagenes SigLIP 2 del split de train. Se reservaron 150 filas de train para elegir el checkpoint, que fue el del paso 40; los pasos posteriores no mejoraron el resultado. Las respuestas doradas se usaron unicamente para calcular la recompensa.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre una imagen: platos, indumentaria, monumentos y costumbres, principalmente de Oriente Medio y el norte de Africa.
- Generacion de respuestas breves de una o dos frases (unas 20-30 palabras), en el estilo de las respuestas doradas de MMCultureQA.
- Integracion con recuperacion aumentada mediante el prompt `rag_v1` y el indice de imagenes SigLIP 2 del proyecto.
- Procesamiento de imagen y texto en un unico paso (pipeline `image-text-to-text`).
- Decodificacion voraz (greedy) recomendada por el autor.
- No dispone de modo de razonamiento explicito, tool calling, soporte de agentes ni capacidades de audio documentadas.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Evaluacion academica de tecnicas de RL sobre adaptadores LoRA: el adaptador sirve como referencia reproducible de un pipeline GRPO con recompensa BERTScore sobre un VLM, documentado paso a paso.
- Investigacion en VQA cultural: permite reproducir la linea base del track en ingles de SemEval-2027 Task 6 (Textual VQA) y comparar variantes de recuperacion y ajuste.
- Prototipado de asistentes de identificacion cultural sobre imagenes: por ejemplo, dado un plato o una prenda, devolver una descripcion breve de su origen o significado, siempre con revision humana.
- Generacion de respuestas cortas para anotacion asistida: el estilo conciso (20-30 palabras) encaja en tareas de etiquetado donde se necesita una respuesta de referencia rapida de revisar.
- Estudio de metodos de recompensa en modelos de vision-lenguaje: permite analizar como BERTScore F1 guia el ajuste fino de un VLM de 4.000 millones de parametros.
- Docencia en cursos de IA: ejemplo practico de PEFT, GRPO y evaluacion con BERTScore sobre un dataset multimodal real.

## Benchmarks y rendimiento

Evaluacion con el scorer oficial (BERTScore F1 con mmBERT-base), split `dev`, subconjunto de 200 elementos (`n=200, seed=0`), decodificacion voraz, float16 y prompt `rag_v1`:

| Sistema | BERTScore F1 | BLEU | ROUGE-L |
|---|---:|---:|---:|
| Este adaptador | 0,8627 | 33,25 | 0,514 |
| Su punto de partida, `mmcqa-lora_rag_r16_n4000` | 0,8611 | 33,24 | 0,516 |
| LoRA sin recuperacion, 4.000 filas (`mmcqa-lora_r16_n4000`), `gold_style_v1` | 0,8571 | 32,05 | 0,503 |
| Qwen3-VL-4B-Instruct, `gold_style_v1` (sin adaptador) | 0,7914 | 16,63 | 0,323 |
| Linea base de los organizadores, Qwen2.5-Omni-3B 4-bit (n=1000) | 0,7396 | 9,67 | 0,251 |

En devtest (1.000 elementos, evaluados por los organizadores en EvalAI): BERTScore F1 0,8592, BLEU 32,47 y ROUGE-L 0,516, frente a 0,8594, 32,26 y 0,517 de su punto de partida. El autor advierte que el subconjunto de 200 elementos tiene un margen de unos +-0,005 y que la diferencia frente al punto de partida no es significativa (+0,0016, intervalo de confianza pareado al 95 % de -0,003 a +0,006; 95 preguntas mejores, 74 peores y 31 iguales).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el ejemplo de la model card carga el modelo base de 4.000 millones de parametros en float16 con `device_map="auto"`, lo que supone del orden de 8-10 GB de VRAM mas el adaptador (0,1 GB).
- GPU recomendadas: el autor entrenó con una T4 (unos 2,3 minutos por paso). Para inferencia son adecuadas GPU con al menos 12-16 GB de VRAM, como RTX 4080, RTX 4090, A10, L4, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas en float16; no se documentan cuantizaciones del adaptador.
- Opciones de despliegue: `transformers` con `PeftModel` y `Qwen3VLForConditionalGeneration` (unico metodo documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BERTScore F1 (dev, n=200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-VL-4B-Instruct) | 4.000 millones (base) + LoRA r16 | No disponible | 0,8627 | CC BY-NC 4.0 | Hugging Face (26 descargas) |
| `mmcqa-lora_rag_r16_n4000` (punto de partida) | 4.000 millones (base) + LoRA r16 | No disponible | 0,8611 | No disponible | Hugging Face |
| `mmcqa-lora_r16_n4000` (sin recuperacion) | 4.000 millones (base) + LoRA r16 | No disponible | 0,8571 | No disponible | Hugging Face |
| Qwen3-VL-4B-Instruct sin adaptador | 4.000 millones | No disponible | 0,7914 | No disponible | Hugging Face |
| Qwen2.5-Omni-3B 4-bit (linea base organizadores) | 3.000 millones | No disponible | 0,7396 (n=1000) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo ingles; el dataset cubre mayoritariamente Oriente Medio y el norte de Africa, por lo que otras culturas quedan fuera.
- El modelo puede afirmar un dato incorrecto con una frase corta y segura; el estilo breve oculta la incertidumbre.
- Las respuestas imitan el estilo de las respuestas doradas, lo que infla el BERTScore frente a respuestas libres largas; la metrica no mide veracidad.
- Hereda los sesgos y limites del modelo base y del dataset.
- Licencia CC BY-NC 4.0: uso comercial prohibido, ya que los datos de entrenamiento son no comerciales.
- No es un modelo fusionado: requiere descargar y cargar `Qwen/Qwen3-VL-4B-Instruct` y aplicar el adaptador con PEFT.
- Requiere el prompt `rag_v1` y el indice de imagenes SigLIP 2 del split de train (codigo en el repositorio del proyecto) para el uso previsto.
- El autor declara explicitamente que el adaptador no mejora a su punto de partida de forma significativa; se publica por registro.
- No apto para respuestas largas, conversaciones multi-turno ni hechos culturales que deban ser correctos sin revision humana.
- La informacion disponible no documenta longitud de contexto, cuantizaciones ni rendimiento en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohinska/mmcqa-lora_rag_grpo_r16_n4000
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Adaptador de partida: https://huggingface.co/mohinska/mmcqa-lora_rag_r16_n4000
- Dataset: https://huggingface.co/datasets/QCRI/MMCQA-SemEval27
- Repositorio del proyecto: no disponible como URL en la informacion proporcionada (el autor menciona `src/mmcqa/t2_text/` con `prompts.py`, `rag.py`, `vlm.py`, `selftrain.py` y `grpo.py`)
