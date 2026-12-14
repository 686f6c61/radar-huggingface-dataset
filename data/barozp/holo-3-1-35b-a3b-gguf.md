# barozp/Holo-3.1-35B-A3B-GGUF

## Resumen

Holo-3.1-35B-A3B es un modelo de lenguaje y visión (vision-language model) con arquitectura de mezcla de expertos (MoE) desarrollado por H Company, disenado especificamente para agentes de uso de ordenador (computer-use agents). El modelo combina comprension de imagenes con razonamiento multi-paso y capacidad de invocar herramientas, lo que lo orienta a tareas de automatizacion de interfaces graficas, navegacion web y control de aplicaciones. Su arquitectura interna se identifica como `qwen3_5_moe` en el `config.json` del modelo fuente, lo que sugiere una base derivada de la familia Qwen 3.5.

Esta ficha documenta la publicacion de cuantizaciones GGUF realizada por el usuario barozp, que amplia la oferta oficial de H Company (que solo distribuia BF16 y Q4_K_M) con un rango de 16 cuantizaciones que van desde IQ2_S (10,65 GB) hasta Q8_0 (36,90 GB). Las cuantizaciones se generaron con `llama-quantize` de llama.cpp a partir del GGUF BF16 oficial y la matriz de importancia (imatrix) proporcionada por H Company, calculada sobre 934 fragmentos de 512 tokens.

El interes de esta publicacion radica en que permite ejecutar un modelo MoE de aproximadamente 34.660 millones de parametros totales en hardware de consumo, gracias a la reduccion de precision y a la activacion dispersa de expertos. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en entornos comerciales. No obstante, el autor no ha medido calidad, uso de memoria ni rendimiento de ninguna de las cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), identificada como `qwen3_5_moe` en el config del modelo fuente; vision-language model |
| Parametros totales | 34.660.610.688 (aproximadamente 34,66 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de arranque usa `-c 32768`) |
| Tipos de cuantizacion | IQ2_S, IQ2_M, Q2_K, IQ3_XXS, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyector de vision en F16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision `mmproj` en F16 |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE), segun se desprende de la etiqueta `moe` y de la designacion `qwen3_5_moe` en el `config.json` del modelo fuente. Incorpora un proyector de vision (`mmproj`) que permite el procesamiento conjunto de imagenes y texto, lo que lo convierte en un modelo image-text-to-text. El numero total de parametros asciende a 34.660.610.688, aunque no se dispone del numero de parametros activos por token ni del numero de expertos.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card de esta publicacion se limita a documentar el proceso de cuantizacion: se partio del GGUF BF16 oficial (`main.bf16.gguf`, 69,38 GB) y de la matriz de importancia (`imatrix.gguf`, 192 MB) de H Company, y se aplico `llama-quantize` para generar cada tipo de cuantizacion. La imatrix se calculo, segun su propio log, sobre 934 fragmentos de 512 tokens, aunque el texto de calibracion no esta documentado. El proyector de vision es el archivo F16 original de H Company, renombrado sin modificaciones (sha256 identico: `d4baaa5ba48e097ed383aac6777677a3f3fbe0fa96d37174856f51c37028be70`).

## Capacidades

- Generacion de texto y razonamiento multi-paso, orientado a tareas de agente.
- Comprension de imagenes (image-text-to-text) mediante el proyector de vision `mmproj`.
- Uso de ordenador (computer-use): interaccion con interfaces graficas, segun la orientacion declarada del modelo.
- Soporte de agentes y razonamiento encadenado para completar tareas complejas.
- Capacidad de invocar herramientas (tool calling / function calling), inferida de las etiquetas `agent` y del ecosistema de agentes de H Company.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.
- Integracion con llama.cpp y servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`).

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede interpretar capturas de pantalla y decidir acciones sobre la interfaz, lo que permite automatizar flujos repetitivos en aplicaciones de escritorio sin API programatica.
- Navegacion web asistida: con entrada de imagen y texto, puede analizar el estado de una pagina renderizada y generar acciones de clic, escritura o desplazamiento dentro de un agente de navegador.
- Agentes de soporte tecnico guiado: el modelo puede observar la pantalla del usuario y proponer pasos correctivos, combinando vision y razonamiento secuencial.
- Pruebas de regresion de interfaces: integrado en pipelines de CI, puede verificar visualmente el estado de una aplicacion tras un despliegue y detectar regresiones en la UI.
- Extraccion de datos de capturas y documentos: al ser image-text-to-text, puede transcribir y estructurar informacion contenida en imagenes dentro de un flujo automatizado.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (21,17 GB) o IQ4_XS (18,73 GB) permiten ejecutar el modelo en equipos con GPU de consumo alta, manteniendo el procesamiento de imagenes en local por motivos de privacidad.
- Prototipado de agentes con llama.cpp: el servidor compatible con OpenAI que ofrece `llama-server` permite conectar el modelo a frameworks de agentes existentes sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto ninguna medida de divergencia KL, perplejidad ni benchmark de tarea sobre las cuantizaciones, y que no se comparo con otras alternativas del mismo tamano.

## Requisitos de hardware

- VRAM estimada: no medida por el autor. Como referencia orientativa por tamano de archivo, IQ2_S ocupa 10,65 GB, Q4_K_M 21,17 GB y Q8_0 36,90 GB; a estos valores hay que sumar el proyector de vision (0,90 GB) y el espacio de contexto KV.
- GPU recomendadas: no disponible (no se realizo ninguna comprobacion de ejecucion).
- GPU de consumo: las cuantizaciones de menor tamano (IQ2_S a Q3_K_L, entre 10,65 y 18,12 GB) podrian caber en GPU de consumo con 16-24 GB de VRAM, aunque no se ha verificado.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--jinja`), y por extension LM Studio, Ollama u otras aplicaciones GGUF; ninguna verificada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Holo-3.1-35B-A3B (esta publicacion, GGUF) | 34,66 mil millones | no disponible | apache-2.0 | GGUF en este repo (16 cuantizaciones) | Vision-language MoE para computer-use |
| Holo-3.1-35B-A3B (oficial de H Company) | 34,66 mil millones | no disponible | apache-2.0 | GGUF BF16 y Q4_K_M | Fuente de esta cuantizacion; Q4_K_M oficial de 21,30 GB frente a 21,17 GB de este repo |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se identificaron comparaciones en la informacion proporcionada |

## Limitaciones y advertencias

- Calidad no medida: no se ejecuto divergencia KL, perplejidad ni benchmark de tarea sobre ninguna cuantizacion; el autor no reclama mejor calidad que otras compilaciones.
- Memoria y hardware no verificados: no se registro ninguna prueba de ejecucion ni el hardware en el que cabe cada archivo.
- Idiomas: los metadatos del Hub solo declaran ingles, por lo que el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no se documenta en la informacion disponible; el ejemplo de arranque usa 32.768 tokens, pero no se confirma como maximo.
- Alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion.
- Dependencia del proyector de vision: para entrada de imagen es imprescindible descargar el archivo `mmproj` junto al modelo.
- Version de herramienta no registrada: no se anoto la version de llama.cpp utilizada en la cuantizacion, lo que puede afectar a la reproducibilidad.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de H Company.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/barozp/Holo-3.1-35B-A3B-GGUF
- Modelo base (Hugging Face): https://huggingface.co/Hcompany/Holo-3.1-35B-A3B
- GGUF oficial de H Company: https://huggingface.co/Hcompany/Holo-3.1-35B-A3B-GGUF
- Guia de inicio rapido de H Company: https://hub.hcompany.ai/quickstart
- llama.cpp: https://github.com/ggml-org/llama.cpp
