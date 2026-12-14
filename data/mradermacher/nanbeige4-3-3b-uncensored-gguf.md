# mradermacher/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo master-is-six/Nanbeige4.3-3B-Uncensored, un derivado "abliterated" y sin censura del modelo base Nanbeige4.3-3B. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de quants en Hugging Face. El modelo original emplea una arquitectura de transformer con bucles (looped-transformer) y esta orientado a despliegue en entornos de borde (edge-ai), con una ventana de contexto declarada de 512k tokens y capacidades bilingues en ingles y chino.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales en un modelo de 3B: una arquitectura con capas recurrentes/bucleadas, un contexto nominal muy extenso y un proceso de "abliteration" que elimina los mecanismos de rechazo (zero-refusal). El resultado es un modelo pequeno, desplegable en hardware modesto mediante llama.cpp u Ollama, pero con caveats importantes de seguridad y de calidad derivados del proceso de modificacion.

Es importante senalar que esta ficha documenta exclusivamente la version GGUF cuantizada; los detalles de entrenamiento del modelo base original no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped-transformer), segun tags del autor |
| Parametros totales | 4.169.800.704 (metadatos del Hub); el nombre comercial indica 3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512k tokens (segun tag "512k"; no verificado en model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se describe con la etiqueta "looped-transformer", lo que sugiere una arquitectura en la que determinadas capas se reutilizan o iteran varias veces para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Esta tecnica busca mejorar la capacidad de razonamiento por parametro, algo relevante en modelos pequenos destinados a edge-ai. El tag "512k" apunta a una ventana de contexto nominal de 512.000 tokens, aunque no se aporta informacion sobre el mecanismo de atencion empleado ni sobre la longitud de contexto realmente efectiva tras el entrenamiento.

El proceso de "abliteration" aplicado por el autor del modelo base (master-is-six) consiste en modificar los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento, dando lugar a un modelo "zero-refusal" y "dual-mode-uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La cuantizacion realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1) y se ofrece tambien una variante con quants ponderados/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Modo dual sin censura (dual-mode-uncensored) y comportamiento zero-refusal: el modelo no aplica rechazos por defecto ante peticiones que un modelo alineado rechazaria.
- Razonamiento de proposito general y respuesta a instrucciones (post-trained).
- Capacidad nominal de manejar contextos muy largos (hasta 512k tokens segun especificacion), sujeta a la calidad real del modelo base.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- No se documenta capacidad de vision ni audio.

## Casos de uso

- Experimentacion en investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el modelo base alineado, en un entorno controlado y aislado.
- Despliegue en dispositivos de borde (edge-ai): con cuantizaciones Q4_K_M de 2,7 GB puede ejecutarse en mini-PC, Raspberry Pi de gama alta o telefonos con llama.cpp, para tareas de generacion de texto offline.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o roleplay donde el autor requiera ausencia de rechazos, asumiendo la responsabilidad legal y etica del uso.
- Prototipado rapido de asistentes conversacionales bilingues (ingles/chino) en local, sin depender de APIs externas, usando Ollama o llama.cpp.
- Procesamiento de documentos largos en chino o ingles: la ventana nominal de 512k permitiria, en teoria, resumir o extraer informacion de corpus extensos, aunque la calidad efectiva a esa longitud no esta verificada.
- Base para fine-tuning ligero: al ser Apache 2.0 y de 3B parametros, sirve como punto de partida para ajustes especificos en hardware de una sola GPU consumer.
- Evaluacion comparativa de tecnicas de cuantizacion: los multiples formatos (Q2_K a f16) permiten medir la degradacion de perplejidad segun el nivel de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero GGUF):
  - Q2_K: ~2 GB
  - Q4_K_M: ~3 GB
  - Q6_K: ~4 GB
  - Q8_0: ~5 GB
  - f16: ~9 GB
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para Q4_K_M o Q5_K_M (RTX 3060, RTX 4060, RTX 4090 con margen amplio). Para f16 se recomienda una GPU con 12 GB o mas (RTX 3060 12GB, RTX 4070 Ti, A100/H100 para cargas concurrentes).
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas para cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI en infraestructura de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En un modelo de ~3-4B con Q4_K_M en una RTX 4090 es razonable esperar decenas de tokens por segundo, pero no se aporta medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored (este) | ~4,17B (nominal 3B) | 512k (nominal) | Apache 2.0 | GGUF, transformers | Looped-transformer, abliterated, en/zh |
| Llama 3.2 3B Instruct | 3,2B | 128k | Llama 3.2 Community | GGUF, safetensors | Alineado, multilingue amplio |
| Qwen2.5 3B Instruct | 3,1B | 32k (128k en variantes) | Apache 2.0 | GGUF, safetensors | Fuerte en chino y codigo |
| Phi-3.5-mini Instruct | 3,8B | 128k | MIT | GGUF, safetensors | Buen razonamiento por parametro |

La comparativa se basa en caracteristicas publicas de cada familia; no se dispone de datos de rendimiento del modelo Nanbeige para confrontar directamente. La principal diferencia es la ausencia de alineamiento de seguridad y la arquitectura bucleada, que no tienen equivalente directo en los modelos citados.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: elimina los rechazos de seguridad, por lo que puede generar contenido danino, ilegal o sesgado sin filtro. No es adecuado para aplicaciones de cara al publico sin capas adicionales de moderacion.
- Riesgo elevado de alucinacion: al ser un modelo de ~3B y sin datos de benchmarks, la fiabilidad factual es limitada.
- La ventana de 512k es nominal; no hay evidencia en la informacion disponible de que la calidad se mantenga a longitudes extremas (efecto "lost in the middle" probable).
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera bajo.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, coherencia) respecto al modelo base; no se aportan mediciones de esta degradacion.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado, especialmente en jurisdicciones con restricciones sobre material generado por IA.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad en produccion.
- El repositorio tiene 37,8 GB por acumulacion de todas las cuantizaciones; descargar solo el fichero GGUF necesario.
- El modelo fue creado en diciembre de 2026 segun metadatos; verificar la vigencia y posibles actualizaciones del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#Nanbeige4.3-3B-Uncensored-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
