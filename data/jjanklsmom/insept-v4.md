# Jjanklsmom/insept-V4

## Resumen

insept V4 es un modelo de lenguaje de 187,4 millones de parametros desarrollado por el usuario Jjanklsmom (proyecto alojado en GitHub bajo el usuario wippsanrinthailand80-commits). Se trata de un modelo "ScratchGPT" entrenado desde cero, con inicializacion aleatoria y sin pesos preentrenados ni LoRA, orientado especificamente a tareas de generacion texto-a-texto con recuperacion aumentada (RAG): recibe una pregunta junto con contexto recuperado y devuelve una respuesta fundamentada con citas.

El modelo emplea una arquitectura transformer de 768 dimensiones, 12 capas y 12 cabezas de atencion, con una longitud de contexto de 2048 tokens y un vocabulario de 65.636 tokens. Esta disenado para el idioma tailandes (th) e ingles (en), y se distribuye en formato GGUF para su uso con llama.cpp, ademas de un checkpoint en PyTorch (.pt).

Su relevancia es principalmente experimental: el autor lo describe explicitamente como un modelo "toy" poco entrenado (1000 pasos de optimizacion en una Colab T4 gratuita, aproximadamente 23 minutos de entrenamiento) que no debe considerarse un asistente fiable. Su interes reside en documentar el pipeline completo de RAG (recuperacion antes de generacion) y en servir como base reproducible para experimentacion en modelos tailandeses de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ScratchGPT): 768d, 12 capas, 12 cabezas de atencion |
| Parametros totales | 187.445.760 (187,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | F16 (GGUF, 364 MB) y Q4_K_M (GGUF, 128 MB); checkpoint .pt en precision original |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | other (licencia personalizada; no especificada en detalle) |
| Formato de pesos | PyTorch (.pt), GGUF (F16 y Q4_K_M), safetensors no disponible |
| Vocabulario | 65.636 tokens |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

insept V4 es un transformer decoder-only de tipo GPT entrenado desde cero ("scratch"), con 12 capas, dimension de modelo 768 y 12 cabezas de atencion. El vocabulario cuenta con 65.636 tokens y la ventana de contexto es de 2048 tokens. Incluye un wrapper de cache KV propio (`scratch_kv_cache.py`) para la inferencia.

El entrenamiento se realizo en una GPU Colab T4 gratuita durante 1000 pasos de optimizacion, con longitud de secuencia 2048 y tamano de lote efectivo 16. La funcion de perdida se aplico solo sobre las respuestas del asistente ("assistant-only loss") en los datos de chat del proyecto, combinando un 15% de lotes de QRaMola/plain-LM (paridad con la version V3). El entrenamiento completo duro aproximadamente 23 minutos, lo que da una idea clara del caracter experimental del modelo. Las metricas finales reportadas son: perdida de validacion LM de 0,798 y perdida de entrenamiento de 1,02. El autor advierte explicitamente que la perdida LM no equivale a correccion en preguntas y respuestas.

La innovacion principal no esta en la arquitectura, sino en el pipeline de RAG: la recuperacion se ejecuta *antes* de la generacion, de modo que el modelo no genera texto libre, sino respuestas fundamentadas en contexto recuperado con citas. El repositorio incluye configuraciones (`configs/insept_v4.json`, `configs/rag_v4.json`), scripts de indexacion (`build_rag_index.py`), de chat RAG (`rag_chat.py`) y de entrenamiento (`train_v4.py`), asi como un corpus de demostracion bilingue tailandes-ingles y un conjunto de evaluacion etiquetado (`demo_eval.jsonl`).

## Capacidades

- Generacion de texto a texto condicionada por contexto recuperado (RAG), con respuestas fundamentadas y citas.
- Procesamiento bilingue tailandes-ingles.
- Soporte del pipeline de recuperacion previa a la generacion (indexacion de documentos, chunking, recuperacion por backend de embeddings hash).
- Compatibilidad con llama.cpp mediante los ficheros GGUF (F16 y Q4_K_M).
- Carga con wrapper de cache KV propio para el checkpoint PyTorch.
- Capacidad de evaluacion mediante un conjunto etiquetado de preguntas y relevancia de chunks.
- No dispone de tool calling, function calling, modo de razonamiento (thinking), vision, audio ni capacidades de agente multi-paso documentadas.

## Casos de uso

- **Prototipado de RAG bilingue tailandes-ingles**: el modelo y su pipeline permiten montar un sistema de preguntas y respuestas sobre un corpus propio (por ejemplo, documentacion interna en tailandes) usando el script `build_rag_index.py` con backend de embeddings hash y `rag_chat.py` para consultas. Es adecuado como banco de pruebas de bajo coste antes de pasar a un generador mas potente.
- **Investigacion academica sobre modelos tailandeses de bajo presupuesto**: el proyecto documenta una receta completa de entrenamiento desde cero en una Colab T4 (23 minutos, 1000 pasos), lo que lo convierte en una referencia reproducible para estudiar el efecto del entrenamiento a pequena escala en un idioma de recursos limitados.
- **Evaluacion de pipelines de recuperacion**: el conjunto `demo_eval.jsonl` con relevancia de chunks etiquetada permite medir la calidad de la recuperacion de forma aislada, independientemente de la calidad del generador.
- **Demostraciones educativas de arquitectura transformer**: el codigo de configuracion (`configs/insept_v4.json`) y el wrapper de cache KV sirven para ilustrar el funcionamiento interno de un transformer GPT de 187 M de parametros con contexto de 2048 tokens.
- **Despliegue ligero en entornos con recursos minimos**: la cuantizacion Q4_K_M (128 MB) permite ejecutar el modelo en CPU o en GPUs de gama baja mediante llama.cpp, util para pruebas de integracion o entornos embebidos.
- **Generacion de respuestas con citas sobre corpus pequenos**: en escenarios donde se requiere trazabilidad de fuentes (por ejemplo, consultas sobre un conjunto reducido de documentos de demostracion), el pipeline devuelve respuestas ancladas a los chunks recuperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento: perdida de validacion LM de 0,798 y perdida de entrenamiento de 1,02 tras 1000 pasos. No hay datos de MMLU, HumanEval, GSM8K ni de evaluacion de correccion de respuestas.

## Requisitos de hardware

- **VRAM estimada**: el checkpoint PyTorch de 187,4 M de parametros ocupa aproximadamente 750 MB en FP32 o 375 MB en FP16; la inferencia con cache KV para 2048 tokens anade una cantidad moderada de memoria.
- **GGUF Q4_K_M**: 128 MB de pesos, ejecutable en CPU y en cualquier GPU con poca VRAM.
- **GGUF F16**: 364 MB de pesos.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; el entrenamiento se realizo en una Tesla T4 de Colab. Tambien es viable en CPU para el formato GGUF.
- **Opciones de despliegue**: llama.cpp para los ficheros GGUF; el checkpoint .pt requiere el wrapper propio del proyecto (`scratch_kv_cache.py`). No hay soporte documentado para vLLM, TGI ni Ollama.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| insept V4 | 187,4 M | 2048 | th, en | other | .pt, GGUF | Entrenado desde cero, experimental, RAG |
| GPT-2 small | 124 M | 1024 | en | MIT | .pt, GGUF | Modelo de referencia de tamano similar, solo ingles, preentrenado a gran escala |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingue | Apache 2.0 | safetensors, GGUF | Mayor tamano y contexto, preentrenado, uso comercial permitido |
| Typhoon (modelos tailandeses) | variable (7B+) | variable | th, en | variable | safetensors, GGUF | Familia tailandesa de mayor escala; no disponible en detalle en la informacion proporcionada |

La comparativa debe interpretarse con cautela: insept V4 es un modelo experimental sin preentrenamiento a gran escala, por lo que su calidad de generacion no es comparable a la de modelos preentrenados del mismo orden de parametros. Su ventaja diferencial es la documentacion completa del pipeline RAG bilingue tailandes-ingles y la reproducibilidad del entrenamiento.

## Limitaciones y advertencias

- El autor lo califica explicitamente como un modelo "toy" poco entrenado: las generaciones de muestra son a menudo repetitivas y no es un asistente fiable.
- La perdida LM baja (0,798 en validacion) no implica correccion en preguntas y respuestas; no hay evaluacion publicada de calidad de respuestas.
- Entrenado solo 1000 pasos en una Colab T4 (aproximadamente 23 minutos), lo que limita severamente su capacidad general.
- Riesgo alto de alucinacion y de respuestas incoherentes fuera del pipeline RAG.
- Cobertura linguistica limitada a tailandes e ingles; no hay datos sobre otros idiomas.
- Contexto maximo de 2048 tokens, insuficiente para documentos largos sin chunking.
- La licencia es "other" y no se detallan sus terminos en la informacion disponible; debe revisarse antes de cualquier uso comercial.
- No dispone de tool calling, agentes, vision ni modo de razonamiento.
- El uso recomendado por el propio autor es emplear el pipeline RAG con un generador mas potente para obtener respuestas utiles.

## Enlaces

- Hugging Face: https://huggingface.co/Jjanklsmom/insept-V4
- Repositorio GitHub del proyecto: https://github.com/wippsanrinthailand80-commits/insept
