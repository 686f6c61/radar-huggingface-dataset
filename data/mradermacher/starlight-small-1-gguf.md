# mradermacher/starlight-small-1-GGUF

## Resumen

`mradermacher/starlight-small-1-GGUF` es la distribucion en formato GGUF del modelo `Profundal/starlight-small-1`, un modelo de generacion de texto de tipo conversacional con aproximadamente 752 millones de parametros y etiquetado para el idioma ingles. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos open source para su uso en motores de inferencia locales.

El modelo resuelve el problema de desplegar un LLM pequeno (sub-1000M de parametros) en hardware modesto, incluyendo CPU y GPU de consumo, mediante cuantizaciones que van desde Q2_K (0,5 GB) hasta f16 (1,6 GB). Es relevante porque permite ejecutar generacion de texto conversacional en entornos con recursos limitados sin depender de APIs externas, bajo licencia Apache 2.0.

La informacion disponible sobre el modelo base es escasa: no se detallan la arquitectura interna, la longitud de contexto ni los datos de entrenamiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun la libreria `transformers`) |
| Parametros totales | 752.393.024 (~752M) |
| Parametros activos | no aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base usa safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base `Profundal/starlight-small-1`. Las etiquetas del Hub indican que se trata de un modelo de tipo `transformers` para `text-generation` con comportamiento conversacional, y que el modelo base se distribuye en formato `safetensors`. No se especifica si emplea atencion estandar, atencion lineal u otra variante, ni el numero de capas o dimensiones ocultas.

Tampoco hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las cuantizaciones publicadas por mradermacher corresponden a cuantizaciones estaticas (sin imatrix/weighted), segun indica el propio autor en la model card.

## Capacidades

- Generacion de texto en ingles con formato conversacional (etiqueta `conversational`).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio ni tool calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la etiqueta `language: en`.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Prototipado rapido de chatbots locales: con 752M de parametros y cuantizaciones de 0,5 a 0,9 GB, el modelo puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, lo que permite iterar sobre prompts y flujos conversacionales sin coste de API.
- Generacion de texto en dispositivos de borde (edge): la version Q4_K_S (0,6 GB) cabe en Raspberry Pi o mini-PC con 4-8 GB de RAM, adecuada para tareas de autocompletado o respuestas breves en ingles.
- Filtrado y clasificacion de texto en pipelines: el modelo puede usarse como componente ligero para etiquetar o resumir entradas en ingles dentro de un pipeline de datos, aprovechando su bajo coste de inferencia.
- Educacion y experimentacion: util como modelo de referencia para estudiantes que quieran estudiar el flujo completo de cuantizacion GGUF y despliegue local sin requerir hardware de gama alta.
- Pruebas de integracion en CI/CD: al ser un modelo pequeno con licencia Apache 2.0, puede incluirse en tests automatizados que validen pipelines de inferencia (carga de GGUF, generacion, tokenizacion) sin consumo significativo de recursos.
- Generacion de texto offline en aplicaciones de escritorio: integrable en herramientas locales que necesiten respuestas en ingles sin conexion a internet, con la version Q8_0 (0,9 GB) como equilibrio entre calidad y tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,6 GB (f16) solo para los pesos; anadir margen para el contexto KV (depende de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para las cuantizaciones Q4-Q8; tarjetas como GTX 1650, RTX 3050 o superiores funcionan sin problema. En gama profesional, A100 o H100 son innecesarias pero compatibles.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluso integradas con memoria compartida suficiente) y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| starlight-small-1 (este) | ~752M | no disponible | Apache 2.0 | GGUF, safetensors | Solo ingles, conversacional |
| Qwen2.5-0.5B | ~494M | 32K | Apache 2.0 | GGUF, safetensors | Multilingue, con tool calling |
| SmolLM2-360M | ~360M | 8K | Apache 2.0 | GGUF, safetensors | Ingles, entrenado en datos curados |
| Llama-3.2-1B | ~1.2B | 128K | Llama 3.2 Community | GGUF, safetensors | Multilingue, tool calling |

Nota: los datos de los modelos comparables se incluyen como referencia general de categoria; no se dispone de comparativas de rendimiento publicadas para starlight-small-1.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a modelos de 752M de parametros, especialmente en tareas de conocimiento factual.
- Longitud de contexto desconocida, lo que dificulta planificar casos de uso con conversaciones largas.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad (el propio autor marca Q3_K_M como "lower quality").
- No hay cuantizaciones con imatrix/weighted disponibles en el momento de la publicacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base `Profundal/starlight-small-1` antes de desplegar en produccion.
- El modelo no documenta soporte de tool calling ni capacidades de agente, por lo que no es adecuado para flujos que requieran function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/starlight-small-1-GGUF
- Modelo base: https://huggingface.co/Profundal/starlight-small-1
- Pagina de descargas del autor: https://hf.tst.eu/model#starlight-small-1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
