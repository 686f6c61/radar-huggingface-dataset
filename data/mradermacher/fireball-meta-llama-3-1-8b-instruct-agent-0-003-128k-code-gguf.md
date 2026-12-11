# mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-GGUF

## Resumen

Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-GGUF es la version cuantizada en formato GGUF del modelo EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code, un ajuste fino de Meta-Llama-3.1-8B-Instruct orientado a tareas de agente y generacion de codigo con ventana de contexto extendida a 128K tokens. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF para llama.cpp, y ofrece el modelo en una bateria de tipos de cuantizacion que van desde Q2_K (3,3 GB) hasta f16 (16,2 GB).

El modelo resuelve el problema de ejecutar localmente un asistente de codigo y agentes con contexto largo sin necesidad de GPUs de datacenter. Al estar basado en Llama 3.1 8B, hereda la arquitectura transformer decoder-only de Meta con 8.030.261.312 parametros, y el ajuste fino de EpistemeAI lo especializa en comportamiento agentico (tool calling, razonamiento multi-paso) y generacion de codigo, segun indican los tags del repositorio y el dataset de entrenamiento EpistemeAI/agentic-test1.

Es relevante ahora porque permite desplegar un agente de codigo con 128K de contexto en hardware de consumo (una RTX 4090 con Q4_K_M, por ejemplo) manteniendo licencia Apache 2.0, lo que facilita su integracion en productos comerciales sin restricciones de uso. La ficha describe la version GGUF; los detalles de entrenamiento del modelo base original no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino sobre Meta-Llama-3.1-8B-Instruct |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (segun nombre del modelo base; no verificado en la model card) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Meta-Llama-3.1-8B-Instruct: un transformer decoder-only con atencion por grupos (GQA), RoPE y tokenizador BPE de Llama 3. El ajuste fino realizado por EpistemeAI parte de ese checkpoint y lo especializa en comportamiento agentico y generacion de codigo, segun indican el nombre del modelo y el dataset de entrenamiento referenciado (EpistemeAI/agentic-test1). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste.

La contribucion de esta ficha es la cuantizacion GGUF realizada por mradermacher, que convierte el modelo a formatos de 2 a 16 bits por peso para su uso con llama.cpp y derivados. El autor indica que las cuantizaciones con imatrix (ponderadas) estan en un repositorio separado (...-i1-GGUF), lo que sugiere que esta version usa cuantizacion estatica estandar. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, heredada de Llama 3.1 Instruct.
- Generacion de codigo: el ajuste fino esta orientado explicitamente a tareas de programacion (sufijo "code" en el nombre).
- Comportamiento agentico: tool calling y razonamiento multi-paso, segun el dataset de entrenamiento agentic-test1 y el sufijo "Agent".
- Contexto largo: ventana de 128K tokens segun el nombre del modelo base (no verificado en la model card).
- Capacidades multilingues: limitadas; la model card solo declara ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en IDE: el modelo puede integrarse en extensiones tipo Continue o similares mediante llama.cpp u Ollama, aprovechando los quants Q4_K_M o Q5_K_M para autocompletado y refactorizacion en una GPU de consumo.
- Agente de automatizacion de tareas de desarrollo: con tool calling y 128K de contexto, puede encadenar pasos (leer repositorio, ejecutar tests, proponer parches) dentro de un pipeline CI/CD.
- Revision de codigo en pull requests: la ventana larga permite cargar varios ficheros y el diff completo en una sola pasada para detectar problemas de seguridad o estilo.
- Generacion de documentacion tecnica a partir de codigo fuente: el modelo puede resumir modulos extensos gracias al contexto de 128K.
- Chatbot de soporte tecnico especializado en programacion: desplegado en local con llama.cpp o TGI, sin dependencia de APIs externas y con licencia Apache 2.0 para uso comercial.
- Prototipado de agentes de investigacion: el modelo sirve como base para experimentar con flujos multi-paso y tool calling en entornos de laboratorio con hardware limitado.
- Despliegue en edge o entornos air-gapped: los quants Q2_K a Q4_K_S caben en GPUs de 4-8 GB, permitiendo inferencia offline en portatiles o estaciones de trabajo sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~3,3 GB; IQ4_XS ~4,6 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB.
- Con contexto de 128K, la KV cache anade varios GB adicionales segun la configuracion de llama.cpp; conviene reservar al menos 2-4 GB extra para contextos largos.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M/Q5_K_M con contexto moderado; RTX 4090 24 GB para Q6_K/Q8_0 con contexto extendido; A100 40/80 GB o H100 para f16 y contextos de 128K completos.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (Q2_K) hasta una RTX 4090 (Q8_0).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI (el tag endpoints_compatible sugiere compatibilidad con TGI y endpoints tipo OpenAI).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code (GGUF) | 8,03B | 128K (segun nombre) | Apache 2.0 | GGUF | Ajuste fino agentico y de codigo sobre Llama 3.1 8B |
| Meta-Llama-3.1-8B-Instruct | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Modelo base oficial de Meta; sin especializacion agentica |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32K (128K con YaRN) | Apache 2.0 | safetensors, GGUF | Especializado en codigo, sin enfoque agentico explicito |
| Codestral-22B | 22B | 32K | MNPL (no comercial) | safetensors | Mayor tamano y calidad en codigo, pero licencia restrictiva |

La comparativa se basa en caracteristicas publicas de los modelos citados; no se dispone de benchmarks del modelo Fireball para comparar rendimiento real.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- El modelo base es un ajuste fino de terceros (EpistemeAI) sobre Llama 3.1; la calidad del ajuste no esta validada con benchmarks publicos en la informacion disponible.
- La ventana de 128K figura en el nombre del modelo pero no se verifica en la model card; conviene probar el comportamiento real en contextos largos antes de produccion.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en tareas de codigo y razonamiento complejo.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para uso en produccion se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, el modelo base Llama 3.1 tiene su propia licencia comunitaria; conviene revisar ambas antes de uso comercial.
- El repositorio tiene muy pocas descargas (224) y cero likes, lo que sugiere poca validacion por parte de la comunidad.
- No hay informacion sobre sesgos especificos del ajuste fino ni sobre filtros de seguridad aplicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-GGUF
- Modelo base (safetensors): https://huggingface.co/EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de entrenamiento: https://huggingface.co/datasets/EpistemeAI/agentic-test1
