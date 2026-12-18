# mradermacher/Moonlight-L3-15B-16k-GGUF

## Resumen

Moonlight-L3-15B-16k-GGUF es la version cuantizada en formato GGUF del modelo Darkknight535/Moonlight-L3-15B-16k, publicada por el usuario mradermacher, conocido por generar y distribuir cuantizaciones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo base cuenta con 15.009.845.248 parametros (aproximadamente 15.000 millones) y, segun su nombre, una ventana de contexto de 16.000 tokens.

Se trata de un modelo de tipo conversacional, etiquetado en el Hub como `not-for-all-audiences`, lo que indica que su contenido puede no ser apto para todo publico. La ficha se centra en la version cuantizada, que ofrece un rango de cuantizaciones estaticas desde Q2_K (5,8 GB) hasta Q8_0 (16,1 GB), permitiendo desplegar un modelo de 15B en hardware de consumo con distintos compromisos de calidad y memoria. Existe tambien una variante con cuantizaciones ponderadas/imatrix (i1) publicada por el mismo autor.

La relevancia actual radica en que facilita la ejecucion local de un modelo de 15B en GPU de consumo y CPU, algo que el modelo original en pesos completos (safetensors) no permite en esos entornos. No obstante, la informacion disponible sobre el modelo base es muy limitada: no se detallan arquitectura, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 15.009.845.248 (aprox. 15B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.000 tokens (segun el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Darkknight535/Moonlight-L3-15B-16k en la informacion proporcionada. El nombre sugiere una posible relacion con la familia Moonlight (que en la literatura open source se asocia a arquitecturas MoE con atencion lineal), pero no hay datos que confirmen si este modelo concreto emplea transformer denso, MoE u otra variante. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La unica informacion tecnica disponible es la relativa al proceso de cuantizacion: mradermacher indica que son cuantizaciones estaticas (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) generadas a partir del modelo base en formato Hugging Face. Se ofrecen tanto cuantizaciones estaticas como ponderadas/imatrix en un repositorio separado, siendo las segundas generalmente preferibles en calidad para un tamano dado.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del Hub.
- Soporte multilingue limitado al ingles (`language: en`).
- No se documentan capacidades de razonamiento avanzado, codigo o matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- El etiquetado `not-for-all-audiences` sugiere que el modelo puede generar contenido sensible o no apto para todo publico.

## Casos de uso

- Experimentacion local con modelos de 15B: gracias a las cuantizaciones GGUF desde Q2_K (5,8 GB) hasta Q8_0 (16,1 GB), es posible probar un modelo de 15.000 millones de parametros en equipos de consumo con llama.cpp, sin necesidad de GPU de datacenter.
- Prototipado de chatbots en ingles: el modelo esta etiquetado como conversacional, por lo que puede usarse para construir prototipos de asistente conversacional en entornos de desarrollo antes de decidir si se migra a un modelo con licencia y documentacion claras.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 14 variantes de cuantizacion distintas, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base, util para investigacion en tecnicas de compresion.
- Despliegue en entornos con memoria limitada: las variantes Q4_K_S (8,7 GB) y Q4_K_M (9,2 GB) estan marcadas como "fast, recommended" por el autor, adecuadas para equipos con 12-16 GB de VRAM o RAM.
- Integracion en pipelines de inferencia local con endpoints compatibles: la etiqueta `endpoints_compatible` indica que puede servirse mediante herramientas que exponen una API compatible con endpoints de texto.
- Investigacion sobre modelos no alineados o de contenido sensible: la etiqueta `not-for-all-audiences` lo hace candidato para estudios sobre seguridad y filtrado de contenido, siempre con las precauciones oportunas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde aproximadamente 6-7 GB con Q2_K (5,8 GB de pesos) hasta aproximadamente 16-18 GB con Q8_0 (16,1 GB de pesos), anadiendo overhead de contexto KV cache para 16.000 tokens.
- GPU recomendadas: no hay datos especificos del autor; por tamano de pesos, una RTX 4090 (24 GB) puede ejecutar Q8_0 con contexto completo, y una RTX 3080/4070 (10-12 GB) puede ejecutar Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q2_K a Q4_K_S; con 16 GB o mas se pueden usar Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con APIs de inferencia de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, cualquier modelo denso de aproximadamente 15B en GGUF (por ejemplo, variantes cuantizadas de modelos de 14-15B de familias conocidas) ocuparia rangos de tamano similares (5-16 GB segun cuantizacion), pero no hay datos en la informacion proporcionada para comparar calidad, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moonlight-L3-15B-16k-GGUF | 15B | 16k (segun nombre) | no disponible | GGUF en Hugging Face |
| Alternativas de ~15B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta disponible, lo que impide determinar si se permite uso comercial; debe consultarse el repositorio del modelo base antes de cualquier despliegue en produccion.
- El modelo esta etiquetado como `not-for-all-audiences`, lo que implica riesgo de generar contenido sensible o inapropiado; no es adecuado para aplicaciones orientadas al publico general sin filtrado adicional.
- Solo soporta ingles, segun los metadatos del Hub; no hay evidencia de capacidades multilingues.
- No hay informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion, por lo que el riesgo de alucinacion y de sesgos no puede evaluarse.
- La longitud de contexto de 16.000 tokens proviene unicamente del nombre del modelo y no esta confirmada en la model card.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M para un equilibrio rapido.
- El modelo base tiene pocas descargas y cero likes en el Hub, lo que sugiere escasa validacion comunitaria.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deberia asumirse su soporte en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Moonlight-L3-15B-16k-GGUF
- Modelo base: https://huggingface.co/Darkknight535/Moonlight-L3-15B-16k
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Moonlight-L3-15B-16k-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Moonlight-L3-15B-16k-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
