# ggufvault/granite-4.1-3b-i1-GGUF

## Resumen

`ggufvault/granite-4.1-3b-i1-GGUF` es una distribucion cuantizada en formato GGUF del modelo base `ibm-granite/granite-4.1-3b` de IBM, preparada por el usuario ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Se trata de una cuantizacion de tipo "i1", es decir, cuantizaciones no lineales compactas del tipo IQ (`IQ4_NL`, `IQ4_XS`) generadas con tecnicas de importancia (imatrix) y con proteccion de tensores de salida y embeddings en `Q8_0`.

El modelo original tiene 3.402.836.480 parametros (aproximadamente 3,4 mil millones) segun los metadatos del Hub, una arquitectura `GraniteForCausalLM` y una ventana de contexto de 131.072 tokens. Esta pensado para tareas conversacionales, generacion de texto y, segun la plantilla de chat embebida, uso de herramientas (tool calling) y respuesta condicionada sobre documentos proporcionados.

Su relevancia practica reside en la combinacion de un contexto muy amplio (128K) con un tamano de parametros pequeno y una licencia Apache 2.0, lo que facilita desplegar el modelo en hardware modesto o en entornos de produccion con requisitos de licencia permisivos. El repositorio ocupa 4,1 GB, incluyendo los distintos archivos de cuantizacion y la plantilla Jinja2 del tokenizador base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GraniteForCausalLM` (transformer causal de decodificacion) |
| Parametros totales | 3.402.836.480 (~3,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix / imatrix, con tensores de salida y embeddings protegidos en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en safetensors |
| Biblioteca / runtime | transformers (metadato del Hub), llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Tamano del repositorio | 4,1 GB |
| Token EOS / stop | `<|end_of_text|>` |
| Plantilla de chat | Jinja2 embebida en el GGUF (`--jinja`), copiada del tokenizador base |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-4.1-3b` emplea la arquitectura `GraniteForCausalLM`, un transformer causal de decodificacion de 3,4 mil millones de parametros con una ventana de contexto maxima de 131.072 tokens. Esta ficha corresponde a una version cuantizada, no a un entrenamiento nuevo: ggufvault toma los pesos del modelo base y los transforma a GGUF mediante llama.cpp.

La cuantizacion utiliza imatrix (matrices de importancia) sobre un corpus de calibracion hibrido denominado `bartowski_v6` / "GGUFVault v6 Hybrid". Segun la model card, la composicion del dataset combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, orientado a cubrir chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. Las cuantizaciones IQ no lineales se aplican con perfil `sota_protect`, manteniendo los tensores de salida y los embeddings en `Q8_0` para limitar la perdida de calidad. No se dispone de datos sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset ni si hubo RLHF o DPO) en la informacion proporcionada.

La plantilla de chat embebida expone dos mecanismos adicionales: uso de herramientas mediante etiquetas XML `<tools>` y `<tool_call>`, con invocaciones en JSON con los campos `name` y `arguments`, y respuesta condicionada a documentos con etiquetas `<documents>`, instruyendo al modelo a ceñirse estrictamente a los hechos de los documentos proporcionados.

## Capacidades

- Generacion de texto y conversacion multi-turno con hasta 131.072 tokens de contexto.
- Soporte de tool calling / function calling mediante etiquetas `<tools>` y `<tool_call>` y argumentos en JSON.
- Soporte de respuesta basada en documentos (`<documents>`), orientada a recuperacion aumentada (RAG) con grounding estricto.
- Razonamiento y matematicas basicas: la seleccion de calibracion incluye GSM8K y fragmentos con cadena de pensamiento, lo que sugiere capacidades de reasoning, aunque no hay metricas publicadas.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python (`python_code_instructions_18k_alpaca`); no obstante, su desempeno real en tareas de codigo no ha sido publicado en esta ficha.
- Capacidad conversacional en ingles principalmente; los idiomas soportados no estan disponibles en la model card.
- Compatible con tiempos de ejecucion locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) y con el entorno `transformers` segun los metadatos del Hub.

## Casos de uso

