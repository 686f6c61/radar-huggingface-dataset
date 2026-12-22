# ciruai/M5-Ultra-512-MXFP4-Mistral-5-Flash

## Resumen

M5-Ultra-512-MXFP4-Mistral-5-Flash es una distribucion cuantizada en MXFP4 del modelo Mistral 5 Flash (mistralai/NemoChonk-Flash-422B-A24B-Preview), publicada por el usuario ciruai y empaquetada especificamente para ejecutarse en Apple Silicon de gama alta, en concreto en un Mac Studio con chip M5 Ultra y 512 GiB de memoria unificada. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 422.100 millones de parametros totales y 24.100 millones activos por token, lo que permite servir un modelo de escala muy grande con un coste computacional por token equivalente al de un modelo denso de ~24B.

La propuesta de valor de esta build es doble: por un lado, conserva los ficheros de expertos MXFP4 originales de Mistral y anade capas densas y cabeza de salida en 8 bits con cache de atencion en BF16; por otro, incluye una ventana de contexto de 1.048.576 tokens (1M) que permite introducir un repositorio completo, un hilo de revision y una respuesta extensa en una misma sesion. El autor reporta metricas de fidelidad frente al checkpoint original (94,39 % de coincidencia en la prediccion top-1 y divergencia KL media de 0,07800 nats) y de rendimiento (54,8 tokens/s en generacion single-stream con prediccion multi-token).

Es relevante ahora porque demuestra que un modelo MoE de mas de 400B puede ejecutarse en hardware de consumo profesional (un unico Mac Studio) sin GPU de centro de datos, mediante cuantizacion MXFP4 y un runtime dedicado (Ciru RCS for Mac). La licencia es la Mistral 5 Ecosystem Open-Weight License, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Parametros totales | 422,1B (422.100 millones) |
| Parametros activos | 24,1B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 en expertos (ficheros originales preservados); pesos densos y cabeza de salida en 8 bits; cache de atencion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | safetensors consolidados en 13 ficheros de pesos, con `params.json`, `tekken.json`, indice consolidado y `SHA256SUMS` |
| Tamano del repositorio | 258,3 GB |
| Memoria residente tras carga | 261,4 GiB |
| Runtime objetivo | Ciru RCS for Mac 0.2.0-beta.39 o superior, macOS 27.2+, Metal 4.1, chip M5 Ultra de 512 GiB |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts derivado de Mistral 5 Flash, con 422,1B de parametros totales y 24,1B activos por token. La build de ciruai no reentrena el modelo: preserva los ficheros de expertos MXFP4 publicados por Mistral AI y aplica cuantizacion de 8 bits a las capas densas y a la cabeza de salida, manteniendo la cache de atencion en BF16. El autor indica que la runtime medida usa esa configuracion mixta y que la comparacion de fidelidad se realizo frente al checkpoint original con expertos MXFP4 y capas densas en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detallan innovaciones de arquitectura internas mas alla de la naturaleza MoE y de la mencion a prediccion multi-token (multi-token prediction) en la generacion single-stream. La model card si documenta el proceso de medicion: 256 tokens por ensayo sobre cuatro prompts (codigo, resumen, planificacion y JSON), tres semillas, razonamiento alto, temperatura 1,0, top-p 1,0 y min-p 0,005, con cache de prefijo vacia al inicio de cada ensayo.

## Capacidades

- Generacion de texto en modo chat, con presets de razonamiento (Balanced/High, Fast chat/Low, Reasoning/Max).
- Razonamiento multi-paso con modo de razonamiento configurable y limite de salida por defecto de 131.072 tokens (262.144 en el preset Reasoning).
- Generacion de codigo: el ejemplo oficial de la model card pide una funcion Python que fusione intervalos de calendario solapados con dos tests.
- Soporte de tool calling / function calling: la edicion Ciru RCS 0.2.0-beta.39 sirve texto y llamadas a herramientas.
- Contexto muy largo de 1.048.576 tokens, pensado para introducir un repositorio, un hilo de revision y la respuesta en una misma sesion.
- Prediccion multi-token (multi-token prediction) para acelerar la generacion single-stream.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.
- Servidor local compatible con API estilo OpenAI en `http://127.0.0.1:18753/v1/chat/completions`.

## Casos de uso

- Revision de codigo sobre repositorios completos: con 1M de tokens de contexto, el modelo puede recibir el arbol de un repositorio, el diff de un pull request y el hilo de comentarios en una sola peticion, y devolver una revision coherente sin trocear el contexto.
- Asistente de programacion en local para equipos con Mac Studio: el modelo se sirve mediante Ciru RCS en el puerto 18753 con API compatible con OpenAI, de modo que editores e IDEs pueden apuntar a `http://127.0.0.1:18753/v1` sin salida a la nube.
- Generacion de codigo en pipelines de CI/CD: las llamadas a herramientas permiten al modelo invocar funciones de validacion, ejecutar tests o consultar el estado de un build, integrándose en flujos automatizados de revision.
- Analisis de documentos extensos y planificacion: el preset Reasoning con limite de salida de 262.144 tokens y razonamiento maximo sirve para descomponer tareas largas, generar planes detallados y resumir documentacion tecnica extensa.
- Extraccion estructurada en JSON: la model card incluye JSON entre los dominios de los prompts de medicion, lo que indica que el modelo esta pensado para salidas estructuradas y pipelines de datos.
- Atendimiento de conversaciones multi-turno con contexto largo: hasta ocho peticiones comparten la cache pool, lo que permite mantener varias sesiones concurrentes con prefijos largos reutilizados.
- Prototipado e investigacion sin GPU de centro de datos: al caber en un unico M5 Ultra de 512 GiB, permite experimentar con un MoE de 422B en un entorno de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de rendimiento y fidelidad del runtime en un M5 Ultra de 512 GiB con Metal 4.1:

