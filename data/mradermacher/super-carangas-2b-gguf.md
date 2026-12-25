# mradermacher/Super-Carangas-2B-GGUF

## Resumen

Super-Carangas-2B-GGUF es la version cuantizada en formato GGUF del modelo Super-Carangas-2B, desarrollado por Carangueijo-Labs y distribuido en cuantizaciones estaticas por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 1.881 millones de parametros (etiquetado como 2B) orientado al razonamiento, con especial enfasis en portugues de Brasil (pt-br) e ingles. La model card del modelo base menciona tecnicas de RLVR (reinforcement learning with verifiable rewards), GRPO y destilacion, lo que indica un entrenamiento post-supervisado orientado a mejorar capacidades de razonamiento.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos. Su relevancia actual radica en que ofrece una alternativa ligera y de codigo abierto para tareas de razonamiento en portugues, un idioma con menos cobertura que el ingles en el ecosistema de modelos abiertos. Al estar disponible en GGUF, puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama, lo que reduce la barrera de entrada para desarrolladores que necesitan inferencia local.

La ficha se centra en la variante GGUF publicada por mradermacher; los detalles de arquitectura y entrenamiento del modelo base no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun la libreria transformers) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones ocultas, etc.). La libreria declarada es transformers y el pipeline no esta especificado. Los tags de la model card indican que el modelo base fue entrenado con tecnicas de RLVR (reinforcement learning with verifiable rewards) y GRPO (Group Relative Policy Optimization), junto con destilacion, lo que sugiere un proceso de ajuste orientado a razonamiento verificable. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

La variante GGUF ha sido generada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion, segun indica el autor. El repositorio ocupa 18,2 GB en total, aunque cada archivo GGUF individual pesa entre 1,1 GB (Q2_K) y 3,9 GB (f16).

## Capacidades

- Generacion de texto conversacional en portugues (pt-br) e ingles.
- Razonamiento: los tags rlvr, grpo y reasoning indican entrenamiento especifico para tareas de razonamiento; la model card no detalla si existe un modo de pensamiento explicito ni etiquetas think.
- Destilacion: el tag distillation sugiere que el modelo incorpora conocimiento de un modelo mayor, aunque no se especifica cual.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: limitadas a portugues e ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo puede gestionar conversaciones multi-turno en pt-br con una huella de memoria reducida (1,1-1,5 GB en cuantizaciones Q4/Q5), adecuado para despliegues en servidores modestos o incluso en local.
- Razonamiento asistido en entornos educativos: los tags de RLVR y GRPO sugieren entrenamiento para resolver problemas verificables; puede emplearse como tutor de matematicas o logica en portugues, aunque sin datos de benchmarks no se puede garantizar su precision.
- Prototipado rapido de chatbots en local: al estar en GGUF, se integra con llama.cpp u Ollama en un portatil con GPU de consumo, lo que permite iterar sin coste de API.
- Generacion de texto en aplicaciones de bajo recursos: para tareas de resumen, reescritura o clasificacion en portugues, el modelo cabe en 1-2 GB de VRAM con cuantizaciones Q4_K_M o Q5_K_M.
- Investigacion sobre tecnicas de razonamiento en modelos pequenos: util como referencia para estudiar el efecto de RLVR/GRPO en modelos de ~2B en un idioma de recursos medios como el portugues.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial, modificacion y redistribucion, lo que facilita su inclusion en productos propietarios.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes GGUF, lo que permite medir el impacto de la cuantizacion en calidad y velocidad para un modelo de razonamiento en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,1 GB (Q2_K, Q3_K_S) y ~3,9 GB (f16), pasando por ~1,4 GB en Q4_K_M y ~2,1 GB en Q8_0. Hay que sumar el espacio para el contexto KV cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones Q4-Q8; modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con 4 GB pueden ejecutar cuantizaciones bajas. Para f16 se recomienda al menos 6 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; en Q4_K_M cabe en GPUs de 2 GB si se limita el contexto.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). El modelo base en transformers puede servirse con vLLM o TGI, aunque la model card no lo confirma.
- Latencia y throughput estimados: no disponibles. El autor recomienda Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Super-Carangas-2B-GGUF | ~1,88 B | no disponible | pt, en | Apache 2.0 | GGUF (12 cuantizaciones) |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32K (segun documentacion publica del modelo) | multilingue | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B-it | ~2,6 B | 8K (segun documentacion publica del modelo) | multilingue | Gemma Terms | safetensors, GGUF |
| Llama-3.2-1B-Instruct | ~1,2 B | 128K (segun documentacion publica del modelo) | multilingue | Llama 3.2 Community | safetensors, GGUF |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen solo como referencia orientativa. Super-Carangas-2B destaca por su enfoque especifico en portugues de Brasil y por el entrenamiento con RLVR/GRPO, pero carece de benchmarks publicados que permitan comparar su rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado principalmente en portugues de Brasil e ingles, puede presentar sesgos culturales y linguisticos propios de esos datos.
- Riesgo de alucinacion: no cuantificado; como modelo de ~2B sin benchmarks publicados, el riesgo de alucinacion en tareas factuales es previsiblemente alto.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a portugues e ingles, sin garantias en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y la licencia del modelo base (Carangueijo-Labs/Super-Carangas-2B).
- Caveats para produccion: no hay benchmarks publicados, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta tool calling, agentes ni modo de pensamiento. Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; el autor recomienda Q4_K_S, Q4_K_M o Q8_0. No hay cuantizaciones imatrix/ponderadas disponibles.
- El repositorio ocupa 18,2 GB en total, por lo que conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Super-Carangas-2B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Super-Carangas-2B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
