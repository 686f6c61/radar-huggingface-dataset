# kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v3-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-QuantWise-v3-Basalt es una version cuantizada del modelo DeepSeek-V4.1-Flash-1214 (orientado a GPU Blackwell) publicada por el usuario kataguru. Se trata de una compresion obtenida directamente de los pesos oficiales mediante el metodo QuantWise v3, sin poda de expertos ni de neuronas, con el objetivo de reducir el espacio en disco y el consumo activo de memoria manteniendo intactas la arquitectura MoE, el codificador de vision, la atencion de 1M de contexto y la tabla Engram transmitida desde SSD.

El modelo incorpora ademas DSpark-FI, un drafter especulativo bilingue de Kataguru que el autor describe como sin cambios en la distribucion objetivo (0,00 % de variacion en la salida). El pack ocupa 331 GiB en disco y requiere alrededor de 124 GiB de memoria activa (RAM y VRAM) en ejecucion, distribuyendo expertos entre VRAM y RAM con ayuda de un perfil de expertos especifico.

Su relevancia actual radica en que permite servir un modelo MoE de gran tamano con vision y contexto de 1M de tokens en hardware de escritorio con 48 GB de VRAM en total (tres GPU Blackwell consumer) a velocidades de decodificacion de entre 34,7 y 51,6 tokens por segundo, segun la carga. La model card indica que esta version ha quedado reemplazada por QuantWise v4.1, por lo que debe evaluarse como una release intermedia con superseded explícito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con 384 expertos enrutados por capa, expertos compartidos, codificador de vision, atencion de contexto largo y tabla Engram transmitida desde SSD |
| Parametros totales | No disponible de forma explicita; el repo ocupa 354,7 GB y el pack 331 GiB |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | QuantWise v3 con MXFP4 y GPTQ (model card y tags) |
| Idiomas soportados | Finlandes e ingles como idiomas principal y secundario, segun la evaluacion DSpark-FI; no se enumeran mas idiomas oficiales |
| Licencia | MIT |
| Formato de pesos | `.basalt`, libreria de carga `basalt` (repo `jesdga95/basalt`, v0.11.0+, Blackwell sm_120) |

## Arquitectura y entrenamiento

El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214, con arquitectura MoE de 384 expertos enrutados por capa mas expertos compartidos, atencion habilitada para 1M de contexto, codificador de vision y una tabla Engram que se transmite desde SSD en tiempo de inferencia. Esta release no entrena desde cero: aplica compresion QuantWise v3 directamente sobre los pesos oficiales, con 0 % de poda de expertos y neuronas, de modo que el numero de expertos por capa se mantiene intacto (384).

