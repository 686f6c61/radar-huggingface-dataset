# janek230806/visec-speechcue-lora

## Resumen

ViSEC SpeechCue LoRA es una colección de adaptadores LoRA/QLoRA publicados por el usuario janek230806 sobre el modelo base `unsloth/llama-3-8b-Instruct` (y, en algunas variantes, sobre `Qwen/Qwen2.5-7B-Instruct`). El objetivo es el reconocimiento de emociones en habla en vietnamita (speech-emotion-recognition) mediante una estrategia de "speech cue": se inyectan representaciones de prosodia en el LLM como tokens adicionales y se entrena al modelo para clasificar la emoción a partir de la transcripción y de esas pistas acústicas.

El repositorio no contiene un modelo autónomo, sino un conjunto de 18 configuraciones de experimento (`TPI2`, `TPI3`, `TPV`, `TP`, `TPqwen`, `TPsp`, `TPvi`, `TV`, `T`) con 5 folds cada una, sumando decenas de adaptadores. Cada fold incluye su propio tokenizador, plantilla de chat y fichero de métricas, lo que lo convierte en un artefacto de investigación reproducible más que en un modelo listo para producción.

Es relevante ahora porque ejemplifica una tendencia concreta: usar LLMs de propósito general como backbone para tareas de clasificación multimodal ligera (audio + texto) mediante adaptadores de bajo rango, sin reentrenar el modelo completo. No obstante, el propio autor indica que los resultados no se han publicado y que la licencia del corpus original (ViSEC) no está clara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LLaMA 3 8B Instruct o Qwen2.5 7B Instruct segun run) con adaptadores LoRA; runs TV/TPV anaden un MLP `prosody_projector` que proyecta vectores de prosodia a 4 tokens |
| Parametros totales | 8B (base LLaMA 3) o 7B (base Qwen2.5); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible (la licencia del corpus ViSEC tambien figura como no clara) |
| Formato de pesos | safetensors (adaptadores PEFT); `prosody_projector.pt` en runs TV/TPV |

## Arquitectura y entrenamiento

El entrenamiento se basa en LoRA con rango 16, alpha 32 y dropout 0.05 aplicado a las proyecciones q, k, v, o, gate, up y down, sobre una cuantizacion QLoRA de 4 bits. Se realiza una sola época con validación cruzada de 5 folds (test en el fold k, validación en k+1), generando un adaptador independiente por fold; el autor advierte explícitamente que el adaptador del fold k solo debe usarse para evaluar sobre el fold de test k.

La innovación técnica es el mecanismo "speech cue": en los runs TV y TPV se añade un proyector MLP que transforma un vector de prosodia en 4 tokens que se concatenan a la entrada del LLM, de modo que el modelo clasifica la emoción combinando la transcripción textual con información acústica. Los runs con `qwen` en el nombre sustituyen LLaMA 3 8B por Qwen2.5 7B Instruct. Cada adaptador se distribuye con su tokenizador y su plantilla de chat, y se incluye un `sample_prompt.json` con el prompt en el formato exacto de entrenamiento. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de emociones en habla en vietnamita a partir de transcripción y, en los runs TV/TPV, de vectores de prosodia.
- Inyección de características acústicas en el espacio de tokens del LLM mediante un proyector MLP (4 tokens por vector de prosodia).
- Generación de texto y razonamiento heredados del modelo base LLaMA 3 8B Instruct o Qwen2.5 7B Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no validado en este adaptador).
- Capacidades multilingües limitadas al modelo base; el adaptador está entrenado únicamente para vietnamita.
- No se documentan modos de razonamiento explícito, visión ni audio nativo más allá del proyector de prosodia.

## Casos de uso

- Investigación en reconocimiento de emociones en habla: reproducir los experimentos de validación cruzada de 5 folds cargando cada adaptador con su fold correspondiente y comparando métricas con `metrics.json`.
- Análisis de atención al cliente en vietnamita: clasificar la emoción de llamadas transcritas para enrutar casos de insatisfacción, usando el adaptador junto con un pipeline ASR previo.
- Moderación de contenido en plataformas de audio vietnamitas: detectar tono emocional negativo en grabaciones y priorizar revisión humana.
- Evaluación de técnicas de fusión multimodal: comparar los runs T (solo texto), TV (texto + prosodia) y TPV para medir la ganancia de inyectar pistas acústicas.
- Estudio de adaptación eficiente con LoRA/QLoRA: usar la colección como referencia de hiperparámetros (r16, alpha 32, 1 época) en tareas de clasificación con LLM.
- Benchmarking de backbones: contrastar LLaMA 3 8B frente a Qwen2.5 7B en una misma tarea de clasificación emocional en vietnamita mediante los runs con y sin `qwen`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados no se han publicado; los ficheros `metrics.json` por fold existen en el repositorio pero no se recogen cifras en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base LLaMA 3 8B requiere aproximadamente 16 GB en FP16 y alrededor de 5-6 GB en cuantización 4-bit; el adaptador LoRA añade una sobrecarga mínima (decenas de MB).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación por folds; RTX 4090 (24 GB) suficiente para inferencia del base en FP16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantización 4-bit; en GPUs de 8-12 GB solo con cuantizaciones agresivas y ventanas de contexto reducidas.
- Opciones de despliegue: `peft` + `transformers` (según el ejemplo de la model card), vLLM o TGI para el modelo base con adaptadores, llama.cpp/Ollama solo si se fusionan los pesos del adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViSEC SpeechCue LoRA (este) | 8B / 7B base + LoRA | no disponible | SER en vietnamita con pistas de prosodia | no disponible | Hugging Face (adaptadores por fold) |
| LLaMA 3 8B Instruct (base) | 8B | 8K (según modelo base) | Generación general | Llama 3 Community License | Hugging Face |
| Qwen2.5 7B Instruct (base alternativo) | 7B | 32K (según modelo base) | Generación general | Apache 2.0 (según variante) | Hugging Face |
| Adaptadores SER específicos (p. ej. wav2vec2 fine-tuned) | 90M-300M | audio | SER | variable | Hugging Face |

La comparación directa con clasificadores SER dedicados no es posible sin cifras publicadas; este adaptador se distingue por usar un LLM como backbone y por la fusión explícita de prosodia en tokens.

## Limitaciones y advertencias

- Resultados no publicados: no hay evidencia cuantitativa del rendimiento del adaptador.
- Licencia no disponible tanto para el adaptador como para el corpus ViSEC, lo que impide confirmar el uso comercial.
- Cada adaptador está ligado a un fold concreto; usarlo fuera de su fold de test invalida la evaluación.
- Entrenado solo para vietnamita y una única época, con riesgo de sobreajuste o infraajuste no cuantificado.
- Riesgo de alucinación y de clasificaciones erróneas heredado del LLM base, especialmente con transcripciones ruidosas.
- Dependencia de un pipeline ASR externo y de un extractor de prosodia no incluido en el repositorio.
- El repositorio ocupa 15,4 GB y contiene múltiples adaptadores y tokenizadores duplicados, lo que complica su despliegue directo.
- No se documentan sesgos demográficos, acústicos ni de dominio del corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/janek230806/visec-speechcue-lora
- Modelo base LLaMA 3 8B Instruct (Unsloth): https://huggingface.co/unsloth/llama-3-8b-Instruct
- Modelo base alternativo Qwen2.5 7B Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Corpus ViSEC: https://huggingface.co/Vinh727/HusTep_ViSEC
- Librería PEFT: https://github.com/huggingface/peft
