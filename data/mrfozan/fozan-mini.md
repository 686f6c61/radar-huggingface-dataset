# MrFozan/fozan-mini

## Resumen

Fozan Mini es un modelo de lenguaje de escala minima (735.232 parametros) desarrollado por el usuario independiente MrFozan. Se trata de un transformer decoder entrenado desde cero en la CPU de un portatil (Intel i3-1215U, 8 GB de RAM, sin GPU) sobre un corpus conversacional en indonesio creado a mano. Su relevancia no reside en su rendimiento, sino en su valor pedagogico y de demostracion: prueba que es posible entrenar y publicar un LLM completo (codigo, datos y pesos) sin infraestructura de GPU ni presupuesto.

El modelo emplea una arquitectura decoder-only de 4 capas, dimension 128, con RoPE, GQA, SwiGLU, RMSNorm y QK-norm, y un tokenizador a nivel de caracter de 70 tokens. La longitud de contexto es de 384 caracteres, lo que equivale aproximadamente a 2-4 frases. El checkpoint recomendado es el resultado de un fine-tuning supervisado (SFT) sobre 225 ejemplos de conversacion en indonesio.

Se publica bajo licencia MIT con todos los artefactos abiertos (pesos, dataset y repositorio de entrenamiento), lo que lo convierte en una referencia util para quienes quieran entender el ciclo completo de entrenamiento de un modelo de lenguaje a escala reducida, mas que en una herramienta para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer pre-norm, 4 capas, dim 128 |
| Parametros totales | 735.232 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 caracteres |
| Tipos de cuantizacion | INT8 opcional en `scripts/chat.py`; no se documentan otras |
| Idiomas soportados | Indonesio (id), registro coloquial |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); safetensors declarado en metadatos del repo |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con normalizacion previa (pre-norm), 4 capas y dimension oculta de 128. Incorpora embeddings posicionales rotatorios (RoPE) sin parametros de posicion, atencion con GQA (4 cabezas de query y 2 de clave-valor), MLP con activacion SwiGLU y hidden de 344, RMSNorm fusionado con QK-norm, y weight tying entre el embedding de entrada y la cabeza de salida. El tokenizador es a nivel de caracter con 70 tokens (4 especiales y 66 caracteres). Para inferencia en CPU se emplean SDPA (kernel fusionado de PyTorch), KV-cache durante la generacion y padding dinamico por lote.

El entrenamiento consta de dos etapas: un pretraining sobre texto crudo (40 epocas, 280 pasos) y un fine-tuning supervisado con enmascaramiento de perdida, calculando la perdida solo sobre los tokens de respuesta (60 epocas, 1020 pasos, learning rate 1e-3, batch 12). El checkpoint publicado es una media exponencial de pesos (EMA) de la epoca 52, seleccionada por una puntuacion de sonda generativa (3/8) y no por la menor perdida de validacion. Se documentan ademas experimentos opcionales de DPO y RL por muestreo de rechazo (RAFT) con recompensa por rubrica, aunque el checkpoint SFT es el recomendado. El dataset contiene 225 ejemplos en indonesio (186 conversaciones en 13 categorias y 39 entradas de diccionario), con respuestas deliberadamente cortas (media de 60 caracteres).

## Capacidades

- Generacion de texto conversacional en indonesio coloquial, limitada a respuestas cortas.
- Saludos, presentacion de identidad y descripcion de capacidades y limitaciones propias.
- Respuestas de cortesia, empatia y aclaracion de preguntas.
- Tareas simples de traduccion, resumen, explicacion y redaccion de borradores.
- Consultas de definicion sobre un diccionario mini integrado (39 entradas).
- Respuesta "no se" ante palabras raras, entrenada explicitamente para reducir invenciones.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Sin capacidades de vision, audio ni modo de razonamiento extendido.
- Multilinguismo practicamente inexistente: solo indonesio, con mezcla limitada de terminos en ingles.

## Casos de uso