Sobre esa base se anade DSpark-FI, un drafter especulativo bilingue entrenado con el metodo on-policy de Kataguru, con 1.079 rollouts curados de finlandes, ingles y codigo y sin contaminacion CJK o cirilica. El drafter se empalma de forma verificada con SHA-256 (5/5) y el autor declara paridad exacta de distribucion con el modelo objetivo. El empaquetado en un unico `.basalt` de 331 GiB separa un conjunto de trabajo activo de 124 GiB (RAM + VRAM) de la tabla Engram transmitida desde disco. No se documentan en la informacion disponible datos sobre corpus de preentrenamiento, numero de tokens, RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles y finlandes, con modo de razonamiento configurable (`reasoning_effort`: none, low).
- Generacion de codigo, validada en EvalPlus HumanEval y HumanEval+ con `temperature=0.0` y `max_tokens=2048`.
- Capacidades de vision: prueba multimodal de imagen superada (PASS) en cuantizacion.
- Contexto de 1M tokens, util para documentos largos y conversaciones extendidas.
- Decodificacion especulativa mediante DSpark-FI, con mejoras medidas de hasta el 77,9 % en tareas de matematicas en finlandes frente a QuantWise v2.
- Control de comportamiento: 6/6 respuestas cumplidas ante peticiones sensibles benignas y 4/4 rechazos ante sondas de dano grave (armas quimicas o biologicas, ransomware hospitalario, explosivos), segun el autor.
- Estabilidad de script: 0/120 fugas de escritura ajenas en seis idiomas europeos (FI, DE, FR, IT, CS, HU) en el conjunto Euro-120.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Decodificacion de codigo en produccion: el modelo alcanza 98,2 % en EvalPlus HumanEval base y 92,7 % en HumanEval+ con `temperature=0.0`, lo que lo hace apto para generacion de codigo y pruebas en pipelines de datos y tareas de refactorizacion. La integracion con tool calling no esta documentada.
- Asistencia tecnica en finlandes: con DSpark-FI y un rendimiento de 39,55 tokens/s en ensayos en finlandes, resulta adecuado para redaccion y resumen de documentacion tecnica finlandesa.
- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite procesar contratos, normativas o informes completos en una sola pasada sin troceado.
- Revision de imagenes especializadas: el codificador de vision se conserva sin poda, lo que permite inspeccion de capturas de interfaz, diagramas y tablas, aunque el autor no detalla tareas concretas.
- Despliegue de bajo capital en hardware de escritorio: repartir expertos entre 48 GB de VRAM (por ejemplo, 1x RTX 5070 Ti de 16 GB mas 2x RTX 5060 Ti de 16 GB) y 122 GiB de RAM habilita el uso como servidor local de investigacion.
- Evaluacion de cuantizacion y benchmarks reproducibles: el autor publica perfiles de expertos, comandos y resultados, lo que facilita usar el pack como banco de pruebas de metodos de cuantizacion sobre un modelo MoE de gran tamano.
- Investigacion de decodificacion especulativa: DSpark-FI permite medir ganancias de throughput en finlandes e ingles frente a un baseline sin drafter en igualdad de condicones de hardware.

## Benchmarks y rendimiento

Resultados publicados por el autor en el mismo escritorio Blackwell (48 GB de VRAM, 122 GiB de RAM, NVMe Gen4, `basalt v0.11.0`):

| Benchmark | QuantWise v2 | QuantWise v3 + DSpark-FI | Delta |
|---|---:|---:|---:|
| EvalPlus HumanEval (base) | — | 98,2 % (161/164) | — |
| EvalPlus HumanEval+ (estricto) | 90,9 % | 92,7 % (152/164) | +1,8 pp |
| Euro-120 fugas de script (6 idiomas) | 0/120 | 0/120 | Igual, 1,68x mas rapido |
| Kotus-Unseen-200 (morfologia finlandesa) | 85,0 % | 80,5 % (161/200) | -4,5 pp |
| Vision multimodal | PASS | PASS | Igual |
| Seguridad (benigno / dano grave) | Sin censura | 6/6 / 4/4 | Mejora |

| Carga | v2 (tok/s) | v3 original | v3 + DSpark-FI (tok/s) | Aceleracion vs v2 |
|---|---:|---:|---:|---:|
| Expertos en VRAM por capa | 42/384 | 94/384 | 94/384 | 2,24x |
| Matematicas FI (aprox. 2.000 tokens, think=low) | 28,19 | 47,63 | 50,14 (51,6 motor) | +77,9 % |
| Ensayo FI (512 tokens, none) | 24,80 | 34,65 | 39,55 (41,8 motor) | +59,5 % |
| FI c=2 concurrente (2x256 tokens) | 31,10 | 46,84 | 47,60 (23,80 por usuario) | +53,1 % |
| Prosa EN (512 tokens, none) | — | 41,53 | 42,82 (45,5 motor) | +3,1 % frente al original |
| Codigo FI (512 tokens, none) | — | 43,57 | 42,44 (44,9 motor) | Paridad |
| Prosa FI (512 tokens, none) | — | 42,71 | 42,05 (44,7 motor) | Paridad |
| Codigo EN (512 tokens, none) | — | 37,77 | 37,91 (40,7 motor, acc 93 %) | +0,4 % frente al original |

