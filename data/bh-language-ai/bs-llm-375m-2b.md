# BH-Language-AI/bs-llm-375m-2b

## Resumen

bs-llm-375m-2b es un modelo de lenguaje de tipo base desarrollado por BH-Language-AI, entrenado desde cero sobre aproximadamente 2.000 millones de tokens con foco en bosnio e ingles. Pese a la nomenclatura "375m" del identificador, el recuento real de parametros en los pesos safetensors es de 442.549.248, lo que lo situa en la franja de los modelos pequenos (~440M). Emplea una arquitectura transformer densa con una ventana de contexto de solo 1024 tokens, una limitacion importante para su uso en produccion.

El modelo se presenta como base LM, es decir, continuador de texto, no como modelo instruccional. No obstante, la model card indica que fue expuesto a seis herramientas concretas (vremenska_prognoza, posalji_email, prevedi_tekst, otvori_aplikaciju, procitaj_fajl, kalkulator) y reporta una precision de nombre de herramienta del 77,9 % y una exactitud del 31,2 % en un subconjunto interno de 77 items. Fuera de ese conjunto, con 24 herramientas, la precision cae al 23 %, lo que refleja un sobreajuste claro al formato de esas seis funciones.

Su relevancia practica es limitada pero concreta: es un modelo pequeno, con licencia Apache 2.0, pesos en safetensors y soporte nativo en transformers, adecuado para experimentacion con tool calling en bosnio y para tareas de continuacion de texto de baja latencia en hardware modesto. La model card advierte de un problema historico de tokenizer corregido el 2026-12-05, por lo que cualquier descarga anterior a esa fecha produce salidas incoherentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia bs_llm, codigo personalizado) |
| Parametros totales | 442.549.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de tipo decoder-only, registrado bajo la etiqueta propia `bs_llm` y con codigo personalizado (`custom_code`), lo que implica que la carga requiere confiar en el codigo del repositorio o usar la variante estandar `LlamaForCausalLM` publicada como `bs-toolcall-375m-t4b-llama`. El modelo fue entrenado desde cero (etiqueta `from-scratch`) sobre aproximadamente 2.000 millones de tokens, segun indica el nombre del repositorio base (`bs-base-375m-t2b`). No se detalla en la informacion disponible la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La model card describe una fase de SFT (supervised fine-tuning) cuyos datos fueron "100 % tool-call", lo que explica que el modelo rinda a 0 % en tareas de conversacion general, clasificacion o comprension lectora. La innovacion tecnica destacable es precisamente esa especializacion: el modelo ha aprendido un formato nativo de invocacion de herramientas con una secuencia de parada `</tool_call>`. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas SSM.

## Capacidades

- Continuacion de texto en bosnio e ingles, con calidad coherente segun la model card (bpb 0,735 tras la correccion del tokenizer).
- Tool calling / function calling restringido a seis herramientas: `vremenska_prognoza`, `posalji_email`, `prevedi_tekst`, `otvori_aplikaciju`, `procitaj_fajl` y `kalkulator`.
- Generacion de argumentos para llamadas a funcion en formato nativo, con parada mediante `</tool_call>`.
- No soporta razonamiento multi-paso ni planificacion agentica: la model card lo excluye explicitamente.
- No soporta vision, audio ni modo thinking.
- Capacidades multilingues limitadas a bosnio e ingles; no se documenta cobertura de otras lenguas.
- No es un modelo instruccional: no responde a instrucciones generales ni mantiene conversaciones.

## Casos de uso

