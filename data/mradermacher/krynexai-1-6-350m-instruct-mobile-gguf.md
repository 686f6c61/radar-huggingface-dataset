# mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-GGUF

## Resumen

KrynexAI-1.6-350M-Instruct-Mobile es un modelo de lenguaje causal de tipo transformer, con aproximadamente 361,8 millones de parametros, desarrollado por KrynexLabs y orientado a inferencia en dispositivo (on-device) y entornos edge. Esta ficha concreta corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue con llama.cpp, Ollama y otras herramientas compatibles con GGUF. El modelo base se distribuye bajo licencia Apache 2.0 y esta etiquetado como derivado de la familia SmolLM, con soporte declarado para ingles, frances y chino.

El modelo resuelve el problema de disponer de un SLM (small language model) conversacional y ligero que pueda ejecutarse en hardware modesto, incluidos moviles y dispositivos integrados, sin depender de GPU de datacenter. Su tamano reducido permite cuantizaciones que ocupan entre 0,3 y 0,8 GB, lo que lo hace viable en entornos con memoria muy limitada. Es relevante ahora porque la demanda de modelos locales, eficientes energeticamente y desplegables sin conexion crece en aplicaciones de asistencia conversacional, prototipado rapido y sistemas embebidos.

La informacion disponible sobre el modelo base es escasa: la model card del repositorio GGUF es una plantilla generica de cuantizacion de mradermacher y no detalla datos de entrenamiento, contexto maximo ni resultados de evaluacion. La ficha se completa con los datos verificables del repositorio y del modelo base, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), familia SmolLM segun etiquetas |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1/imatrix en repositorio aparte) |
| Idiomas soportados | en, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); safetensors y PyTorch en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo decoder-only con 361,8 millones de parametros, etiquetado en el repositorio como perteneciente a la familia SmolLM y como base-model. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las etiquetas incluyen referencias a ONNX, bfloat16, TensorBoard y transformers.js, lo que sugiere que el modelo base fue preparado para exportacion a multiples runtimes (incluido el navegador via transformers.js) y entrenado o evaluado con seguimiento mediante TensorBoard.

La innovacion principal de esta publicacion no reside en la arquitectura, sino en el trabajo de cuantizacion estatica realizado por mradermacher, que genera 12 variantes GGUF con distintos niveles de compresion, desde Q2_K (0,3 GB) hasta f16 (0,8 GB). Tambien se ofrece un repositorio paralelo con cuantizaciones ponderadas/imatrix (i1-GGUF), que suelen preservar mejor la calidad en tamanos equivalentes. No se dispone de informacion sobre tecnicas de decodificacion especulativa, attention linear ni otras optimizaciones internas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, frances y chino.
- Razonamiento basico y respuesta a instrucciones, segun su naturaleza Instruct.
- Capacidad de ejecucion local en dispositivo (on-device) y entornos edge.
- Compatibilidad con transformers.js para inferencia en navegador.
- Soporte de exportacion a ONNX segun las etiquetas del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en aplicaciones moviles: con cuantizaciones de 0,3-0,4 GB, el modelo puede integrarse en apps Android/iOS mediante llama.cpp o MLC para respuestas locales sin conexion, reduciendo latencia y preservando privacidad.
- Prototipado rapido de chatbots: al ser un SLM de 350M, permite iterar sobre prompts y flujos conversacionales en una maquina de desarrollo sin GPU dedicada, antes de escalar a modelos mayores.
- Inferencia en navegador con transformers.js: la etiqueta transformers.js y el formato ONNX del modelo base permiten desplegar un asistente embebido en una web que funciona enteramente en el cliente.
- Sistemas embebidos y dispositivos IoT con recursos limitados: la variante Q2_K (0,3 GB) cabe en dispositivos con poca RAM y puede ejecutar tareas de clasificacion de texto o generacion corta.
- Filtrado y preprocesado de texto en pipelines: el modelo puede emplearse para tareas auxiliares como resumir, reformular o clasificar fragmentos antes de pasarlos a un modelo mayor, reduciendo coste computacional.
- Educacion y demos de IA local: util para talleres y entornos docentes donde se quiere mostrar el ciclo completo de cuantizacion, despliegue y evaluacion de un LLM sin infraestructura cloud.
- Traduccion ligera entre ingles, frances y chino en contextos de baja exigencia, aprovechando el soporte multilingue declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K) y 0,8 GB (f16) solo para los pesos; anadir overhead de contexto y runtime (tipicamente 0,2-0,5 GB adicionales).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; el modelo cabe holgadamente en GTX 1050, RTX 3050, RTX 4060 o superiores. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e integradas con suficiente RAM compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, transformers.js (navegador), ONNX Runtime, y servidores compatibles con la API de endpoints (etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI-1.6-350M-Instruct-Mobile (GGUF) | 361,8 M | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| SmolLM-360M-Instruct | 360 M aprox. | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500 M aprox. | 32k (segun model card publica) | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2k (segun model card publica) | Apache 2.0 | Hugging Face |

Los datos de contexto de los modelos comparables se indican segun sus model cards publicas; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo pequeno entrenado con datos no documentados, es probable que herede sesgos de su corpus, pero no hay evidencia publicada.
- Riesgo de alucinacion: alto esperado por el tamano reducido (350M) y la ausencia de datos de alineacion documentados; no debe usarse para tareas factuales criticas sin verificacion.
- Limitaciones de contexto o idioma: solo se declaran en, fr y zh; el castellano no esta soportado oficialmente. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile por si anade condiciones adicionales.
- Caveats para produccion: la model card del repositorio GGUF es una plantilla generica sin informacion sobre entrenamiento, evaluacion ni contexto; la calidad de las cuantizaciones bajas (Q2_K, Q3_K_S) puede degradar notablemente la coherencia. Para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 610 descargas y 0 likes en el momento de la consulta, lo que indica adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-GGUF
- Modelo base: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-i1-GGUF
- Pagina de resumen de descargas del cuantizador: https://hf.tst.eu/model#KrynexAI-1.6-350M-Instruct-Mobile-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador (nethype GmbH): https://www.nethype.de/