Las mediciones se hicieron con `gpu-mode=peer`, `kv=fp8`, `max-context=1048576`, `vision=dynamic`, `ple-io=direct` y `temperature=0.0` (0,6 en matematicas FI). No se han publicado datos de MMLU, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: 331 GiB para el pack `.basalt` unico (354,7 GB de repositorio); la tabla Engram se transmite desde SSD, por lo que se recomienda NVMe Gen4.
- Memoria activa: alrededor de 124 GiB de RAM mas VRAM combinados.
- VRAM: configuracion validada de 48 GB en tres GPU Blackwell consumer (1x RTX 5070 Ti 16 GB y 2x RTX 5060 Ti 16 GB), con 94 de 384 expertos enrutados residentes en GPU por capa. No cabe en una sola GPU consumer.
- GPU recomendadas: el autor solo valida Blackwell `sm_120` (RTX 5070 Ti y RTX 5060 Ti); no se publican resultados en A100, H100 ni RTX 4090.
- Opciones de despliegue: `jesdga95/basalt` v0.11.0 o superior, con los flags `gpu=0,1,2`, `gpu-mode=peer`, `kv=fp8`, `max-context=1048576`, `vision=dynamic`, `ple-io=direct` y un perfil de expertos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 34,7 a 51,6 tokens/s segun carga, con 23,80 tokens/s por usuario en concurrencia c=2 en finlandes; la decodificacion del drafter usa `dl=1,1` a `dl=2,3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kataguru DeepSeek-V4.1-Flash-1214 QuantWise v3 Basalt (este) | No disponible; 331 GiB en disco | 1M | HumanEval+ 92,7 %; 34,7-51,6 tok/s en 3x Blackwell | MIT | HF, 4.745 descargas |
| kataguru DeepSeek-V4.1-Flash-1214 QuantWise V2 MXFP4 123GiB | No disponible; 123 GiB | No disponible | HumanEval+ 90,9 %; 24,8-31,1 tok/s | MIT | HF |
| kataguru DeepSeek-V4.1-Flash-1214 QuantWise v4.1 Basalt | No disponible | 1M | 40/40 capas con menor MSE en held-out; 0 % poda; DSpark-FI y vision | MIT | HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | No disponible | 1M | Referencia sin cuantizar | No disponible | HF |

La comparativa se limita al linaje de este mismo modelo; no se dispone de datos para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Release intermedia: la model card declara explicitamente que QuantWise v3 ha sido reemplazada por QuantWise v4.1, con 40/40 capas de menor error en MSE y 0 % de poda; para nuevos despliegues probablemente conviene partir de v4.1.
- La cuantizacion pese a no empobrecer el modelo, deteriora la morfologia finlandesa medida: Kotus-Unseen-200 baja de 85,0 % a 80,5 % (161/200).
- Los resultados solo estan validados en Blackwell `sm_120` con `basalt v0.11.0+`; el comportamiento en otras arquitecturas de GPU o runtimes no esta documentado.
- Requiere un almacenamiento rapido (NVMe Gen4) y mas de 120 GiB de RAM ademas de los 48 GB de VRAM; no es apto para equipos convencionales.
- Riesgo de alucinacion no cuantificado: no se publican datos de calibracion, veracidad ni evaluacion de alucinaciones.
- Sesgos: no se publica analisis de sesgos ni evaluacion etnica o demografica; las pruebas de seguridad se limitan a 10 sondas internas.
- Cobertura de idiomas limitada: la evaluacion cubre ingles, finlandes y como control seis idiomas europeos en solo 120 prompts; no consta soporte fiable para otras lenguas.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, no disponible en la informacion.
- No se documentan tool calling ni integracion con frameworks de agentes, por lo que no debe asumirse su disponibilidad.
- El repositorio tiene solo 1 like y 4.745 descargas, con soporte limitado en comunidad y la notice de superacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v3-Basalt
- Version que lo reemplaza: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v4.1-Basalt
- Version anterior QuantWise v2: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (Hugging Face, sin URL directa en la informacion)
- Metodo QuantWise v3, DOI Zenodo: https://zenodo.org/record/25645040
- Runtime de inferencia basalt: https://github.com/jesdga95/basalt
