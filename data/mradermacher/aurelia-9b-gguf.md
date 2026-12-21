# mradermacher/aurelia-9b-GGUF

## Resumen
aurelia-9b-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo MethosPi/aurelia-9b, un modelo de lenguaje de 9.197.093.888 parametros (~9,2 B) afinado para italiano y latin con enfasis en filosofia estoica, humanidades y literatura. Las cuantizaciones las produce mradermacher, un autor conocido por publicar versiones cuantizadas de modelos open source para su ejecucion local con llama.cpp y derivados.

El modelo base se entrena sobre un conjunto de datos que incluye instrucciones en italiano (fine-instructions-ita-70k), Wikipedia, Project Gutenberg y un dataset de "midtrain" de cultura italiana, lo que explica su orientacion hacia contenidos humanisticos y literarios en italiano y latin. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

Su relevancia practica radica en que ofrece un modelo de ~9 B especializado en italiano y latin con cuantizaciones que van desde 4,1 GB (Q2_K) hasta 18,5 GB (f16), permitiendo desplegarlo en GPUs de consumo y en entornos con recursos limitados, algo poco comun en modelos con especializacion linguistica y cultural tan marcada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | italiano (it), latin (la) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que es un transformer de ~9,2 B de parametros. Los metadatos indican que fue afinado con Unsloth y fusionado (merged), lo que sugiere un proceso de fine-tuning sobre un modelo preentrenado y posterior merge de adaptadores.

Los datasets de entrenamiento documentados son anakin87/fine-instructions-ita-70k (instrucciones en italiano), wikimedia/wikipedia, manu/project_gutenberg (textos literarios de dominio publico) y FinancialSupport/italian-culture-midtrain-v2 (cultura italiana). No se especifica el numero total de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional en italiano y latin.
- Razonamiento y respuesta a instrucciones en el dominio humanistico (filosofia, literatura, historia).
- Conocimiento de contenidos culturales italianos y textos clasicos (Project Gutenberg).
- Capacidad multimodal aparente: el repo incluye ficheros `mmproj` (multi-modal supplement), lo que sugiere soporte de vision, aunque la model card no lo detalla.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues limitadas a italiano y latin segun los metadatos.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion.

## Casos de uso
- Tutoria y asistencia en filosofia estoica: el modelo puede mantener conversaciones sobre textos de Seneca, Epicteto o Marco Aurelio gracias a su entrenamiento sobre Project Gutenberg y datasets de filosofia, respondiendo en italiano o latin.
- Analisis y comentario de textos literarios italianos: util para generar resumenes, comentarios o explicaciones de obras clasicas italianas, aprovechando el dataset de cultura italiana.
- Traduccion y asistencia con latin: el soporte de latin permite tareas de traduccion, glosas o explicacion gramatical en contextos educativos.
- Chatbot especializado en humanidades para plataformas educativas: su tamano de ~9 B y cuantizaciones de 5-6 GB permiten desplegarlo en servidores modestos para atender consultas de estudiantes en italiano.
- Generacion de contenido editorial cultural: redaccion de articulos, fichas o resumenes sobre temas humanisticos en italiano con un modelo autoalojado.
- Prototipado local de asistentes en italiano: con cuantizaciones Q4_K_M (5,9 GB) puede ejecutarse en GPUs de consumo para pruebas de concepto de aplicaciones conversacionales en italiano.
- Procesamiento de documentos historicos o literarios en italiano: extraccion de informacion, resumenes o preguntas y respuestas sobre corpus de dominio publico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~4,1 GB, Q3_K_S ~4,5 GB, Q4_K_S ~5,6 GB, Q4_K_M ~5,9 GB, Q5_K_M ~6,8 GB, Q6_K ~7,7 GB, Q8_0 ~9,9 GB, f16 ~18,5 GB. A estos valores hay que sumar el overhead de contexto y el fichero mmproj (~0,7-1,0 GB) si se usa la parte multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Para cuantizaciones Q4_K_M basta una GPU de 8-12 GB; para f16 se recomienda 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_S/Q4_K_M; en 6 GB con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, Lemonade (la model card menciona `lemonade pull mradermacher/aurelia-9b-GGUF:Q4_K_M`), y servidores compatibles con GGUF. vLLM y TGI no estan documentados para este formato.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| aurelia-9b-GGUF | ~9,2 B | no disponible | it, la | Apache 2.0 | GGUF |
| MethosPi/aurelia-9b (base) | ~9,2 B | no disponible | it, la | Apache 2.0 | transformers/safetensors |
| mradermacher/aurelia-9b-i1-GGUF | ~9,2 B | no disponible | it, la | Apache 2.0 | GGUF (imatrix) |
| MethosPi/aurelia-9b-GGUF | ~9,2 B | no disponible | it, la | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado con Wikipedia y Project Gutenberg, puede reflejar sesgos de esas fuentes.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de ~9 B, es esperable en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo se declaran italiano y latin; el rendimiento en castellano u otros idiomas no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_M) degradan la calidad segun la propia model card; se recomienda Q4_K_S o superior. La parte multimodal (mmproj) no esta documentada en detalle, por lo que su uso en produccion requiere validacion. No hay benchmarks publicados que respalden el rendimiento en tareas concretas.

## Enlaces
- Modelo cuantizado: https://huggingface.co/mradermacher/aurelia-9b-GGUF
- Modelo base: https://huggingface.co/MethosPi/aurelia-9b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/aurelia-9b-i1-GGUF
- Listado de modelos cuantizados del base: https://huggingface.co/models?other=base_model%3Aquantized%3AMethosPi%2Faurelia-9b
- Pagina de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Lemonade (cliente mencionado): https://lemonade-server.ai/
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