- **Atencion al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens, lo que permite mantener el historial completo de la sesion sin truncar.
- **Asistente con acceso a herramientas**: gracias a la plantilla de chat con etiquetas `<tools>` y `<tool_call>`, el modelo puede seleccionar funciones y emitir argumentos JSON para integrarse en agentes que consultan APIs, bases de datos o servicios internos.
- **RAG con grounding estricto**: la plantilla `<documents>` instruye al modelo a responder solo a partir de los documentos proporcionados, lo que lo hace adecuado para sistemas de preguntas y respuestas sobre corpus propietarios con trazabilidad.
- **Ejecucion local en CPU o GPU consumer**: al estar cuantizado a IQ4_NL / IQ4_XS, el modelo cabe en GPUs de gama media y en CPUs con llama.cpp, Ollama o LM Studio, lo que facilita prototipos y despliegues on-premise sin dependencia de servicios en la nube.
- **Agentes multi-paso**: combinando tool calling y contexto largo, el modelo puede mantener el estado de una tarea en varios turnos, con la limitacion de que los benchmarks publicados no muestran su desempeno real en agentes.
- **Procesamiento de documentos extensos**: con una ventana de 131.072 tokens, el modelo puede resumir, extraer informacion estructurada o responder preguntas sobre contratos, informes o articulos tecnicos de gran extension.
- **Generacion de codigo asistida**: la calibracion incluye instrucciones de codigo Python; el modelo puede usarse como asistente de programacion en entornos locales, aunque no hay datos de rendimiento real en HumanEval ni en benchmarks similares.
- **Chatbot conversacional generico**: su tamano (3,4B) y su licencia Apache 2.0 lo hacen adecuado para desplegar chatbots ligeros en produccion con requisitos de licencia permisivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un perfil de cuantizacion `sota_protect` y un corpus de calibracion hibrido, pero no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas frente al modelo base o frente a otras cuantizaciones.

## Requisitos de hardware

- **VRAM estimada**: para cuantizaciones IQ4_NL / IQ4_XS de un modelo de 3,4B parametros, la huella aproximada de pesos es de 2 a 2,5 GB; con el contexto completo de 128K tokens, la memoria KV necesaria puede ser considerable y no esta cuantificada en la informacion proporcionada.
- **GPU recomendadas**: no se indica ninguna en la model card. Con estos tamanos, el modelo es desplegable en GPUs consumer de gama media, aunque no se dispone de datos oficiales de cualquiera en particular.
- **GPU consumer compatibles**: no disponible explicitamente; por tamano, deberia caber en tarjetas con al menos 4–8 GB de VRAM, pero no hay confirmacion de los autores.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y el entorno `transformers` (segun metadatos del Hub).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| granite-4.1-3b-i1-GGUF (esta ficha) | 3,4B | 128K | Apache 2.0 | GGUF en Hugging Face | Distribucion cuantizada con imatrix y proteccion Q8_0 |
| ibm-granite/granite-4.1-3b (modelo base) | 3,4B | 128K | Apache 2.0 | Hugging Face | Pesos originales sin cuantizar; cuantizaciones Q_K estandar en `ggufvault/granite-4.1-3b-GGUF` |
| Otros modelos GGUF cuantizados de ~3B | no disponible | no disponible | no disponible | Hugging Face | No se dispone de datos de modelos comparables en la informacion proporcionada |

La unica comparativa con datos concretos es la que la propia model card establece entre esta distribucion `i1-GGUF` (cuantizaciones IQ con imatrix) y la version estandar con K-Quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) disponible en `ggufvault/granite-4.1-3b-GGUF`. El modelo base es el mismo (`ibm-granite/granite-4.1-3b`) y la licencia tambien es Apache 2.0. No se dispone de datos sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- **Sesgos**: no disponibles en la informacion proporcionada; al ser una cuantizacion, los sesgos y sesgos conocidos provienen del modelo base de IBM y no se detallan en la model card.
- **Riesgo de alucinacion**: presente como en cualquier modelo de 3,4B. La plantilla `<documents>` ayuda a mitigar el riesgo solo en escenarios RAG con grounding explicito.
- **Contexto e idiomas**: la ventana de 131.072 tokens es grande, pero los idiomas soportados no estan documentados; la calibracion y las plantillas estan en ingles, por lo que su rendimiento en castellano no esta garantizado.
- **Metricas ausentes**: no hay resultados de benchmarks publicados por el cuantizador, por lo que no es posible garantizar que las cuantizaciones IQ4_NL / IQ4_XS mantengan la calidad del modelo base en tareas concretas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (`ibm-granite/granite-4.1-3b`) y de las cuantizaciones separadas antes de un despliegue en produccion.
- **Caveat de contexto**: 128K tokens de contexto implican un uso elevado de memoria KV en tiempo de ejecucion; con cuantizaciones de 4 bits y GPU consumer, podria requerir reducir la ventana o aplicar cuantizacion del KV cache, aunque no se indica en la model card.
- **Repositorio con cero descargas y cero likes** en el momento de redactar la ficha; el autor es un cuantizador comunitario, no IBM, y la calidad de la cuantizacion no esta auditada por terceros.
- **Calibracion con datasets publicos**: la mezcla usa `OpenHermes-2.5`, `gsm8k` y `python_code_instructions_18k_alpaca`; no se indica deduplicacion ni exclusion de conjuntos de evaluacion, lo que puede sesgar comparaciones si se usan esos datasets como referencia.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/ggufvault/granite-4.1-3b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/granite-4.1-3b-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
