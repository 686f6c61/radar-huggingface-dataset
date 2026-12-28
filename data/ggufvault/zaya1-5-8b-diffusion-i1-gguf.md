# ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-i1-GGUF es la version cuantizada en formato GGUF de Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario ggufvault el 15 de diciembre de 2026. Se trata de una conversion para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, generada con cuantizacion ponderada por matriz de importancia (imatrix) y tensor-locking `sota_protect` sobre el modelo original de 9.510 millones de parametros y arquitectura `ZayaForCausalLM`.

El modelo base es un modelo de lenguaje de 8B con nombre de difusion, etiquetado en el Hub con rasgos de mixture-of-experts y speculative decoding, y con una ventana de contexto de 131.072 tokens. La relevancia de esta ficha radica en que permite ejecutar un modelo de 128K de contexto en hardware de consumo mediante cuantizaciones de 4 y 2 bits, algo especialmente util para desarrolladores que quieren probar modelos de contexto extendido sin GPU de datacenter.

La distribucion incluye el fichero de calibracion `imatrix.dat` y emplea la plantilla de chat ChatML con soporte de tool calling y un modo de razonamiento hibrido (etiquetas think) heredado del modelo base. Su licencia es Apache 2.0 y el idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ZayaForCausalLM` (etiquetado como mixture-of-experts y diffusion en los tags del Hub; no se detalla la arquitectura interna en la model card) |
| Parametros totales | 8.840.069.624 segun metadatos del Hub; 9,51B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ2_M (esta edicion i1-GGUF con imatrix); la edicion estandar ofrece Q8_0, Q6_K, Q5_K_M, Q4_K_M en otro repositorio |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con `imatrix.dat` incluido en el repositorio |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `ZayaForCausalLM` y los tags del Hub mencionan `diffusion`, `speculative-decoding` y `mixture-of-experts`, pero no se ofrecen detalles sobre el numero de expertos, la atencion empleada ni la composicion del preentrenamiento del modelo base. La informacion disponible tampoco indica si hubo RLHF, DPO u otra fase de alineamiento posterior.

Lo que si documenta la model card es el proceso de cuantizacion: se aplico cuantizacion ponderada por matriz de importancia (`--chunks 40 --chunk 512`, unos 20.480 tokens de calibracion) usando el corpus `bartowski_v6`, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es cubrir chat multi-turno, function calling, razonamiento matematico y fragmentos de codigo. Esta calibracion multi-dominio es relevante porque las cuantizaciones de 4 y 2 bits preservan mejor el comportamiento en tool calling y matematicas cuando el imatrix incluye ejemplos de esas tareas.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 128K tokens.
- Razonamiento conversacional multi-turno, con plantilla ChatML y modo de pensamiento hibrido (`enable_thinking`, `preserve_thinking` en la plantilla Jinja2; etiquetas think del modelo base).
- Tool calling / function calling: la plantilla embebe las herramientas en un bloque `<tools>` y el modelo emite respuestas en formato `<tool_call>` con `name` y `arguments` en JSON.
- Uso potencial en agentes y encadenamiento multi-paso, apoyado en la ventana de 128K y el soporte de herramientas.
- Cuantizacion IQ2_M de muy baja huella para ejecucion en hardware muy limitado.
- Especificaciones de corner case de sampling no disponibles: la model card no documenta parametros recomendados.

## Casos de uso

- Asistentes conversacionales en local con historiales extensos: los 131.072 tokens de contexto permiten mantener conversaciones o sesiones de lectura de documentos largos sin truncar, y la cuantizacion IQ4_XS mantiene el uso de VRAM dentro de un rango razonable.
- Integracion en aplicaciones de escritorio con Ollama o LM Studio: al existir ficheros GGUF listos para `ollama run` y para carga directa en LM Studio, se puede distribuir un asistente privado sin dependencias de nube.
- Automatizacion con function calling: la plantilla ChatML con bloque `<tools>` y `<tool_call>` permite conectar el modelo a APIs internas (calendario, busqueda, bases de datos) y encadenar llamadas de herramientas.
- Procesamiento de contexto largo en pipeline de documentos: resumir o extraer datos de documentos que superan el contexto habitual de 8K-32K tokens, aprovechando los 128K.
- Prototipado de agentes multi-paso en hardware de consumo: con IQ2_M se puede iterar rapidamente en flujos de agentes con herramientas sin depender de un clúster GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio separa la edicion iMatrix de la edicion estandar de K-quants, lo que permite comparar IQ4_NL frente a Q4_K_M en tareas de codigo y matematicas dentro del mismo modelo.
- Pruebas de razonamiento en local: la calibracion incluye GSM8K, de modo que la cuantizacion esta ajustada para tareas de cadena de pensamiento y evaluaciones matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se detalla el tamano de cada fichero GGUF, pero el repositorio completo ocupa 14,0 GB; con cuantizaciones IQ4_NL e IQ4_XS de 8-9,5B de parametros, la inferencia se situa aproximadamente en el rango de 5-6 GB de memoria para pesos, y en torno a 2,5-3,5 GB con IQ2_M (estimacion orientativa, no confirmada por la model card).
- GPU recomendadas: no aparecen datos especificos en la documentacion; por tamano de cuantizacion, una RTX 4090 o una GPU de 12-24 GB permitiria ejecutar IQ4_* con margen de cache KV, mientras que IQ2_M podria caber en GPUs de 4-8 GB.
- Consumer GPU: si, con IQ2_M e IQ4_XS la mayoria de GPUs consumer modernas de 8 GB o mas pueden cargar el modelo; el contexto de 128K exige mucha mas memoria para la cache KV, por lo que en consumer GPU conviene reducir la longitud efectiva de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; dependen del runtime, del backend y de la cuantizacion seleccionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-i1-GGUF (este) | 8,84B (9,51B segun card) | 131.072 | no disponible | Apache 2.0 | GGUF en HF, Ollama/LM Studio/llama.cpp |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 9,51B | 131.072 | no disponible | Apache 2.0 | pesos originales en HF |
| ggufvault/ZAYA1.5-8B-Diffusion-GGUF (K-quants) | 9,51B | 131.072 | no disponible | Apache 2.0 | GGUF Q4_K_M a Q8_0 |
| Alternativas de otros modelos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo declara exclusivamente ingles; no hay garantia de calidad en castellano ni en otros idiomas, y las cuantizaciones de 2 y 4 bits suelen degradar primero la calidad en idiomas no dominantes.
- Alucinacion: no hay publicados estudios de fiabilidad ni benchmarks que cuantifiquen la tasa de alucinacion; en un modelo de 8B cabe esperar riesgo apreciable en tareas factuales y debe validarse en produccion.
- Cuantizacion agresiva: IQ2_M introduce perdida notable de calidad frente a IQ4_XS o a las K-quants; para tareas de codigo o tool calling se recomienda IQ4_NL o IQ4_XS.
- Cifras contradictorias: los metadatos del Hub indican 8.840.069.624 parametros mientras la card indica 9,51B; conviene verificar antes de dimensionar hardware.
- Arquitectura no documentada en detalle: no hay informacion sobre numero de expertos ni sobre parametros activos; los tags `mixture-of-experts` y `diffusion` no se aclaran en la documentacion.
- Memoria de contexto: aunque el contexto soportado es de 131.072 tokens, la cache KV correspondiente puede exceder la VRAM de GPUs consumer, por lo que en la practica habra que reducir el contexto o usar cuantizacion de cache.
- Licencia Apache 2.0: permite uso comercial sin obligaciones de atribucion fuerte, pero al ser una cuantizacion de terceros conviene revisar la documentacion del modelo base por si el autor original anade terminos adicionales.
- Repositorio de terceros: la cuantizacion la publica ggufvault, no Zyphra; no cuenta con validacion oficial del autor del modelo.

## Enlaces

- Modelo cuantizado: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Fichero de calibracion: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF/resolve/main/imatrix.dat
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Edicion con K-quants: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5 (referenciado en la card como `Bartowski calibration_datav5.txt`)
- Dataset OpenHermes 2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
