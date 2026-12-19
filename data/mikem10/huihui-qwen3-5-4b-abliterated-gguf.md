# MikeM10/Huihui-Qwen3.5-4B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-4B-abliterated-GGUF es una recopilacion de cuantizaciones en formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-4B-abliterated, publicado en el Hub por el usuario MikeM10. El modelo subyacente es una variante "abliterated" (sin filtros de rechazo) del Qwen3.5-4B de Alibaba Qwen, con 4.205.751.296 parametros segun los metadatos del Hub. El repositorio contiene unicamente pesos cuantizados estaticos generados con la herramienta de mradermacher, orientados a inferencia local con llama.cpp y derivados.

La relevancia de esta ficha radica en que permite ejecutar un modelo conversacional de ~4,2 mil millones de parametros en hardware de consumo, con cuantizaciones desde 1,9 GB (Q2_K) hasta 8,5 GB (f16), e incluye ficheros mmproj para un componente multimodal (vision) en dos precisiones. Al tratarse de una variante abliterated, el modelo elimina la capa de rechazo del modelo original, lo que lo hace adecuado para escenarios de investigacion sobre alineamiento y seguridad, pero inapropiado para despliegues de cara al publico sin controles adicionales.

La licencia declarada es Apache 2.0, heredada del modelo base Qwen3.5-4B, y el idioma indicado en los metadatos es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles especificos no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B ni del proceso de abliteration aplicado por huihui-ai. Por la nomenclatura y el tamano (~4,2B parametros), se trata de un transformer denso de la familia Qwen3.5, pero no se dispone de datos sobre numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal) ni ventana de contexto.

Tampoco se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni si hubo fases de RLHF, DPO u otras tecnicas de alineamiento. La unica innovacion tecnica documentada en la model card es el proceso de abliteration (eliminacion de la direccion de rechazo en los pesos) realizado por huihui-ai sobre el modelo original, y la posterior cuantizacion estatica en GGUF realizada por mradermacher. Se menciona que existen cuantizaciones ponderadas/imatrix en un repositorio separado (Huihui-Qwen3.5-4B-abliterated-i1-GGUF), pero no se detallan sus caracteristicas tecnicas.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno (tag "conversational").
- Capacidad multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagenes en llama.cpp.
- Modo "uncensored"/abliterated: el modelo no aplica rechazo ante solicitudes que el modelo original filtraria.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte explicito de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capa de rechazo, comparando respuestas frente al Qwen3.5-4B original para analizar que direcciones de activacion controlan el rechazo y como afecta la abliteration a la utilidad general.
- Generacion de texto creativo sin restricciones editoriales: para escritura de ficcion con tematicas sensibles (violencia, contenido adulto no explicito) en entornos privados, aprovechando la ausencia de filtros y el bajo coste de inferencia en GPU de consumo.
- Asistente conversacional local en ingles: con cuantizaciones Q4_K_M (2,8 GB) o Q5_K_M (3,2 GB) puede ejecutarse en portatiles con GPU de 6-8 GB, ofreciendo respuestas multi-turno sin dependencia de la nube.
- Procesamiento de imagenes en local: los ficheros mmproj permiten usar el modelo como asistente visual (descripcion de imagenes, extraccion de texto) en llama.cpp, con el componente de vision en Q8_0 (0,5 GB) o f16 (0,8 GB).
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que permite medir el impacto de la precision en perplejidad y calidad de respuesta para un modelo de ~4,2B, util como caso de estudio en pipelines de cuantizacion.
- Prototipado de agentes en entornos aislados: aunque no se documenta tool calling, el modelo puede integrarse en cadenas de generacion simples (resumen, reescritura, clasificacion) en pipelines offline donde no se requiera moderacion de contenido.
- Educacion e investigacion academica: como ejemplo practico de modelo abliterated para cursos sobre seguridad en IA, con la advertencia de que su uso debe limitarse a entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~1,9 GB; Q3_K_S ~2,2 GB; Q4_K_S ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. Anadir ~0,5-0,8 GB si se usa el componente multimodal mmproj.
- Overhead adicional por KV cache y buffers: no disponible (depende de la longitud de contexto, que no se documenta).
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4090 24 GB con cualquiera de las cuantizaciones; en GPUs de datacenter (A100, H100) es sobredimensionado pero funcional.
- Cabe en consumer GPU: si, desde GPUs de 6-8 GB con cuantizaciones Q4 o inferiores; para f16 se recomienda 12 GB o mas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI, pero las cuantizaciones GGUF requieren llama.cpp o derivados.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-abliterated-GGUF (este) | ~4,2B | no disponible | Apache 2.0 | GGUF (12 cuantizaciones + mmproj) | Variante abliterated, solo ingles |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated | ~4,2B | no disponible | Apache 2.0 | transformers (safetensors) | Modelo base sin cuantizar del que deriva este repo |
| Qwen/Qwen3.5-4B | ~4,2B | no disponible | Apache 2.0 | transformers | Modelo original con filtros de rechazo |
| mradermacher/Huihui-Qwen3.5-4B-abliterated-i1-GGUF | ~4,2B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas del mismo modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante abliterated: no aplica rechazo ante solicitudes potencialmente daninas, lo que supone un riesgo relevante en despliegues publicos y puede entrar en conflicto con politicas de uso aceptable de plataformas y legislacion aplicable (por ejemplo, el Reglamento de IA de la UE).
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-4B y estar entrenado principalmente en ingles, es previsible sesgo hacia contenido anglosajon, pero no hay datos publicados.
- Riesgo de alucinacion: no cuantificado; los modelos de ~4B parametros presentan mayor tendencia a la fabricacion de hechos que modelos de mayor tamano, especialmente en tareas de conocimiento factual.
- Limitacion de idioma: los metadatos indican solo ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Longitud de contexto: no disponible, lo que impide garantizar el comportamiento en conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza abliterated del modelo puede requerir evaluacion legal adicional segun el caso de uso y la jurisdiccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha (2026-12-18), lo que sugiere que es un espejo o recarga reciente de las cuantizaciones de mradermacher; conviene verificar la integridad de los ficheros antes de usarlos en produccion.
- La model card es una plantilla generica de mradermacher; no incluye informacion especifica sobre el modelo base, su entrenamiento ni sus limitaciones.
- El tamano del repositorio (39,7 GB) incluye todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MikeM10/Huihui-Qwen3.5-4B-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Cuantizaciones imatrix (mradermacher): https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Huihui-Qwen3.5-4B-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
