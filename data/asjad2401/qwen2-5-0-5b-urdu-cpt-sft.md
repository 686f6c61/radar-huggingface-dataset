# asjad2401/qwen2.5-0.5b-urdu-cpt-sft

## Resumen

El modelo `asjad2401/qwen2.5-0.5b-urdu-cpt-sft` es un ajuste fino bilingüe urdu-inglés derivado de Qwen/Qwen2.5-0.5B, desarrollado por Muhammad Asjad (CMS ID 454597) como proyecto de la asignatura CS 417 Large Language Models. Se trata de un modelo compacto de 494 millones de parámetros (0,5B) orientado a generación de texto conversacional en urdu e inglés, entrenado en dos fases: preentrenamiento continuado (CPT) y ajuste supervisado (SFT).

Su relevancia radica en mejorar el modelado del urdu, un idioma poco representado en los modelos base: reduce la perplejidad en urdu de 11,74 (modelo base) a 5,81, mantiene las respuestas en el idioma del prompt en un 100 % de los casos (frente al 58 % del base y el 88 % del Instruct) y obtiene una puntuación de juez de 4,42 sobre 10 en 60 prompts. El repositorio tiene 1,0 GB y está publicado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (causal LM, decoder-only); detalles de capas no disponibles en la informacion proporcionada |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; solo se indica el formato, no cuantizaciones publicadas) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer causal de 494 millones de parámetros, y se somete a full fine-tuning en dos etapas. En la primera, de preentrenamiento continuado (CPT), se entrenan 30 millones de tokens con una composicion del 75 % de urdu (Wikipedia en urdu depurada, VOA Urdu y CC-100) y un 25 % de replay en ingles (FineWeb-Edu), con learning rate 5e-5 y scheduler coseno. En la segunda, de ajuste supervisado (SFT), se entrenan 15.200 conversaciones en formato ChatML (urdu-instruct, Urdu Alpaca, English Alpaca y pares de traduccion urdu-ingles) durante 2 épocas con learning rate 2e-5, calculando la perdida unicamente sobre los tokens del asistente.

La innovacion practica de esta receta es doble: el replay de ingles en la fase CPT mitiga el olvido catastrófico del idioma ingles, y el calculo de perdida solo sobre tokens del asistente en la fase SFT ayuda a mantener el formato conversacional y la adherencia al idioma del prompt. El autor reporta que la perplejidad en ingles empeora ligeramente (de 14,13 a 17,05), un efecto esperado por el CPT. No se menciona el uso de RLHF, DPO u otras técnicas de alineacion.

## Capacidades

- Generacion de texto conversacional bilingüe urdu-ingles en formato ChatML.
- Mejora notable del modelado del urdu: perplejidad de 5,81 frente a 11,74 del modelo base.
- Adherencia al idioma del prompt en el 100 % de los 60 prompts evaluados, frente al 58 % del base y el 88 % del Instruct.
- Capacidad de respuesta a instrucciones sencillas en urdu e ingles (SFT sobre conjuntos Alpaca e instrucciones en urdu).
- Traduccion urdu-ingles en escenarios basicos (los pares de traduccion formaban parte del SFT), aunque la direccion ingles→urdu es debil segun el autor.
- Razonamiento y codigo muy limitados por el tamano de 0,5B (capacidad inherente a la escala, no documentada de forma especifica).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think no mencionadas).

## Casos de uso

- Asistente conversacional en urdu para atencion al cliente basica: el SFT sobre urdu-instruct y el 100 % de adherencia al idioma permiten mantener respuestas en urdu en turnos sencillos, con la ventaja de ejecutarse en hardware muy modesto.
- Generacion de texto en urdu para contenidos y borradores: con perplejidad de 5,81, el modelo produce urdu mas fluido que el Qwen2.5-0.5B base, util para redaccion de parrafos cortos, resumenes y descripciones.
- Traduccion urdu→ingles de frases cortas: los pares de traduccion del SFT habilitan traduccion basica en esa direccion, apropiada para preprocesado ligero en pipelines.
- Prototipado de chatbilingüe en entornos educativos: el formato ChatML y el codigo de uso de 10 lineas permiten experimentar con LLMs conversacionales en un portatil sin GPU dedicada.
- Evaluacion comparativa de recetas CPT + SFT: el autor publica perplejidades, puntuaciones de juez y adherencia al idioma, lo que lo convierte en una referencia reproducible para experimentos de adaptacion linguistica a bajo coste.
- Asistente de ajuste fino como modelo docente: por su tamano (0,5B) y su codigo publico en GitHub, sirve para ensenar las fases de preentrenamiento continuado, replay de idioma y SFT con perdida enmascarada.
- Clasificacion y generacion corta en ingles con vocabulario sencillo: aunque con algo de perdida de calidad en ingles tras el CPT, sigue siendo util para tareas de generacion corta y baja latencia en local.

