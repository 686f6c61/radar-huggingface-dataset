# mradermacher/ferdowsi-9b-v1.1-GGUF

## Resumen
`mradermacher/ferdowsi-9b-v1.1-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `ClueyLabs/ferdowsi-9b-v1.1`, un modelo bilingue persa-ingles orientado a conversacion, llamada a herramientas (tool calling) y modo de razonamiento explicito (etiquetas think). El trabajo original es de ClueyLabs y las cuantizaciones han sido generadas por mradermacher para su uso en entornos de inferencia local y servidores compatibles con GGUF.

El modelo base cuenta con 9.197.093.888 parametros (unos 9.200 millones) y una arquitectura identificada en las etiquetas del Hub como "qwen3.5", con soporte para transformers, vLLM y formatos safetensors. Su relevancia practica es que ofrece una alternativa abierta bajo licencia Apache 2.0 para aplicaciones que requieren buen manejo del farsi (persa) junto con ingles, algo poco frecuente en modelos de este tamano.

Esta ficha describe principalmente el paquete de cuantizaciones (tipos Q2_K a f16, tamanos de 4,1 GB a 18,5 GB), que permite desplegar el modelo desde GPUs de consumo hasta servidores con vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo "qwen3.5" (etiqueta del Hub; sin detalles adicionales en la model card) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticas: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16; adicionalmente mmproj en Q8_0 y f16 (suplemento multimodal) |
| Idiomas soportados | fa (persa/farsi), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (este repo); safetensors en el modelo base |

## Arquitectura y entrenamiento
La model card del repositorio no incluye informacion detallada sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni uso de tecnicas como RLHF o DPO. Las unicas indicaciones provienen de las etiquetas del Hub: se identifica la arquitectura como "qwen3.5", con soporte de transformers y vLLM, y se etiqueta el modelo como bilingue (farsi/ingles), conversacional, con tool calling y modo "thinking" (etiquetas think).

El paquete GGUF es de cuantizacion estatica (quantize_version 2, conversion desde formato HF, tensor-quantised), generado por mradermacher con cuantizaciones sin imatrix/weighted disponibles en el momento de la publicacion. Se incluye ademas un suplemento multimodal (`mmproj`) en cuantizaciones Q8_0 y f16, lo que indica que el modelo base podria admitir entrada de imagenes, aunque la model card no lo detalla.

## Capacidades
- Generacion de texto conversacional en farsi (persa) e ingles.
- Tool calling / function calling (etiqueta explicita en el Hub).
- Modo de razonamiento explicito mediante etiquetas think.
- Capacidades conversacionales multi-turno.
- Posible soporte multimodal (se incluyen archivos mmproj en el repo, sin documentacion adicional).
- Compatible con endpoints (tag "endpoints_compatible") y con servidores vLLM para pesos safetensors del modelo base.
- Multi-step reasoning / agentes: implicito por tool calling y thinking, aunque sin detalle documentado.

## Casos de uso
- Atencion al cliente en farsi: el modelo puede gestionar conversaciones multi-turno en persa con salida de calidad comercial; el soporte bilingue permite servir usuarios iranies y hablantes de ingles desde un mismo despliegue.
- Asistentes de codigo con llamada a herramientas: aprovecha tool calling para integrarse en clientes tipo "function calling" (consulta de APIs, ejecucion de acciones). El modo think ayuda en tareas de varios pasos.
- Chatbots en local sobre GPU de consumo: con cuantizaciones Q4_K_M (5,9 GB) o Q5_K_M (6,8 GB) cabe en GPUs de 8-12 GB usando llama.cpp, Ollama o LM Studio.
- Traduccion y localizacion fa↔en: el modelo puede redactar y traducir textos tecnicos y de negocio entre persa e ingles en un solo modelo.
- Agentes de automatizacion internal: la combinacion de tool calling y modo think permite crear pipelines con llamadas a herramientas en entornos con recursos limitados.
- Servicios de analisis documental en persa: extraccion de informacion, resumenes y clasificacion de documentos en farsi con salida estructurada en ingles.
- Prototipado rapido con GGUF: prototipado local en portatiles o estaciones sin acceso a APIs, cargando el GGUF directamente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (inferencia, incluyendo overhead aproximado): ~5 GB para Q2_K (4,1 GB); ~7 GB para Q4_K_M (5,9 GB); ~8 GB para Q5_K_M (6,8 GB); ~10 GB para Q8_0 (9,9 GB); ~20 GB para f16 (18,5 GB). Se suma aproximadamente 0,7-1,0 GB si se usa el suplemento multimodal mmproj.
- GPUs recomendadas: RTX 3060 12 GB / RTX 4070 12 GB para Q4_K_M; RTX 4090 24 GB para Q8_0 y f16; A100 40/80 GB H100 para despliegues con vLLM del modelo base en safetensors. Para cuantizaciones bajas (Q2_K-Q3_K_M), GPUs de 6-8 GB son suficientes.
- Cabe en GPU de consumo: si, ampliamente, salvo f16 que necesita ~20 GB (encaja en RTX 4090 o superiores, no en 12 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, y la infraestructura de inference de GGUF en general. Para el modelo base en safetensors: transformers, vLLM (etiqueta vllm) y cualquier endpoint compatible OpenAI.
- Latencia y throughput: no disponibles (no se proporcionan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Farsi soportado | Formato de distribucion |
|---|---|---|---|---|---|
| ferdowsi-9b-v1.1 (este, GGUF) | ~9,2B | no disponible | Apache 2.0 | Si (fa/en) | GGUF | 
| Qwen3 8B / 9B | ~8-9B | no disponible en esta ficha | Apache 2.0 (y versiones de comunidad) | Parcial (multilingue, no optimizado para fa) | safetensors, GGUF | 
| PersianLLM / Dorna (modelos iranies) | variable | no disponible | variable | Si | variable | 

La ausencia de benchmarks publicados no permite comparar rendimiento numerico. En disponibilidad, el paquete GGUF es especialmente practico para inferencia local, mientras que las cuantizaciones oficiales de Qwen3 o alternativas persas se distribuyen en formatos y licencias diferentes.

## Limitaciones y advertencias
- Sin benchmarks publicados: no hay evidencia numerica en esta ficha que respalde el rendimiento en tareas concretas (MMLU, HumanEval, etc.); se recomienda evaluar antes de desplegar en produccion.
- Model card escasa: no se documentan datos de entrenamiento, composicion del dataset ni tecnicas de alineacion; se desconoce el nivel de sesgo y alucinacion.
- Idiomas limitados: solo fa y en; no esta garantizado un rendimiento aceptable en otras lenguas.
- Longitud de contexto no documentada: es un riesgo para disenar aplicaciones con ventanas largas.
- Cuantizaciones estaticas: las IQ/weighted no estan disponibles por parte del cuantizador en este repo; las versiones Q2_K y Q3_K pueden degradar calidad de forma notable.
- Suplemento multimodal: aunque se incluye mmproj, no hay documentacion sobre como usarlo ni sobre la calidad del soporte de imagenes.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene sus propios terminos; conviene revisar el repositorio del modelo base (ClueyLabs/ferdowsi-9b-v1.1) antes de produccion.
- Repo de gran tamano (85,6 GB totales): descargar solo los archivos necesarios.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/ferdowsi-9b-v1.1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#ferdowsi-9b-v1.1-GGUF
- Guia general sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
