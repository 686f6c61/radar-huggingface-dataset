# HyperFX/Qwen3.8-27B-Heretic-GGUF

## Resumen

Qwen3.8-27B-Heretic-GGUF es una distribucion en formato GGUF del modelo Qwen3.8-27B-Heretic, un modelo de lenguaje y vision de aproximadamente 26.900 millones de parametros derivado de la familia Qwen3.5. El autor de esta conversion es el usuario HyperFX, que publica los pesos cuantizados en Hugging Face bajo licencia Apache 2.0, manteniendo como modelo base la variante sin cuantizar HyperFX/Qwen3.8-27B-Heretic.

El modelo se presenta como una variante "Heretic" y "uncensored", lo que en la practica indica un ajuste orientado a reducir los rechazos y filtros de seguridad del modelo original. Incorpora tambien la etiqueta vision-language-model, por lo que admite entrada multimodal de imagen y texto, y se distribuye con un proyector multimodal separado (mmproj) para su uso en llama.cpp.

La relevancia de esta ficha radica en que ofrece pesos listos para inferencia local en formatos Q4 y Q8, compatibles con llama.cpp y el ecosistema Unsloth. El repositorio ocupa 46,3 GB y acumula 2785 descargas, lo que lo situa como una opcion practica para desplegar un modelo de ~27B con capacidades de vision en hardware de consumo o en servidores de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (vision-language model) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4, Q8_0, BF16 (proyector multimodal mmproj en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia Qwen3.5 y su naturaleza de modelo denso con capacidad multimodal. El dato de parametros reales (26.895.998.464) corresponde a los safetensors del modelo base, lo que confirma un tamano cercano a 27B. El repositorio incluye un fichero `Qwen3.8-27B-Heretic.BF16-mmproj.gguf`, que es el proyector de vision necesario para el procesamiento de imagenes en llama.cpp, y los pesos principales en `Q8_0.gguf` y variantes Q4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El sufijo "Heretic" hace referencia a un proceso de ajuste orientado a la eliminacion de rechazos (abliteration o fine-tuning sin censura), pero el autor no documenta la metodologia concreta. La conversion a GGUF se realizo con Unsloth, segun la model card.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en formato chat (uso con `--jinja` en llama.cpp).
- Procesamiento de imagenes y texto (vision-language model) mediante el proyector mmproj y `llama-mtmd-cli`.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el modelo original rechazaria.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- Soporte de plantillas de chat Jinja para formateo de conversaciones.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Modo thinking o razonamiento extendido: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local de un modelo de ~27B: gracias a los pesos Q4 y Q8 en GGUF, se puede ejecutar en llama.cpp sobre estaciones de trabajo con GPU de 24 GB o en configuraciones CPU+GPU, sin depender de servicios en la nube.
- Analisis de imagenes en local: con el fichero mmproj y `llama-mtmd-cli`, el modelo puede describir, clasificar o extraer informacion de imagenes en entornos con requisitos de privacidad, como documentacion medica o industrial.
- Asistente conversacional sin filtros: util en investigacion sobre seguridad, red teaming y evaluacion de sesgos, donde se necesita un modelo que no rechace peticiones para estudiar sus respuestas.
- Prototipado de agentes y pipelines: la etiqueta `endpoints_compatible` y el soporte de plantillas Jinja permiten desplegarlo detras de servidores compatibles con la API de OpenAI y conectarlo a frameworks de agentes.
- Generacion de contenido creativo: narrativa, guiones y textos largos donde el ajuste sin censura amplia el rango de respuestas aceptadas.
- Despliegue en servidores de gama media: con cuantizacion Q4, el modelo cabe en una unica GPU de 24 GB (RTX 4090, A5000) o en dos GPU de 16 GB, lo que reduce el coste frente a alternativas de mayor tamano.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q4 y Q8 del mismo modelo, permite medir la degradacion de calidad entre niveles de compresion en tareas de vision y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 28-30 GB solo para los pesos, mas overhead de contexto; Q4 se situa en torno a 15-17 GB; el proyector mmproj en BF16 anade alrededor de 1-2 GB cuando se usa vision.
- GPU recomendadas: A100 40/80 GB o H100 para Q8 con contexto largo; RTX 4090 (24 GB), RTX 3090 (24 GB) o A5000 para Q4; dos GPU de 16 GB en paralelo para Q4 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantizaciones mas agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), Ollama (mediante importacion del GGUF), y servidores compatibles con la API de OpenAI gracias a la etiqueta `endpoints_compatible`. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-GGUF | ~26,9B | no disponible | Si (mmproj) | Apache 2.0 | GGUF |
| Qwen3.8-27B-Heretic (base) | ~26,9B | no disponible | Si | Apache 2.0 | safetensors |
| Qwen3.5-27B (original, sin ajuste Heretic) | ~27B | no disponible | Si | Apache 2.0 | safetensors/GGUF |
| Gemma 3 27B | ~27B | 128K (segun documentacion publica de Google) | Si | Gemma license | safetensors/GGUF |

La comparativa con Gemma 3 27B se incluye por coincidencia de tamano y capacidad multimodal; los datos de contexto de Gemma 3 provienen de su documentacion publica, no de la informacion proporcionada para este modelo. Para el resto de alternativas no se dispone de datos de rendimiento comparables en la informacion disponible.

## Limitaciones y advertencias

- El ajuste "uncensored" implica que el modelo puede generar contenido sensible, ofensivo o inseguro; no es adecuado para aplicaciones de cara al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de ~27B; no hay evaluaciones publicadas que cuantifiquen su fiabilidad.
- No se documentan los idiomas soportados ni el rendimiento fuera del ingles; el soporte multilingue no esta garantizado.
- La longitud de contexto no esta especificada; planificar el despliegue con un contexto conservador y verificar el limite real en llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que los pesos originales y la licencia pertenecen a sus creadores; conviene verificar la cadena de licencias del modelo base Qwen3.5.
- El proceso de eliminacion de rechazos puede degradar capacidades de razonamiento o instruccion; no hay benchmarks que lo confirmen.
- El repositorio tiene 0 likes y fue creado en noviembre de 2026; la madurez y el mantenimiento del proyecto no estan contrastados.
- El uso de vision requiere el fichero mmproj y `llama-mtmd-cli`; no todos los servidores compatibles con GGUF soportan entrada multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/HyperFX/Qwen3.8-27B-Heretic-GGUF
- Modelo base: https://huggingface.co/HyperFX/Qwen3.8-27B-Heretic
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
