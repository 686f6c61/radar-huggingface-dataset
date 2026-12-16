# mradermacher/Prima-LelantaclesV6.25-7b-GGUF

## Resumen

Prima-LelantaclesV6.25-7b es un modelo de lenguaje de 7.241.732.096 parametros (~7,24 mil millones) obtenido mediante fusion de modelos (merge) con la herramienta mergekit y publicado por el usuario Nitral-Archive. Esta ficha corresponde a la version cuantizada a GGUF que mantiene mradermacher, quien distribuye conversiones estaticas en multiples niveles de precision (Q2_K hasta f16) para facilitar su ejecucion en hardware de consumo mediante llama.cpp y entornos compatibles con GGUF.

El modelo esta etiquetado unicamente en ingles y se distribuye bajo licencia "other" (no estandar), por lo que las condiciones exactas de uso comercial deben consultarse en el repositorio del modelo base. Al tratarse de una fusion sin model card tecnica detallada, no hay informacion publicada sobre arquitectura interna, datos de entrenamiento, longitud de contexto ni metodologia de alineacion, lo que limita su evaluacion rigurosa para produccion.

Su relevancia practica radica en la disponibilidad de cuantizaciones GGUF listas para usar en GPUs de consumo (desde ~2,8 GB en Q2_K hasta 14,6 GB en f16), lo que permite desplegar un modelo de ~7B en equipos con 8-16 GB de VRAM. No obstante, la ausencia de benchmarks y de documentacion del modelo base lo convierten en una opcion experimental mas que en una eleccion recomendada para sistemas criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de fusion generado con mergekit; no se detalla la arquitectura interna) |
| Parametros totales | 7.241.732.096 (~7,24B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | other (no estandar; consultar condiciones en el modelo base) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers |
| Tamano del repo | 63,9 GB (incluye todas las cuantizaciones) |
| Modelo base | Nitral-Archive/Prima-LelantaclesV6.25-7b |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Los metadatos indican que se trata de una fusion (merge) realizada con mergekit a partir de componentes no especificados en la informacion disponible. El modelo base, Nitral-Archive/Prima-LelantaclesV6.25-7b, no incluye en la informacion proporcionada detalles sobre numero de capas, dimensiones de atencion, tipo de atencion (estandar o linear), funcion de activacion ni tokenizador.

Tampoco hay datos sobre el entrenamiento: no se indica el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. Al ser un merge, el modelo hereda las caracteristicas de sus componentes, pero estos no se detallan. No se mencionan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La unica informacion tecnica concreta es el proceso de cuantizacion: mradermacher indica que las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1) y que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado exclusivamente para el idioma ingles.
- Razonamiento y conversacion: capacidades inferidas por su naturaleza de modelo de lenguaje de ~7B, aunque no hay documentacion que las confirme.
- Generacion de codigo y matematicas: no disponible (no se documenta).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere compatibilidad con la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Experimentacion con fusiones de modelos: investigadores que quieran evaluar el comportamiento de un merge de ~7B en tareas de generacion de texto en ingles, usando las cuantizaciones GGUF para pruebas rapidas en local.
- Despliegue en equipos de consumo: la cuantizacion Q4_K_M (4,5 GB) permite ejecutar el modelo en GPUs con 8 GB de VRAM mediante llama.cpp u Ollama, adecuado para prototipos y demos.
- Generacion de texto offline en ingles: aplicaciones de escritorio o entornos sin conexion que necesiten un modelo de ~7B con requisitos de memoria reducidos (Q2_K de 2,8 GB para equipos muy limitados).
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que permite medir el impacto de la precision en la calidad de salida para un mismo modelo base.
- Integracion en pipelines de transformers: al estar etiquetado con la libreria transformers y ser compatible con endpoints, puede cargarse en entornos estandar de Hugging Face para pruebas de inferencia.
- Base para fine-tuning experimental: el modelo base en formato transformers puede servir como punto de partida para ajuste fino en ingles, aunque sin garantias de calidad por falta de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (2,8 GB): ~3-4 GB de VRAM.
  - Q3_K_S (3,3 GB) a Q3_K_L (3,9 GB): ~4-5 GB.
  - IQ4_XS (4,0 GB) y Q4_K_S (4,2 GB): ~5 GB.
  - Q4_K_M (4,5 GB): ~5-6 GB, recomendado por el autor como "fast, recommended".
  - Q5_K_S (5,1 GB) y Q5_K_M (5,2 GB): ~6-7 GB.
  - Q6_K (6,0 GB): ~7-8 GB.
  - Q8_0 (7,8 GB): ~9-10 GB.
  - f16 (14,6 GB): ~16 GB o mas.
- GPU recomendadas: no hay datos especificos del autor; por tamano, cabria en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 en cuantizaciones bajas y medias.
- Cabe en consumer GPU: si, en GPUs con 6-12 GB de VRAM usando cuantizaciones Q4_K_M o inferiores; f16 requiere GPUs de gama alta o profesionales.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y potencialmente vLLM/TGI si se usa el modelo base en formato transformers (no confirmado para la version GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales con alternativas de ~7B en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prima-LelantaclesV6.25-7b-GGUF | ~7,24B | no disponible | other | GGUF | Fusion via mergekit; solo ingles; sin benchmarks |
| Mistral-7B-Instruct (GGUF) | ~7,24B | 32k (segun version) | Apache 2.0 | GGUF | Modelo ampliamente documentado y con benchmarks publicos |
| Llama 3.1 8B (GGUF) | ~8B | 128k | Llama 3.1 Community License | GGUF | Multilingue, con benchmarks y soporte de tool calling |
| Qwen2.5-7B (GGUF) | ~7,6B | 128k | Apache 2.0 (segun variante) | GGUF | Multilingue, con benchmarks publicados |

La comparativa muestra que Prima-LelantaclesV6.25-7b carece de la documentacion, benchmarks y licencias estandar de las alternativas citadas, lo que dificulta su seleccion frente a modelos establecidos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una fusion sin documentacion, no se han evaluado sesgos.
- Riesgo de alucinacion: no cuantificado; sin benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: solo ingles segun la etiqueta; longitud de contexto no disponible.
- Restricciones de licencia: licencia "other" no estandar; es imprescindible revisar las condiciones del modelo base (Nitral-Archive/Prima-LelantaclesV6.25-7b) antes de cualquier uso comercial.
- Ausencia de model card tecnica: no hay informacion sobre arquitectura, datos de entrenamiento ni alineacion, lo que impide evaluar su idoneidad para produccion.
- Cuantizaciones estaticas sin imatrix: el autor indica que no hay cuantizaciones ponderadas/imatrix disponibles, lo que puede reducir la calidad en niveles bajos (Q2_K, Q3_K_S).
- Modelo de fusion experimental: los merges con mergekit pueden presentar comportamientos impredecibles y degradacion en tareas especificas.
- Bajo numero de descargas (146) y likes (1): indica poca validacion por parte de la comunidad.
- Repositorio de 63,9 GB: requiere espacio en disco considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Prima-LelantaclesV6.25-7b-GGUF
- Modelo base: https://huggingface.co/Nitral-Archive/Prima-LelantaclesV6.25-7b
- Listado de cuantizaciones y descargas: https://hf.tst.eu/model#Prima-LelantaclesV6.25-7b-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
