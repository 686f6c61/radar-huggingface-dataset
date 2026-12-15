# mradermacher/g3-27b-frankenglitter-GGUF

## Resumen

`mradermacher/g3-27b-frankenglitter-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo base `ToastyPigeon/g3-27b-frankenglitter`, un modelo de lenguaje conversacional de aproximadamente 27.000 millones de parametros (27.009.346.304 segun los metadatos del Hub). El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de quants de la comunidad open source, y esta pensado para permitir la inferencia del modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo base no dispone de model card publica en la informacion disponible: no se documentan arquitectura, datos de entrenamiento, longitud de contexto ni licencia. Los metadatos solo indican que es un modelo en ingles, de tipo conversacional y compatible con `transformers`. La relevancia de esta publicacion radica en que ofrece 11 cuantizaciones estaticas (de Q2_K a Q8_0) mas dos ficheros `mmproj` de soporte multimodal, lo que sugiere que el modelo base incorpora capacidad de vision.

El repositorio ocupa 188,1 GB en total y acumula 237 descargas en el momento de la consulta, con fecha de creacion el 2 de abril de 2025 y ultima actualizacion el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base sin model card publica) |
| Parametros totales | 27.009.346.304 (~27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `ToastyPigeon/g3-27b-frankenglitter`. Los metadatos del Hub indican que el modelo original es compatible con la libreria `transformers` y que la cuantizacion se ha realizado con `convert_type: hf` y `quantize_version: 2`, lo que es consistente con un transformer estandar convertido a GGUF. La presencia de ficheros `mmproj` (proyeccion multimodal) apunta a que el modelo incorpora un adaptador de vision, pero no se detalla el codificador visual ni el esquema de fusion.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La cuantizacion de mradermacher es estatica (sin imatrix); el propio autor remite a una publicacion hermana con cuants ponderados/imatrix en `mradermacher/g3-27b-frankenglitter-i1-GGUF` para quienes prioricen calidad sobre tamano.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Capacidad multimodal probable: el repositorio incluye ficheros `mmproj-Q8_0` (0,7 GB) y `mmproj-f16` (1,0 GB), necesarios en llama.cpp para modelos con vision.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante infraestructura de inferencia estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: con la cuantizacion Q4_K_M (16,6 GB) el modelo cabe en una GPU de 24 GB (RTX 3090, RTX 4090) o en un Mac con memoria unificada de 32 GB o mas, permitiendo ejecutar un modelo de 27B sin depender de la nube.
- Prototipado de asistentes conversacionales en ingles: el tag `conversational` y la disponibilidad en GGUF facilitan montar un chatbot local con llama.cpp u Ollama para pruebas de concepto.
- Evaluacion de modelos antes de comprometerse con el modelo base: las cuantizaciones permiten medir calidad y latencia con hardware modesto antes de descargar los pesos completos en safetensors.
- Despliegue en servidores sin GPU dedicada: las variantes Q2_K (10,6 GB) y Q3_K_S (12,3 GB) permiten ejecucion en CPU con 16 GB de RAM, util para entornos de desarrollo o demos.
- Procesamiento de imagenes junto a texto: si se confirma la capacidad multimodal mediante los ficheros `mmproj`, el modelo podria usarse para descripcion de imagenes o preguntas visuales en local con llama.cpp.
- Experimentacion en investigacion reproducible: al estar todas las cuantizaciones publicadas con tamanos explicitos, se pueden comparar curvas de perplejidad y calidad entre niveles de cuantizacion (el autor enlaza graficas comparativas de ikawrakow).
- Servido mediante API compatible con OpenAI: el tag `endpoints_compatible` permite integrarlo en stacks tipo llama.cpp server o vLLM (si el modelo base lo soporta) para exponer un endpoint interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - Q2_K: ~10,6 GB.
  - Q3_K_S: ~12,3 GB.
  - Q3_K_M: ~13,5 GB.
  - Q3_K_L: ~14,6 GB.
  - IQ4_XS: ~15,0 GB.
  - Q4_K_S: ~15,8 GB.
  - Q4_K_M: ~16,6 GB.
  - Q5_K_S: ~18,9 GB.
  - Q5_K_M: ~19,4 GB.
  - Q6_K: ~22,3 GB.
  - Q8_0: ~28,8 GB.
  - Sumar ~0,7-1,0 GB si se usa el proyector multimodal `mmproj`.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 o RTX 3090 (24 GB) es suficiente; para Q8_0 se necesita una GPU de 32 GB o mas (A100 40 GB, H100, o dos consumer en tensor parallel). En CPU, Q4_K_M requiere al menos 24 GB de RAM para dejar margen al contexto.
- Cabe en consumer GPU: si, en tarjetas de 16-24 GB con cuantizaciones Q3 a Q5; en tarjetas de 8-12 GB solo con Q2_K/Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints estandar. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de tamano similar (por ejemplo, otros modelos de ~27B en ingles). La unica comparacion posible es interna al propio repositorio: frente a la version imatrix (`mradermacher/g3-27b-frankenglitter-i1-GGUF`), las cuantizaciones estaticas de esta publicacion son mas rapidas de generar pero de calidad ligeramente inferior a igualdad de tamano.

## Limitaciones y advertencias

- Ausencia de model card del modelo base: no se documentan arquitectura, datos de entrenamiento, contexto maximo ni sesgos conocidos, lo que dificulta evaluar su idoneidad para produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar el repositorio base `ToastyPigeon/g3-27b-frankenglitter` antes de cualquier despliegue.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) degradan la calidad; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M para uso general.
- El repositorio pesa 188,1 GB en total; descargar todas las variantes no es practico, conviene seleccionar solo la cuantizacion necesaria.
- La fecha de actualizacion (diciembre de 2026) es posterior a la creacion; no se detalla que cambios se introdujeron.
- No hay informacion sobre soporte de tool calling, agentes o modo de razonamiento, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/g3-27b-frankenglitter-GGUF
- Modelo base: https://huggingface.co/ToastyPigeon/g3-27b-frankenglitter
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/g3-27b-frankenglitter-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#g3-27b-frankenglitter-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
