# hanzoai/zen-musician

## Resumen

Zen Musician (Hanzo AI Edition) es un modelo de generacion de musica a partir de letras y texto, empaquetado por Hanzo AI y la Zoo Labs Foundation dentro de su linea Zen LM. Se trata de un reempaquetado de la etapa 1 del pipeline YuE de M-A-P (`m-a-p/YuE-s1-7B-anneal-en-cot`), no de un modelo entrenado desde cero por Hanzo. El modelo esta orientado a desarrolladores que necesitan integrar generacion de canciones en flujos agenticos y en la nube de Hanzo (`api.hanzo.ai`, `hanzo-engine`).

Arquitectura `LlamaForCausalLM` de aproximadamente 6,2 mil millones de parametros con vocabulario de 83 968 tokens (firma de YuE), hidden size 4096 y 32 capas. Es la primera etapa del pipeline: convierte letras y descripciones en una representacion intermedia que despues debe pasar por el modelo de etapa 2 (`m-a-p/YuE-s2-1B-general`) para obtener audio final. Su relevancia actual radica en que ofrece una distribucion con licencia Apache-2.0 y pesos en `safetensors`, compatible con `transformers` y text-generation-inference, pensada para despliegue en produccion y entornos agenticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, etapa 1 del pipeline YuE) |
| Parametros totales | 6.224.613.376 (~6,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano aproximado de 12,5 GB, pipeline `text-to-audio`, `hidden_size` 4096, 32 capas y vocabulario de 83 968 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer causal tipo Llama (`LlamaForCausalLM`) de 7B nominales, con 4096 dimensiones ocultas, 32 capas y un vocabulario de 83 968 tokens, que es la firma caracteristica de la familia YuE. En el pipeline YuE, esta etapa 1 actua como un modelo de lenguaje musical: genera la secuencia de tokens que representa la composicion a partir de las letras y del prompt de estilo, y la etapa 2 (un modelo separado de 1B) es la encargada de decodificar esa representacion en audio.

No se ha realizado ningun entrenamiento desde cero por parte de Hanzo AI: el modelo es un reempaquetado de `m-a-p/YuE-s1-7B-anneal-en-cot` de M-A-P, que originalmente incorpora ajuste fino con annealing y un enfoque de chain-of-thought (segun la nomenclatura `anneal-en-cot` del checkpoint original). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de musica a partir de letras en ingles (texto a audio en la etapa 1 del pipeline YuE).
- Generacion condicionada por prompt de estilo o genero musical, segun el flujo de YuE.
- Capacidad de razonamiento musical intermedio mediante la representacion en tokens de la composicion.
- Integracion con `transformers` y text-generation-inference.
- Compatibilidad declarada con endpoints de Hanzo Cloud y `hanzo-engine`, orientada a uso agentico.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles.
- Multilingue: solo ingles (`en`).

## Casos de uso

- Generacion de canciones completas en produccion: el modelo actua como etapa 1 del pipeline YuE; combinado con `m-a-p/YuE-s2-1B-general`, permite pasar de letras y un prompt de estilo a audio. Es adecuado para plataformas que quieran ofrecer composicion musical automatizada sin entrenar un modelo propio.
- Prototipado de bandas sonoras y demos musicales: desarrolladores de herramientas DAW o asistentes creativos pueden integrar el modelo para generar borradores rapidos a partir de letras escritas por el usuario, aprovechando su licencia Apache-2.0 para uso comercial.
- Investigacion en generacion de musica simbolica: el modelo sirve como base para experimentos academicos sobre representaciones tokenizadas de musica y sobre pipelines de dos etapas, al estar disponible como checkpoint abierto.
- Pipelines agenticos en Hanzo Cloud: gracias a la compatibilidad declarada con `api.hanzo.ai` y `hanzo-engine`, el modelo puede exponerse como endpoint dentro de flujos multi-paso donde un agente genera letras y luego invoca la sintesis musical.
- Aplicaciones educativas de composicion: herramientas para ensenar teoria musical pueden mostrar como un prompt de letra y estilo se transforma en una composicion intermedia antes de la sintesis final.
- Experimentacion con cuantizacion y despliegue: el checkpoint en `safetensors` con 6,2B parametros permite probar tecnicas de cuantizacion y servir el modelo via text-generation-inference en infraestructura propia, aunque no se documentan recetas oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por tamano (~6,2B parametros en `safetensors`, repositorio de 12,5 GB), el peso en precision completa rondaria los 12-13 GB; en cuantizacion de 8 bits o 4 bits se reduciria sustancialmente, aunque no hay cuantizaciones publicadas en la informacion disponible.
- GPU recomendadas: no disponibles. Para inferencia en precision completa o mixta, tarjetas con 16-24 GB de VRAM del tipo RTX 4090 o GPU de centro de datos como A100/H100 son el rango tipico para modelos de este tamano, aunque no se especifica en la documentacion.
- Cabida en GPU de consumo: probable en GPUs con 24 GB o mas si se aplica cuantizacion, pero no confirmado por el autor.
- Opciones de despliegue: `transformers` y text-generation-inference (declarados en tags), endpoints compatibles con Hanzo Cloud. No se documenta soporte de llama.cpp, Ollama u otras herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen-musician | ~6,2 B | no disponible | Texto a musica (etapa 1 YuE) | Apache-2.0 | Hugging Face |
| m-a-p/YuE-s1-7B-anneal-en-cot | 7 B (nominal) | no disponible | Texto a musica (etapa 1 YuE) | Apache-2.0 | Hugging Face |
| m-a-p/YuE-s2-1B-general | ~1 B | no disponible | Texto a musica (etapa 2, decodificacion a audio) | Apache-2.0 (segun proyecto YuE) | Hugging Face |

El modelo de Hanzo es, en esencia, un reempaquetado del checkpoint de M-A-P; la comparativa relevante es frente al original y a la etapa 2 del mismo pipeline, que es complementaria y no alternativa. No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo de texto a audio final: requiere la etapa 2 de YuE (`m-a-p/YuE-s2-1B-general`) para producir audio.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No es un modelo entrenado por Hanzo AI; toda la atribucion y las posibles limitaciones del checkpoint original de M-A-P aplican.
- No se documentan cuantizaciones oficiales ni recetas de despliegue optimizadas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; al ser un modelo de generacion musical, el riesgo se traslada a contenido musical incoherente o letras no alineadas con el prompt.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del proyecto YuE original antes de uso comercial en produccion.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria amplia del reempaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen-musician
- Modelo base de Hanzo: https://huggingface.co/zenlm/zen-musician
- Checkpoint original de la etapa 1: https://huggingface.co/m-a-p/YuE-s1-7B-anneal-en-cot
- Modelo de la etapa 2: https://huggingface.co/m-a-p/YuE-s2-1B-general
- Repositorio del proyecto YuE: https://github.com/multimodal-art-projection/YuE
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Coleccion Zen Musician: https://huggingface.co/collections/zenlm/zen-musician-music-generation
- Zoo Labs Foundation: https://zoo.ngo
- API de Hanzo: https://api.hanzo.ai
