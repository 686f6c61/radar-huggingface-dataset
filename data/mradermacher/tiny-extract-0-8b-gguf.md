# mradermacher/tiny-extract-0.8b-GGUF

## Resumen

tiny-extract-0.8b-GGUF es la version cuantizada en formato GGUF del modelo tiny-extract-0.8b, publicado por el usuario mradermacher a partir del modelo base ScriptBoyDK7/tiny-extract-0.8b. Se trata de un modelo pequeno de aproximadamente 752 millones de parametros, orientado a la extraccion estructurada de informacion y a la generacion de salidas JSON, con soporte multimodal (incluye ficheros mmproj para el proyector visual) y etiquetado como compatible con transformers y endpoints.

El modelo esta disenado para tareas de "system-1": extraccion rapida y directa de datos estructurados a partir de entradas de texto o multimodal, en lugar de razonamiento profundo de multiples pasos. Su tamano reducido lo hace adecuado para despliegues en entornos con recursos limitados, incluidas GPU de consumo, y su licencia Apache 2.0 facilita el uso comercial.

La relevancia actual de esta ficha radica en que ofrece una alternativa ligera y cuantizable para pipelines de extraccion de datos, validacion de JSON y procesamiento documental, donde modelos de mayor tamano resultan sobredimensionados o demasiado costosos de ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3.5 en los tags) |
| Parametros totales | 752.393.024 (aproximadamente 0,75B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags de la model card, que mencionan qwen3.5, multimodal, grpo, sft y system-1. Esto sugiere que el modelo base fue entrenado combinando ajuste supervisado (SFT) y aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), una tecnica habitual para mejorar el cumplimiento de formatos y la precision en tareas estructuradas. El tag "multimodal" y la presencia de ficheros mmproj indican soporte para entradas visuales junto con texto.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Esta ficha corresponde a la version cuantizada realizada por mradermacher mediante cuantizacion estatica y conversion desde el formato Hugging Face del modelo original.

## Capacidades

- Extraccion estructurada de informacion y generacion de salidas JSON.
- Procesamiento multimodal (texto e imagen) mediante el proyector mmproj incluido.
- Generacion de texto conversacional (tag conversational).
- Orientado a tareas de "system-1": respuestas rapidas y directas sin cadenas de razonamiento extensas.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Soporte de cuantizacion amplio para despliegue en CPU y GPU.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de campos de facturas o recibos: el modelo puede recibir una imagen o texto y devolver un JSON con los campos relevantes, aprovechando su soporte multimodal y su entrenamiento en structured-output.
- Validacion y normalizacion de formularios: en pipelines de ingestion de datos, se usaria para convertir texto libre en esquemas JSON estrictos antes de insertarlos en bases de datos.
- Procesamiento de documentos en el borde (edge): gracias a su tamano de 0,75B y a las cuantizaciones Q4_K_S o Q4_K_M (0,6 GB), puede ejecutarse en dispositivos con poca memoria para extraer metadatos localmente.
- Clasificacion y etiquetado de contenido: el modelo puede asignar categorias estructuradas a textos o imagenes en tareas de moderacion o enrutamiento.
- Automatizacion de extraccion en lotes: con cuantizaciones pequenas y baja latencia esperada, es adecuado para procesar grandes volumenes de documentos en servidores modestos.
- Asistente de extraccion en herramientas internas: integrado via llama.cpp u Ollama, puede servir como motor de extraccion para aplicaciones de escritorio o entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB con Q2_K o Q3_K, 0,6 GB con Q4_K_S/IQ4_XS/Q4_K_M, 0,7 GB con Q5/Q6, 0,9 GB con Q8_0 y 1,6 GB con f16. El proyector multimodal anade 0,2-0,3 GB.
- GPU recomendadas: cualquier GPU de consumo con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tiny-extract-0.8b-GGUF | 0,75B | no disponible | Apache 2.0 | GGUF | Extraccion estructurada y multimodal |
| Modelos Qwen de ~0,5-1B | ~0,5-1B | no disponible | variable | safetensors/GGUF | Alternativas generalistas de tamano similar; no se dispone de datos concretos en esta ficha |
| Otros modelos de extraccion JSON pequenos | no disponible | no disponible | variable | GGUF | No se dispone de comparativa cuantitativa en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas detalladas con modelos concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (idioma declarado: en); el rendimiento en castellano u otros idiomas no esta garantizado.
- Modelo de 0,75B: capacidad de razonamiento limitada; no es adecuado para tareas complejas de multiples pasos.
- Riesgo de alucinacion en la extraccion de campos inexistentes o ambiguos; conviene validar las salidas JSON con esquemas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad de la extraccion; se recomienda Q4_K_M o superior para produccion.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de los datos de entrenamiento originales.
- No hay informacion sobre la longitud de contexto soportada, lo que limita la planificacion de entradas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/tiny-extract-0.8b-GGUF
- Modelo base: https://huggingface.co/ScriptBoyDK7/tiny-extract-0.8b
- Pagina de resumen del modelo: https://hf.tst.eu/model#tiny-extract-0.8b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