## Benchmarks y rendimiento

El autor publica una evaluacion propia en la model card (perplejidad, puntuacion de juez de 1 a 10 sobre 60 prompts y porcentaje de respuestas en el idioma del prompt). No hay datos de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Modelo | PPL urdu | PPL ingles | Juez (1-10, 60 prompts) | Respuestas en idioma del prompt |
|---|---:|---:|---:|---:|
| Qwen2.5-0.5B | 11,74 | 14,13 | 2,32 | 58 % |
| Qwen2.5-0.5B-Instruct | 12,54 | 14,93 | 3,62 | 88 % |
| Este modelo (CPT + SFT) | 5,81 | 17,05 | 4,42 | 100 % |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, alrededor de 1,0 GB de pesos mas overhead de activaciones y KV, aproximadamente 1,5-2,0 GB; en cuantizacion de 4 bits, aproximadamente 0,3-0,5 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM en fp16 (GTX 1650, RTX 3060, T4, L4, A10); en CUDA de centro de datos funciona en A100/H100 sin ser necesarios.
- Cabe en GPU de consumo: si, cualquier GPU consumer moderna (RTX 3060, 4070, 4090) e incluso en CPU con llama.cpp si se dispone de pesos GGUF convertidos.
- Opciones de despliegue: Hugging Face `transformers` (metodo documentado en la model card), vLLM y TGI para servicio, llama.cpp/Ollama tras conversion a GGUF (no se distribuyen GGUF en el repo; solo safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de 0,5B cabe esperar generacion en tiempo real en GPU consumer y decenas de tokens por segundo en CPU, pero son inferencias no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PPL urdu / juez) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| asjad2401/qwen2.5-0.5b-urdu-cpt-sft | 0,5B | No disponible | 5,81 / 4,42 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B | 0,5B | No disponible | 11,74 / 2,32 | Apache 2.0 | Hugging Face (base oficial) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible | 12,54 / 3,62 | Apache 2.0 | Hugging Face (instruct oficial) |

## Limitaciones y advertencias

- Riesgo alto de alucinacion factual: con 0,5B de parametros el propio autor advierte de que el modelo inventa hechos con frecuencia; no debe usarse para respuestas factuales.
- Traduccion ingles→urdu debil segun la model card, pese a incluir pares de traduccion en el SFT.
- Olvido parcial del ingles: la perplejidad en ingles empeora de 14,13 a 17,05 tras el CPT y el seguimiento de instrucciones en ingles queda ligeramente por debajo de un modelo solo SFT.
- Modelo muy pequeno (494 millones de parametros): capacidad limitada de razonamiento, matematicas, codigo y tareas de multiples pasos; no soporta tool calling ni agentes.
- Cobertura linguistica restringida a urdu e ingles; no se documenta el comportamiento en otros idiomas.
- Contexto maximo no documentado: no debe asumirse una ventana larga sin verificar el max_position_embeddings del modelo base.
- Licencia Apache 2.0 permisiva para uso comercial, pero el desarrollo es un proyecto academico sin evaluacion independiente ni soporte; el repositorio no tiene descargas ni likes.
- No se publican cuantizaciones precalculadas ni resultados en benchmarks estandar, lo que dificulta comparar de forma objetiva con modelos de la misma escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asjad2401/qwen2.5-0.5b-urdu-cpt-sft
- Codigo del proyecto: https://github.com/asjad2401/urdu-english-qwen-cpt-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
