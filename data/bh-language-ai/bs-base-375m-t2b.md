# BH-Language-AI/bs-base-375m-t2b

## Resumen

bs-base-375m-t2b es un modelo de lenguaje de tipo base (no instruccional) desarrollado por BH-Language-AI, entrenado desde cero sobre aproximadamente 2.000 millones de tokens con foco en bosnio e ingles. Con 442,5 millones de parametros reales segun los pesos en safetensors (etiquetado comercialmente como 375M), emplea una arquitectura transformer decoder-only con implementacion de codigo personalizado (`bs_llm`) y se distribuye bajo licencia Apache 2.0. Su ventana de contexto es de solo 1024 tokens.

El modelo resuelve una tarea muy concreta: la continuacion de texto y, de forma secundaria, la generacion de llamadas a herramientas (tool calling) en un conjunto cerrado de seis funciones predefinidas (consulta meteorologica, envio de correo, traduccion, apertura de aplicacion, lectura de fichero y calculadora). No es un modelo de chat ni un asistente general: la model card indica explicitamente que los datos de ajuste fueron 100 % tool-call, por lo que tareas como clasificacion, comprension lectora o conversacion abierta no estan cubiertas.

Su relevancia actual es acotada pero interesante para investigacion: es un ejemplo de modelo pequeno entrenado desde cero para un idioma de bajos recursos (bosnio), con un tokenizer propio y una familia de variantes (base, tool-call en formato nativo y tool-call en formato estandar LlamaForCausalLM). Es util como banco de pruebas de bajo coste para experimentos de function calling en entornos con recursos limitados, no como componente de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementacion propia `bs_llm`, `custom_code`) |
| Parametros totales | 442.549.248 (etiquetado como 375M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero, con una implementacion de atencion y capas empaquetada como codigo personalizado (`bs_llm`) que requiere `trust_remote_code=True` en transformers. Se entreno sobre aproximadamente 2.000 millones de tokens (de ahi el sufijo `t2b`), con un tokenizer BPE propio cuyo vocabulario y orden difieren de los tokenizers estandar. La model card advierte que hasta el 5 de diciembre de 2026 se distribuyo un tokenizer incorrecto (otro BPE, distinto orden de vocabulario) que producia salidas incoherentes; la version corregida reporta `bpb` de 0,735 con texto bosnio coherente.

El ajuste posterior se realizo exclusivamente sobre datos de tool-call para seis herramientas concretas, lo que explica su comportamiento: alta precision en la identificacion del nombre de la herramienta dentro del conjunto visto (77,9 % en BosnianBench 2.0 con 77 items) y degradacion severa fuera de el (23 % de name_acc con 24 herramientas, 18 de ellas nunca vistas). No se documentan fases de RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal. La generacion de la llamada debe detenerse con la secuencia de parada `</tool_call>`, ya que el modelo puede continuar emitiendo texto tras el cierre del bloque.

## Capacidades

- Continuacion de texto en bosnio e ingles (uso principal como base LM).
- Generacion de llamadas a funciones en formato nativo para seis herramientas: `vremenska_prognoza`, `posalji_email`, `prevedi_tekst`, `otvori_aplikaciju`, `procitaj_fajl` y `kalkulator`.
- Soporte de function calling y tool calling limitado al conjunto de herramientas visto durante el ajuste.
- Capacidad multilingue restringida a bosnio e ingles.
- No soporta razonamiento multi-paso, agentes, vision, audio ni modo thinking.
- No soporta clasificacion, analisis de sentimiento, comprension lectora ni resumen (0 % en benchmark segun la model card).

## Casos de uso

- Prototipado de function calling en bosnio: permite validar pipelines de deteccion de intencion y extraccion de argumentos en un idioma de bajos recursos sin depender de modelos multilingues grandes, usando las seis herramientas predefinidas como catalogo cerrado.
- Investigacion sobre tokenizers de bajos recursos: sirve para estudiar el impacto de un BPE propio en la perplejidad (bpb 0,735 reportado) y comparar con tokenizers multilingues estandar en corpus bosnios.
- Banco de pruebas de robustez en tool calling: util para medir la degradacion al ampliar el catalogo de herramientas (de 6 a 24, con caida de name_acc de 77,9 % a 23 %) y disenar estrategias de validacion de argumentos.
- Educacion y docencia: ejemplo compacto y reproducible de entrenamiento desde cero de un LM de 442M parametros, con familia de variantes (base, formato nativo, formato LlamaForCausalLM) para explicar diferencias de empaquetado.
- Generacion de texto asistida en bosnio: continuacion de parrafos o plantillas en aplicaciones editoriales internas, siempre con revision humana y sin esperar calidad de modelo instruccional.
- Evaluacion de infraestructura de inferencia de bajo coste: su tamano permite desplegarlo en una sola GPU consumer para pruebas de latencia, cuantizacion y serving antes de escalar a modelos mayores.
- Baseline en benchmarks bosnios: referencia para comparar modelos nuevos en BosnianBench 2.0 en la subtarea de tool calling con catalogo cerrado.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (BosnianBench 2.0):

| Benchmark | Metrica | Resultado |
|---|---|---|
| BosnianBench 2.0, 77 items con las 6 herramientas vistas | name_acc | 77,9 % |
| BosnianBench 2.0, 77 items con las 6 herramientas vistas | exact match | 31,2 % |
| Test completo con 24 herramientas (18 no vistas) | name_acc | 23 % |
| Test completo con 24 herramientas (18 no vistas) | exact match | 8 % |
| Tareas de clasificacion, comprension lectora y tema | rendimiento | 0 % |
| Perplejidad en bosnio (tokenizer corregido) | bpb | 0,735 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,8 GB solo para pesos (442,5M parametros x 4 bytes), mas activaciones y cache KV para 1024 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 0,9 GB para pesos; en cuantizacion de 8 bits, alrededor de 0,45 GB (no hay cuantizaciones oficiales publicadas).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien cabe en CPU.
- Despliegue: transformers con `trust_remote_code=True` es la via documentada; no se confirman recetas para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF oficiales limita estas opciones.
- Latencia y throughput: no disponible en la informacion proporcionada; por tamano, se espera inferencia en decenas de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.
- Requiere descargar el tokenizer corregido publicado el 5 de diciembre de 2026; versiones anteriores producen salidas incoherentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bs-base-375m-t2b | 442,5M | 1024 | bs, en | Apache 2.0 | Base LM con tool calling cerrado a 6 herramientas |
| Qwen2.5-0.5B | 494M | 32.768 | multilingue (29 idiomas, incluye tareas de codigo) | Apache 2.0 | Modelo base e instruccional con contexto mucho mayor y ecosistema amplio |
| SmolLM2-360M | 362M | 8.192 | principalmente ingles | Apache 2.0 | Base e instruccional, con variantes GGUF y soporte en llama.cpp |
| Gemma-2-2B | 2.600M | 8.192 | multilingue | Gemma license | Mayor capacidad pero licencia no Apache y mas requisitos de VRAM |

La comparativa se basa en caracteristicas publicas de cada familia; no se dispone de resultados cruzados en BosnianBench 2.0 para estos modelos en la informacion proporcionada. Frente a ellos, bs-base-375m-t2b destaca solo por su especializacion en bosnio y su tamano minimo; pierde en contexto, idiomas, tooling de despliegue y calidad general.

## Limitaciones y advertencias

- No es un modelo instruccional ni de chat: la model card lo declara explicitamente no apto para conversacion general, clasificacion, comprension lectora ni deteccion de tema (0 % en benchmark).
- Alucinacion de argumentos: inventa valores no presentes en la peticion (por ejemplo, fechas), por lo que no es fiable para ejecutar acciones sin validacion posterior.
- Tool calling limitado a seis herramientas: ante una herramienta desconocida devuelve la mas cercana del conjunto visto, con alto riesgo de error (name_acc 23 % con 24 herramientas).
- Contexto muy corto (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Puede seguir generando texto despues del bloque de llamada; es obligatorio usar `</tool_call>` como secuencia de parada.
- Historial de tokenizer defectuoso hasta diciembre de 2026: cualquier descarga anterior debe repetirse; el fallo producia salidas sin sentido.
- Cobertura linguistica reducida a bosnio e ingles; no hay garantias en otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y fiabilidad del modelo hacen desaconsejable su uso en produccion sin capas de validacion y supervision.
- No hay cuantizaciones oficiales ni soporte documentado en runners populares (llama.cpp, Ollama, vLLM), lo que complica el despliegue estandarizado.
- Riesgo de sesgos no evaluado: no se documentan analisis de sesgo, toxicidad ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-base-375m-t2b
- Variante tool-call en formato nativo: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b
- Variante tool-call en formato LlamaForCausalLM: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b-llama
- Organizacion en Hugging Face: https://huggingface.co/BH-Language-AI
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
