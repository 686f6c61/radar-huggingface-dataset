# mradermacher/Himeyuri-Magnum-12B-DELLA-GGUF

## Resumen

Himeyuri-Magnum-12B-DELLA-GGUF es la version cuantizada en formato GGUF del modelo Himeyuri-Magnum-12B-DELLA, un modelo de lenguaje de 12.247.782.400 parametros (~12,2B) creado por yamatazen mediante tecnicas de fusion de modelos (mergekit) con los metodos magnitude amplification y DELLA. La cuantizacion corre a cargo de mradermacher, que publica un conjunto de ficheros GGUF con distintos niveles de compresion (desde Q2_K hasta Q8_0) para facilitar la inferencia en hardware local.

El modelo esta orientado a conversacion (etiqueta chatml) y soporta ingles y japones. Al estar distribuido en GGUF, es directamente utilizable con motores de inferencia como llama.cpp, Ollama o LM Studio, sin necesidad de GPU de gran capacidad. El repositorio acumula 4.331 descargas, lo que indica un uso moderado dentro de la comunidad de modelos locales.

Su relevancia radica en que ofrece una alternativa de ~12B parametros, bilingue en ingles y japones, ejecutable en GPUs de consumo, aunque la informacion publica disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de fusion con mergekit; detalles internos no disponibles) |
| Parametros totales | 12.247.782.400 (~12,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1 en repo separado) |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es yamatazen/Himeyuri-Magnum-12B-DELLA, generado mediante mergekit combinando tecnicas de fusion de modelos: magnitude amplification y DELLA. No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, dimensiones, atencion) ni sobre el proceso de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se indica si el modelo base parte de un transformer denso estandar o de una variante con innovaciones tecnicas.

La cuantizacion GGUF realizada por mradermacher emplea el formato de cuantizacion estandar de llama.cpp (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen cuantizaciones estaticas en el repositorio principal y cuantizaciones ponderadas/imatrix en un repositorio separado (mradermacher/Himeyuri-Magnum-12B-DELLA-i1-GGUF).

## Capacidades

- Generacion de texto y conversacion multi-turno en formato ChatML.
- Razonamiento general y respuesta a instrucciones.
- Capacidades multilingues limitadas a ingles y japones.
- No se documenta soporte explicito de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento explicito (thinking mode).
- No se documentan capacidades de generacion de codigo o matematicas de forma especifica.

## Casos de uso

- Chat local bilingue ingles-japones: el modelo puede ejecutarse en una GPU de consumo con cuantizaciones Q4_K_M (7,6 GB) o Q5_K_M (8,8 GB), sirviendo para asistentes conversacionales en entornos sin conexion.
- Prototipado de aplicaciones conversacionales: al estar en formato GGUF compatible con llama.cpp y Ollama, permite iterar rapidamente en el desarrollo de chatbots sin depender de APIs externas.
- Inferencia en equipos con VRAM limitada: las cuantizaciones Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten desplegar el modelo en GPUs de 6-8 GB, aunque con perdida de calidad.
- Traduccion y generacion de contenido en japones: el soporte nativo de japones lo hace adecuado para tareas de redaccion o resumen en ese idioma.
- Evaluacion comparativa de tecnicas de fusion: investigadores interesados en mergekit y DELLA pueden usar este modelo como caso de estudio de fusion de modelos de 12B.
- Despliegue en servidores de inferencia compatibles con GGUF: mediante llama.cpp server o motores que soporten el formato, se puede exponer una API local para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~4,9 GB; Q4_K_M ~7,6 GB; Q5_K_M ~8,8 GB; Q8_0 ~13,1 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4090 o A100/H100 para Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_S (7,2 GB) o Q4_K_M (7,6 GB) ajustando el contexto; en 12 GB con Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier motor compatible con GGUF (vLLM no soporta GGUF de forma nativa).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Himeyuri-Magnum-12B-DELLA-GGUF | ~12,2B | No disponible | No disponible | GGUF | Fusion mergekit, en/ja |
| Modelos de ~12B GGUF de la comunidad (p. ej. Mistral-Nemo-12B) | ~12B | 128K (en Mistral-Nemo) | Apache 2.0 (en Mistral-Nemo) | GGUF/safetensors | Referencia de la misma categoria |
| Qwen2.5-14B-Instruct-GGUF | ~14B | 32K | Apache 2.0 | GGUF | Alternativa multilingue mas grande |

No se dispone de datos de rendimiento comparativo para este modelo concreto; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse el modelo base antes de usarlo en produccion.
- Sesgos conocidos: no documentados, pero al ser una fusion de modelos sin informacion de datos de entrenamiento, el riesgo de sesgos es desconocido.
- Riesgo de alucinacion: no evaluado; sin benchmarks publicados no hay evidencia de robustez.
- Limitaciones de contexto e idioma: solo ingles y japones; longitud de contexto no disponible.
- Caveats para produccion: la ausencia de benchmarks, licencia y documentacion tecnica detallada desaconseja su uso en entornos criticos sin evaluacion previa.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan notablemente la calidad; se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Himeyuri-Magnum-12B-DELLA-GGUF
- Modelo base: https://huggingface.co/yamatazen/Himeyuri-Magnum-12B-DELLA
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Himeyuri-Magnum-12B-DELLA-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Himeyuri-Magnum-12B-DELLA-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