| Metrica | Valor |
|---|---:|
| Generacion single-stream con prediccion multi-token | 54,8 tokens/s |
| Tiempo mediano hasta el primer token en prompts cortos | 468 ms |
| Procesamiento de prompt (2.048 tokens) | 1.542 tokens/s |
| Memoria residente tras carga | 261,4 GiB |
| Coincidencia de la prediccion top-1 con la fuente | 94,39 % |
| Prediccion top-1 de la fuente dentro del top-10 de esta build | 99,35 % |
| Divergencia KL media respecto a la fuente | 0,07800 nats |

La comparacion de fidelidad se realizo sobre 1.070 posiciones fijas de prediccion del siguiente token frente al checkpoint original con expertos MXFP4 y capas densas en BF16. El propio autor advierte de que esta metrica mide la fidelidad del runtime respecto al checkpoint, no la precision de las respuestas.

## Requisitos de hardware

- Memoria: 261,4 GiB residentes tras la carga; el autor recomienda el tier de 512 GiB para dejar margen al modelo, memoria de trabajo y cache compartida.
- Tamano en disco: 258,3 GB para el modelo, mas espacio para la aplicacion y caches.
- Hardware objetivo: Apple M5 Ultra con 512 GiB de memoria unificada, macOS 27.2 o superior y Metal 4.1.
- GPU de centro de datos: no disponible; esta build esta empaquetada para Apple Silicon y no se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en tarjetas consumer convencionales por el tamano del checkpoint (258,3 GB) y los 261,4 GiB residentes; solo es viable en un Mac Studio de 512 GiB.
- Opciones de despliegue: Ciru RCS for Mac 0.2.0-beta.39 o superior, con servidor local compatible con la API de OpenAI en el puerto 18753. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia estimados: 54,8 tokens/s en generacion single-stream, 1.542 tokens/s de prefill a 2.048 tokens y 468 ms medianos hasta el primer token en prompts cortos, segun mediciones del autor.
- Concurrencia: hasta ocho peticiones comparten la cache pool.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5-Ultra-512-MXFP4-Mistral-5-Flash (esta build) | 422,1B | 24,1B | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Hugging Face, runtime Ciru RCS for Mac |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422,1B | 24,1B | no disponible | no disponible | Hugging Face, checkpoint original MXFP4 |
| M5-Ultra-256-CVQ-Mistral-5-Flash (build alternativa de ciruai) | no disponible | no disponible | no disponible | no disponible | Hugging Face, tier de 256 GiB |

La comparativa con modelos de otros fabricantes de tamano o categoria similar no esta disponible en la informacion proporcionada. La unica alternativa documentada es la build CVQ de 256 GiB del mismo autor, pensada para un tier de memoria menor, aunque no se detallan sus metricas.

## Limitaciones y advertencias

- Dependencia de hardware y runtime: la build solo esta documentada para M5 Ultra con 512 GiB, macOS 27.2+ y Ciru RCS for Mac 0.2.0-beta.39 o superior; no hay soporte documentado para GPUs NVIDIA ni para runtimes habituales como vLLM o llama.cpp.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License incluye terminos y excepciones que deben revisarse antes de cualquier uso comercial; la etiqueta de Hugging Face es `license: other`.
- Fidelidad no equivalente a precision: las metricas de coincidencia top-1 (94,39 %) y divergencia KL (0,07800 nats) miden el parecido del runtime con el checkpoint, no la calidad de las respuestas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion; como cualquier modelo generativo de gran escala, puede producir contenido plausible pero incorrecto.
- Idiomas soportados no disponibles: no se documenta cobertura multilingue, por lo que no se puede garantizar un rendimiento adecuado fuera del idioma de entrenamiento.
- Contexto de 1M tokens con coste: aunque la ventana es de 1.048.576 tokens, el prefill medido es de 1.542 tokens/s, de modo que llenar el contexto completo tiene un coste de computo muy alto.
- Memoria muy ajustada: 261,4 GiB residentes sobre un tier de 512 GiB dejan margen, pero cualquier carga concurrente adicional compite por la misma memoria unificada.
- Repositorio con muy poca traccion: 3 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado la build de forma independiente.
- Sin datos de entrenamiento ni de alineamiento: no se detalla el dataset, el numero de tokens ni si hubo RLHF o DPO, lo que dificulta evaluar sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/M5-Ultra-512-MXFP4-Mistral-5-Flash
- Ficheros y checksums: https://huggingface.co/ciruai/M5-Ultra-512-MXFP4-Mistral-5-Flash/tree/main
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/bc99044e7a0f40f04f349437a65aa4d4677124fc
- Comparativa de la familia: https://rcs.ciru.ai/mistral-5
- Mediciones: https://rcs.ciru.ai/mistral-5/measurements.json
- Build alternativa CVQ de 256 GiB: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Mistral-5-Flash
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/ciruai/M5-Ultra-512-MXFP4-Mistral-5-Flash/blob/main/LICENSE.md