- Docencia y divulgacion sobre entrenamiento de LLM: el modelo, su dataset y su repositorio permiten recorrer el pipeline completo (pretraining, SFT, DPO, RL, evaluacion) en una CPU domestica.
- Demostracion interactiva en navegador: el Space oficial ejecuta el modelo en el cliente sin servidor, util para talleres y charlas donde se quiera mostrar inferencia real de un transformer.
- Prototipado de interfaces conversacionales: sirve para validar flujos de chat multi-turno y formateo de mensajes antes de invertir en un modelo mayor.
- Pruebas de pipeline de datos y tokenizacion: su tokenizador a nivel de caracter y su dataset con campo `messages` permiten ensayar preprocesado, enmascaramiento de perdida y evaluacion por categorias.
- Experimentacion con tecnicas de alineacion: los checkpoints DPO y RAFT publicados permiten estudiar sobreajuste por DPO y muestreo de rechazo en un entorno de bajo coste.
- Benchmark de infraestructura de inferencia en CPU: util para medir latencia, uso de KV-cache y efecto de INT8 en hardware sin GPU antes de escalar a modelos mayores.
- Generacion de respuestas plantilla en indonesio para pruebas de integracion: permite rellenar entornos de desarrollo con texto en ese idioma sin depender de servicios externos.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| SFT, prueba de memorizacion (`[HAFAL]`) | 20/21 |
| SFT, prueba de capacidad nueva (`[BARU]`) | 7/22 |
| Perdida de validacion (checkpoint SFT) | 2,9433 |
| Puntuacion de sonda generativa (seleccion de checkpoint) | 3/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano del modelo (735.232 parametros); no se publican cifras oficiales.
- GPU recomendadas: no requiere GPU; el entrenamiento y la inferencia documentados se ejecutaron en CPU (Intel i3-1215U, 8 GB de RAM).
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el Space oficial lo ejecuta en el navegador.
- Opciones de despliegue: script propio `scripts/chat.py` (PyTorch, con SDPA y KV-cache) y la clase `ChatEngine` del paquete `fozan`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fozan Mini | 735.232 | 384 caracteres | Indonesio | MIT | Pesos, dataset y codigo abiertos |
| TinyStories-1M (Microsoft) | ~1 M | No disponible | Ingles | MIT | Pesos en Hugging Face |
| Karpathy nanoGPT (config. por defecto) | ~10 M | No disponible | Ingles | MIT | Codigo y pesos de ejemplo |
| Modelos de chat en indonesio de escala media (p. ej. Sahabat-AI) | Miles de millones | No disponible | Indonesio | No disponible | Pesos en Hugging Face |

La comparativa se limita a modelos de escala didactica o de nicho linguistico; no se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Con solo 225 ejemplos de entrenamiento no hay generalizacion: el modelo memoriza el estilo del dataset y responde de forma incoherente ante preguntas alejadas de el.
- Contexto de 384 caracteres, equivalente a 2-4 frases; no mantiene conversaciones largas ni documentos.
- Tokenizacion a nivel de caracter: ineficiente y con vocabulario muy limitado (66 caracteres).
- Sin acceso a internet ni conocimiento de hechos recientes o datos actualizados.
- No es apto para datos factuales, calculos complejos ni asesoramiento de ningun tipo.
- Puede repetir frases o producir texto sin sentido; la salida debe revisarse siempre.
- Idioma limitado al indonesio coloquial, con mezcla escasa de terminos en ingles.
- Licencia MIT: permite uso comercial, pero el modelo carece de la calidad minima para cualquier aplicacion en produccion.
- El checkpoint DPO presenta tendencia al sobreajuste (over-DPO); el SFT es el recomendado por el autor.
- Riesgo de sesgos derivado de un corpus pequeno y escrito por un unico autor; no se documenta ninguna evaluacion de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrFozan/fozan-mini
- Dataset: https://huggingface.co/datasets/MrFozan/fozan-mini-dataset
- Demo (Space): https://huggingface.co/spaces/MrFozan/fozan-mini-demo
- Repositorio GitHub: https://github.com/mahakammoonlightstudio-beep/llm-fozan
- Release v2.0.0 con checkpoints: https://github.com/mahakammoonlightstudio-beep/llm-fozan/releases/tag/v2.0.0
