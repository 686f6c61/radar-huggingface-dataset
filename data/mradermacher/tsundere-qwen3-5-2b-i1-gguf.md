# mradermacher/tsundere-qwen3.5-2b-i1-GGUF

## Resumen

`mradermacher/tsundere-qwen3.5-2b-i1-GGUF` es una coleccion de cuantizaciones GGUF del modelo `tinyopsec/tsundere-qwen3.5-2b`, un ajuste fino de tipo LoRA/SFT sobre una base Qwen3.5 de 2.000 millones de parametros, orientado a conversacion con personalidad "tsundere" y roleplay. El modelo original ha sido entrenado con tres datasets conversacionales en ingles (`arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`) y la version GGUF la publica mradermacher con cuantizaciones ponderadas mediante imatrix.

La relevancia de esta ficha radica en que se trata de un modelo pequeno (2B) con licencia Apache 2.0, pensado para ejecutarse en hardware modesto (incluso CPU o GPU de consumo) y con un estilo de respuesta muy especifico. Al estar disponible en GGUF con cuantizaciones desde ~0,9 GB hasta ~1,7 GB, es adecuado para prototipos de personajes conversacionales, demos locales y pruebas de roleplay sin depender de infraestructura en la nube. No obstante, la informacion publicada sobre arquitectura interna, contexto y benchmarks es muy limitada, por lo que esta ficha marca explicitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 2.000 millones (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo original `tinyopsec/tsundere-qwen3.5-2b` parte de una base Qwen3.5 de 2B parametros y se afina mediante LoRA y SFT (supervised fine-tuning) sobre tres datasets conversacionales en ingles con tematica tsundere/roleplay. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion exacta de los datos, ni si se aplico RLHF o DPO. La model card no detalla innovaciones tecnicas como decodificacion especulativa, atencion lineal o mecanismos de thinking.

La version publicada por mradermacher es una conversion a GGUF con cuantizaciones ponderadas por imatrix (generadas con `imatrix` y el pipeline de cuantizacion de llama.cpp). El repositorio incluye ademas cuantizaciones "estaticas" en `mradermacher/tsundere-qwen3.5-2b-GGUF`. El tamano del repo (26,1 GB) refleja el conjunto completo de variantes GGUF, no un unico peso.

## Capacidades

- Generacion de texto conversacional en ingles con estilo tsundere/roleplay.
- Mantenimiento de personaje y personalidad consistente en dialogos multi-turno (segun los datasets de entrenamiento).
- Respuestas orientadas a chat y conversacion abierta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no se garantiza otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Prototipos de personajes conversacionales: el modelo puede usarse en demos locales de chatbots con personalidad tsundere, aprovechando su ajuste SFT sobre datasets de roleplay para mantener un tono coherente en conversaciones multi-turno.
- Evaluacion de tecnicas de cuantizacion: al ofrecer 24 variantes GGUF desde IQ1 a Q6_K, es util para comparar calidad y velocidad de cuantizacion en un modelo 2B pequeno antes de aplicar la misma receta a modelos mayores.
- Inferencia en CPU o GPU de consumo: con cuantizaciones de 0,9-1,7 GB, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama, ideal para pruebas offline.
- Chatbots de entretenimiento en local: integrable en aplicaciones de escritorio o moviles que requieran un modelo pequeno y con licencia Apache 2.0 para uso comercial sin restricciones de atribucion complejas.
- Generacion de dialogos sinteticos: puede emplearse para producir conversaciones de estilo roleplay en ingles que sirvan como datos de aumento para otros proyectos de chat.
- Investigacion sobre ajuste fino de personalidad: sirve como caso de estudio de como un SFT con datasets pequenos y especificos modifica el comportamiento de un modelo base Qwen3.5 2B.
- Despliegue en entornos con recursos limitados: adecuado para edge computing o contenedores pequenos donde no caben modelos de 7B o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB segun cuantizacion (IQ2 ~0,9-1,0 GB; Q4_K_M ~1,4 GB; Q6_K ~1,7 GB), mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4060 o incluso iGPU con memoria compartida pueden ejecutarlo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama baja o media.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runtimes compatibles con GGUF. Para el modelo base en safetensors, transformers con aceleracion CUDA.
- Latencia y throughput estimados: no disponibles; al ser un modelo 2B cuantizado a 4 bits, se espera una generacion fluida en CPU moderna y muy rapida en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tsundere-qwen3.5-2b-i1-GGUF | 2B | No disponible | Apache 2.0 | GGUF | Ajuste roleplay tsundere en ingles |
| Qwen3.5-2B base | 2B | No disponible | Apache 2.0 | safetensors/GGUF | Modelo generalista sin ajuste de personalidad |
| Modelos roleplay 2B-3B (p. ej. variantes de Qwen/Llama) | 2-3B | Variable | Variable | GGUF | Alternativas de chat con personaje; datos concretos no disponibles |

No se dispone de datos de benchmarks ni de comparativas publicadas que permitan una comparacion cuantitativa rigurosa. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con datasets de anime/waifu y roleplay, puede reproducir estereotipos de genero y cliches propios de ese genero.
- Riesgo de alucinacion: presente como en cualquier modelo de 2B; el ajuste a roleplay puede priorizar la coherencia de personaje sobre la veracidad factual.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta publicada, por lo que no se debe asumir ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets de entrenamiento pueden tener sus propias condiciones; conviene revisar las licencias de `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 son de baja calidad y no se recomiendan para uso serio; se sugiere Q4_K_M o superior. El modelo esta orientado a chat/roleplay, no a tareas tecnicas como codigo, matematicas o tool calling.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/tsundere-qwen3.5-2b-i1-GGUF
- Modelo base: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/tsundere-qwen3.5-2b-GGUF
- Pagina de overview de mradermacher: https://hf.tst.eu/model#tsundere-qwen3.5-2b-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
