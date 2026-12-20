# mradermacher/raiw-text-rewriter-4b-GGUF

## Resumen

`mradermacher/raiw-text-rewriter-4b-GGUF` es una coleccion de cuantizaciones GGUF del modelo `wiltodelta/raiw-text-rewriter-4b`, un reescritor de texto de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a la transferencia de estilo factual y a la reescritura de texto generado por IA. Lo publica mradermacher, un conocido cuantizador de la comunidad, a partir del modelo base de wiltodelta, bajo licencia Apache 2.0.

El modelo se entrenó con DPO (Direct Preference Optimization) sobre el dataset `wiltodelta/ai-text-humanizer-bench` y la model card lo etiqueta como `gemma4`, lo que sugiere una arquitectura derivada de la familia Gemma. Su proposito principal es reescribir texto manteniendo los hechos pero alterando el estilo para que no suene a generacion automatica, ademas de eliminar marcas de agua de IA. Es relevante porque ofrece una alternativa compacta, multilingue (9 idiomas) y ejecutable en hardware de consumo mediante GGUF, frente a soluciones de reescritura basadas en modelos mucho mas grandes.

La ficha cubre la version GGUF distribuida por mradermacher; los datos de arquitectura y entrenamiento no detallados en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de la familia Gemma (tag `gemma4`); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko (9 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La model card identifica el modelo con el tag `gemma4`, lo que apunta a una arquitectura transformer de la familia Gemma, aunque no se detallan capas, dimensiones ni mecanismos de atencion concretos. El modelo base fue entrenado con DPO (Direct Preference Optimization) sobre el dataset `wiltodelta/ai-text-humanizer-bench`, un conjunto orientado a evaluar y entrenar reescritura de texto generado por IA. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases previas de preentrenamiento o SFT.

La innovacion destacable es el enfoque de "transferencia de estilo factual": el modelo reescribe texto preservando el contenido factual mientras modifica el estilo para eliminar patrones caracteristicos de texto generado por IA, incluyendo la eliminacion de marcas de agua. Esta version GGUF es una cuantizacion estatica del modelo base, generada con el pipeline de mradermacher (convert_type hf, quantize_version 2); no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion.

## Capacidades

- Reescritura de texto con preservacion del contenido factual (factual style transfer).
- Humanizacion de texto generado por IA: reduce patrones estilisticos tipicos de modelos.
- Eliminacion de marcas de agua de IA en texto.
- Capacidades multilingues en 9 idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Formato conversacional (tag `conversational`), apto para interfaces de chat.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Humanizacion de contenidos editoriales: reescribir borradores generados por IA para publicacion en blogs o medios, manteniendo los hechos y ajustando el estilo para que no suene automatico; el modelo esta entrenado especificamente con DPO para esta tarea.
- Normalizacion de textos en pipelines de contenido: procesar lotes de articulos en varios idiomas (es, en, fr, de, pt, etc.) para homogeneizar el estilo y reducir marcas detectables de generacion automatica antes de publicar.
- Limpieza de marcas de agua de IA: eliminar marcas de agua textuales insertadas por herramientas generativas en documentos internos o borradores, con el caveat legal correspondiente.
- Reescritura en atencion al cliente: reformular respuestas generadas automaticamente para que suenen mas naturales antes de enviarlas, usando el formato conversacional del modelo.
- Traduccion con reescritura de estilo: en flujos multilingues, reescribir traducciones para que el registro sea natural en el idioma destino, aprovechando el soporte de 9 idiomas.
- Prototipado local en portatil o estacion de trabajo: gracias a las cuantizaciones Q4_K_M (~2,8 GB) y Q2_K (~2,1 GB), se puede ejecutar en GPU de consumo para pruebas de reescritura en tiempo real sin depender de la nube.
- Investigacion sobre deteccion de texto IA: usar el modelo como generador de ejemplos humanizados para evaluar detectores o construir datasets de contraste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de humanizacion; solo referencia el dataset `wiltodelta/ai-text-humanizer-bench` como material de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos): Q2_K ~2,1 GB; Q3_K_M ~2,4 GB; Q4_K_S/IQ4_XS ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. Sumar overhead de contexto KV cache (no disponible la longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060/4060 o superiores para cuantizaciones medias; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM; tambien en CPU via llama.cpp con cuantizaciones Q4 o menores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI en formato Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raiw-text-rewriter-4b (esta ficha) | ~4,2 B | No disponible | Reescritura/humanizacion de texto IA, 9 idiomas | Apache 2.0 | GGUF + HF |
| Gemma 2 2B / 9B | 2 B / 9 B | 8 K (Gemma 2) | Modelo generalista | Gemma Terms | HF, GGUF |
| Qwen2.5 3B / 7B | 3 B / 7 B | 32 K (Qwen2.5) | Modelo generalista multilingue | Apache 2.0 (segun variante) | HF, GGUF |
| Llama 3.2 3B | 3 B | 128 K | Modelo generalista | Llama Community License | HF, GGUF |

La comparativa es aproximada: no hay benchmarks publicados del modelo para comparar rendimiento numerico. Frente a los generalistas, raiw-text-rewriter-4b esta especializado en reescritura y humanizacion, mientras que los generalistas ofrecen mas contexto y capacidades amplias pero no estan afinados para esta tarea.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de reescritura, puede alterar hechos o introducir detalles no presentes en el texto original; conviene validar el contenido factual en usos sensibles.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo de la familia Gemma, puede heredar sesgos del preentrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; el soporte multilingue cubre 9 idiomas, sin garantia de calidad uniforme entre ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base debe verificarse por si tuviera terminos adicionales (la model card del cuantizador indica Apache 2.0 para este repo).
- Caveat de produccion: la eliminacion de marcas de agua de IA puede tener implicaciones legales o de politica en determinadas jurisdicciones o plataformas; no se recomienda su uso para ocultar el origen de contenido donde la divulgacion sea obligatoria.
- Cuantizaciones de baja precision (Q2_K, Q3_K_M) pueden degradar la calidad de reescritura; la model card recomienda Q4_K_S/Q4_K_M para un equilibrio velocidad/calidad y Q8_0 para maxima calidad.
- No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/raiw-text-rewriter-4b-GGUF
- Modelo base: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#raiw-text-rewriter-4b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
