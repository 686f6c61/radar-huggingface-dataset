# hemlo231/halo-dictation-cleanup-qwen2.5-0.5b-sft

## Resumen

Halo Dictation Cleanup Qwen2.5-0.5B SFT es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario hemlo231 para la competicion White Circle Halo (track ft-hf). Su tarea concreta es la limpieza de transcripciones de dictado: recibe texto generado por reconocimiento automatico del habla (ASR) con errores, muletillas, repeticiones y puntuacion deficiente, y devuelve una version corregida y legible.

Se trata de un checkpoint intermedio del modelo enviado a la competicion (hemlo231/halo-dictation-cleanup-qwen2.5-0.5b), publicado para poder reproducir la comparacion entre la etapa SFT y la etapa SFT + DPO. Con 494 millones de parametros y una ventana de contexto de 512 tokens durante el entrenamiento, es un modelo pequeno orientado a una tarea muy acotada, lo que lo hace adecuado para despliegue en local o en entornos con recursos limitados.

Su relevancia radica en que demuestra como un modelo de 0,5B parametros, ajustado con 6.024 ejemplos revisados, puede resolver de forma especializada una tarea de post-procesado de voz a texto, un caso de uso frecuente en aplicaciones de dictado, notas de voz y accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud maxima usada en entrenamiento); contexto nativo de Qwen2.5-0.5B no disponible en la informacion |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct (revision `7ae5576`), un transformer decoder-only denso de la familia Qwen2. Se realizo un ajuste fino completo (no LoRA) con Halo 1.3.0 en su modo SFT. El conjunto de entrenamiento consta de 6.024 ejemplos revisados (`data/llm/sft_train.jsonl` mas las 24 filas de entrenamiento de `data/seed.jsonl` del dataset hemlo231/halo-dictation-cleanup-data).

Hiperparametros declarados: 2 epocas, batch de 16, learning rate 2e-5, longitud maxima de 512 tokens, semilla 42, 754 pasos de entrenamiento. No se menciona uso de RLHF ni DPO en esta etapa; el DPO se aplica en el modelo final de la competicion, para el que este checkpoint sirve como politica inicial y referencia congelada. El autor indica que debe usarse con el system prompt definido en `dictation/corpus.py` del repositorio de codigo.

## Capacidades

- Limpieza y correccion de transcripciones de dictado en ingles: elimina muletillas, repeticiones y errores de ASR, y restaura puntuacion.
- Generacion de texto conversacional (heredada del modelo base Qwen2.5-0.5B-Instruct).
- Instrucciones via system prompt: el comportamiento depende del prompt de sistema especifico de la tarea.
- Soporte multilingue: limitado al ingles segun la model card.
- Tool calling, agentes, vision, audio, modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Post-procesado de dictado por voz en aplicaciones moviles o de escritorio: el modelo recibe la salida cruda del ASR y devuelve texto limpio con puntuacion, aprovechando su tamano reducido para ejecutarse en local sin depender de la nube.
- Notas de voz y actas de reunion: transcripciones de audio con muletillas y frases incompletas se convierten en texto legible para almacenamiento o envio por correo.
- Asistentes de accesibilidad: usuarios que escriben mediante dictado obtienen texto corregido antes de enviarlo, reduciendo la necesidad de edicion manual.
- Pipelines de transcripcion automatica: integrado como etapa de limpieza posterior a un motor ASR (Whisper, etc.) antes de pasar el texto a un resumidor o a un sistema de busqueda.
- Prototipado y evaluacion de tecnicas SFT/DPO: al ser un checkpoint intermedio publicado, sirve para reproducir la comparacion SFT frente a SFT + DPO en tareas de limpieza de texto.
- Despliegue en entornos con recursos limitados: con menos de 500 millones de parametros, puede ejecutarse en CPU o en GPUs de gama baja para tareas de limpieza de texto en tiempo real.
- Generacion de datos de entrenamiento: puede usarse para pre-anotar pares (texto sucio, texto limpio) que luego se revisan manualmente.

## Benchmarks y rendimiento

Resultados declarados por el autor con decodificacion greedy:

| Conjunto | Casos | Fully right | Corrections fixed | Accidental edits | Critical errors |
|---|---|---|---|---|---|
| Test 2 | 292 | 212 | 105 de 172 | 13 de 105 | 63 |
| Test 1 | 412 | 349 | 171 de 224 | 4 de 127 | 37 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/bf16 (494M parametros); en torno a 0,3-0,5 GB con cuantizacion de 4 bits si se convierte a GGUF.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers, text-generation-inference (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp u Ollama si se convierte a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Dictation Cleanup Qwen2.5-0.5B SFT (este) | 494M | 512 tokens en entrenamiento | Limpieza de dictado en ingles | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494M | Contexto nativo de Qwen2.5 (no disponible en la informacion) | Instrucciones generales | Apache 2.0 | Hugging Face |
| hemlo231/halo-dictation-cleanup-qwen2.5-0.5b (modelo final SFT + DPO) | 494M | 512 tokens en entrenamiento | Limpieza de dictado en ingles | Apache 2.0 | Hugging Face |

El modelo base es de proposito general y no esta especializado en limpieza de dictado; el modelo final de la competicion anade DPO sobre este checkpoint. No se dispone de datos de benchmarks comparativos entre los tres en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado para otros idiomas.
- Ventana de contexto de 512 tokens en entrenamiento: textos mas largos pueden degradar la calidad o requerir troceado.
- Tasa de errores criticos no despreciable: 63 de 292 casos en Test 2 y 37 de 412 en Test 1 segun los resultados del autor.
- Riesgo de ediciones accidentales: 13 de 105 correcciones en Test 2 introdujeron cambios no deseados.
- Es un checkpoint intermedio (SFT); el autor recomienda el modelo final SFT + DPO para uso en produccion.
- Requiere el system prompt especifico de la tarea (`dictation/corpus.py`); sin el, el comportamiento puede degradarse.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones y sesgos del modelo base Qwen2.5-0.5B-Instruct.
- Riesgo de alucinacion inherente a modelos generativos pequenos; en tareas de correccion puede introducir contenido no presente en la transcripcion original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hemlo231/halo-dictation-cleanup-qwen2.5-0.5b-sft
- Modelo final de la competicion: https://huggingface.co/hemlo231/halo-dictation-cleanup-qwen2.5-0.5b
- Write-up de la competicion: https://huggingface.co/spaces/hemlo231/halo-dictation-cleanup-writeup
- Dataset de entrenamiento: https://huggingface.co/datasets/hemlo231/halo-dictation-cleanup-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio Halo: https://github.com/whitecircle/halo
- Codigo de dictado local: https://github.com/XERO47/halo/tree/dictation/local_dictation
