# mradermacher/clairic-4b-clean-GGUF

## Resumen

`mradermacher/clairic-4b-clean-GGUF` es la version cuantizada en formato GGUF del modelo `Humanlearning/clairic-4b-clean`, un modelo de lenguaje de 4.022 millones de parametros (~4B) orientado a generacion de salidas estructuradas, JSON e extraccion de informacion. La familia Clairic esta construida sobre la arquitectura Qwen3, segun las etiquetas del repositorio, y el modelo ha sido ajustado sobre el dataset `interfaze-ai/system-one-extraction`, lo que sugiere una especializacion en tareas de extraccion estructurada de datos a partir de texto.

El repositorio lo mantiene mradermacher, un conocido cuantizador de la comunidad que publica versiones estaticas en GGUF de modelos populares para su uso con llama.cpp y derivados. La relevancia actual radica en que ofrece una alternativa ligera (~2,5 GB en Q4_K_M) para pipelines de extraccion de informacion y salidas JSON estrictas, ejecutable en hardware de consumo, con licencia Apache 2.0.

Al tratarse de una cuantizacion derivada, todas las capacidades, entrenamiento y limitaciones del modelo provienen del modelo base `Humanlearning/clairic-4b-clean`; este repositorio solo aporta los pesos convertidos a GGUF en 12 variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo base `Humanlearning/clairic-4b-clean` sigue la arquitectura de la familia Qwen3, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El ajuste se ha realizado sobre el dataset `interfaze-ai/system-one-extraction`, orientado a extraccion de informacion estructurada, lo que explica las etiquetas `structured-output`, `json` e `information-extraction`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

Este repositorio concreto no entrena el modelo: mradermacher realiza una conversion estatica a GGUF (`convert_type: hf`, `quantize_version: 2`, `output_tensor_quantised: 1`) a partir de los pesos originales. Las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion, segun indica la propia model card. Se ofrecen 12 variantes que cubren desde Q2_K (1,8 GB) hasta f16 (8,2 GB).

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Generacion de salidas estructuradas y JSON, orientada a extraccion de informacion.
- Extraccion de datos estructurados a partir de texto no estructurado.
- Compatible con endpoints (tag `endpoints_compatible`).
- Razonamiento y codigo: no confirmado explicitamente en la informacion disponible, aunque la base Qwen3 suele incluir estas capacidades.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Extraccion de entidades y campos desde documentos: el modelo esta ajustado sobre un dataset de extraccion (`system-one-extraction`), por lo que encaja en pipelines que reciben texto libre (correos, contratos, formularios) y devuelven JSON con campos definidos.
- Enriquecimiento de registros en bases de datos: usar el modelo para normalizar y estructurar descripciones textuales en columnas tipadas, ejecutandose en local con Q4_K_M (~2,6 GB) en una GPU de consumo.
- Clasificacion y etiquetado con esquema fijo: generar salidas JSON con categorias predefinidas para tareas de triaje, moderacion o enrutamiento de tickets.
- Procesamiento por lotes en entornos sin GPU dedicada: las variantes Q2_K a Q4_K_S permiten ejecucion en CPU con llama.cpp, adecuadas para volumen alto de extracciones simples.
- Asistente conversacional especializado en ingles: el tag `conversational` y la base Qwen3 permiten usar el modelo como chatbot ligero en aplicaciones de nicho donde la salida debe ser estructurada.
- Prototipado rapido de agentes de extraccion: al ser compatible con endpoints y con el ecosistema GGUF (Ollama, llama.cpp), sirve para validar prompts de extraccion antes de escalar a modelos mayores.
- Integracion en pipelines de datos: generar JSON validable que alimente procesos ETL, aprovechando la especializacion en salidas estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2 GB (Q2_K) y ~8,5 GB (f16), segun la variante GGUF. La recomendada Q4_K_M ocupa 2,6 GB en disco y requiere aproximadamente 3-3,5 GB de VRAM considerando overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4; A100, H100 o RTX 4090 para f16 y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (6 GB), RTX 4060, RTX 4070 o superiores con cuantizaciones Q4 o Q5. Tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| clairic-4b-clean (este) | ~4B | no disponible | Extraccion / JSON | Apache 2.0 | GGUF, safetensors |
| Qwen3-4B (base de familia) | ~4B | no disponible en esta ficha | Generica, multilingue | Apache 2.0 (segun familia Qwen3) | GGUF, safetensors |
| Otros modelos 4B de extraccion estructurada | no disponible | no disponible | Extraccion | no disponible | no disponible |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. Como referencia cualitativa, el modelo se posiciona como un Qwen3-4B afinado para extraccion estructurada, por lo que comparte tamano y licencia con la familia base, pero con especializacion en salidas JSON.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente en ingles, el rendimiento en otros idiomas sera previsiblemente bajo.
- Riesgo de alucinacion: presente como en cualquier LLM de 4B; en tareas de extraccion conviene validar la salida JSON contra un esquema.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el modelo base tambien declara Apache 2.0.
- Caveats para produccion: las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad de la salida estructurada; se recomienda Q4_K_M o superior. No habia cuantizaciones imatrix disponibles en el momento de la publicacion. El repositorio tiene 0 descargas y 0 likes, por lo que carece de validacion comunitaria.
- Es una cuantizacion de terceros: cualquier problema de calidad debe contrastarse con el modelo base `Humanlearning/clairic-4b-clean`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/clairic-4b-clean-GGUF
- Modelo base: https://huggingface.co/Humanlearning/clairic-4b-clean
- Dataset de entrenamiento: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Pagina de conveniencia de cuantizaciones: https://hf.tst.eu/model#clairic-4b-clean-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
