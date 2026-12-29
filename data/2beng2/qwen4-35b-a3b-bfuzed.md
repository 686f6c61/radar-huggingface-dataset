# 2beng2/Qwen4-35B-A3B-BFuzed

## Resumen

Qwen4-35B-A3B-BFuzed es la conversion al formato propietario BFuzed del modelo Qwen4-35B-A3B de Qwen, un modelo de mezcla de expertos (MoE) multimodal de 35.000 millones de parametros totales con unos 3.000 millones activos por token. El repositorio, publicado por el usuario 2beng2, ofrece cuatro niveles de compresion que van desde una copia sin perdida (BFuzed16, 52,7 GB) hasta BFuzed6.59 (29,9 GB), todos ellos acompañados de una tabla de busqueda PLE de 41,0 GB que permanece en el SSD.

Su relevancia reside en que reduce de forma drastica los requisitos de memoria: el motor BFuzed admite ejecutar estos pesos en GPU NVIDIA con tan solo 10 GB de VRAM, dejando en RAM lo que no cabe en la tarjeta. Al ser un modelo MoE con unos 3.000 millones de pesos activos por token, la penalizacion por el desbordamiento a RAM es mucho menor que en un modelo denso equivalente. Incluye ademas decodificacion especulativa opcional mediante un modelo borrador DFlash2, que acelera la generacion sin alterar la salida.

El repositorio ocupa 200,5 GB en total y esta etiquetado con la tarea `image-text-to-text`, lo que indica capacidades multimodales de imagen y texto. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, tipologia Qwen4; detalles finos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | No disponible (la model card menciona prompts de hasta 128K tokens en las pruebas de prefill) |
| Tipos de cuantizacion | BFuzed16 (sin perdida, BF16 bit a bit), BFuzed8.88, BFuzed7.89 y BFuzed6.59 (media de bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bfuzed` (formato propietario del motor BFuzed); modelo borrador opcional en `safetensors` (DFlash2) |
| Tarea | image-text-to-text (multimodal) |
| Tamano del repositorio | 200,5 GB |
| Tabla PLE compartida | 41,0 GB, necesaria para todos los niveles |
| Modelo borrador | DFlash2, 0,8 GB (opcional) |

Niveles concretos del repositorio:

| Nivel | Fichero (GB) | VRAM (GiB) | KLD | Top-1 match |
|---|---:|---:|---:|---:|
| BFuzed16 | 52,7 | 46,1 | sin perdida | sin perdida |
| BFuzed8.88 | 40,3 | 34,9 | 0,0114 | 97,5% |
| BFuzed7.89 | 35,8 | 30,8 | 0,0155 | 97,1% |
| BFuzed6.59 | 29,9 | 25,3 | 0,0225 | 96,6% |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B de Qwen, una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y uns 3.000 millones activos por token. Esta estructura dispersa es precisamente la que hace viable la ejecucion con desbordamiento parcial a RAM del motor BFuzed: solo una fraccion pequena de los pesos participa en cada paso de generacion. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se emplearon tecnicas de alineacion como RLHF o DPO; todos estos datos figuran como no disponibles. Si se confirma que el modelo maneja entrada imagen-texto, coherente con la etiqueta `image-text-to-text`.

La innovacion destacable reside en el formato BFuzed. En el nivel sin perdida (BFuzed16), los exponentes de los pesos BF16 se almacenan con menos bits mientras que el signo y la fraccion se conservan intactos, de modo que la GPU reconstruye cada peso bit a bit durante el computo. Los niveles mas pequenos cuantizan los expertos y, en el caso de BFuzed6.59, tambien alrededor de la mitad de los pesos restantes. Adicionalmente, el motor incorpora decodificacion especulativa soportada por un modelo borrador DFlash2 de 0,8 GB: el borrador propone tokens y el modelo los verifica, manteniendo la salida identica token a token.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`).
- Razonamiento y generacion de codigo, segun las pruebas de velocidad por escenario (conversacion, codigo, prompt de 32K tokens).
- Razonamiento matematico y tareas de texto largo, presentes en la evaluacion de compresion (mencion de "code, math and text").
- Decodificacion especulativa opcional con modelo borrador DFlash2.
- Servido mediante APIs compatibles con OpenAI y Anthropic a traves del motor BFuzed, lo que facilita la integracion con herramientas como Claude Code, Codex, Open WebUI, Continue, Cline u OpenCode.
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Asistente de una sola GPU para desarrolladores: con 10 o 12 GB de VRAM (por ejemplo una RTX 4090 o una RTX 3090) se puede ejecutar BFuzed6.59 junto con 48 GB de RAM, sirviendo el modelo a traves de la API compatible con OpenAI en `http://127.0.0.1:8816/v1`. Es adecuado porque el reparto VRAM/RAM aprovecha la dispersion de la arquitectura MoE.
- Asistentes de codigo en equipo: con BFuzed6.59 sobre una RTX 5090 se alcanzan 548 tokens/s en generacion de codigo y 13.483 tokens/s en prefill de 32K, lo que permite iterar sobre ficheros de codigo dentro de flujos tipo Cline o OpenCode.
- Agentes de desarrollo con contexto largo: el prefill de prompts de 128K tokens alcanza 14.860 tokens/s en RTX 5090 con el nivel BFuzed16, lo que hace viable trabajar sobre repositorios y sesiones de agente extensas.
- Procesamiento multimodal de documentos: con tarea image-text-to-text se puede analizar imagenes y texto combinados, por ejemplo para extraccion de informacion o asistencia a partir de capturas y documentos.
- Servidor local compatible con Anthropic/OpenAI para Claude Code y Codex: el motor expone la misma API que herramientas ya conocidas, lo que permite conectar clientes existentes sin adaptaciones propias.
- Despliegue en maquinas con 64 GB de RAM y 32 GB de VRAM: BFuzed6.59 cabe por completo en VRAM y reduce la latencia de lectura de pesos; con dos GPU de 64 GB en total se puede usar BFuzed16 sin perdida con 16 GB de RAM.
- Evaluacion de cuantizacion en investigacion: los niveles BFuzed8.88, 7.89 y 6.59 permiten medir el compromiso entre tamano y fidelidad (KLD de 0,0114 a 0,0225 y coincidencia top-1 de 96,6% a 97,5%) frente al original BF16.

