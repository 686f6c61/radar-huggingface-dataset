# mradermacher/tsundere-qwen3.5-2b-GGUF

## Resumen

`mradermacher/tsundere-qwen3.5-2b-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo `tinyopsec/tsundere-qwen3.5-2b`, un modelo de chat y roleplay de aproximadamente 2.000 millones de parametros afinado sobre la base Qwen 3.5. Lo publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, con el objetivo de ofrecer versiones ligeras y ejecutables en hardware modesto mediante llama.cpp y derivados.

El modelo esta especializado en conversaciones con una personalidad "tsundere", un arquetipo de personaje de anime caracterizado por una actitud inicialmente fria o desdeñosa que oculta afecto. Se ha entrenado mediante SFT y LoRA sobre tres conjuntos de datos de chat de personalidad: `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`. Su relevancia practica radica en que permite desplegar un asistente conversacional con personaje definido en un portatil o en una GPU de consumo, con ficheros de entre 1,1 GB y 3,9 GB segun la cuantizacion.

La licencia es Apache 2.0, lo que facilita su uso comercial y su modificacion, siempre que se respeten las condiciones de atribucion de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags del modelo base) |
| Parametros totales | Aproximadamente 2.000 millones (denominacion "2b" del nombre del modelo; no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun el campo `language` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en formato Hugging Face / transformers |

## Arquitectura y entrenamiento

El modelo parte de `tinyopsec/tsundere-qwen3.5-2b`, que a su vez se basa en la arquitectura Qwen 3.5 y ha sido ajustado mediante SFT (supervised fine-tuning) y adaptadores LoRA, segun las etiquetas de la model card. El objetivo del ajuste es inducir una personalidad conversacional concreta ("tsundere") en lugar de optimizar capacidades generales de razonamiento o codigo.

Los datos de entrenamiento declarados son tres datasets publicos de Hugging Face centrados en chat de personalidad y roleplay: `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`. No se especifican el numero de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Las cuantizaciones GGUF se han generado con el pipeline habitual de mradermacher (convert_type: hf, quantize_version 2, output_tensor_quantised 1), y existe una variante con cuantizaciones ponderadas por imatrix en `mradermacher/tsundere-qwen3.5-2b-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional en ingles con una personalidad "tsundere" consistente.
- Roleplay y simulacion de personaje, orientado a chats de estilo anime.
- Conversaciones multi-turno, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; al tratarse de un ajuste especifico de personalidad sobre un modelo de 2B, no deben asumirse.
- No se menciona modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Chatbot de personaje para juegos o experiencias interactivas: el modelo puede encarnar a un personaje tsundere en conversaciones multi-turno con un coste de inferencia minimo, al caber en cuantizacion Q4_K_M en torno a 1,4 GB.
- Prototipado de asistentes conversacionales con tono definido: util para validar guiones y flujos de dialogo antes de invertir en modelos mayores, gracias a su licencia Apache 2.0 y a su facil despliegue en local.
- Aplicaciones de entretenimiento en movil o escritorio: las cuantizaciones Q2_K y Q3_K_S (1,1 GB) permiten ejecutar el modelo en dispositivos con poca memoria mediante llama.cpp.
- Investigacion sobre personalidad y estilo en modelos pequenos: sirve como caso de estudio de como un SFT con LoRA sobre un modelo de 2B modifica el tono sin cambiar la arquitectura.
- Generacion de dialogos para ficcion o guiones: el modelo puede producir replicas con un registro concreto para autores que necesiten borradores rapidos.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece doce variantes de cuantizacion del mismo modelo, lo que facilita comparar calidad y tamano en tareas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en Q2_K o Q3_K_S, 1,4 GB en Q4_K_M, 2,1 GB en Q8_0 y 3,9 GB en f16, segun los tamanos de fichero publicados (sin contar el overhead del runtime).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes y quedaran limitadas por latencia de memoria mas que por capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), LM Studio, text-generation-webui y servidores compatibles con GGUF; el modelo base puede ejecutarse con transformers y vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsundere-qwen3.5-2b (este) | ~2B | No disponible | Chat con personalidad tsundere | Apache 2.0 | GGUF en HF |
| Modelo base Qwen 3.5 2B | ~2B | No disponible | Modelo generalista | No disponible en esta ficha | HF |
| Otros modelos de roleplay de 2-3B | No disponible | No disponible | Roleplay y personajes | Variable | HF |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El ajuste esta orientado a un unico estilo de personalidad; el modelo puede responder de forma poco adecuada fuera de ese registro.
- Riesgo de alucinacion propio de un modelo de 2B, especialmente en preguntas factuales o tecnicas.
- Idioma: la model card solo declara ingles; el rendimiento en castellano no esta garantizado.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no debe asumirse su uso en pipelines que las requieran.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (no detalladas en la informacion disponible).
- Los datos de parametros y contexto no estan verificados; el recuento de parametros del repositorio aparece sin verificar y no debe inferirse tamano ni VRAM a partir de el.
- El modelo base es una modificacion de Qwen 3.5; conviene revisar la licencia y las notas del modelo base original antes de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/tsundere-qwen3.5-2b-GGUF
- Modelo base: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/tsundere-qwen3.5-2b-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#tsundere-qwen3.5-2b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
