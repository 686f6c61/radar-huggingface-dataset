# mradermacher/Nanbeige4.3-3B-Abliterated-Arete-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-Arete-GGUF es la version cuantizada en formato GGUF del modelo balllvin/Nanbeige4.3-3B-Abliterated-Arete, un modelo base de aproximadamente 3B de parametros (4.169.800.704 parametros en los metadatos del Hub) derivado de la familia Nanbeige, que emplea una arquitectura de transformer con lazos (looped-transformer). Sobre ese modelo base se han aplicado tecnicas de abliteration (eliminacion de direcciones de rechazo) y un ajuste posterior con DPO, lo que da lugar a una variante conversacional orientada a reducir las negativas del modelo.

El repositorio lo mantiene mradermacher, un cuantizador conocido de la comunidad, y ofrece cuantizaciones estaticas en GGUF que van desde Q2_K (1,9 GB) hasta f16 (8,4 GB), ademas de una version con cuantizacion ponderada/imatrix publicada en un repositorio separado. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

Es relevante ahora porque permite ejecutar un modelo de ~3B con capacidades conversacionales en hardware de consumo (incluso portatiles o GPUs de gama media) mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF, y porque la variante "abliterated" ofrece una alternativa sin filtros de rechazo para casos de investigacion y experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformers) |
| Parametros totales | 4.169.800.704 (~3B, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nanbeige 4.3 y utiliza una arquitectura de transformer con bucles (looped-transformer), en la que ciertas capas se reutilizan de forma iterativa para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El repositorio GGUF es una conversion estatica del modelo balllvin/Nanbeige4.3-3B-Abliterated-Arete, que a su vez aplica abliteration (ablacion de la direccion de rechazo en el espacio de activaciones) y un ajuste con DPO (Direct Preference Optimization) sobre el modelo Nanbeige original.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni el proceso exacto de RLHF/DPO. La cuantizacion la realiza mradermacher mediante conversion desde el formato Hugging Face a GGUF, con cuantizaciones estaticas (sin imatrix) en este repositorio y una version ponderada/imatrix en un repositorio hermano.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento general y respuesta a instrucciones (modelo ajustado con DPO).
- Comportamiento "abliterated": reduccion de rechazos y respuestas negativas, pensado para experimentacion sin filtros.
- Capacidad de ejecucion en local mediante runtimes GGUF (llama.cpp, Ollama, LM Studio, etc.).
- No se ha documentado soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Experimentacion en local con modelos sin filtros: investigadores que estudian el comportamiento de modelos abliterated pueden ejecutar esta variante cuantizada en una GPU de consumo para analizar sesgos, rechazos y calidad de respuesta.
- Prototipado rapido de chatbots en ingles y chino: con cuantizaciones Q4_K_M (2,7 GB) se puede desplegar un asistente conversacional en un portatil con 8 GB de VRAM o incluso en CPU.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece 12 niveles de cuantizacion, lo que permite comparar calidad (perplejidad) frente a tamano y velocidad en un mismo modelo.
- Generacion de texto en entornos con recursos limitados: el modelo cabe en GPUs de gama media (RTX 3060, RTX 4060) y en Apple Silicon, adecuado para tareas de redaccion y resumen sin conexion.
- Investigacion sobre looped transformers: al ser un modelo de arquitectura poco comun, sirve para estudiar el impacto de los bucles en el rendimiento tras cuantizacion.
- Integracion en pipelines de inferencia compatibles con GGUF: mediante llama.cpp o servidores compatibles con la API de OpenAI se puede exponer el modelo como endpoint local para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead aproximado):
  - Q2_K: ~2,5 GB
  - Q3_K_M: ~3 GB
  - IQ4_XS / Q4_K_S: ~3,2-3,5 GB
  - Q4_K_M: ~3,5 GB
  - Q5_K_M: ~4 GB
  - Q6_K: ~4,5 GB
  - Q8_0: ~5,5 GB
  - f16: ~9 GB
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 2070); 8-12 GB para Q6/Q8 (RTX 3070, RTX 4070); f16 requiere ~10 GB (RTX 3080 10GB, RTX 4080).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas usando Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En un modelo de ~3B cuantizado a 4 bits, es razonable esperar decenas de tokens por segundo en GPUs de consumo, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-Arete-GGUF | ~3B (4,17B en metadatos) | no disponible | Apache 2.0 | GGUF | Looped transformer abliterated, en/zh |
| Nanbeige4.3-3B (original) | ~3B | no disponible | no disponible | safetensors | Modelo base sin abliteration ni DPO |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete | ~3B | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva esta cuantizacion |
| Otros modelos 3B de la comunidad (p. ej. Llama-3.2-3B, Qwen2.5-3B) | ~3B | 128K (Llama-3.2) / 32K (Qwen2.5) | Llama / Apache 2.0 | GGUF, safetensors | Alternativas mainstream con benchmarks publicados |

La comparativa con modelos mainstream es aproximada: no se dispone de datos de benchmarks del modelo Nanbeige en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico.

## Limitaciones y advertencias

- El proceso de abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible, ofensivo o inseguro; no es recomendable para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de ~3B: la capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos mayores.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto no disponible; no se debe asumir una ventana larga.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la abliteration pueden introducir riesgos legales o de reputacion que conviene evaluar.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No hay benchmarks publicados que respalden el rendimiento del modelo; cualquier evaluacion debe hacerse de forma empirica.
- El repositorio tiene 0 likes y 1282 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-Arete-GGUF
- Modelo base: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-Arete-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Nanbeige4.3-3B-Abliterated-Arete-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos (mradermacher): https://huggingface.co/mradermacher/model_requests
