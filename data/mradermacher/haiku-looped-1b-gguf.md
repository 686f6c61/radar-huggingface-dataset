# mradermacher/Haiku-Looped-1B-GGUF

## Resumen

Haiku-Looped-1B es un modelo de lenguaje de 1.432.519.552 parametros (aproximadamente 1,4 mil millones) desarrollado por mondk, especializado en la generacion de haikus y poemas cortos en ingles. La version aqui documentada es una cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base se entrena sobre el dataset mondk/Good-Haiku y emplea una arquitectura "looped" (con capas recurrentes o reutilizadas), una innovacion que busca aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros.

La relevancia de este modelo radica en su especializacion: frente a modelos generalistas, Haiku-Looped-1B esta afinado para una tarea creativa concreta y muy acotada, lo que lo hace util para experimentacion en generacion poetica, prototipado de aplicaciones literarias y estudio de arquitecturas looped en modelos pequenos. Al estar disponible en GGUF, se puede desplegar en CPU o en GPU modestas, lo que reduce la barrera de entrada para investigadores y desarrolladores.

No obstante, la informacion publicada es limitada: no se detallan la longitud de contexto, la licencia, los idiomas soportados ni los resultados de benchmarks, por lo que muchos apartados de esta ficha se marcan como "no disponible". La model card original del modelo base no esta incluida en la informacion proporcionada; solo se dispone de la model card de la cuantizacion de mradermacher.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas looped (reutilizadas), segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 1.432.519.552 (aprox. 1,4 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers presumiblemente safetensors, no confirmado |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer "looped", lo que sugiere que algunas capas se reutilizan o iteran varias veces durante el forward pass, una tecnica que permite aumentar la capacidad efectiva del modelo sin multiplicar el numero de parametros. Sin embargo, la informacion proporcionada no detalla el numero de capas, la dimension del hidden state, el numero de cabezas de atencion ni el mecanismo exacto de looping. El modelo base es mondk/Haiku-Looped-1B, y la version documentada es una cuantizacion estatica realizada por mradermacher con la libreria transformers y formato GGUF.

En cuanto al entrenamiento, solo se sabe que se uso el dataset mondk/Good-Haiku, orientado a la generacion de haikus y poemas cortos en ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. La model card de la cuantizacion no incluye estos detalles, y la del modelo base no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto creativo, especificamente haikus y poemas cortos en ingles.
- Generacion de "story" (relatos breves), segun los tags del modelo.
- Conversacion basica (tag "conversational" en los metadatos del Hub).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking".
- No se dispone de informacion sobre capacidades de codigo o matematicas; dado su tamano y especializacion, es previsible que sean limitadas, pero no se confirma.

## Casos de uso

- Generacion de haikus para aplicaciones literarias o educativas: el modelo esta afinado especificamente con el dataset Good-Haiku, por lo que puede producir poemas de 5-7-5 silabas en ingles con un estilo coherente y sin necesidad de prompts complejos.
- Prototipado de chatbots poeticos: gracias a su tamano reducido y a las cuantizaciones GGUF, se puede integrar en un chatbot ligero que responda con versos o relatos breves en tiempo real sobre CPU.
- Experimentacion con arquitecturas looped: investigadores pueden estudiar el comportamiento de capas reutilizadas en un modelo pequeno y comparar su eficiencia frente a transformers convencionales de parametros similares.
- Generacion de contenido para juegos o narrativa interactiva: el modelo puede producir relatos cortos o descripciones poeticas bajo demanda, con latencia baja en hardware de consumo.
- Educacion y talleres de IA: su tamano (0,7-1,6 GB en cuantizaciones) permite desplegarlo en portatiles y entornos docentes sin GPU dedicada, facilitando demostraciones practicas de generacion de texto.
- Filtrado o aumento de datasets poeticos: puede usarse para generar variaciones de haikus que amplien corpus de entrenamiento o para tareas de aumento de datos en proyectos de NLP creativo.
- Despliegue en dispositivos edge: al caber en menos de 1 GB en Q4_K_S, es viable en Raspberry Pi o moviles con llama.cpp, para aplicaciones de poesia generativa offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,7 GB (Q2_K) y 3,0 GB (f16), segun la tabla de cuantizaciones de la model card. La opcion recomendada Q4_K_M ocupa 1,0 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, GTX 1650 o superiores son suficientes. Para f16 se recomienda al menos 4 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Tambien es posible usar transformers con el modelo base en precision completa.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera una generacion fluida en CPU moderna (varios tokens por segundo) y muy rapida en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Haiku-Looped-1B (este) | 1,4 B | no disponible | no disponible | GGUF | Especializado en haikus y poesia |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Generalista, no especializado en poesia |
| Qwen2.5-1.5B | 1,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Generalista multilingue, con tool calling |
| SmolLM2-1.7B | 1,7 B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Generalista, entrenado con datos diversos |

La comparativa es orientativa: los modelos alternativos son generalistas y cuentan con documentacion y benchmarks publicos, mientras que Haiku-Looped-1B esta especializado y carece de datos publicos de rendimiento. No se dispone de informacion sobre modelos looped comparables de este tamano.

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no se puede confirmar si se permite uso comercial; es imprescindible contactar con el autor o revisar el modelo base antes de usarlo en produccion.
- El modelo solo declara soporte de ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.
- Riesgo de alucinacion y de generar poemas que no respeten la metrica 5-7-5, especialmente en cuantizaciones muy bajas (Q2_K, Q3_K_S).
- La especializacion en haikus implica un rendimiento previsiblemente pobre en tareas generales de razonamiento, codigo o matematicas.
- No se documentan sesgos conocidos, pero al entrenarse con un dataset especifico de haikus podria reflejar sesgos estilisticos o culturales de dicho corpus.
- La longitud de contexto es desconocida; para conversaciones multi-turno o entradas largas se debe probar empiricamente antes de confiar en el modelo.
- Las cuantizaciones Q3_K_M se marcan como "lower quality" en la model card; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Haiku-Looped-1B-GGUF
- Modelo base: https://huggingface.co/mondk/Haiku-Looped-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/mondk/Good-Haiku
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Haiku-Looped-1B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
