# beileng/rewrite4-flash-in-brpo-q4km

## Resumen

rewrite4-flash-in-brpo-q4km es un modelo derivado de Qwen/Qwen4-35B-A3B, afinado mediante aprendizaje por refuerzo (metodo denominado BRPO, con variante DivPO) por el autor beileng para una tarea muy concreta: la reescritura de novelas web y textos de rol en chino para eliminar el llamado "estilo de IA" (de-AI rewriting), no la generacion creativa desde cero ni la continuacion. Se trata de un checkpoint intermedio del entrenamiento online por refuerzo (marca "Wave 29"), empaquetado en GGUF con cuantizacion Q4_K_M y un fichero de importancia imatrix calculado sobre trayectorias reales de la misma distribucion.

Sobre el modelo base, Qwen4-35B-A3B, no hay informacion detallada en la ficha; los metadatos del Hub indican 56.376.690.560 parametros almacenados en el repo y la etiqueta MoE, con arquitectura identificada como `qwen4exp` en llama.cpp. El repo pesa 33,9 GB y declara el tag `q4_k_m`.

Su relevancia practica está en la especializacion: frente a los checkpoints SFT previos, el autor afirma reducciones superiores a la mitad en errores logicos y de persona gramatical, ademas de mayor eficacia eliminando cliches y una mejora en eficiencia de razonamiento. El modelo esta destinado explicitamente a investigacion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE sobre `qwen4exp` (requiere llama.cpp mainline con soporte `qwen4exp`); incluye capa MTP de decodificacion especulativa y tabla PLE (`per_layer_token_embd`) |
| Parametros totales | 35B en el nombre del modelo; 56.376.690.560 parametros en metadatos del Hub; incluye 20,5B en la tabla PLE |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo base) |
| Longitud de contexto | Recomendado >= 14336 tokens; valor recomendado 16384 |
| Tipos de cuantizacion | Q4_K_M (este repo); Q3_K_M, MLX 4-bit y NVFP4 en otros repositorios de la serie; tabla PLE cuantizada a IQ4_NL |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0, con la advertencia de que los terminos especificos se rigen por la normativa oficial de Qwen |
| Formato de pesos | GGUF (orientado a llama.cpp); tambien hay BF16 en otro repositorio de la serie |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con aproximadamente 3B parametros activos, e incorpora dos elementos particulares que condicionan el despliegue. El primero es una tabla de embedding por capa basada en PLE (`per_layer_token_embd`) de unos 20,5B parametros, almacenada en IQ4_NL y de aproximadamente 11,5 GiB: se consulta de forma dispersa y no entra en el calculo matricial denso, por lo que puede residir en memoria de sistema sin penalizar apenas el rendimiento. El segundo es una capa nativa MTP (Multi-Token Prediction) que actua como decodificacion especulativa. La cuantizacion Q4_K_M se ha generado usando la matriz de importancia `imatrix_w29.dat`, calculada sobre trayectorias reales del checkpoint Wave 29, en lugar de un dataset heuristico generico.

El post-entrenamiento combina SFT y un entrenamiento online por refuerzo con dos variantes que el autor etiqueta como BRPO y divpo. El alineamiento se ha realizado integramente a `temperature = 0.85` y `min_p = 0.08`, de modo que la distribucion de inferencia recomendada coincide con la de entrenamiento. La model card afirma que, respecto al checkpoint SFT, el checkpoint de refuerzo reduce a menos de la mitad los errores logicos y de persona gramatical, mejora de forma apreciable la eliminacion de formulismos y aumenta la eficiencia del razonamiento. No se informa del numero de tokens de entrenamiento ni de la composicion del dataset.

## Capacidades

- Reescritura de texto en chino orientada a eliminar el estilo de IA en novelas web, ficcion y textos de rol, respetando marca de genero, nombre y registro de los personajes.
- Flujo de inferencia parametrizado: una unica funcion `user` de llama.cpp, sin rol de sistema, concatenando `INSTRUCTION.txt` y el texto con puntuaciones por frase generadas por `jevnovel3 0.8B` (`beileng/jev-novel-3-0.8b-fp8`).
- Separacion de la cadena de razonamiento del texto final y modo de pensamiento extenso, con limite de generacion por defecto de 10240 tokens para evitar truncamientos.
- Capacidad de llamada por API HTTP compatible con el servidor de llama.cpp, con soporte de endpoints propios de herramientas del backend de rewrite.
- No esta pensado para creacion desde cero, continuacion ni generacion creativa libre.
- Capacidades multimodales, de audio, de uso de herramientas generico o de agentes: no disponibles en la informacion recogida.
- Multilinguismo: solo chino.

## Casos de uso

- Procesado por lotes de novelas web: tomar capitulos originales anotados por `jevnovel3` y reescribirlos con la plantilla `INSTRUCTION.txt` para eliminar formulismos tipicos de modelos LLM, manteniendo nombres y persona de los personajes.
- Mejora de dialogos en juegos de rol de texto: el backend `github.com/bei-leng/rewrite` puede conectarse a SillyTavern para reescribir respuestas de personajes antes de mostrarlas al usuario, ayudando a evitar el "tono de IA".
- Revision editorial semiautomatica: evaluar frases con marcadores de "IA" y cargar solo los fragmentos afectados, generando una propuesta de reescritura con contexto suficiente (la ventana sugerida de 14336-16384 tokens cubre capitulos completos).
- Servicio API de reescritura: el backend expone un puerto HTTP que permite integrar la reescritura en un CMS, un foro o una herramienta interna de correccion sin reentrenar.
- Entrenamiento posterior en investigacion: partir del BF16 publicado y reentrenar con datos propios o investigar el efecto de distintas politicas de RL sobre la coherencia, gracias a la disponibilidad de checkpoints de la serie.
- Investigacion academica sobre "estilo de IA" en chino: el checkpoint Wave 29 y la comparativa de `EXAMPLES.md` permiten medir la percepcion de naturalidad en tareas de reescritura.
- Despliegue en estaciones de trabajo con 24 GiB de VRAM: la estrategia de descargar la PLE a CPU permite ejecutar el modelo en RTX 3090/4090 o L40S sin incurrir en el coste total de memoria.

