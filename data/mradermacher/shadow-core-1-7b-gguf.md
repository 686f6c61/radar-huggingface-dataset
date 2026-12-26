# mradermacher/Shadow-Core-1.7B-GGUF

## Resumen

Shadow-Core-1.7B-GGUF es la version cuantizada en formato GGUF del modelo Shadow-Core-1.7B, publicado originalmente por shadowtalkai y convertido por mradermacher, conocido por distribuir cuantizaciones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo base cuenta con aproximadamente 1.728 millones de parametros (1,73 mil millones) y esta orientado a tareas conversacionales en ingles.

La relevancia de esta publicacion radica en que ofrece hasta doce variantes de cuantizacion (desde Q2_K de 0,9 GB hasta f16 de 3,6 GB), lo que permite ejecutar el modelo en hardware muy modesto, incluidos equipos de consumo sin GPU dedicada o con GPU de gama baja. El repositorio acumula 2.171 descargas desde su creacion el 23 de diciembre de 2026, lo que indica interes activo en despliegues locales de baja huella de memoria.

No obstante, la informacion disponible es limitada: la model card del cuantizador no incluye datos sobre arquitectura interna, longitud de contexto, licencia, datos de entrenamiento ni benchmarks. Esta ficha recoge exclusivamente lo que consta en los metadatos y en la documentacion proporcionada, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo transformer segun la libreria declarada, transformers; detalles internos no publicados) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,73 mil millones) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (12 variantes GGUF); ademas existen cuantizaciones ponderadas/imatrix en el repositorio i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp); el modelo base se publica en formato Hugging Face para transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base shadowtalkai/Shadow-Core-1.7B en la documentacion disponible. Los metadatos del Hub indican que el modelo original se distribuye con la libreria transformers y que esta version es una conversion a GGUF realizada por mradermacher mediante su flujo habitual de cuantizacion (quantize_version 2, con conversion desde formato Hugging Face). El recuento de parametros completo (1.728.801.600) es coherente con un modelo de escala 1.7B.

Tampoco constan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO u otras) ni innovaciones tecnicas especificas. La model card del cuantizador se limita a listar las variantes generadas, enlazar el repositorio de cuantizaciones imatrix (i1-GGUF) y remitir a la documentacion de TheBloke sobre el uso de archivos GGUF. Cualquier afirmacion sobre la arquitectura o el proceso de entrenamiento del modelo base requeriria consultar directamente la model card de shadowtalkai/Shadow-Core-1.7B, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio y el pipeline declarado.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que permite su despliegue en infraestructuras de inferencia compatibles con el formato GGUF.
- Ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio, entre otros), gracias a la disponibilidad de cuantizaciones desde Q2_K hasta f16.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles confirmado; no consta soporte de otros idiomas.

## Casos de uso

