# mradermacher/gemma-3-12b-telugu-GGUF

## Resumen

gemma-3-12b-telugu-GGUF es la distribucion en formato GGUF del modelo gemma-3-12b-telugu, un ajuste fino del modelo base Gemma 3 de 12.000 millones de parametros de Google DeepMind, especializado en el idioma telugu. El modelo original fue entrenado por bharathkumar1922001 y esta cuantizado por mradermacher, un conocido publicador de cuantizaciones GGUF para llama.cpp y ecosistemas compatibles.

El modelo resuelve la necesidad de disponer de un LLM de 12B con capacidades conversacionales en telugu (y presumiblemente ingles, aunque la model card solo declara `en` como idioma) que pueda ejecutarse en hardware de consumo mediante cuantizaciones de 4 a 8 bits. Al derivar de Gemma 3, hereda la arquitectura transformer multimodal de Google, incluyendo un proyector visual (mmproj) que permite procesar imagenes junto al texto.

Es relevante porque permite desplegar un modelo de 12B con contexto largo y capacidades multimodales en GPUs de consumo (a partir de 8 GB de VRAM con cuantizaciones Q4), lo que facilita el desarrollo de aplicaciones en telugu sin depender de APIs en la nube. La licencia Gemma permite uso comercial con ciertas restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), multimodal con proyector visual |
| Parametros totales | 11.766.034.176 (11,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Gemma 3 base soporta hasta 128K, pero no confirmado para este fine-tune) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (declarado en la model card); telugu por el fine-tune (no declarado formalmente) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Gemma 3 12B de Google DeepMind, un transformer decoder-only con atencion por ventanas deslizantes y atencion global intercalada, disenado para contexto largo. Incluye un proyector multimodal (mmproj) que permite el procesamiento de imagenes, heredado de la arquitectura multimodal de Gemma 3. El ajuste fino fue realizado por bharathkumar1922001 sobre el checkpoint base, presumiblemente con datos en telugu, aunque la model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion fue realizada por mradermacher mediante conversion a GGUF desde el formato Hugging Face (convert_type: hf) y cuantizacion estatica (quantize_version: 2, output_tensor_quantised: 1). No se han generado cuantizaciones ponderadas/imatrix para este modelo segun la model card. No se dispone de informacion sobre innovaciones tecnicas adicionales del fine-tune.

## Capacidades

- Generacion de texto conversacional en telugu e ingles (idioma declarado: en).
- Capacidades multimodales: procesamiento de imagenes mediante el proyector visual (mmproj) incluido en el repo.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 3 (no verificados especificamente para este fine-tune).
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se dispone de informacion sobre tool calling, function calling, agentes o modo de razonamiento explicito para este fine-tune concreto.

## Casos de uso

- Atencion al cliente en telugu: el modelo puede gestionar conversaciones multi-turno en telugu gracias a su ajuste fino, desplegable en local con cuantizaciones Q4 para entornos con requisitos de privacidad.
- Traduccion y localizacion telugu-ingles: util para equipos que necesitan traducir documentacion o contenido entre ambos idiomas sin depender de APIs externas.
- Procesamiento de documentos con imagenes: gracias al proyector multimodal, puede extraer texto de capturas o formularios en telugu y responder preguntas sobre ellos.
- Asistentes educativos en telugu: generacion de explicaciones, resumenes y material didactico para comunidades telugu, ejecutable en hardware de consumo.
- Analisis de feedback de usuarios: clasificacion y resumen de resenas o comentarios en telugu en pipelines de analitica.
- Prototipado rapido en investigacion NLP para telugu: al estar en GGUF, permite experimentar con llama.cpp y Ollama en estaciones de trabajo sin GPU de datacenter.
- Chatbot de soporte tecnico bilingue: combinacion de ingles y telugu para equipos distribuidos, con despliegue en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~4,9 GB; Q3_K_M ~6,1 GB; Q4_K_S ~7,0 GB; Q4_K_M ~7,4 GB; Q5_K_M ~8,5 GB; Q6_K ~9,8 GB; Q8_0 ~12,6 GB. Anadir ~0,7-1,0 GB si se usa el proyector multimodal.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4/Q5; RTX 4090 24 GB para Q8_0 con contexto largo; A100/H100 para despliegues concurrentes o contexto completo.
- Cabe en GPU de consumo: si, desde Q4_K_S en GPUs de 8 GB (con contexto limitado) hasta Q8_0 en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. Para el modelo base en safetensors: vLLM, TGI, transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-3-12b-telugu-GGUF | 11,77B | no disponible | en (+ telugu por fine-tune) | gemma | GGUF |
| Gemma 3 12B (base) | 12B | hasta 128K (segun Google) | multilingue | gemma | safetensors, GGUF |
| Qwen2.5-14B | 14B | 128K | multilingue (incluye indicos parcialmente) | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B | 8B | 128K | multilingue | Llama 3.1 | safetensors, GGUF |

Nota: los datos de Gemma 3 base, Qwen2.5-14B y Llama 3.1 8B provienen de conocimiento general de los modelos; no se han verificado contra la informacion proporcionada en esta ficha. No se dispone de benchmarks comparativos para el fine-tune en telugu.

## Limitaciones y advertencias

- La model card solo declara `en` como idioma; el soporte de telugu es inferido del nombre del modelo y del fine-tune, pero no esta formalmente verificado en la documentacion.
- No se han publicado benchmarks que validen la calidad del fine-tune en telugu; el rendimiento real en ese idioma es desconocido.
- Riesgo de alucinacion inherente a los LLM de 12B, especialmente en idiomas de bajos recursos como el telugu.
- La licencia Gemma impone restricciones de uso comercial y requiere aceptar los terminos de Google; revisar antes de desplegar en produccion.
- No hay cuantizaciones imatrix/ponderadas disponibles, lo que puede reducir la calidad en cuantizaciones bajas (Q2, Q3) frente a alternativas.
- El contexto maximo efectivo del fine-tune no esta documentado; asumir el del modelo base puede ser arriesgado.
- El repo pesa 83,9 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- Solo 32 descargas y 0 likes: modelo con muy poca validacion por la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/gemma-3-12b-telugu-GGUF
- Modelo base del fine-tune: https://huggingface.co/bharathkumar1922001/gemma-3-12b-telugu
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#gemma-3-12b-telugu-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gemma 3 (Google): no disponible en la informacion proporcionada
