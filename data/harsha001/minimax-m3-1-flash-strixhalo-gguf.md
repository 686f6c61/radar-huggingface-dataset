# Harsha001/MiniMax-M3.1-Flash-StrixHalo-GGUF

## Resumen

MiniMax-M3.1-Flash-StrixHalo-GGUF es una cuantizacion comunitaria de MiniMax-M3.1-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por MiniMax, adaptada por el usuario Harsha001 para ejecutarse en un unico equipo AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. El modelo base tiene 313.211.018.421 parametros totales segun los metadatos del Hub; esta version aplica poda de expertos enrutados (expert pruning) sobre los ficheros GGUF de Unsloth para reducir el peso a unos 96,6-96,8 GB, lo que permite encajar el modelo y una ventana de contexto de 64K (unos 8 GB de cache KV) en un presupuesto de memoria GPU de aproximadamente 100 GiB.

La relevancia de esta ficha radica en que los cuants dinamicos mas pequenos de Unsloth (UD-IQ1_M con 129 GB y UD-IQ2_XXS con 135 GB) no caben en los 128 GB de memoria compartida de Strix Halo. Esta build elimina los expertos menos usados de cada capa MoE sin recuantizar los tensores restantes, manteniendo los pesos de Unsloth byte a byte. Es una release de prueba comunitaria: verificada en CPU y en una NVIDIA GB10 con CUDA, pero no ejecutada aun en una GPU Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expertos enrutados; texto unicamente en esta build |
| Parametros totales | 313.211.018.421 (modelo base, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K (recomendado por el autor, ~8 GB de cache KV); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF UD-IQ1_M (poda a 93 de 128 expertos por capa) y UD-IQ2_XXS (poda a 89 de 128 expertos por capa) |
| Idiomas soportados | no disponible |
| Licencia | minimax-community (MiniMax Community License) |
| Formato de pesos | GGUF, dividido en 3 ficheros por build; imatrix |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de MiniMax con 313.211.018.421 parametros totales. La adaptacion de Harsha001 no reentrena ni recuantiza: parte de los ficheros GGUF de `unsloth/MiniMax-M3.1-Flash-GGUF` y elimina los expertos enrutados menos utilizados en cada capa MoE, junto con sus filas de router. La seleccion de expertos se realiza mediante la puntuacion REAP (peso del router multiplicado por el tamano de salida del experto, promediado sobre los tokens que alcanzan ese experto), medida sobre 98.304 tokens de texto y codigo mixtos usando el fichero UD-IQ2_XXS de Unsloth, ya que no existe copia en precision completa en el lado del autor. La build de 93 expertos conserva el 88,1% del peso de enrutamiento y la de 89 expertos el 86,0%; las listas de expertos conservados estan en el directorio `keep/`.

Las innovaciones tecnicas de esta build son la poda selectiva de expertos para encajar en memoria unificada de 128 GB y el uso de kernels de expertos de 1-2 bits en Vulkan mediante el fork ROCmFPX. El modelo base incluye proyector de vision y modelo borrador especulativo, pero ninguno de los dos se incluye ni se ha probado en esta version. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat embebida (soporte `--jinja`).
- Razonamiento de tipo thinking: el autor advierte de que es un modelo con etiquetas think y recomienda asignar suficientes tokens de salida.
- Razonamiento matematico: la build obtiene 191/200 (95,5%) en las primeras 200 preguntas de GSM8K con decodificacion greedy.
- Generacion de codigo: el modelo se ha evaluado con texto mixto de Wikipedia en ingles y codigo fuente, y la puntuacion REAP se midio sobre texto y codigo.
- Capacidades multilingues: no disponible (los idiomas del modelo base no se detallan).
- Vision: no incluida en esta build (el proyector de vision se excluyo).
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Decodificacion especulativa: no incluida en esta build (el modelo borrador se excluyo).

## Casos de uso

- Inferencia local en un equipo Strix Halo con 128 GB de memoria unificada: el modelo cabe con 64K de contexto dentro de un presupuesto de aproximadamente 100 GiB de memoria GPU, lo que permite ejecutar un MoE de 313.000 millones de parametros en hardware de escritorio.
- Razonamiento matematico y resolucion de problemas paso a paso: la build de 93 expertos obtiene 191/200 en GSM8K con 285 tokens de respuesta media, adecuada para tareas de calculo con trazas de razonamiento.
- Asistente de codigo local: el modelo se ha validado con corpus mixtos de texto y codigo fuente y la puntuacion REAP se midio sobre codigo, por lo que es util para generacion y explicacion de codigo en entornos sin conexion.
- Conversacion multi-turno con contexto largo: la ventana de 64K con ~8 GB de cache KV permite mantener conversaciones extensas o procesar documentos largos en una sola sesion.
- Servidor de inferencia compatible con la API de llama-server: el repositorio incluye instrucciones para lanzar `llama-server` con `-ngl 99 -c 65536 --jinja`, lo que facilita integrarlo en aplicaciones locales mediante endpoints compatibles.
- Evaluacion y experimentacion con poda de expertos: las listas `keep/` y los dos niveles de poda (93 y 89 expertos) permiten estudiar el compromiso entre tamano, perplejidad y calidad de razonamiento en modelos MoE.
- Pruebas de rendimiento en Vulkan y ROCm: el fork ROCmFPX y `llama-bench` permiten medir velocidad y memoria en GPU AMD, con la advertencia de que los kernels de 1-2 bits aun no estan optimizados.

## Benchmarks y rendimiento

| Build | GSM8K (primeras 200 preguntas) | Respuestas cortadas | Longitud media de respuesta | Velocidad de prompt (pp512, GB10) |
|---|---|---|---|---|
| UD-IQ1_M-E93 | 191/200 (95,5%) | 0 | 285 tokens | 218 t/s |
| UD-IQ2_XXS-E89 | 191/200 (95,5%) | 2 | 357 tokens | 315 t/s |

| Build | Expertos por capa | Base | Tamano | Perplejidad (menor es mejor) |
|---|---|---|---|---|
| UD-IQ1_M-E93 (recomendada) | 93 de 128 | Unsloth UD-IQ1_M | 96,6 GB | 61,96 |
| UD-IQ2_XXS-E89 | 89 de 128 | Unsloth UD-IQ2_XXS | 96,8 GB | 62,11 |
| UD-IQ1_M sin podar (referencia) | 128 | - | 129,4 GB | 52,02 |

Notas metodologicas: la perplejidad se calcularon sobre 8 fragmentos de 2048 tokens de texto mixto de Wikipedia en ingles y codigo fuente, en CPU y con el mismo texto para todas las filas. GSM8K se ejecuto con `llama-server`, plantilla de chat embebida, decodificacion greedy, hasta 6144 tokens de salida y 4 peticiones en paralelo. Las pruebas se realizaron en una NVIDIA DGX Spark (GB10, CUDA), no en Strix Halo; la velocidad de generacion (tg128) fue de aproximadamente 12,6 t/s con otros procesos de CPU en ejecucion, por lo que debe tratarse como cota inferior. No existe puntuacion del modelo sin podar con la misma configuracion. En el mismo texto, CUDA y CPU coinciden en el token superior solo el 82-83% de las veces (divergencia KL media de 0,20-0,26).

## Requisitos de hardware

- Memoria GPU: aproximadamente 100 GiB para la build de ~97 GB con 64K de contexto (~8 GB de cache KV). En Windows hay que ajustar la memoria grafica maxima en la BIOS o en AMD Software dejando RAM suficiente para el sistema; en Linux hay que elevar el limite GTT.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. Las pruebas del autor se hicieron en NVIDIA DGX Spark (GB10, CUDA).
- GPU de consumo: no cabe en GPU de consumo con VRAM convencional (24 GB o menos); esta disenada para memoria unificada de 128 GB.
- Opciones de despliegue: fork ROCmFPX con backend Vulkan (`-DGGML_VULKAN=ON`), `llama-server`, `llama-bench` y `hf download` para descargar una sola carpeta. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prompt speed de 218 t/s (UD-IQ1_M-E93) y 315 t/s (UD-IQ2_XXS-E89) en GB10 con pp512; generacion de ~12,6 t/s (tg128) como cota inferior. El autor advierte de que la velocidad inicial sera baja porque los kernels de expertos de 1-2 bits en Vulkan no estan optimizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-StrixHalo-GGUF (UD-IQ1_M-E93) | 313.211.018.421 totales (93/128 expertos por capa) | 64K recomendado | Perplejidad 61,96; GSM8K 95,5% | minimax-community | Hugging Face (Harsha001) |
| Unsloth UD-IQ1_M (sin podar) | 313.211.018.421 totales (128/128 expertos) | no disponible | Perplejidad 52,02 | minimax-community | Hugging Face (unsloth) |
| Unsloth UD-IQ2_XXS (sin podar) | 313.211.018.421 totales (128/128 expertos) | no disponible | no disponible | minimax-community | Hugging Face (unsloth) |
| DeepSeek-V4.1-Flash-1214 for Strix Halo (128 GB) | no disponible | no disponible | no disponible | no disponible | Hugging Face (Harsha001), mencionado en la model card |

La comparativa se limita a variantes del mismo modelo base y a otra build del mismo autor; no hay datos de modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de prueba comunitaria: verificada en CPU y en NVIDIA GB10 con CUDA, pero no ejecutada aun en una GPU Strix Halo; el autor solicita informes de velocidad, memoria y calidad en la pestana Community.
- Perdida de calidad por la poda: la perplejidad pasa de 52,02 (sin podar) a 61,96 (UD-IQ1_M-E93) y 62,11 (UD-IQ2_XXS-E89), un coste claro por encajar en 128 GB.
- Sin comparacion directa en tareas dificiles: no hay puntuacion del modelo sin podar con la misma configuracion de GSM8K; el autor indica que GSM8K es facil para un modelo de este tamano y solo demuestra que las builds podadas siguen razonando correctamente.
- Diferencias entre backends: CUDA y CPU coinciden en el token superior solo el 82-83% de las veces (KL media 0,20-0,26); el router del modelo podado presenta empates cercanos entre expertos, por lo que no debe esperarse la misma salida en Vulkan, CUDA y CPU.
- Modelo de tipo thinking: requiere asignar suficientes tokens de salida; con presupuestos cortos puede truncar respuestas (2 respuestas cortadas en la build E89).
- Solo texto: no incluye proyector de vision ni modelo borrador especulativo, y no se han probado.
- Rendimiento inicial bajo: los kernels de expertos de 1-2 bits en Vulkan no estan optimizados.
- Licencia: MiniMax Community License, con condiciones de uso comunitario; revisar el fichero LICENSE antes de uso comercial.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- El tamano que muestra Hugging Face en la pagina suma ambas builds; solo se descarga una carpeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/MiniMax-M3.1-Flash-StrixHalo-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- GGUF de Unsloth: https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Encuesta de cuantizacion: https://hv3002.github.io/ROCmFPX/
- Build relacionada del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
