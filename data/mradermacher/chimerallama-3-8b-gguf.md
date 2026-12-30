# mradermacher/ChimeraLlama-3-8B-GGUF

## Resumen
ChimeraLlama-3-8B-GGUF es la version cuantizada en formato GGUF del modelo mlabonne/ChimeraLlama-3-8B, un merge de modelos Llama 3 de 8.030 millones de parametros generado con mergekit y lazymergekit. La cuantizacion la publica mradermacher, un autor reconocido en la comunidad por producir y mantener cuantizaciones estáticas de modelos open source listas para su uso en llama.cpp, Ollama y otras herramientas compatibles con GGUF.

El modelo resuelve el problema de ejecutar un LLM conversacional de 8B en hardware de consumo, ofreciendo doce variantes de cuantizacion desde Q2_K (3,3 GB) hasta f16 (16,2 GB) y un repositorio paralelo con cuantizaciones ponderadas/imatrix para una mejor calidad por tamano. Su relevancia actual reside en que permite desplegar localmente un modelo fusionado con capacidad conversacional en GPU de 8-16 GB de VRAM o incluso en CPU, sin depender de APIs. Esta es una ficha centrada en la version GGUF; los detalles sobre la arquitectura del merge subyacente no están documentados en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama (merge con mergekit/lazymergekit; configuracion detallada no disponible) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo subyacente, mlabonne/ChimeraLlama-3-8B, es una fusion de modelos base Llama 3 de 8B creada con mergekit y lazymergekit. Este repositorio contiene unicamente los ficheros GGUF resultantes de cuantizar dicho merge; la model card no incluye informacion sobre los modelos padre, la estrategia exacta de fusion, los datos de entrenamiento ni si hubo fases de RLHF o DPO.

La cuantizacion se ha realizado con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) y conversion a GGUF. Los tamano disponibles cubren un rango amplio: Q2_K (3,3 GB), Q3_K_S (3,8 GB), Q3_K_M (4,1 GB), Q3_K_L (4,4 GB), IQ4_XS (4,6 GB), Q4_K_S (4,8 GB), Q4_K_M (5,0 GB), Q5_K_S (5,7 GB), Q5_K_M (5,8 GB), Q6_K (6,7 GB), Q8_0 (8,6 GB) y f16 (16,2 GB). El autor recomienda Q4_K_S y Q4_K_M como opciones rapidas, Q6_K como muy buena calidad y Q8_0 como la mejor calidad con velocidad razonable; las cuantizaciones ponderadas mediante imatrix estan disponibles en un repositorio separado (ChimeraLlama-3-8B-i1-GGUF) y suelen ofrecer mejor calidad al mismo tamano.

## Capacidades
- Generacion de texto conversacional y multi-turno en ingles.
- Formato de chat Llama 3, compatible con pipelines conversacionales.
- Compatible con endpoints Hugging Face (tag endpoints_compatible).
- Ejecucion local en llama.cpp, Ollama y otras herramientas basadas en GGUF.
- Posibilidad de descarga de cuantizaciones desde 3,3 GB para entornos con poca memoria.
- Disponibilidad de variantes de alta fidelidad (Q8_0 y f16) para reprochar calidad artificial no cuantizada.
- No consta soporte de tool calling, vision, audio, agentes o modo de razonamiento en la informacion disponible.
- Multilingue: no disponible; solo se declara ingles.

## Casos de uso
- Prototipado local en portatiles: ejecutar la variante Q4_K_M (5,0 GB) con Ollama o llama.cpp para probar asistentes conversacionales sin GPU dedicada.
- Generacion de texto offline en estaciones sin conexion: usar la version Q8_0 (8,6 GB) para mantener calidad conversacional en entornos aislados.
- Evaluacion de estrategias de merge: comprobar el comportamiento del merge ChimeraLlama-3-8B mediante cuantizaciones rapidas antes de invertir en versiones en precision completa.
- Chatbots de soporte interno en ingles: un modelo de 8B conversacional puede gestionar interacciones basicas integrado en aplicaciones de escritorio o backend local.
- Generacion de texto en aplicaciones de bajo consumo: la variante Q2_K (3,3 GB) permite ejecucion en dispositivos con RAM o VRAM limitadas, aceptando una mayor perdida de calidad.
- Despliegue en servidores con endpoints compatibles: al estar marcado como endpoints_compatible, puede servirse en entornos de inferencia que acepten GGUF como backend.
- Fine-tuning o pruebas de destilacion: usar la version f16 (16,2 GB) como referencia de calidad frente a las cuantizaciones mas agresivas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto y memoria activa. Orientativamente: Q2_K ~3,3 GB, Q4_K_M ~5,0 GB, Q8_0 ~8,6 GB, f16 ~16,2 GB.
- GPU recomendadas: A100 y H100 para f16 o lotes grandes; RTX 4090, 4080, 3090 o 3080 para Q4-K_M y superiores con holgura; GPU de 6-8 GB para Q3 y Q4_K_S.
- Cabe en GPU de consumo: si, desde Q2_K en GPU de 4 GB (con contexto limitado) hasta Q8_0 en GPU de 12-16 GB; el modelo f16 requiere 16 GB o mas.
- Despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; tambien es compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. Las cuantizaciones Q4_K_S y Q4_K_M estan marcadas por el autor como "fast".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChimeraLlama-3-8B-GGUF | 8,03 B | No disponible | GGUF | other | Hugging Face (417 descargas, 2 likes) |
| ChimeraLlama-3-8B-i1-GGUF | 8,03 B (imatrix) | No disponible | GGUF | other | Hugging Face (mismo autor, repositorio i1) |
| mlabonne/ChimeraLlama-3-8B | 8,03 B | No disponible | safetensors (merge original) | other | Hugging Face |
| Modelos Llama 3 8B comparables | 8 B | No disponible | GGUF / safetensors | Licencia Llama 3 | Amplia disponibilidad |

La comparativa con otros modelos Llama 3 8B es limitada porque la ficha no incluye datos de contexto, rendimiento ni composicion del merge.

## Limitaciones y advertencias
- La model card no especifica el contenido detallado de la licencia "other"; antes de un uso comercial debe revisarse la licencia del modelo base mlabonne/ChimeraLlama-3-8B y eventualmente la de Llama 3.
- Solo se declara soporte de ingles; otros idiomas no estan garantizados y pueden degradar la calidad.
- Al ser un merge de modelos, el comportamiento especifico depende de los modelos padre, no documentados aqui; puede presentar sesgos o alucinaciones heredados de estos.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; el autor indica explicitamente calidad inferior en Q3_K_M y recomienda Q4_K_S o Q4_K_M para uso rapido.
- No se han publicado benchmarks que permitan comparar objetivamente con alternativas.
- El repositorio pesa 71,8 GB en total, por lo que es necesario seleccionar y descargar solo el fichero de cuantizacion requerido, no el repositorio completo.
- No se documenta longitud de contexto nativa; usarlo en conversaciones muy largas puede exceder la ventana efectiva del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/mradermacher/ChimeraLlama-3-8B-GGUF
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ChimeraLlama-3-8B-i1-GGUF
- Modelo base (merge): https://huggingface.co/mlabonne/ChimeraLlama-3-8B
- Pagina de descarga y vista general del autor: https://hf.tst.eu/model#ChimeraLlama-3-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Organizacion nethype GmbH: https://www.nethype.de/