- Prototipado de asistentes de voz o chat en bosnio: el modelo puede generar continuaciones de texto y llamadas a funciones basicas con baja latencia, util para validar pipelines de tool calling antes de migrar a un modelo mayor.
- Clasificacion de intenciones mediante plantillas de continuacion: la model card incluye un ejemplo de clasificacion de mensajes en categorias (upit, komanda, bezbedno, opasno), aprovechable como filtro previo en un sistema de atencion al cliente en bosnio.
- Enrutado de comandos a herramientas en un asistente domestico: con las seis funciones aprendidas (abrir aplicacion, leer fichero, calculadora), el modelo puede mapear una frase del usuario a una llamada estructurada, siempre con validacion posterior.
- Generacion de correos y traducciones asistidas: las herramientas `posalji_email` y `prevedi_tekst` permiten construir flujos de redaccion y traduccion bosnio-ingles en entornos con recursos limitados.
- Experimentacion academica con modelos desde cero en lenguas de bajos recursos: sirve como linea base reproducible para estudiar el efecto del SFT especializado en tool calling sobre un LM pequeno.
- Despliegue en dispositivos de borde o entornos sin GPU: con 442M de parametros y pesos safetensors de ~0,9 GB, cabe en CPU y en GPUs de consumo para tareas de continuacion de texto de corta longitud.
- Evaluacion comparativa en BosnianBench: el modelo tiene un skor publicado en el dataset `bosnianbench` (2.704 items v3), util para medir modelos bosnios en tareas de herramientas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| BosnianBench 2.0 (subconjunto interno, 77 items, 6 herramientas) | name_acc | 77,9 % |
| BosnianBench 2.0 (subconjunto interno, 77 items, 6 herramientas) | exact | 31,2 % |
| Test completo con 24 herramientas | name_acc | 23 % |
| Test completo con 24 herramientas | exact | 8 % |
| Tareas generales (conversacion, clasificacion, comprension lectora) | rendimiento | 0 % (datos SFT 100 % tool-call) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica que existe un skor publico en el dataset `bosnianbench` sobre 2.704 items v3, pero no se reproduce el valor en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,9 GB para pesos, mas overhead de activaciones y cache KV; en la practica, menos de 2 GB.
- En cuantizacion de 8 bits o 4 bits (no oficial, generada por el usuario): por debajo de 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4). En A100 o H100 el modelo esta infrautilizado; su utilidad en esas GPUs seria el batcheo masivo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (libreria nativa, con `AutoModelForCausalLM` y `AutoTokenizer`); vLLM, llama.cpp, Ollama y TGI no estan documentados oficialmente para este modelo, aunque al ser un transformer denso estandar (variante `LlamaForCausalLM`) podria convertirse a GGUF con las herramientas habituales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| BH-Language-AI/bs-llm-375m-2b | 442M | 1024 | bs, en | Apache 2.0 | Base LM especializado en 6 herramientas; sin benchmarks publicos estandar |
| Qwen2.5-0.5B | ~494M | 32.768 | multilingue | Apache 2.0 | Modelo instruccional generalista con contexto muy superior y soporte de tool calling |
| SmolLM2-360M | ~360M | 8.192 | en (principalmente) | Apache 2.0 | Base e instruct, con contexto 8 veces mayor |
| Gemma-2-2B | ~2.600M | 8.192 | multilingue | Gemma license | Mayor capacidad pero licencia no Apache y mas recursos |

La comparativa se basa en caracteristicas publicas de modelos de la misma franja; no se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa directa con bs-llm-375m-2b.

## Limitaciones y advertencias

- Contexto muy corto (1024 tokens): insuficiente para conversaciones multi-turno largas, documentos extensos o agentes con historial.
- Especializacion excesiva: el SFT 100 % tool-call provoca rendimiento del 0 % en tareas generales (conversacion, clasificacion, comprension lectora, tema del texto).
- Alucinacion de argumentos: la model card advierte que inventa parametros no presentes en la peticion (por ejemplo, fechas), por lo que no es fiable para acciones sin validacion externa.
- Generacion posterior a la llamada: puede seguir generando texto despues del cierre de la herramienta; es obligatorio usar la secuencia de parada `</tool_call>`.
- Herramientas fuera de las seis aprendidas: el modelo devuelve la mas cercana conocida, con una caida de precision hasta el 23 % en el test de 24 herramientas.
- Tokenizer historico defectuoso: las descargas anteriores al 2026-12-05 incluian un tokenizer incorrecto que producia salidas sin sentido; es necesario redescargar el modelo actualizado.
- Idiomas limitados a bosnio e ingles: no se documenta cobertura de castellano ni de otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es instruccional ni esta validado para produccion sin capas de validacion y orquestacion.
- Codigo personalizado (`custom_code`): la carga con la clase nativa requiere confiar en el codigo del repositorio o usar la variante `LlamaForCausalLM`; conviene auditar el codigo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-llm-375m-2b
- Variante en formato LlamaForCausalLM: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b-llama
- Modelo base: https://huggingface.co/BH-Language-AI/bs-base-375m-t2b
- Dataset de evaluacion BosnianBench: https://huggingface.co/datasets/bosnianbench
