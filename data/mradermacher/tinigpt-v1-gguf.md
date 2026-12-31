# mradermacher/TiniGPT-v1-GGUF

## Resumen

TiniGPT-v1-GGUF es la version cuantizada en formato GGUF del modelo TiniGPT-v1, desarrollado por TiniLabs y distribuida por el usuario mradermacher. Se trata de un modelo de lenguaje de tipo GPT-2 entrenado desde cero, con un enfoque en modelos pequenos y eficientes, orientado a ejecucion en CPU. Con 12.179.800 parametros de pesos completos y un entrenamiento basado en EleutherAI/the_pile_deduplicated, el modelo esta disenado para escenarios donde los recursos computacionales son muy limitados.

La relevancia de esta ficha reside en que ofrece una version cuantizada en multiples formatos (desde IQ4_XS hasta f16) de un modelo extremadamente pequeno (12,2 millones de parametros), lo que permite su despliegue en entornos con hardware minimo, incluso en CPU. El modelo esta licenciado bajo Apache 2.0 y soporta unicamente el idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), entrenado desde cero |
| Parametros totales | 12.179.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

TiniGPT-v1 es un modelo de lenguaje basado en la arquitectura GPT-2 (transformer decoder-only) entrenado desde cero por TiniLabs. El modelo emplea tecnicas como sampled-softmax y un diseno con enfasis en embeddings (embedding-heavy), segun las etiquetas de la model card. El entrenamiento se realizo en CPU, lo que refuerza su orientacion a entornos de bajos recursos.

El dataset de entrenamiento es EleutherAI/the_pile_deduplicated, una version deduplicada de The Pile. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles.
- Modelo de lenguaje base (no se indica ajuste por instrucciones ni chat).
- Entrenado desde cero con arquitectura GPT-2.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se indica soporte de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado educativo: el modelo permite experimentar con generacion de texto y fine-tuning en entornos academicos o de aprendizaje, dado su tamano minimo (12,2 M de parametros) y su capacidad de ejecucion en CPU.
- Pruebas de pipelines de inferencia: util para validar flujos de trabajo con llama.cpp, Ollama u otras herramientas que consumen GGUF, sin requerir GPU.
- Experimentacion con cuantizacion: las multiples variantes GGUF (desde IQ4_XS hasta f16) permiten estudiar el impacto de la cuantizacion en calidad y rendimiento en modelos muy pequenos.
- Generacion de texto en dispositivos embebidos: su reducido tamano (aproximadamente 0,1 GB por cuantizacion) lo hace apto para entornos con memoria muy limitada.
- Investigacion sobre modelos entrenados en CPU: sirve como referencia para estudiar las limitaciones y posibilidades de entrenar modelos desde cero sin aceleracion por GPU.
- Benchmarking de herramientas GGUF: util como caso de prueba ligero para comparar el rendimiento de distintos backends de inferencia (llama.cpp, Ollama, etc.) en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en todas las cuantizaciones (el archivo GGUF mas grande, f16, ocupa aproximadamente 0,1 GB).
- GPU recomendadas: no se requiere GPU; el modelo esta disenado para ejecucion en CPU.
- Cabe en cualquier GPU consumer, incluso en GPU integradas, y en CPU sin problemas.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TiniGPT-v1-GGUF | 12,2 M | no disponible | Apache 2.0 | GGUF | Entrenado en CPU, GPT-2 desde cero |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | safetensors, GGUF | Modelo de referencia de tamano similar, mucho mayor |
| DistilGPT-2 | 82 M | 1024 | MIT | safetensors, GGUF | Version destilada de GPT-2 |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo extremadamente pequeno (12,2 M de parametros), con capacidad de generacion de texto muy limitada en comparacion con modelos actuales.
- Entrenado unicamente en ingles; no soporta otros idiomas.
- No se indica ajuste por instrucciones ni formato de chat; su uso como asistente conversacional no esta garantizado.
- Riesgo elevado de alucinacion y de generar texto incoherente debido a su reducido tamano.
- No se dispone de informacion sobre sesgos conocidos, aunque al entrenarse con The Pile puede heredar sesgos presentes en dicho corpus.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas del modelo hacen que su aplicacion en produccion sea muy restringida.
- No se dispone de informacion sobre la longitud de contexto soportada.
- Las cuantizaciones de menor calidad (Q2_K, Q3_K_S) pueden degradar aun mas la calidad de generacion.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/mradermacher/TiniGPT-v1-GGUF
- Modelo base: https://huggingface.co/TiniLabs/TiniGPT-v1
- Pagina de descargas del autor: https://hf.tst.eu/model#TiniGPT-v1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
