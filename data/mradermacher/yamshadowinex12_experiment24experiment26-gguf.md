# mradermacher/YamshadowInex12_Experiment24Experiment26-GGUF

## Resumen

YamshadowInex12_Experiment24Experiment26-GGUF es la version cuantizada en formato GGUF del modelo MaziyarPanahi/YamshadowInex12_Experiment24Experiment26, un merge de tipo experimento publicado por MaziyarPanahi y cuantizado por mradermacher. El modelo original cuenta con 7.241.732.096 parametros (aproximadamente 7,2 mil millones) y esta orientado a generacion de texto en ingles. La ficha del repositorio lo etiqueta como un merge, lo que indica que se ha construido combinando pesos de otros modelos en lugar de entrenarse desde cero.

La relevancia de esta publicacion reside en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o herramientas compatibles con GGUF. El repositorio acumula 63,9 GB de artefactos y 93 descargas en el momento de la consulta, con licencia Apache 2.0. No se dispone de informacion sobre arquitectura interna, contexto o datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como merge; libreria transformers) |
| Parametros totales | 7.241.732.096 (~7,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en Safetensors |
| Tamano del repo | 63,9 GB |
| Modelo base | MaziyarPanahi/YamshadowInex12_Experiment24Experiment26 |
| Cuantizador | mradermacher |
| Fecha de creacion | 2025-01-19 |
| Ultima actualizacion | 2026-12-18 |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la documentacion disponible. El repositorio lo etiqueta como "merge", lo que sugiere que los pesos provienen de la combinacion de modelos existentes mas que de un entrenamiento desde cero. La libreria asociada es transformers y el pipeline declarado en los tags es text-generation-inference, pero no se especifica si la arquitectura subyacente es un transformer denso estandar, un MoE u otra variante.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card del cuantizador unicamente documenta el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y advierte de que no hay cuantizaciones con imatrix o ponderadas disponibles en el momento de la publicacion. No se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, segun los tags del repositorio (language: en).
- Compatible con text-generation-inference y con el ecosistema transformers.
- Ejecutable mediante GGUF en llama.cpp, Ollama y otros runners compatibles.
- Capacidad de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata; no se documentan otros idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (4,5 GB) y Q5_K_M (5,2 GB), el modelo puede cargarse en GPUs de consumo para experimentar con generacion de texto en ingles sin depender de la nube.
- Evaluacion comparativa de merges: al ser un merge experimental, resulta util para investigadores que quieran medir el efecto de combinar pesos frente al modelo base, ejecutando el mismo prompt en distintas cuantizaciones para observar degradacion de calidad.
- Integracion en pipelines de generacion de texto: el formato GGUF permite desplegarlo con llama.cpp o servidores compatibles (por ejemplo, endpoints compatibles con la API de OpenAI) para tareas de completado y chat en ingles.
- Generacion de texto en entornos con VRAM limitada: la cuantizacion Q2_K (2,8 GB) o Q3_K_S (3,3 GB) permite ejecutar el modelo en GPUs de 4 GB, util para pruebas de concepto y entornos educativos.
- Fine-tuning o destilacion como base: al estar bajo Apache 2.0 y en formato transformers/Safetensors en el modelo original, puede servir como punto de partida para experimentos de ajuste en ingles.
- Analisis de calidad de cuantizaciones: el repositorio incluye una grafica comparativa de perplejidad entre tipos de cuantizacion, lo que facilita elegir el compromiso tamano/calidad para un caso concreto (por ejemplo, Q4_K_S como opcion rapida recomendada frente a Q8_0 como mejor calidad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, sin contar overhead de contexto): Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_S ~4,2 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB.
- GPU recomendadas: para Q4_K_M o Q5_K_M, GPUs de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070); para Q8_0, GPUs de 10-12 GB (RTX 3080, RTX 4070); para f16, GPUs de 16 GB o superiores (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en configuraciones de 4 GB o mas segun la cuantizacion elegida.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (para el modelo base en Safetensors), y servidores compatibles con GGUF. No se documenta soporte especifico de vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo tiene ~7,2 B de parametros y licencia Apache 2.0, lo que lo situa en la categoria de modelos de ~7B con cuantizaciones GGUF, pero no se han publicado metricas que permitan una comparacion rigurosa con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| YamshadowInex12_Experiment24Experiment26-GGUF | ~7,2 B | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo etiquetado como "merge" experimental: no hay documentacion sobre el proceso de fusion ni sobre la calidad resultante frente a los modelos de origen.
- Solo soporta ingles segun la metadata; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se han publicado benchmarks, por lo que no es posible verificar su calidad en tareas de razonamiento, codigo o matematicas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de ~7B sin datos de alineacion documentados, debe validarse en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; la propia model card advierte que Q3_K_M tiene "lower quality" y que f16 es "overkill".
- No hay cuantizaciones con imatrix o ponderadas disponibles en el momento de la publicacion, lo que limita las opciones de calidad intermedia.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los modelos fusionados pueden tener condiciones adicionales no documentadas en esta ficha.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- El repositorio tiene pocas descargas (93) y ningun "like", lo que sugiere una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/YamshadowInex12_Experiment24Experiment26-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/YamshadowInex12_Experiment24Experiment26
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#YamshadowInex12_Experiment24Experiment26-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
