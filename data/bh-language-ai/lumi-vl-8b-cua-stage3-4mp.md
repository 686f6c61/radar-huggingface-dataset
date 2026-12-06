# BH-Language-AI/lumi-vl-8b-cua-stage3-4mp

## Resumen

lumi-vl-8b-cua-stage3-4mp es un adaptador LoRA experimental para computer use (CUA) y GUI grounding, desarrollado por BH-Language-AI y publicado bajo licencia Apache-2.0. Se construye sobre el modelo base Qwen/Qwen3.5-9B, un transformer multimodal de 9,41 mil millones de parametros, 32 capas, dimension oculta de 4096 y una ventana de contexto de 262 144 tokens. El adaptador tiene como objetivo localizar elementos de interfaz grafica y ejecutar acciones sobre ellos a partir de capturas de pantalla a resolucion 4 MP.

El modelo es la tercera etapa de una linea de adaptadores sobre el mismo base. Segun la propia model card, esta etapa rinde peor que la etapa 2 en todas las resoluciones evaluadas: 59,75 % frente a 64,5 % en 4 MP, y 48,5 % frente a 51,25 % en 2 MP sobre un conjunto de 400 muestras. El autor identifica que la mejora asociada a 4 MP proviene de la resolucion y no del entrenamiento con el dataset de recoleccion (harvest), que resulto mayoritariamente web y perjudico ligeramente el resultado.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de GUI grounding de tamano medio con contexto muy largo; por otro, sirve como caso de estudio de un resultado negativo publicado con transparencia. El autor marca el modelo explicitamente como experimental y no recomendado para produccion, y remite a la etapa 2 como opcion preferente dentro de la misma linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto) sobre Qwen3.5-9B; adaptador LoRA (PEFT) |
| Parametros totales | 9,41 B (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens (262k) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el base se distribuye en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors/bf16 |
| Capas | 32 |
| Dimension oculta | 4096 |
| Precision de referencia | bf16, aproximadamente 18,8 GB |
| Tamano del repo | 0,5 GB |
| Etapas de entrenamiento | 800 pasos, 4 MP, lr 4e-5, inicializado desde Stage-2 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal que procesa texto e imagen, con 32 capas, hidden size de 4096 y contexto de 262k tokens. Sobre el se aplica un adaptador LoRA orientado a GUI grounding y computer use, entrenado en tres etapas sucesivas. Esta ficha corresponde a la etapa 3, inicializada desde los pesos de la etapa 2 y entrenada durante 800 pasos a resolucion de 4 MP con una tasa de aprendizaje de 4e-5.

El cambio principal de esta etapa es la incorporacion de un dataset de recoleccion (harvest) de 2.591 muestras con un peso 4x, compuesto por contenido web (wiki, documentacion, GitHub, Hugging Face, Hacker News) y elementos de interfaz de escritorio (Windows Settings, Explorer, Wordpad, Paint y la UI del propio harness de evaluacion). El dataset es privado (`datasets/BH-Language-AI/cua-harvest-data`). El hallazgo declarado por el autor es que la mejora observada a 4 MP procede de la resolucion y no del entrenamiento con harvest, y que la composicion mayoritariamente web de este ultimo introdujo ruido. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa para este adaptador.

## Capacidades

- GUI grounding: localizacion de elementos de interfaz (botones, campos, menus) sobre capturas de pantalla, con evaluacion a 2 MP y 4 MP.
- Computer use: generacion de acciones sobre la interfaz a partir de una instruccion en lenguaje natural y una captura.
- Procesamiento multimodal: entrada conjunta de imagen y texto heredada del base Qwen3.5-9B.
- Contexto largo: ventana de 262k tokens, util para historiales de interaccion o capturas acompanadas de documentacion extensa.
- Generacion de texto y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; el adaptador se centra en grounding, no en planificacion.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluacion de investigacion en GUI grounding: el adaptador sirve como punto de comparacion reproducible frente a la etapa 2 y a otros adaptadores de la misma linea, usando el benchmark publicado con predicciones por item y scorer.
- Prototipado de agentes de escritorio: permite experimentar con localizacion de elementos en pantallas de Windows (Settings, Explorer, Wordpad, Paint) antes de invertir en un modelo mayor o en una cascada.
- Automatizacion de tareas de soporte interno: dado que el base mantiene 262k tokens de contexto, se puede alimentar una captura junto con un manual de procedimiento largo y pedir la accion correspondiente.
- Generacion de datos de entrenamiento: las predicciones del adaptador sobre capturas propias pueden usarse como etiquetas debiles para curar datasets de grounding especificos de escritorio, que es precisamente la siguiente linea de trabajo declarada por el autor.
- Analisis de regresiones por resolucion: util para medir cuanto aporta realmente subir de 2 MP a 4 MP en un pipeline de computer use, con el caveat de que esta etapa concreta no es la mejor de la serie.
- Docencia y divulgacion: ejemplo documentado de resultado negativo con numeros, comando de evaluacion y dataset descrito, adecuado para explicar practicas de publicacion transparente en IA.
- No se recomienda su uso en produccion ni en atencion al cliente automatizada, segun la propia model card.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a la evaluacion interna de la linea de adaptadores sobre 400 muestras (n=400) a dos resoluciones:

| Adaptador | 2 MP (n=400) | 4 MP (n=400) |
|---|---|---|
| Stage-2 (recomendado por el autor) | 51,25 % | 64,5 % |
| Stage-3 (este modelo) | 48,5 % | 59,75 % |

El autor menciona ademas un resultado de 59,75 % (239/400 muestras) como cifra de este modelo y aclara que el 85,71 % (1.355/1.581) corresponde a una cascada de tres modelos (27B + Indeed-UI-32B + KV-Ground-8B) publicada por separado como `GAMA-Cascade`, no a este adaptador. No se han publicado resultados de MMLU, HumanEval, GSM8K ni ScreenSpot-Pro completos para este modelo concreto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el base en bf16 ocupa aproximadamente 18,8 GB, por lo que la inferencia completa requiere alrededor de 20-24 GB de VRAM sumando cache de activaciones y el adaptador.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin cuantizar; RTX 4090 (24 GB) al limite en bf16 con batches pequenos.
- GPU de consumo: cabe en RTX 4090 y en RTX 3090 (24 GB) en bf16 con `device_map="auto"`; en GPUs de 16 GB o menos seria necesario cuantizar, aunque no se documentan recetas de cuantizacion para este adaptador.
- Despliegue: la model card solo documenta uso con `transformers` + `peft` (`AutoModelForCausalLM`, `AutoTokenizer`, `device_map="auto"`, `torch_dtype="auto"`). Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible. La evaluacion a 4 MP implica procesar imagenes de alta resolucion, lo que incrementa el coste del encoder visual respecto a 2 MP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GUI (4 MP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-stage3-4mp (este) | 9,41 B base + LoRA | 262k | 59,75 % (n=400) | Apache-2.0 | Hugging Face, 92 descargas |
| lumi-vl-8b-cua Stage-2 | mismo base + LoRA | 262k | 64,5 % (n=400) | Apache-2.0 | misma organizacion |
| GAMA-Cascade (cascada de 3 modelos) | 27B + Indeed-UI-32B + KV-Ground-8B | no disponible | 85,71 % (1.355/1.581) | no disponible | Hugging Face (`BH-Language-AI/gama-cascade-sspro`) |
| Qwen/Qwen3.5-9B (base sin adaptar) | 9,41 B | 262k | no disponible | Apache-2.0 | Hugging Face |

La comparacion relevante es interna a la linea: la etapa 2 supera a esta etapa 3 en ambas resoluciones, y la cascada de tres modelos supera ampliamente a cualquier adaptador individual a costa de un coste de inferencia mucho mayor.

## Limitaciones y advertencias

- Marcado explicitamente como EXPERIMENTAL y no recomendado para produccion por el propio autor.
- Rendimiento inferior a la etapa 2 en todas las resoluciones evaluadas; no es la mejor opcion ni siquiera dentro de su propia familia.
- El dataset de recoleccion era mayoritariamente web y degrada el rendimiento en tareas de escritorio; el autor lo reconoce como causa probable del resultado.
- Evaluacion limitada a 400 muestras por resolucion en el benchmark interno; no hay resultados publicados en benchmarks estandar como ScreenSpot-Pro completo para este adaptador.
- Riesgo de alucinacion en la localizacion de elementos: un grounding incorrecto puede derivar en acciones erroneas sobre la interfaz, con impacto real si se usa en automatizacion.
- Sesgos: no documentados en la informacion disponible; al heredar el base Qwen3.5-9B, arrastra los sesgos de sus datos de entrenamiento.
- Idiomas soportados no documentados; la model card esta parcialmente en serbio y los ejemplos de uso estan en ese idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la condicion experimental y el bajo rendimiento desaconsejan ese escenario.
- Repositorios espejo (GitCode, AtomGit, CSDN) pueden estar desactualizados; la unica version mantenida es la de Hugging Face, con correcciones como el tokenizer del 2026-12-05.
- El dataset de entrenamiento es privado, lo que limita la reproducibilidad completa del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-stage3-4mp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cascada GAMA (resultados medidos del sistema): https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Benchmark GUI y scorer: https://github.com/gamai-io/cua
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas (gama-mandate 1.0.58): https://doi.org/10.5281/zenodo.24732646
- Dataset de recoleccion (privado): datasets/BH-Language-AI/cua-harvest-data