## Benchmarks y rendimiento

Datos de velocidad publicados por el autor en la model card (un único request, temperatura 0,6; tokens/s):

| GPU | Nivel | Conversacion | Codigo | Prefill de 32K |
|---|---|---:|---:|---:|
| RTX 5090 | BFuzed16 | 268 | 298 | 11.360 |
| RTX 5090 | BFuzed6.59 | 346 | 548 | 13.483 |
| RTX 4090 | BFuzed6.59 | 206 | 324 | 9.051 |
| RTX 3090 | BFuzed6.59 | 140 | 210 | 4.806 |

Maximos declarados en RTX 5090: 828 tokens/s en generacion con temperatura 0 y 14.860 tokens/s en prefill de 128K tokens.

Fidelidad frente a BFuzed16 (KLD menor es mejor, medido sobre WikiText; Top-1 match sobre conversaciones):

| Nivel | KLD | Top-1 match |
|---|---:|---:|
| BFuzed16 | sin perdida | 100% |
| BFuzed8.88 | 0,0114 | 97,5% |
| BFuzed7.89 | 0,0155 | 97,1% |
| BFuzed6.59 | 0,0225 | 96,6% |

La model card compara estos niveles con UD-Q8_K_XL y MXFP8 de Basalt en textos adicionales (sesiones de agente, codigo, matematicas y texto), pero no publica cifras numericas de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM segun nivel: BFuzed16 requiere 46,1 GiB; BFuzed8.88, 34,9 GiB; BFuzed7.89, 30,8 GiB; BFuzed6.59, 25,3 GiB.
- La GPU puede ser de 10 o 12 GB si se acepta un reparto VRAM/RAM: BFuzed6.59 con 48 GB de RAM en ese caso.
- Con 16 o 24 GB de VRAM, BFuzed6.59 se recomienda con 32 GB de RAM.
- Con 32 GB de VRAM, BFuzed6.59 cabe solo en VRAM y se recomiendan 16 GB de RAM.
- Con 64 GB de VRAM (dos GPU), se puede usar BFuzed16 con 16 GB de RAM.
- Si la RAM disponible es insuficiente, parte del modelo se lee del SSD, con penalizacion severa de latencia.
- La tabla PLE de 41,0 GB permanece en el SSD y es imprescindible.
- Opciones de despliegue: el motor BFuzed (Windows y Linux sobre GPU NVIDIA) sirve el modelo mediante API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver la tabla de la seccion anterior (por ejemplo, 206 tokens/s en conversacion con RTX 4090 para BFuzed6.59).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/servidor | Relacion con este |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (Qwen) | 35B totales / 3B activos | No disponible | Apache 2.0 | Pesos originales | Modelo base a partir del cual se genera BFuzed |
| BFuzed16 | 35B / 3B activos | No disponible | Apache 2.0 | `.bfuzed` | Version sin perdida bit a bit del base |
| BFuzed6.59 | 35B / 3B activos | No disponible | Apache 2.0 | `.bfuzed` | Version cuantizada mas pequena (29,9 GB) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Modelo borrador | No disponible | Apache 2.0 | safetensors | Borrador opcional para decodificacion especulativa |

