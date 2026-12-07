# atom-llm/atom-Qwen3-4B-Thinking-2507-refmem

## Resumen

atom-Qwen3-4B-Thinking-2507-refmem es un ajuste fino del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, desarrollado por el equipo atom-llm (Farid Adilazuarda, Piotr Nawrot y Edoardo M. Ponti). El modelo aplica RLVR (Reinforcement Learning with Verifiable Rewards) sobre prompts de hasta 160.000 tokens e incorpora un mecanismo denominado RefMem (refreshable memory), en el que la caché KV se trata como un estado aprendido cuyas entradas se vuelven a decidir en cada cruce de ventana.

El problema que aborda es el entrenamiento y la inferencia en contextos largos con un coste de memoria contenido: en lugar de mantener una caché KV completa que crece linealmente con la longitud de la secuencia, RefMem aprende qué entradas conservar y cuáles descartar. Segun los resultados publicados por el autor, RefMem alcanza un 56,0 % de media en tareas de contexto largo, practicamente a la par que la memoria completa (56,8 %) pero con menor huella.

El modelo conserva la arquitectura base de Qwen3 (transformer denso de 4.028 millones de parametros) y la licencia Apache 2.0. Requiere el paquete `atom` instalado desde GitHub y `trust_remote_code=True` para cargarse, y puede servirse con SGLang v0.5.23 mediante un modulo especifico (`sglang_atom.serve`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3) con memoria refrescable RefMem |
| Parametros totales | 4.028.016.128 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | entrenado con prompts de hasta 160K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB), requiere `custom_code` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Thinking-2507, un transformer denso de 4.028 millones de parametros con modo de razonamiento (thinking). Sobre esa base, atom-llm aplica RLVR sobre prompts de hasta 160.000 tokens y sustituye la gestion estandar de la cache KV por RefMem: la cache se modela como un estado aprendido cuyas entradas se re-deciden en cada cruce de ventana, de modo que el modelo aprende dinamicamente que informacion retener a medida que la secuencia avanza.

La innovacion principal es, por tanto, el mecanismo de memoria adaptativa, que permite entrenar e inferir en contextos muy largos reduciendo el coste de memoria frente a la cache completa. El modelo requiere codigo personalizado (`trust_remote_code=True`) y el paquete `atom` para funcionar; el autor proporciona ademas un servidor compatible con la API de OpenAI sobre SGLang v0.5.23 con el brazo de memoria `mw`.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (heredado de Qwen3-4B-Thinking-2507).
- Procesamiento de contexto largo: entrenado con prompts de hasta 160K tokens.
- Memoria refrescable (RefMem) que reduce la huella de la cache KV en secuencias largas.
- Respuesta a preguntas sobre documentos y corpus extensos (evaluado en MRCR, LongBench v1 y v2, CorpusQA, DocMath y FRAMES).
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Servicio compatible con la API de OpenAI a traves de SGLang.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Idiomas soportados: no disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o expedientes de decenas de miles de tokens en una sola pasada, apoyandose en RefMem para mantener la memoria acotada; es adecuado por su entrenamiento especifico con prompts de hasta 160K tokens.
- Question answering sobre corpus tecnicos: en escenarios tipo CorpusQA o DocMath, el modelo responde preguntas que requieren localizar y combinar informacion dispersa a lo largo de un corpus largo.
- Razonamiento multi-documento: tareas tipo FRAMES, donde hay que integrar hechos de varias fuentes, encajan con el modo thinking del modelo y su ventana extendida.
- Asistentes de investigacion: resumen y sintesis de articulos o transcripciones largas manteniendo coherencia entre secciones gracias a la memoria refrescable.
- Servicio de inferencia en produccion con API OpenAI: desplegando el servidor SGLang de atom, se puede exponer el modelo como endpoint compatible con clientes existentes.
- Procesamiento de historiales de conversacion largos: atencion al cliente o soporte tecnico con sesiones de muchos turnos, donde la cache KV comprimida reduce el coste por sesion.
- Experimentacion en investigacion sobre memoria en LLM: el modelo sirve como referencia reproducible para comparar RefMem frente a memoria completa o DMS.

## Benchmarks y rendimiento

Precision (%) en tareas de contexto largo, media de tres semillas. *Capped* es la proporcion de respuestas que alcanzaron el limite de tokens.

| Memoria | MRCR | LongBench v2 | CorpusQA | DocMath | FRAMES | LongBench v1 QA | Media | Capped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full | 49,3 | 44,7 | 57,0 | 62,6 | 65,6 | 61,4 | 56,8 | 0,3 |
| **RefMem** | **45,6** | **45,9** | **56,6** | **62,7** | **64,0** | **61,3** | **56,0** | **0,6** |
| DMS | 43,2 | 42,5 | 55,1 | 62,4 | 62,5 | 60,2 | 54,3 | 0,3 |

RefMem queda 0,8 puntos por debajo de la memoria completa en la media, pero supera a DMS en 1,7 puntos y mejora a la memoria completa en LongBench v2 (+1,2) y DocMath (+0,1).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para pesos (4.028 M de parametros), mas la cache KV comprimida de RefMem y el overhead de activaciones; en la practica se recomienda al menos 16 GB para secuencias largas.
- GPU recomendadas: A100 (40/80 GB) o H100 para contextos cercanos a 160K tokens; RTX 4090 (24 GB) puede servir para contextos moderados en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB (RTX 4080/4090, por ejemplo) para contextos no extremos; los pesos en bf16 ocupan unos 8 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el paquete `atom`, o el servidor SGLang v0.5.23 incluido en el repositorio (`sglang_atom.serve --arm mw`), que expone una API compatible con OpenAI.
- llama.cpp, Ollama o TGI: no disponibles para este modelo en la informacion proporcionada (requiere codigo personalizado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en tareas largas | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| atom-Qwen3-4B-Thinking-2507-refmem | 4.028 M | hasta 160K (entrenamiento) | 56,0 (RefMem) | Apache 2.0 | Hugging Face, requiere paquete `atom` |
| Qwen3-4B-Thinking-2507 (base) | 4.028 M | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Memoria completa (variante del paper) | 4.028 M | hasta 160K | 56,8 | Apache 2.0 | solo como referencia experimental |
| DMS (variante del paper) | 4.028 M | hasta 160K | 54,3 | Apache 2.0 | solo como referencia experimental |

Las variantes Full y DMS son brazos de comparacion del propio paper, no modelos publicados de forma independiente. No se dispone de datos de benchmarks de otros modelos de 4B en la informacion proporcionada para una comparacion externa.

## Limitaciones y advertencias

- Requiere codigo personalizado (`trust_remote_code=True`) y el paquete `atom` instalado desde GitHub; no funciona con una carga estandar de transformers sin esas dependencias.
- El soporte de servido esta limitado a SGLang v0.5.23 con el modulo `sglang_atom`; no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI.
- En la media de tareas largas queda 0,8 puntos por debajo de la memoria completa, con una caida mas acusada en MRCR (45,6 frente a 49,3).
- La tasa de respuestas truncadas (Capped) es mayor que en memoria completa (0,6 % frente a 0,3 %).
- Idiomas soportados no documentados; el comportamiento multilingue heredado de Qwen3 no esta verificado en esta ficha.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Modelo con muy poca traccion (9 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de codigo de terceros (`atom`, SGLang) debe revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atom-llm/atom-Qwen3-4B-Thinking-2507-refmem
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper (PDF en el repositorio): https://github.com/atom-llm/atom/blob/main/paper.pdf
- Codigo: https://github.com/atom-llm/atom
- Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
