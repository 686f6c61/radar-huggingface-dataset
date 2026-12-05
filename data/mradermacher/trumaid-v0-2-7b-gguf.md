# mradermacher/TruMaid-v0.2-7B-GGUF

## Resumen

TruMaid-v0.2-7B-GGUF es la distribucion en formato GGUF del modelo TruMaid-v0.2-7B, un modelo de lenguaje de aproximadamente 7.241 millones de parametros (7,24 B) desarrollado originalmente por el usuario cousteauche y cuantizado por mradermacher. Se trata de un modelo derivado de un proceso de fusion (merge) de otros modelos, segun indican las etiquetas `mergekit` y `merge` de la model card, y esta orientado exclusivamente al idioma ingles. La relevancia de esta publicacion radica en que ofrece el modelo original en multiples niveles de cuantizacion GGUF, lo que permite su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

El repositorio no incluye informacion sobre la arquitectura interna, los datos de entrenamiento ni los resultados de evaluacion del modelo base. La model card se limita a listar los ficheros cuantizados disponibles y a remitir a la documentacion del modelo original. Por tanto, cualquier evaluacion de capacidades debe realizarse empiricamente sobre el modelo.

La fecha de creacion del repositorio es el 7 de abril de 2025 y la ultima actualizacion registrada es el 5 de diciembre de 2026. El repositorio ocupa 63,9 GB e incluye cuantizaciones desde Q2_K (2,8 GB) hasta f16 (14,6 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de fusion; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Modelo base | cousteauche/TruMaid-v0.2-7B |
| Herramienta de cuantizacion | llama.cpp (via mradermacher) |
| Etiquetas | mergekit, merge, transformers, gguf |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura concreta del modelo base. Las etiquetas `mergekit` y `merge` indican que TruMaid-v0.2-7B se genero mediante una fusion de modelos (model merging), una tecnica que combina los pesos de dos o mas modelos preentrenados o ajustados para obtener un modelo resultante sin entrenamiento adicional desde cero. El modelo base del que deriva esta cuantizacion es cousteauche/TruMaid-v0.2-7B.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. El proceso de cuantizacion realizado por mradermacher emplea la herramienta de llama.cpp y genera ficheros GGUF con distintos niveles de precision; la model card menciona que existen cuantizaciones ponderadas/imatrix en un repositorio separado (TruMaid-v0.2-7B-i1-GGUF), que suelen ofrecer mejor calidad que las cuantizaciones estaticas de tamano similar.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado unicamente para el idioma ingles.
- Razonamiento y conversacion: capacidades inferidas por su naturaleza de modelo de lenguaje de 7 B, sin datos de evaluacion que las confirmen.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado soporte multilingue; solo ingles.
- No se ha documentado vision, audio ni modo de razonamiento explicito.
- Compatible con endpoints (etiqueta `endpoints_compatible`) para despliegue en infraestructura de Hugging Face.

## Casos de uso

- Prototipado local en ingles: al disponer de cuantizaciones desde 2,8 GB (Q2_K) hasta 7,8 GB (Q8_0), el modelo puede ejecutarse en portatiles y estaciones de trabajo con GPU de consumo para experimentar con generacion de texto en ingles sin depender de la nube.
- Generacion de texto creativo y asistencia de escritura en ingles: el modelo puede emplearse como base para redaccion, resumen o reescritura en ingles, siempre que se valide la calidad empiricamente dado que no hay benchmarks publicados.
- Chat conversacional de bajo coste: desplegado con llama.cpp u Ollama, sirve para prototipos de asistentes conversacionales en ingles en entornos con recursos limitados.
- Evaluacion de tecnicas de fusion de modelos: al ser un modelo derivado de mergekit, resulta util para investigadores que estudien el comportamiento de modelos fusionados frente a sus componentes originales.
- Fine-tuning ligero sobre cuantizaciones de alta precision: la version f16 (14,6 GB) o Q8_0 (7,8 GB) pueden servir como punto de partida para ajustes posteriores en ingles.
- Pruebas de integracion en pipelines de inferencia: la etiqueta `endpoints_compatible` permite desplegarlo en infraestructura compatible con la API de Hugging Face para validar flujos de trabajo antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M o inferiores, una GPU de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) es suficiente. Para Q8_0 se recomienda 10-12 GB (RTX 3080, RTX 4070 Ti). Para f16 se recomienda 16-24 GB (RTX 4090, A100 40 GB) o ejecucion en CPU con suficiente RAM.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (Q2_K a Q6_K) en GPUs con 6 GB o mas de VRAM; Q8_0 requiere 8-10 GB; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del nivel de cuantizacion. Las cuantizaciones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el autor.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Se comparan con alternativas genericas de ~7 B en formato GGUF ampliamente utilizadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TruMaid-v0.2-7B-GGUF | 7,24 B | no disponible | no disponible | GGUF | Fusion via mergekit; solo ingles |
| Mistral-7B-Instruct (GGUF) | 7,24 B | 32k (segun version) | Apache 2.0 | GGUF | Referencia consolidada; multilingue |
| Llama 3.1 8B Instruct (GGUF) | 8,03 B | 128k | Llama 3.1 Community License | GGUF | Mayor contexto y ecosistema |
| Qwen2.5-7B-Instruct (GGUF) | 7,62 B | 32k | Apache 2.0 (mayoria de versiones) | GGUF | Multilingue, buen rendimiento en codigo |

La comparacion de rendimiento no es posible por ausencia de benchmarks publicados para TruMaid-v0.2-7B.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor del modelo base antes de usarlo en produccion.
- Solo ingles: no se ha documentado soporte para castellano ni otros idiomas.
- Sin benchmarks: no hay evidencia publicada de calidad, lo que desaconseja su uso en produccion sin evaluacion previa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; sin datos especificos del modelo.
- Origen por fusion: al ser un modelo derivado de mergekit, puede heredar sesgos y comportamientos de los modelos componentes, que no se detallan.
- Contexto desconocido: se desconoce la ventana de contexto maxima, lo que limita el diseno de aplicaciones con entradas largas.
- Repositorio con muy pocas descargas (5) y sin likes: escasa validacion por parte de la comunidad.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general y Q6_K para maxima calidad dentro de tamanos razonables.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/TruMaid-v0.2-7B-GGUF
- Modelo base: https://huggingface.co/cousteauche/TruMaid-v0.2-7B
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/TruMaid-v0.2-7B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#TruMaid-v0.2-7B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