La model card menciona ademas comparaciones con UD-Q8_K_XL y el fichero MXFP8 de Basalt para el mismo modelo base, sin detallar especificaciones de esos formatos en la informacion disponible. No se proporcionan datos para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni idiomas soportados; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Como en cualquier modelo cuantizado, los niveles BFuzed8.88, 7.89 y 6.59 no son identicos al original: KLD de 0,0114 a 0,0225 y coincidencia top-1 de 96,6% a 97,5%. BFuzed16 es el unico sin perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos especificos de tasas.
- El formato `.bfuzed` es propietario: solo funciona con el motor BFuzed y no es directamente ejecutable con vLLM, llama.cpp u Ollama. El servidor BFuzed no incluye ventana de chat propia; requiere configurar un cliente compatible.
- La tabla PLE de 41,0 GB debe permanecer en SSD para todos los niveles; sin ella el modelo no funciona.
- Si la RAM no alcanza el requisito del nivel elegido, parte del modelo se lee de SSD con latencia muy alta.
- El repositorio ocupa 200,5 GB y conviene descargar solo el fichero del nivel y el PLE seleccionados.
- Los niveles mayores son mas fieles pero lentos en tarjetas pequenas: BFuzed16 a plena velocidad exige 64 GB de RAM.
- Licencia Apache 2.0 heredada del modelo base; revisar las atribuciones de Qwen y del modelo borrador DFlash2 antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2beng2/Qwen4-35B-A3B-BFuzed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor BFuzed: https://github.com/BFuzed/BFuzed
- Web de BFuzed: https://bfuzed.com
- Descarga del motor: https://bfuzed.com/download
- Documentacion de conexion de clientes: https://bfuzed.com/docs/connect
- Benchmarks: https://bfuzed.com/benchmarks
- Investigacion: compresion sin perdida: https://bfuzed.com/research/lossless-compression
- Investigacion: niveles mas pequenos: https://bfuzed.com/research/smaller-levels
- Investigacion: interior del motor: https://bfuzed.com/research/inside-the-engine
- Explicacion de KLD y Top-1 match: https://bfuzed.com/research/smaller-levels
