# kataguru/Deepseek-4.1-SpitTake

## Resumen

Deepseek-4.1-SpitTake es una edicion modificada del modelo oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario kataguru en Hugging Face. Se distribuye como un unico fichero en el formato propietario Basalt y su proposito es reducir el espacio de los expertos enrutados de un MoE de gran tamano (de 269,1 GiB a 72,09 GiB, un 73,2 % menos) sin reentrenar pesos: el proceso es estrictamente 0-SGD, derivado matematicamente de los pesos oficiales. Mantiene los 384 expertos por capa (15.360 en total) y la memoria Engram FP8 sin perdida de 188,83 GiB, ademas de vision, decodificacion especulativa DSpark y un contexto elastico de 1.048.576 tokens (1M).

El objetivo es hacer viable la ejecucion de un MoE frontera en estaciones de trabajo con 64-128 GB de RAM y GPU de consumo, evitando el desbordamiento a SSD. La cuantizacion es mixta por experto en tres niveles (IQ3_XXS, IQ2_XXS e IQ1_M) con anchuras de neurona variables segun la prominencia de cada experto en los dominios de codigo y fines. Los idiomas declarados son ingles y fines, y la licencia es MIT. La libreria de ejecucion es Basalt, con un binario precompilado para Linux x86_64 en arquitectura Blackwell (sm_120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion MLA, expertos enrutados variable-width y memoria Engram FP8 |
| Parametros totales | no disponible (384 expertos por capa, 40 capas) |
| Parametros activos | no disponible; enrutamiento dinamico cum_n_ff con min_k = 6, max_k = 12 |
| Longitud de contexto | 1.048.576 tokens (1M), elastico en FP8 |
| Tipos de cuantizacion | Mixta por experto: IQ3_XXS (3,06 bpw), IQ2_XXS (2,06 bpw) e IQ1_M (1,75 bpw); Engram FP8 sin cuantizar |
| Idiomas soportados | Ingles (en) y fines (fi) |
| Licencia | MIT |
| Formato de pesos | Basalt (fichero unico); runtime Linux x86_64 sm_120 |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un MoE de 384 expertos y 40 capas con pesos MXFP4 en los expertos enrutados y una memoria Engram en FP8 de 188,83 GiB. SpitTake no realiza entrenamiento alguno: es 0-SGD, sin fine-tuning, sin LoRA y sin datos sinteticos. La transformacion consiste en asignar a cada experto una anchura de neurona variable (Kide V2, entre 256 y 2304, redondeada a multiplos de 256 con padding cero matematicamente exacto) segun su prominencia ponderada por dominio, conservando un 49,4 % de las neuronas reales.

Sobre esa base se aplica cuantizacion mixta en tres niveles: los 64 expertos mas usados por capa (66,0 % de aciertos de enrutamiento en fines y 61,9 % en codigo) se mantienen en IQ3_XXS con una anchura media del 91,9 %; los 64 siguientes en IQ2_XXS con anchura media del 76,5 %; y los 256 restantes en IQ1_M con anchura media del 32,0 %, cuantizados con imatrix de Hessiano diagonal. La memoria Engram permanece sin perdida y se lee directamente desde NVMe con O_DIRECT, sin consumir RAM ni VRAM. El enrutamiento dinamico cum_n_ff (theta = 0,40, rho = 0,15, pure_s_ext = true) va incrustado en los metadatos del fichero Basalt, sin variables de entorno. El runtime incorpora ademas decodificacion especulativa DSpark y un guardia anti-bucle de cuatro capas.

## Capacidades

- Generacion de texto, razonamiento y matematicas en modelos de tipo frontera.
- Generacion de codigo con soporte de perfil experto especifico de codigo y fines.
- Multimodalidad de vision con pipeline image-text-to-text.
- Modo de razonamiento con etiquetas think y control de presupuesto de razonamiento.
- Razonamiento de multiples pasos y contexto largo de hasta 1M tokens.
- Capacidades multilingues limitadas a ingles y fines.
- Ejecucion optimizada para GPU Blackwell mediante el runtime Basalt incluido.

## Casos de uso

- Generacion de codigo en produccion: el perfil experto de codigo y las anchuras Kide V2 favorecen tareas de programacion, integrables en pipelines de revision y assistencia.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar repositorios o expedientes extensos en una sola pasada sin trocear.
- Atencion al cliente multilingue (en/fi): conversaciones multi-turno con contexto muy largo y respuestas en los dos idiomas soportados.
- Procesamiento de imagenes y texto: el pipeline image-text-to-text permite extraccion de informacion de capturas, facturas o diagramas acompanados de instrucciones.
- Investigacion en inferencia eficiente: el modelo sirve como referencia para evaluar cuantizacion mixta por experto y enrutamiento dinamico frente a pesos oficiales.
- Despliegue en estaciones de trabajo: con 72,09 GiB de expertos es posible ejecutar en hardware de consumo con desbordamiento minimo a SSD, algo inviable con los 269,1 GiB originales.
- Evaluacion comparativa de motores (Basalt): util para medir throughput, latencia y estabilidad de decodificacion especulativa en arquitecturas Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta edicion de 72 GiB mas alla de las cifras de la edicion companera de 58 GiB (GPQA 86,87 % y MBPP 96,0 %), que no son aplicables directamente a este modelo. Tampoco se proporcionan datos de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: los expertos ocupan 72,09 GiB en total; el reparto por dispositivo depende de la configuracion del runtime.
- Memoria Engram: 188,83 GiB en FP8, leidos desde NVMe con O_DIRECT y sin consumo de RAM ni VRAM.
- GPU recomendadas: arquitectura Blackwell (sm_120) con binario Linux x86_64 precompilado; el modelo base parte de MXFP4, orientado a GPUs de datacenter.
- Configuracion de consumo: la edicion companera de 58 GiB apunta a una RTX 50xx de 16 GB con 64-96 GB de RAM; esta de 72 GiB requiere una estacion de trabajo mas grande (48 GB de VRAM + 128 GB de RAM segun la model card, aunque con desbordamiento a SSD).
- Despliegue: runtime Basalt (`./runtime/basalt-linux-x86_64-sm120 serve`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Expertos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deepseek-4.1-SpitTake (este) | Basalt | 72,09 GiB (384/384) | 1M | MIT | Hugging Face |
| Deepseek-4.1-SpitTake-58Gb | Basalt | edicion reducida (0 % IQ1_M) | 1M | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (oficial) | MXFP4 + FP8 Engram | 269,1 GiB | 1M | no disponible | Hugging Face |
| AdaMix (adaptacion basada en SpitTake) | Basalt | 141,7 GiB | 1M | no disponible | no disponible |

Frente al oficial, SpitTake reduce el espacio de expertos un 73,2 % y frente a AdaMix un 49,1 %, manteniendo el mismo numero de expertos y contexto.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de tipo frontera; el runtime incluye guardias anti-bucle que reducen bucles de razonamiento, no la alucinacion.
- La cuantizacion agresiva en IQ1_M de los expertos menos usados puede degradar tareas poco frecuentes o de idioma minoritario.
- Solo ingles y fines; no se documenta soporte para otros idiomas, incluido el espanol.
- La cuantizacion de Engram a Q4_0 provoca una perdida seria (KL = 0,0509 y -6,32 pp en Top-1), por lo que hacerlo compromete fuertemente la calidad.
- Requiere hardware y runtime especificos (Basalt, Linux x86_64, sm_120); no es compatible con pilas estandar como llama.cpp o vLLM.
- Licencia MIT, sin restriccion comercial conocida, pero los datos del modelo base y su licencia original deben verificarse por separado.
- Tamanos de repo de 571 GB y dependencia de almacenamiento NVMe rapido para Engram.
- Perdida de idioma (CJK bleed) documentada en la edicion companera y no medida en esta edicion.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Deepseek-4.1-SpitTake
- Edicion de 58 GiB: https://huggingface.co/kataguru/Deepseek-4.1-SpitTake-58Gb.basalt
- Paper parte I (Zenodo): https://doi.org/10.5281/zenodo.25297127
- Paper parte II (Zenodo): https://doi.org/10.5281/zenodo.25440775
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Basalt (Linux x86_64 sm_120), diff y SHA256SUM: incluidos en el repositorio.
