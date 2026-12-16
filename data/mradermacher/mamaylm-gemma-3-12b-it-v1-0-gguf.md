# mradermacher/MamayLM-Gemma-3-12B-IT-v1.0-GGUF

## Resumen

MamayLM-Gemma-3-12B-IT-v1.0-GGUF es la version cuantizada en formato GGUF del modelo INSAIT-Institute/MamayLM-Gemma-3-12B-IT-v1.0, un modelo de lenguaje instructivo de aproximadamente 11.766 millones de parametros derivado de la familia Gemma 3 de Google. La cuantizacion ha sido realizada por mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos populares para su uso en herramientas como llama.cpp, Ollama y otros motores de inferencia local.

El modelo base esta desarrollado por el INSAIT Institute (Bulgaria) y esta especializado en bulgaro (uk) e ingles (en), con enfasis en el idioma bulgaro, como indica el nombre "MamayLM". Se trata de un modelo instructivo (IT) afinado para seguir instrucciones y mantener conversaciones multi-turno, con soporte para capacidades multimodales (existen ficheros mmproj en el repositorio, lo que indica que el modelo base es multimodal).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 12B parametros en hardware de consumo mediante cuantizacion GGUF, con opciones desde Q2_K (4,9 GB) hasta Q8_0 (12,6 GB), facilitando el despliegue local de un modelo multilingue especializado en bulgaro e ingles sin necesidad de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3) |
| Parametros totales | 11.766.034.176 (~11,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | uk (bulgaro), en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 83,9 GB |
| Libreria | transformers |
| Pipeline | no disponible |
| Descargas | 712 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 3 de Google, una arquitectura transformer decoder-only. Al tratarse de una cuantizacion GGUF del modelo INSAIT-Institute/MamayLM-Gemma-3-12B-IT-v1.0, la arquitectura subyacente es la de Gemma 3 12B, aunque la model card de esta cuantizacion no detalla las especificaciones internas (numero de capas, dimensiones de atencion, etc.). La presencia de ficheros mmproj (multi-modal projection) indica que el modelo base soporta entrada multimodal, probablemente vision, aunque no se detalla en la informacion disponible.

Los datasets listados en la model card del modelo base incluyen Goader/kobza, HuggingFaceFW/fineweb-2, HPLT/HPLT2.0_cleaned, wikimedia/wikipedia, HuggingFaceTB/smoltalk2 y open-r1/Mixture-of-Thoughts. Esto sugiere un entrenamiento que combina datos web multilingues (fineweb-2, HPLT), datos enciclopedicos (Wikipedia), datos de instruccion y conversacion (smoltalk2) y datos de razonamiento (Mixture-of-Thoughts). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones son estaticas (no imatrix), realizadas con quantize_version 2 y output_tensor_quantised 1.

## Capacidades

- Generacion de texto en bulgaro e ingles, con enfasis en el idioma bulgaro.
- Modelo instructivo (IT) afinado para seguir instrucciones y mantener conversaciones multi-turno.
- Capacidades multimodales: la presencia de ficheros mmproj-Q8_0 y mmproj-f16 indica soporte para entrada multimodal (probablemente vision), aunque no se detalla en la informacion disponible.
- Razonamiento: el dataset Mixture-of-Thoughts sugiere capacidad de razonamiento, aunque no se especifican detalles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a bulgaro e ingles segun los metadatos.
- Capacidad especial: no se mencionan capacidades adicionales (thinking mode, audio, etc.) en la informacion disponible.

## Casos de uso

- Atencion al cliente en bulgaro: el modelo puede gestionar conversaciones multi-turno en bulgaro e ingles, siendo adecuado para empresas que operen en Bulgaria o con clientes bulgaroparlantes. Su naturaleza instructiva permite seguir guiones y mantener contexto conversacional.
- Generacion de contenido en bulgaro: redaccion de articulos, correos y documentacion en bulgaro con calidad nativa, aprovechando que el modelo ha sido entrenado con datasets especificos en ese idioma (kobza, HPLT, Wikipedia).
- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF desde 4,9 GB (Q2_K) hasta 12,6 GB (Q8_0), el modelo puede ejecutarse en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090 mediante llama.cpp u Ollama, sin necesidad de infraestructura cloud.
- Asistente de codigo y documentacion tecnica en ingles: al estar afinado en ingles y con datasets de instruccion (smoltalk2), puede utilizarse para generar y explicar codigo, aunque no se dispone de benchmarks especificos de codigo.
- Traduccion bulgaro-ingles: el modelo soporta ambos idiomas, por lo que puede emplearse en tareas de traduccion y localizacion entre bulgaro e ingles, aunque no se han publicado evaluaciones especificas de calidad de traduccion.
- Prototipado de aplicaciones multimodales: la disponibilidad de ficheros mmproj permite experimentar con entrada de imagenes y texto en entornos locales, aunque no se detallan las capacidades exactas de vision.
- Investigacion en NLP para bulgaro: el modelo es util para investigadores que trabajen en procesamiento del lenguaje natural en bulgaro, dado que es uno de los pocos modelos instructivos de 12B con soporte nativo para ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (4,9 GB): ~5-6 GB de VRAM.
  - Q3_K_S (5,6 GB) / Q3_K_M (6,1 GB) / Q3_K_L (6,6 GB): ~6-7 GB de VRAM.
  - IQ4_XS (6,7 GB) / Q4_K_S (7,0 GB) / Q4_K_M (7,4 GB): ~7-8 GB de VRAM.
  - Q5_K_S (8,3 GB) / Q5_K_M (8,5 GB): ~8-9 GB de VRAM.
  - Q6_K (9,8 GB): ~10-11 GB de VRAM.
  - Q8_0 (12,6 GB): ~13-14 GB de VRAM.
  - Ficheros mmproj adicionales: 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa la parte multimodal.
- GPU recomendadas: RTX 3060 12 GB (Q4_K_M o Q5_K_M), RTX 4070 12 GB (Q4_K_M o Q5_K_M), RTX 4090 24 GB (Q8_0 con margen), A100/H100 para despliegue en servidor con mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con cuantizaciones hasta Q5_K_M; en GPUs de 8 GB solo cuantizaciones Q2_K a Q3_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede desplegarse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| MamayLM-Gemma-3-12B-IT-v1.0-GGUF | ~11,8B | no disponible | uk, en | gemma | GGUF | Hugging Face (712 descargas) |
| Gemma 3 12B IT (Google) | ~12B | no disponible | multilingue | gemma | safetensors, GGUF | Hugging Face (ampliamente disponible) |
| Qwen2.5-14B-Instruct | ~14B | no disponible | multilingue (incluye bulgaro parcial) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Mistral-Nemo-12B-Instruct | ~12B | no disponible | multilingue | Apache 2.0 | safetensors, GGUF | Hugging Face |

Nota: los datos de contexto y rendimiento de los modelos comparables no se detallan en la informacion proporcionada; se indican como "no disponible". La principal diferencia de MamayLM frente a Gemma 3 12B IT es su especializacion en bulgaro y el afinado con datasets especificos (kobza, HPLT, etc.).

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion especifica sobre sesgos en la model card; al estar entrenado con datos web (fineweb-2, HPLT, Wikipedia), es probable que herede sesgos presentes en esas fuentes.
- Riesgo de alucinacion: como todo modelo de lenguaje generativo, existe riesgo de alucinacion, especialmente en tareas factuales o en dominios poco representados en los datos de entrenamiento. No se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el modelo solo soporta bulgaro e ingles segun los metadatos; no se garantiza un buen rendimiento en otros idiomas. La longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: la licencia es "gemma", que impone condiciones de uso (Gemma Terms of Use). Es necesario revisar los terminos de la licencia Gemma antes de usar el modelo en produccion o con fines comerciales, ya que incluye restricciones de uso aceptable y requisitos de atribucion.
- Caveats para produccion: las cuantizaciones estaticas (no imatrix) pueden degradar la calidad respecto al modelo base en cuantizaciones bajas (Q2_K, Q3_K_S). Se recomienda usar Q4_K_M o superior para produccion. El modelo es una cuantizacion de terceros (mradermacher), no una version oficial de INSAIT o Google; la calidad de la cuantizacion depende del proceso aplicado.
- La parte multimodal (mmproj) requiere ficheros adicionales y no se detalla su funcionamiento exacto en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/MamayLM-Gemma-3-12B-IT-v1.0-GGUF
- Modelo base (INSAIT-Institute): https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-12B-IT-v1.0
- Cuantizaciones imatrix (weighted): https://huggingface.co/mradermacher/MamayLM-Gemma-3-12B-IT-v1.0-i1-GGUF
- Pagina de resumen del modelo (mradermacher): https://hf.tst.eu/model#MamayLM-Gemma-3-12B-IT-v1.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos (mradermacher): https://huggingface.co/mradermacher/model_requests