## Benchmarks y rendimiento

En la informacion disponible no se publican puntuaciones numericas de benchmarks generales (MMLU, HumanEval, GSM8K, etc.). La model card solo aporta las afirmaciones cualitativas del autor: reduccion de errores logicos y de persona de mas de la mitad respecto al SFT, mayor eliminacion de cliches y mayor eficiencia del razonamiento. Se remite a `TECHNICAL_REPORT.md` y `EXAMPLES.md` del repositorio para los datos experimentales completos; no obstante, esos numeros no aparecen en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: el autor indica aproximadamente 19,5 GiB para el nucleo MoE + atencion en GPU; la tabla PLE de unos 11,5 GiB puede quedar en CPU (`-ot "per_layer_token_embd=CPU"`). El volumen total del repositorio es 33,9 GB y la ejecucion completa con PLE requiere 48 GiB o mas de VRAM.
- GPU recomendadas: 24 GiB (RTX 3090, RTX 4090, RTX A5000, L4, L40S) en despliegue parcial; A100 80GB, H100 80GB o L40S 48GB para carga completa.
- GPU de consumidor: si cabe en 24 GiB con la PLE en memoria de sistema; tambien hay una variante Q3_K_M orientada a 16 GiB en la serie.
- Opciones de despliegue: `llama.cpp` mainline con soporte `qwen4exp` (`llama-server`), reproduciendo los flags del autor (`-ngl 99 -ot "per_layer_token_embd=CPU" -c 16384 --temp 0.85 --min-p 0.08 --top-p 1.0 --top-k 0 --repeat-penalty 1.0`). Tambien existe version MLX 4-bit para Apple Silicon y un backend de rewrite que ofrece API HTTP propia.
- Latencia y rendimiento: no disponibles en la informacion recogida; el autor habla de "velocidad completa" con la PLE en CPU en tarjetas de 24 GiB, pero no aporta valores de throughput ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash-in-brpo-q4km (este) | 35B MoE (3B activos), ~56,4B con PLE | 14336-16384 recomendados | Reescritura en chino para eliminar estilo IA | Apache-2.0 (condicionado por la licencia de Qwen) | GGUF Q4_K_M, Q3_K_M, BF16, MLX 4-bit, NVFP4 |
| rewrite4-flash SFT (version anterior) | Mismo base | Similar | Mismo proposito sin RL | Apache-2.0 | En repositorios de la serie (no detallados) |
| Qwen4-35B-A3B (modelo base) | 35B MoE (A3B) | No disponible | Generacion de proposito general | Licencia de Qwen | Hugging Face |
| Resto de checkpoints Wave (BRPO) | Mismo base | Similar | Variantes del mismo RL | Apache-2.0 | Coleccion `beileng/rewrite4-flashbrpo-...` |

No hay datos comparativos de rendimiento entre estas opciones en la informacion facilitada. En la misma categoria (reescritura especifica para chino) no se han encontrado otros modelos de referencia.

## Limitaciones y advertencias

- Modelo restringido al chino: no se ha validado el rendimiento en castellano, ingles ni otros idiomas; el autor solo declara `zh` en la metadata.
- Pensado exclusivamente para reescritura con una plantilla especifica (`INSTRUCTION.txt`): su uso como modelo conversacional o generador general esta fuera de su distribucion de entrenamiento y puede degradarse notablemente.
- Sensibilidad a los parametros de muestreo: si se sube la temperatura pueden aparecer errores de persona gramatical y regresiones hacia cliches previos; el autor recomienda insistir en `temperature = 0.85`, `min_p = 0.08`, `top_p = 1.0`, `top_k = 0` y sin penalizacion por repeticion.
- Checkpoint intermedio: es un estado de entrenamiento (Wave 29) y no una version final, por lo que puede presentar inestabilidades residuales.
- Riesgo de alucinacion y de introducir cambios no previstos en textos largos; se recomienda evaluar manualmente muestras antes de produccion.
- Licencia: el autor afirma Apache-2.0 para los pesos, pero remite a la normativa oficial de Qwen como referencia; hay que revisarla antes de uso comercial. La model card, ademas, pide explicitamente no usar el modelo para fines ilegales.
- Requiere versiones muy recientes de `llama.cpp` con soporte de `qwen4exp`; versiones antiguas no cargaran el modelo o lo haran incorrectamente.
- El modelo no esta concebido como servicio multi-tenant de proposito general: la configuracion recomendada es una instancia `llama-server` por instancia de modelo, con la PLE en CPU o GPU segun la VRAM disponible.

## Enlaces

- Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Repositorio BF16 (para reentrenamiento y cuantizacion): https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16
- Version MLX 4-bit (Apple Silicon): https://huggingface.co/beileng/rewrite4-flash-in-brpo-mlx-4bit
- Version NVFP4 (alta concurrencia): https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Version GGUF Q3_K_M (16 GiB): https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Coleccion de checkpoints Wave: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Informe tecnico: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km/blob/main/TECHNICAL_REPORT.md
- Ejemplos de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km/blob/main/EXAMPLES.md
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de puntuacion por frase: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
