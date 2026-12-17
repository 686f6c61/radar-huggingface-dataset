# mohinska/mmcqa-lora_rag_rs_r16_n4000

## Resumen

`mmcqa-lora_rag_rs_r16_n4000` es un adaptador LoRA (PEFT) sobre el modelo multimodal Qwen3-VL-4B-Instruct, desarrollado por el usuario mohinska como proyecto del curso "Artificial Intelligence" de la UCU. Su proposito es responder preguntas culturales sobre imagenes (platos tipicos, indumentaria, monumentos, costumbres de Oriente Medio y el norte de Africa) con respuestas cortas de una o dos frases, imitando el estilo de las respuestas gold del conjunto MMCultureQA.

El adaptador se entrena en dos fases: primero sobre el adaptador de recuperacion `mmcqa-lora_rag_r16_n4000` y despues mediante rejection sampling, generando 7 respuestas por pregunta y seleccionando como objetivo la mas cercana a la gold segun BERTScore F1. Se publica como registro experimental para la tarea SemEval-2027 Task 6, Task 2 (Textual VQA, pista en ingles).

Su relevancia es limitada: el propio autor advierte que no supera de forma significativa a su punto de partida (+0.0008 de BERTScore F1 con intervalo de confianza del 95% de -0.003 a +0.005). Es un ejemplo util de pipeline de self-training con rejection sampling sobre un VLM de 4B, pero no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (adaptador de 0.1 GB; el modelo base Qwen3-VL-4B-Instruct tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se evalua en float16; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles |
| Licencia | CC BY-NC 4.0 (no comercial; los datos de entrenamiento son no comerciales) |
| Formato de pesos | safetensors (PEFT/LoRA, libreria peft) |

Configuracion LoRA:

| Ajuste LoRA | Valor |
|---|---|
| rank / alpha / dropout | 16 / 32 / 0.05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Punto de partida | `mmcqa-lora_rag_r16_n4000` (entrenable, mismo rank) |
| Learning rate | 2e-5 (el primer entrenamiento uso 1e-4) |
| Epocas | 1 sobre 580 filas, batch 1 x 8 pasos de acumulacion |
| Perdida | Solo sobre los tokens de respuesta |
| Semilla | 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de 4.000 millones de parametros que procesa imagen y texto y genera texto. El adaptador LoRA modifica las proyecciones de atencion y las capas MLP (gate, up, down) del transformer con rank 16, alpha 32 y dropout 0.05.

El entrenamiento parte del adaptador `mmcqa-lora_rag_r16_n4000` y aplica rejection sampling: se toman 1.000 preguntas de entrenamiento no vistas por el adaptador inicial, se responden 7 veces cada una (una decodificacion greedy y 6 con muestreo a temperatura 0.8 y top-p 0.95), y se conserva como objetivo la respuesta con mayor BERTScore F1 frente a la gold, siempre que alcance al menos 0.88. De las 1.000 preguntas, 580 cumplieron el criterio (F1 medio de las respuestas elegidas: 0.924). El adaptador continuo entrenando sobre esas 580 respuestas generadas por el propio modelo, no sobre las respuestas gold. El muestreo requirio 2,3 horas en una GPU T4 y el entrenamiento 0,36 horas en la misma GPU. Los datos provienen del split de entrenamiento de QCRI/MMCQA-SemEval27 (imagen, pregunta, respuesta gold; licencia CC BY-NC), con el prompt `rag_v1`.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre una imagen y una pregunta en ingles, en estilo corto de una o dos frases (20-30 palabras).
- Preguntas culturales sobre platos, ropa, monumentos y costumbres, con cobertura principal de Oriente Medio y el norte de Africa.
- Integracion con un indice de imagenes SigLIP 2 del split de entrenamiento para el prompt `rag_v1` (recuperacion de contexto).
- Generacion de texto condicionada a imagen mediante el modelo base Qwen3-VL-4B-Instruct.
- Decodificacion greedy recomendada por el autor para obtener respuestas estables.
- No soporta tool calling, agentes, modo thinking, audio ni vision avanzada mas alla de la del modelo base; el adaptador no anade esas capacidades.

## Casos de uso

- Evaluacion academica de tecnicas de self-training: el adaptador sirve como referencia reproducible de rejection sampling sobre un VLM de 4B, con configuracion LoRA y prompts documentados en el repositorio del proyecto.
- Punto de partida para experimentos de VQA cultural: un investigador puede cargar el adaptador sobre Qwen3-VL-4B-Instruct y comparar su rendimiento frente al adaptador inicial `mmcqa-lora_rag_r16_n4000` en el split de desarrollo.
- Generacion de respuestas cortas en estilo gold: util para construir datasets sinteticos de respuestas breves a preguntas visuales culturales, siempre que se revise manualmente la veracidad.
- Prototipado de pipelines RAG multimodales: el prompt `rag_v1` y el codigo de recuperacion (`rag.py`, `prompts.py`, `vlm.py`) permiten reproducir el flujo completo de recuperacion SigLIP 2 mas generacion con el adaptador.
- Estudio de calibracion y sesgos en VQA cultural: el modelo permite analizar como un VLM de 4B expresa incertidumbre en respuestas cortas y como hereda sesgos del dataset MMCQA.
- Docencia y formacion: ejemplo practico de fine-tuning con PEFT, evaluacion con BERTScore y analisis de significancia estadistica con intervalos de confianza emparejados.

## Benchmarks y rendimiento

Evaluacion con el scorer oficial (BERTScore F1 con mmBERT-base) en el split `dev`, subconjunto de 200 elementos (`n=200, seed=0`), decodificacion greedy, float16 y prompt `rag_v1`:

| Sistema | BERTScore F1 | BLEU | ROUGE-L |
|---|---:|---:|---:|
| Este adaptador | 0.8619 | 32.69 | 0.519 |
| Su punto de partida, `mmcqa-lora_rag_r16_n4000` | 0.8611 | 33.24 | 0.516 |
| LoRA sin recuperacion, 4.000 filas (`mmcqa-lora_r16_n4000`), `gold_style_v1` | 0.8571 | 32.05 | 0.503 |
| Qwen3-VL-4B-Instruct sin adaptador, `gold_style_v1` | 0.7914 | 16.63 | 0.323 |
| Baseline de los organizadores, Qwen2.5-Omni-3B 4-bit (n=1000) | 0.7396 | 9.67 | 0.251 |

La diferencia frente al adaptador inicial es de +0.0008 (72 preguntas mejores, 62 peores, 66 iguales; IC 95% emparejado de -0.003 a +0.005), lo que el propio autor califica de ruido. El subconjunto de 200 elementos tiene un margen aproximado de +-0.005. El adaptador no se envio al leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-VL-4B-Instruct en float16 requiere aproximadamente 8-10 GB de VRAM, mas el adaptador LoRA (0.1 GB).
- GPU recomendadas: el entrenamiento del adaptador se realizo en una NVIDIA T4 (2,3 h de muestreo y 0,36 h de entrenamiento). Para inferencia son suficientes GPUs con al menos 10-12 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3080/3090, RTX 4070/4080/4090 con cuantizacion o en float16 segun el modelo base.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` sobre `Qwen3VLForConditionalGeneration`), tal como muestra la model card. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este adaptador.
- Latencia y throughput estimados: no disponibles. El autor indica que el muestreo de 7 respuestas por pregunta para 1.000 preguntas tardo 2,3 h en una T4, lo que da una referencia aproximada de coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (BERTScore F1, dev n=200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mmcqa-lora_rag_rs_r16_n4000` (este adaptador) | LoRA sobre 4B | No disponible | 0.8619 | CC BY-NC 4.0 | Hugging Face (21 descargas) |
| `mmcqa-lora_rag_r16_n4000` (adaptador inicial) | LoRA sobre 4B | No disponible | 0.8611 | CC BY-NC 4.0 | Hugging Face |
| `mmcqa-lora_r16_n4000` (sin recuperacion) | LoRA sobre 4B | No disponible | 0.8571 | CC BY-NC 4.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | 4B | No disponible | 0.7914 | Licencia del modelo base | Hugging Face |
| Qwen2.5-Omni-3B 4-bit (baseline organizadores) | 3B | No disponible | 0.7396 (n=1000) | Licencia del modelo base | Hugging Face |

Los adaptadores comparados pertenecen al mismo autor y al mismo proyecto; las diferencias de rendimiento entre ellos son pequenas y, en el caso de este adaptador frente a su punto de partida, no significativas.

## Limitaciones y advertencias

- Solo ingles; el dataset cubre principalmente Oriente Medio y el norte de Africa, por lo que otras culturas no estan representadas.
- El modelo puede afirmar un dato incorrecto en una frase corta y segura; el estilo breve oculta la incertidumbre.
- Las respuestas imitan el estilo de las gold, lo que eleva el BERTScore respecto a respuestas largas y libres; esta metrica no mide veracidad.
- Licencia CC BY-NC 4.0: uso comercial prohibido, tanto por el adaptador como por los datos de entrenamiento (QCRI/MMCQA-SemEval27).
- Hereda los sesgos y limitaciones del modelo base Qwen3-VL-4B-Instruct y del dataset.
- No es adecuado para respuestas largas, conversaciones multi-turno ni hechos culturales que deban ser correctos sin revision humana.
- El adaptador no supera de forma estadisticamente significativa a su punto de partida; no debe presentarse como una mejora.
- Requiere el prompt `rag_v1` y el indice de imagenes SigLIP 2 del split de entrenamiento para reproducir el comportamiento evaluado; sin ese contexto de recuperacion el rendimiento puede diferir.
- El dataset de entrenamiento esta restringido (gated) en Hugging Face y no se incluye en el repositorio del adaptador.
- El repositorio tiene 0.1 GB y 21 descargas; es un artefacto experimental, no un modelo mantenido para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohinska/mmcqa-lora_rag_r16_n4000
- Adaptador inicial: https://huggingface.co/mohinska/mmcqa-lora_rag_r16_n4000 (referenciado en la model card como punto de partida y como adaptador enviado al leaderboard)
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset: https://huggingface.co/datasets/QCRI/MMCQA-SemEval27
- Codigo del proyecto: repositorio del proyecto con `src/mmcqa/t2_text/` (`prompts.py`, `rag.py`, `vlm.py`, `selftrain.py`, `grpo.py`); URL no disponible en la informacion proporcionada.
