# contrastivelabs/Nenya-1-Metal-8bit

## Resumen

Nenya-1-Metal-8bit es la distribucion en formato de pesos del motor Metal del modelo Nenya 1 de Contrastive Labs, pensada para ejecutar inferencia sobre la GPU de equipos Mac con Apple Silicon. No se trata de un modelo nuevo, sino de una conversion del modelo base contrastivelabs/Nenya-1 a un unico fichero de pesos de 8 bits (3,47 GB) que consume el motor propietario `nenya-mac`, instalable via pip. El modelo base es un Mixture-of-Experts orientado a function calling y tool use, segun las etiquetas del repositorio.

La relevancia de esta publicacion es practica: ofrece una via de despliegue local en hardware de consumo Apple (M1 en adelante) con velocidades de decodificacion medidas de entre 55 y 155 tokens por segundo segun el chip, y un consumo de memoria pico en torno a 4 GB durante la decodificacion. Esto lo situa en la categoria de modelos pequenos de "frontera" para tareas cotidianas, con enfasis declarado en llamadas a herramientas.

La informacion publica disponible es limitada en cuanto a arquitectura detallada, numero de parametros, composicion del entrenamiento y resultados numericos de benchmarks: la model card remite a graficos externos y a la web del autor para los datos de evaluacion, sin desglose en texto. Esta ficha refleja unicamente lo verificable en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (segun etiquetas del repo); detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido velocidades hasta 16K tokens de prompt, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | 8 bits (unico formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.oe` (formato propio del motor `nenya-mac`), fichero unico de 3.469.197.312 bytes |

## Arquitectura y entrenamiento

El modelo base Nenya 1 se describe en las etiquetas del repositorio como un Mixture-of-Experts con capacidades de function calling y tool use, orientado a generacion de texto. No se detalla en la informacion disponible el numero de expertos, la dimension oculta, el mecanismo de atencion ni la composicion del dataset de entrenamiento. Tampoco se especifica si hubo fases de RLHF, DPO u otro ajuste por preferencias.

La innovacion tecnica destacable de esta publicacion no esta en el modelo sino en el runtime: el motor `nenya-mac` ejecuta los pesos en la GPU Metal de Apple Silicon con procesamiento de prompt por lotes de 512 tokens a traves de todas las capas simultaneamente, y decodificacion autoregresiva de una secuencia a la vez. El fichero `Nenya-1.oe.json` documenta la procedencia de la conversion (revision de entrada `45dc847992`, hashes de entrada y salida y version del conversor), lo que permite auditar la trazabilidad del peso publicado.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Function calling y tool use: la model card demuestra una llamada a `get_weather` con extraccion correcta de argumentos en formato JSON; cuando se pasan herramientas, el motor usa decodificacion greedy.
- Integracion con APIs de agentes mediante el diccionario de mensajes estilo OpenAI (`role`, `content`, `tool_calls`).
- Ejecucion local en GPU de Apple Silicon a traves del paquete `nenya[mac]`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Asistentes locales con llamada a herramientas: el modelo puede recibir un esquema de funciones y devolver `tool_calls` estructuradas, lo que permite construir agentes que consulten APIs (meteorologia, calendario, busquedas) sin salir del Mac del usuario.
- Automatizacion de escritorio en macOS: al ejecutarse sobre Metal con unos 4 GB de memoria pico, encaja en flujos tipo Raycast, Alfred o scripts de Automator que necesiten un modelo generativo siempre disponible y sin coste por token.
- Prototipado de agentes en portatiles: con 155 tokens/s en un M2 Pro en contexto vacio, el ciclo de iteracion sobre prompts y esquemas de herramientas es rapido y no requiere instancias cloud.
- Extraccion de datos estructurados: la model card menciona evaluaciones de extraction y classification frente a otros modelos abiertos, lo que sugiere uso para convertir texto libre en JSON con esquemas definidos.
- Clasificacion y enrutado de tickets o correos: tareas de etiquetado cortas donde la latencia baja (TTFT de 0,04 s en prompts de 16 tokens) importa mas que la profundidad de razonamiento.
- Procesamiento de documentos de hasta 16K tokens: con tiempos de primer token de 17,3 s en M2 Pro para 16K tokens de prompt, es viable para resumir o extraer informacion de contratos e informes en local.
- Entornos con requisitos de privacidad: al no enviar datos a la nube, sirve para prototipos en sectores regulados donde el texto no puede salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye graficos externos (BFCL v4 single-turn para tool calling, y latencia, coste y energia por llamada) alojados en el repositorio del modelo base y en contrastivelabs.com, pero sin cifras desglosadas en texto.

Los unicos datos cuantitativos publicados son de rendimiento del motor en Apple Silicon:

| Metrica | M2 Pro | M4 base | M1 base |
|---|---|---|---|
| Decodificacion, contexto vacio (tok/s) | 155,1 | 127,1 | 74,3 |
| Decodificacion, 16K tokens (tok/s) | 123,4 | 92,5 | 55,5 |
| Memoria pico en decodificacion, 1K tokens | 3,75 GB | 4,10 GB | 4,07 GB |
| Memoria pico en decodificacion, 16K tokens | 3,94 GB | 4,30 GB | 4,26 GB |
| TTFT, prompt de 1.024 tokens | 0,55 s | 0,57 s | no disponible |
| TTFT, prompt de 16.384 tokens | 17,3 s | 18,6 s | no disponible |

## Requisitos de hardware

- VRAM/ memoria unificada: el fichero de pesos ocupa 3,47 GB; la memoria pico del proceso durante la decodificacion se situa entre 3,75 y 4,30 GB segun chip y longitud de contexto, incluyendo el fichero mapeado en memoria.
- GPU soportadas: exclusivamente Apple Silicon (M1 o posterior) mediante Metal. No hay soporte declarado para CUDA, ROCm ni CPU x86.
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; los datos publicados proceden de M1 base, M4 base y M2 Pro.
- Despliegue: el unico runtime documentado es `nenya-mac` (pip install "nenya[mac]"), con Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.oe` es propietario, por lo que no es portable a esos motores.
- Throughput: 155,1 tok/s en M2 Pro y 74,3 tok/s en M1 base en contexto vacio; procesamiento de prompt de hasta 1.873 tok/s en M2 Pro con prompts de 1.024 tokens.
- Concurrencia: el motor procesa una secuencia a la vez, sin batching continuo declarado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de parametros, contexto ni resultados de benchmarks de Nenya 1 que permitan una comparacion rigurosa con alternativas de la misma categoria. La model card menciona comparaciones graficas frente a ocho modelos abiertos en BFCL v4, extraccion y clasificacion, pero sin cifras ni nombres en el texto disponible.

## Limitaciones y advertencias

- Dependencia total del runtime propietario `nenya-mac`: los pesos en formato `.oe` no son utilizables con transformers, llama.cpp, vLLM ni Ollama, lo que limita la portabilidad y crea dependencia de un unico proveedor de motor.
- Plataforma unica: solo Apple Silicon con Metal; no hay ruta de despliegue en servidores Linux con GPU NVIDIA o AMD.
- Una secuencia a la vez: no apto para servir a multiples usuarios concurrentes sin capa de encolado o multiples procesos.
- Sin datos publicos de parametros, contexto maximo ni composicion del entrenamiento, lo que dificulta evaluar sesgos, cobertura idiomatica y riesgos de alucinacion.
- Idiomas soportados no declarados: no se puede asumir buen rendimiento en castellano sin evaluacion propia.
- Riesgo de alucinacion inherente a modelos generativos pequenos; en tareas de extraccion o clasificacion conviene validar la salida con esquemas y comprobaciones posteriores.
- Aunque la licencia es Apache 2.0, conviene revisar `NOTICE` por si el modelo base incorpora componentes con atribuciones adicionales.
- El repositorio tiene un volumen de descargas muy bajo (34) y una sola interaccion, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/contrastivelabs/Nenya-1-Metal-8bit
- Modelo base: https://huggingface.co/contrastivelabs/Nenya-1
- Web del autor: https://contrastivelabs.ai
- Benchmarks detallados: https://contrastivelabs.com
- Paquete del motor en PyPI: https://pypi.org/project/nenya-mac/
- Licencia: https://huggingface.co/contrastivelabs/Nenya-1-Metal-8bit/blob/main/LICENSE