- Asistentes conversacionales locales en ingles: el modelo puede ejecutarse en un portatil o en un equipo de escritorio sin GPU dedicada usando la cuantizacion Q4_K_M (1,2 GB), lo que lo hace adecuado para prototipos de chatbot offline con requisitos minimos de memoria.
- Integracion en aplicaciones de escritorio con llama.cpp: al disponer de variantes desde Q2_K (0,9 GB) hasta Q8_0 (1,9 GB), los desarrolladores pueden empaquetar el modelo dentro de aplicaciones nativas y ofrecer inferencia sin conexion con un consumo de RAM/disco controlado.
- Experimentacion academica y docencia: un modelo de 1,73B en GGUF permite estudiar el comportamiento de modelos conversacionales y la degradacion de calidad segun la cuantizacion (de Q2_K a f16) en entornos con recursos limitados.
- Despliegue en entornos edge o contenedores con restricciones de memoria: las cuantizaciones Q3_K_S y Q4_K_S (1,0-1,2 GB) caben en instancias con poca RAM, utiles para microservicios de generacion de texto en ingles con baja concurrencia.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo, lo que permite medir empiricamente el compromiso entre tamano, velocidad y perplejidad (la model card enlaza graficas comparativas de tipos de cuantizacion de ikawrakow y notas de Artefact2).
- Base para fine-tuning o destilacion posteriores: al estar el modelo original disponible en formato transformers, los investigadores pueden partir del modelo base para ajustes especificos antes de cuantizar de nuevo a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas de MMLU, HumanEval, GSM8K ni de perplejidad para las distintas cuantizaciones, y tampoco se han proporcionado datos del modelo base.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun el tamano de cada cuantizacion): Q2_K ~0,9 GB; Q3_K_S ~1,0 GB; Q3_K_M ~1,0 GB; Q3_K_L ~1,1 GB; IQ4_XS ~1,1 GB; Q4_K_S ~1,2 GB; Q4_K_M ~1,2 GB; Q5_K_S ~1,3 GB; Q5_K_M ~1,4 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,6 GB. A estos valores hay que anadir el espacio para el contexto KV cache, no cuantificado en las cifras anteriores.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de las cuantizaciones, el modelo cabe holgadamente en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas o en CPU.
- Cabe en GPU de consumo: si, en todas las cuantizaciones listadas por debajo de Q8_0 sin problemas; incluso la f16 (3,6 GB) cabe en GPUs con 6 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp y sus envoltorios (Ollama, LM Studio, llama-cpp-python), dado que el formato es GGUF. Tambien es compatible con endpoints segun la etiqueta del repositorio. vLLM y TGI no estan confirmados para esta variante GGUF.
- Latencia y throughput estimados: no disponibles. Dependeran de la cuantizacion elegida, el hardware y la longitud de contexto; la model card recomienda Q4_K_S y Q4_K_M como "rapidos" y Q8_0 como "rapido, mejor calidad".

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada (ni benchmarks ni especificaciones detalladas de modelos alternativos de la misma escala). A modo de referencia estructural, se indican modelos de escala 1.7B en formato GGUF ampliamente utilizados, pero sin cifras verificadas en esta ficha:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| Shadow-Core-1.7B-GGUF | 1,73B | No disponible | No disponible | Si (12 variantes) |
| Qwen2.5-1.5B-Instruct (referencia de escala similar) | 1,54B | No verificado en esta ficha | No verificado en esta ficha | Si, en repositorios de terceros |
| Llama 3.2 1B Instruct (referencia de escala similar) | 1,24B | No verificado en esta ficha | No verificado en esta ficha | Si, en repositorios de terceros |

La comparativa cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se ha publicado informacion sobre sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no cuantificado en la documentacion; al tratarse de un modelo de 1,73B sin benchmarks publicados, se recomienda validar las salidas en produccion.
- Limitaciones de contexto o idioma: solo consta soporte de ingles; la longitud de contexto no esta publicada, por lo que no se puede garantizar el manejo de conversaciones largas.
- Restricciones de licencia para uso comercial: la licencia figura como "no disponible" tanto en los metadatos como en la model card. No debe asumirse uso comercial permitido sin consultar el repositorio del modelo base shadowtalkai/Shadow-Core-1.7B.
- Caveats de produccion: las cuantizaciones de menor bit (Q2_K, Q3_K_S) degradan la calidad; la propia model card advierte que Q3_K_M es de "menor calidad" y recomienda Q4_K_S/Q4_K_M como compromiso rapido y Q8_0 como mejor calidad. Las cuantizaciones ponderadas/imatrix (recomendadas por el autor en otros modelos) estan en el repositorio separado Shadow-Core-1.7B-i1-GGUF.
- El repositorio tiene 0 likes y una fecha de creacion muy reciente (23 de diciembre de 2026), lo que implica poca validacion comunitaria hasta la fecha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Shadow-Core-1.7B-GGUF
- Modelo base original: https://huggingface.co/shadowtalkai/Shadow-Core-1.7B
- Cuantizaciones ponderadas/imatrix (i1-GGUF): https://huggingface.co/mradermacher/Shadow-Core-1.7B-i1-GGUF
- Pagina de conveniencia del cuantizador: https://hf.tst.eu/model#Shadow-Core-1.7B-GGUF
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de tipos de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador (nethype GmbH): https://www.nethype.de/
