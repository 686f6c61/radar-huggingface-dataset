# Jjanklsmom/insept-V4

## Resumen

insept-V4 es un modelo de lenguaje de tipo text-to-text desarrollado por el usuario Jjanklsmom (proyecto vinculado al repositorio de GitHub wippsanrinthailand80-commits/insept). Se trata de un modelo entrenado desde cero ("scratch"), sin pesos preentrenados ni ajuste LoRA, con 187,4 millones de parametros y una arquitectura transformer densa de 12 capas, 768 dimensiones y 12 cabezas de atencion, con una longitud de contexto de 2048 tokens y un vocabulario de 65.636 entradas. Esta disenado especificamente para una tarea de generacion aumentada por recuperacion (RAG) en la que la recuperacion de contexto ocurre antes de la generacion y el modelo produce respuestas fundamentadas con citas.

El modelo esta orientado a los idiomas tailandes e ingles y se presenta como un proyecto experimental y "toy" (de juguete), segun la propia model card. Su entrenamiento se realizo en una GPU gratuita de Colab T4 durante aproximadamente 23 minutos, con 1000 pasos de optimizacion, batch efectivo de 16 y una perdida final de validacion LM de 0,798. El autor advierte explicitamente de que la perdida LM no equivale a correccion en preguntas y respuestas y de que el modelo no es un asistente fiable.

Su relevancia actual es limitada como modelo de produccion, pero resulta interesante como ejemplo didactico de construccion de un pipeline RAG completo (indexacion, recuperacion y generacion) con un modelo propio pequeno, reproducible en hardware de consumo y con documentacion de receta de entrenamiento abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (ScratchGPT), 12 capas, 768 dimensiones, 12 cabezas de atencion |
| Parametros totales | 187.445.760 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | checkpoint PyTorch `.pt` (`insept_v4_1000.pt`) |
| Vocabulario | 65.636 tokens |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo decoder (denominado ScratchGPT en la documentacion) con 12 capas, dimension de modelo de 768, 12 cabezas de atencion y una ventana de contexto de 2048 tokens. El vocabulario consta de 65.636 tokens, gestionado mediante la libreria `tokenizers` con un fichero `tokenizer/tokenizer.json`. La inferencia se realiza a traves de un wrapper propio de cache KV (`scratch_kv_cache.load_kv_model`), lo que sugiere una implementacion casera del mecanismo de atencion con cache de claves y valores.

El entrenamiento se realizo desde cero (inicializacion aleatoria, sin pesos preentrenados ni LoRA) en una GPU Colab T4, con 1000 pasos de optimizacion, secuencia de 2048, batch efectivo de 16 y una receta de perdida solo sobre el turno del asistente ("assistant-only loss") aplicada a los datos de chat del proyecto, combinada con un 15% de lotes QRaMola/plain-LM para mantener la paridad con la version V3. El tiempo total de entrenamiento fue de aproximadamente 23 minutos. La perdida final de validacion LM fue de 0,798 y la perdida final de entrenamiento de 1,02. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada a contexto recuperado (text-to-text con recuperacion previa a la generacion).
- Produccion de respuestas fundamentadas con citas a fragmentos del contexto recuperado.
- Soporte de pipeline RAG completo: indexacion de documentos, recuperacion por embeddings (backend "hash" en el ejemplo) y generacion.
- Manejo de conversaciones multi-turno basicas a traves de los datos de chat del proyecto.
- Capacidades multilingues limitadas a tailandes e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking), vision ni audio.

## Casos de uso

- Demostracion educativa de un pipeline RAG completo: el modelo sirve para ilustrar el flujo de indexacion, recuperacion y generacion con citas en un entorno reproducible de bajo coste (Colab T4), usando los scripts `build_rag_index.py` y `rag_chat.py` del repositorio.
- Prototipado de asistentes documentales en tailandes e ingles: se puede usar como generador de referencia en un sistema RAG sobre un corpus pequeno de documentos de demostracion (`demo/rag_demo_corpus`), evaluando la relevancia de los fragmentos recuperados con `demo/demo_eval.jsonl`.
- Investigacion sobre entrenamiento desde cero en hardware de consumo: la receta documentada en `docs/V4_TRAINING.md` permite reproducir el entrenamiento en una T4 y estudiar el efecto de presupuestos reducidos (1000 pasos) sobre la calidad del modelo.
- Pruebas de integracion de wrappers de cache KV: el modelo y su cargador (`scratch_kv_cache`) sirven como banco de pruebas para implementaciones propias de atencion con cache en PyTorch.
- Evaluacion comparativa de generadores en RAG: dado que el autor recomienda usar un generador mas potente para respuestas utiles, el modelo puede actuar como linea base debil en experimentos de evaluacion de calidad de respuestas generadas.
- Docencia y talleres sobre IA generativa: su tamano (187 M de parametros), su licencia permisiva en la practica y su documentacion abierta lo hacen adecuado para talleres donde no se dispone de GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida final de validacion LM | 0,798 |
| Perdida final de entrenamiento | 1,02 |
| Pasos de optimizacion | 1000 |
| Tiempo de entrenamiento (Colab T4) | ~23 minutos |

El autor advierte explicitamente de que la perdida LM no mide la correccion en preguntas y respuestas y de que las generaciones de muestra suelen ser repetitivas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 187,4 M de parametros en precision completa (FP32) el checkpoint ocupa aproximadamente 0,75 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (Colab); para inferencia es suficiente cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090) o incluso CPU para pruebas puntuales.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: el modelo se carga con el wrapper propio del proyecto (`scratch_kv_cache.load_kv_model`) y scripts de Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales con otros modelos. Como referencia cualitativa por tamano y categoria (modelos pequenos para RAG y generacion de texto):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| insept-V4 | 187,4 M | 2048 | other | Hugging Face (repo propio) |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos directamente comparables con datos verificables.

## Limitaciones y advertencias

- Modelo "toy" y infraentrenado segun el propio autor: las generaciones de muestra suelen ser repetitivas y no es un asistente fiable.
- La perdida LM baja (0,798) no implica correccion en preguntas y respuestas; hay que evaluar las respuestas generadas de forma honesta antes de afirmar calidad.
- El autor recomienda usar el pipeline RAG con un generador mas potente para obtener respuestas utiles.
- Sesgos conocidos: no documentados, pero al estar entrenado con datos del proyecto y posiblemente datos QRaMola, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: alto, dado el bajo presupuesto de entrenamiento y la naturaleza generativa del modelo.
- Limitaciones de contexto: ventana de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Limitaciones de idioma: solo tailandes e ingles; no se documenta soporte de castellano.
- Restricciones de licencia: la licencia es "other" y no se detallan los terminos; es necesario consultar el repositorio antes de un uso comercial.
- No se documenta soporte para tool calling, agentes ni modos de razonamiento avanzados, lo que limita su uso en produccion.
- El formato de pesos es un checkpoint `.pt` propietario del proyecto, no safetensors ni GGUF, lo que dificulta su integracion con herramientas estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jjanklsmom/insept-V4
- Repositorio del proyecto en GitHub: https://github.com/wippsanrinthailand80-commits/insept
- Documentacion del pipeline RAG (referenciada): `docs/V4_RAG.md` en el repositorio
- Receta de entrenamiento (referenciada): `docs/V4_TRAINING.md` en el repositorio
- Configuracion de arquitectura (referenciada): `configs/insept_v4.json`
- Configuracion del pipeline RAG (referenciada): `configs/rag_v4.json`
