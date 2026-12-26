# mradermacher/DreamyAI-Open-Coder-4B-GGUF

## Resumen

DreamyAI-Open-Coder-4B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Sepeix/DreamyAI-Open-Coder-4B, un modelo de lenguaje de 4.022.468.096 parametros orientado a generacion de codigo, razonamiento y conversacion. Las cuantizaciones han sido generadas y publicadas por mradermacher, un conocido cuantizador de la comunidad open source, el 23 de diciembre de 2026.

El modelo base esta etiquetado con la familia qwen3, lo que sugiere una arquitectura derivada de Qwen3, aunque la model card no detalla la arquitectura interna ni los datos de entrenamiento. Su relevancia practica radica en que ofrece una version de ~4B parametros ejecutable en hardware de consumo mediante llama.cpp, con cuantizaciones desde 1,8 GB (Q2_K) hasta 8,2 GB (f16), lo que permite desplegarlo en GPUs consumer y en CPU con requisitos de memoria modestos.

Al tratarse de un repositorio de cuantizacion, la model card se limita a listar los ficheros GGUF disponibles, sus tamanos y recomendaciones de uso; no incluye informacion sobre entrenamiento, licencia, benchmarks ni capacidades detalladas mas alla de las etiquetas del Hub (reasoning, coding, conversational).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3 segun tags del Hub; detalles no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; versiones imatrix en el repo i1-GGUF |
| Idiomas soportados | Ingles (segun metadatos del modelo base; no se detallan otros) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo base Sepeix/DreamyAI-Open-Coder-4B mas alla de la etiqueta qwen3 en el Hub, que sugiere una implementacion basada en Qwen3. El numero de parametros (4.022.468.096) corresponde a un modelo denso de ~4B. Se desconoce si emplea attention con GQA, si tiene modo de razonamiento explicito (las etiquetas incluyen reasoning y las fichas de la familia Qwen3 suelen usar etiquetas think) o si el entrenamiento incluyo RLHF, DPO o fine-tuning supervisado sobre datos de codigo.

El repositorio de mradermacher es exclusivamente de cuantizacion: los datos de entrenamiento, composicion del dataset, numero de tokens y proceso de alineacion no estan disponibles en la informacion proporcionada. La cuantizacion se realizo con el pipeline habitual de llama.cpp (convert_type: hf, quantize_version 2) y se ofrecen tambien cuantizaciones ponderadas con imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational).
- Razonamiento y resolucion de problemas (etiqueta reasoning).
- Generacion y asistencia de codigo (etiqueta coding).
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Ejecucion local via llama.cpp y otros motores compatibles con GGUF.
- Soporte de modo de razonamiento estilo etiquetas think: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Capacidades de vision o audio: no disponibles.
- Multilinguismo: solo se declara ingles.

## Casos de uso

- Asistente de codigo local en portatil o estacion de trabajo: con la cuantizacion Q4_K_M (2,6 GB) el modelo cabe en GPUs consumer de 4-6 GB VRAM y permite autocompletado, generacion de funciones y explicacion de codigo sin enviar datos a la nube.
- Integracion en entornos air-gapped: al ejecutarse con llama.cpp en CPU, es apto para entornos sin conexion externa donde se requiere asistencia de programacion sobre codigo propietario.
- Automatizacion de revision de codigo en pipelines de CI: el modelo puede generar comentarios y sugerencias sobre diffs, aprovechando su naturaleza de 4B para ejecutarse en runners con recursos limitados.
- Chat tecnico de soporte a desarrolladores: su etiqueta conversational permite mantener dialogos sobre APIs, errores de compilacion y conceptos de programacion en ingles.
- Prototipado rapido de scripts y generacion de tests unitarios: util por su bajo coste de inferencia frente a modelos de mayor tamano.
- Razonamiento paso a paso en tareas de matematicas o logica basicas ligadas a codigo (algoritmos, complejidad), gracias a la etiqueta reasoning.
- Fine-tuning posterior: al disponer del modelo base en formato transformers, se puede partir de el para ajustes especificos de dominio antes de recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de KV cache): Q2_K ~1,8 GB; Q3_K_M ~2,2 GB; IQ4_XS ~2,4 GB; Q4_K_M ~2,6 GB; Q5_K_M ~3,0 GB; Q6_K ~3,4 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB VRAM para Q4_K_M con contexto moderado (RTX 3060, RTX 4060, RTX 4070); Q8_0 cabe en RTX 4080/4090 o A10G; f16 requiere ~10 GB o mas (RTX 3080 12GB, RTX 4090, A100/H100).
- Cabe en GPU consumer: si, practicamente todas las cuantizaciones hasta Q8_0 en GPUs de 8 GB o superiores; Q2_K/Q3 pueden ejecutarse incluso en iGPUs o con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (via Modelfile con GGUF), LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa (requeririan el modelo base en safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DreamyAI-Open-Coder-4B-GGUF | 4,02B | No disponible | No disponible | GGUF | Cuantizaciones de 1,8 a 8,2 GB |
| Qwen3-4B (referencia de familia) | ~4B | No disponible | No disponible | Safetensors/GGUF | Familia inferida por el tag qwen3 |
| Otros modelos de codigo ~4B (p. ej. variantes Qwen-Coder) | ~4B | No disponible | No disponible | GGUF | Comparativa no disponible en la informacion |

La comparativa no puede completarse con datos verificados: no se dispone de contexto, licencia ni benchmarks del modelo base ni de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia del modelo base y de las cuantizaciones no declarada: habria que consultar el repositorio de Sepeix antes de cualquier uso comercial.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no disponible, lo que impide planificar tareas con documentos largos.
- Riesgo de alucinacion en codigo y afirmaciones tecnicas, propio de modelos de 4B sin benchmarks publicados.
- La model card es una plantilla generica de mradermacher: no hay informacion sobre sesgos, filtrado de seguridad ni evaluacion cualitativa.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad de generacion de codigo; se recomienda Q4_K_M o superior para tareas sensibles a sintaxis.
- El repo ocupa 36,4 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.
- Compatibilidad con vLLM/TGI no directa al ser GGUF; para produccion con esos motores habria que usar el modelo base.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/DreamyAI-Open-Coder-4B-GGUF
- Modelo base: https://huggingface.co/Sepeix/DreamyAI-Open-Coder-4B
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/DreamyAI-Open-Coder-4B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#DreamyAI-Open-Coder-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
