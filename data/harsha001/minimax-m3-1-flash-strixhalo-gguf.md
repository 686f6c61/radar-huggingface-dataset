# Harsha001/MiniMax-M3.1-Flash-StrixHalo-GGUF

## Resumen

MiniMax-M3.1-Flash-StrixHalo-GGUF es una version podada por expertos del modelo MiniMax-M3.1-Flash de MiniMaxAI, preparada por el usuario Harsha001 para que quepa en una maquina AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria compartida. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 313.211.018.421 parametros totales; las cuantizaciones dinamicas mas pequenas de Unsloth (UD-IQ1_M y UD-IQ2_XXS) ocupan 129 GB y 135 GB respectivamente, demasiado para 128 GB, por lo que este repositorio elimina los expertos enrutados menos usados de cada capa MoE sin recuantizar ningun tensor.

El resultado son dos builds de 96,6 GB y 96,8 GB, con 93 y 89 expertos conservados de 128 por capa, que dejan 64K tokens de contexto disponible. El coste en calidad es medible: la perplejidad sube de 52,02 (sin podar) a 61,96 (build E93) y 62,11 (build E89). A cambio, el modelo mantiene un 95,5% en GSM8K (191/200) con decodificacion voraz, lo que indica que el razonamiento basico se conserva pese al recorte.

Es relevante ahora porque permite ejecutar un modelo MoE de mas de 300.000 millones de parametros en hardware de consumo de gama alta con memoria unificada, algo impensable con las cuantizaciones estandar. El repositorio incluye instrucciones para compilar el fork ROCmFPX con backend Vulkan y ejecutar `llama-server` con 64K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expertos enrutados podados |
| Parametros totales | 313.211.018.421 (metadatos del Hub; el recorte elimina expertos enrutados) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K tokens (segun la model card, con `-c 65536`) |
| Tipos de cuantizacion | GGUF: UD-IQ1_M (build E93) y UD-IQ2_XXS (build E89), ambos con poda de expertos |
| Idiomas soportados | no disponible |
| Licencia | minimax-community (etiqueta `license: other`, `license_name: minimax-community`) |
| Formato de pesos | GGUF (3 archivos por build) |
| Tamano del repo | 193,4 GB |
| Tamano por build | 96,6 GB (E93) / 96,8 GB (E89) |
| Modelo base | MiniMaxAI/MiniMax-M3.1-Flash (via unsloth/MiniMax-M3.1-Flash-GGUF) |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base MiniMax-M3.1-Flash es un transformer MoE con 128 expertos enrutados por capa. Este repositorio no reentrena ni recuantiza: parte de los archivos GGUF de Unsloth y elimina los expertos enrutados menos usados en cada capa MoE, junto con sus filas de router. La seleccion de expertos se hace por capa mediante la puntuacion REAP (peso del router multiplicado por el tamano de salida del experto, promediado sobre los tokens que llegan al experto), medida sobre 98.304 tokens de texto y codigo mezclados. Como no hay copia en precision completa, las puntuaciones se midieron sobre el archivo UD-IQ2_XXS de Unsloth. El build de 93 expertos conserva el 88,1% del peso de enrutamiento y el de 89 expertos el 86,0%. Las listas de expertos conservados estan en la carpeta `keep/` del repositorio.

Todos los tensores conservados son identicos byte a byte a los de Unsloth. El modelo es solo texto: el proyector de vision y el modelo borrador especulativo del original no se incluyen ni se probaron. La model card indica que es un modelo de razonamiento (thinking model) y recomienda darle suficientes tokens de salida. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional (tag `conversational`, plantilla de chat con `--jinja`).
- Razonamiento paso a paso: es un modelo de tipo thinking, segun la model card; requiere presupuesto amplio de tokens de salida.
- Razonamiento matematico basico: 95,5% en GSM8K (191/200) con decodificacion voraz.
- Generacion de codigo: el conjunto de evaluacion de perplejidad mezcla texto de Wikipedia en ingles y codigo fuente.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modo thinking sugiere capacidad de razonamiento encadenado, pero no hay datos.
- Vision: no incluida (el proyector de vision del original se excluye).
- Decodificacion especulativa: no incluida (el modelo borrador del original se excluye).

## Casos de uso

- Inferencia local en Strix Halo: ejecutar un MoE de 313.000 millones de parametros en una maquina AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada, usando ROCmFPX con backend Vulkan y `llama-server` con 64K de contexto. Es el caso de uso principal declarado por el autor.
- Razonamiento matematico en local: el 95,5% en GSM8K lo hace adecuado para resolver problemas aritmeticos de varios pasos en entornos sin GPU de datacenter, siempre que se concedan hasta 6144 tokens de salida.
- Asistencia de codigo en local: la perplejidad se midio sobre mezcla de texto y codigo, y el modelo conserva el comportamiento del base en ese dominio; util para autocompletado y explicacion de codigo en un portatil o mini-PC con 128 GB.
- Prototipado de agentes conversacionales: la ventana de 64K y la plantilla de chat con `--jinja` permiten conversaciones multi-turno con contexto largo sin salir del equipo local.
- Evaluacion de tecnicas de poda de expertos: el repositorio documenta la metodologia REAP, las listas `keep/` y las cifras de perplejidad, por lo que sirve como referencia reproducible para investigar compresion de MoE.
- Entornos con requisitos de privacidad: al ejecutarse en una sola maquina sin dependencias de API externa, encaja en escenarios donde los datos no pueden salir de la organizacion.
- Comparacion de backends: util para estudiar diferencias de salida entre Vulkan, CUDA y CPU en modelos MoE podados, dado que el autor documenta discrepancias del 82-83% en el token top entre CUDA y CPU.

## Benchmarks y rendimiento

| Build | GSM8K (primeras 200 preguntas) | Respuestas cortadas | Longitud media de respuesta | Velocidad de prompt (pp512, GB10) |
|---|---|---|---|---|
| UD-IQ1_M-E93 | 191/200 (95,5%) | 0 | 285 tokens | 218 t/s |
| UD-IQ2_XXS-E89 | 191/200 (95,5%) | 2 | 357 tokens | 315 t/s |

| Build | Perplejidad (menor es mejor) | Tamano |
|---|---|---|
| UD-IQ1_M-E93 (recomendado) | 61,96 | 96,6 GB |
| UD-IQ2_XXS-E89 | 62,11 | 96,8 GB |
| Unsloth UD-IQ1_M sin podar (referencia) | 52,02 | 129,4 GB |

Notas metodologicas de la model card: la perplejidad se midio sobre 8 fragmentos de 2048 tokens de texto mixto de Wikipedia en ingles y codigo fuente, en CPU, con el mismo texto para todas las filas. GSM8K se evaluo con `llama-server`, plantilla de chat embebida, decodificacion voraz, hasta 6144 tokens de salida y 4 peticiones en paralelo. Las pruebas se ejecutaron en un NVIDIA DGX Spark (GB10, CUDA), no en Strix Halo. La velocidad de generacion (tg128) fue de unos 12,6 t/s, con otros procesos de CPU en marcha, por lo que es una cota inferior. El autor advierte que no hay puntuacion del modelo sin podar con el mismo setup de GSM8K, y que GSM8K es facil para un modelo de este tamano. Entre backends, CUDA y CPU coinciden solo en el 82-83% de los casos en el token top (divergencia KL media de 0,20 a 0,26) porque el router del modelo podado tiene empates cercanos entre expertos.

## Requisitos de hardware

- VRAM/memoria: alrededor de 100 GiB de memoria de GPU para el build recomendado (96,6 GB de pesos mas margen para contexto y buffers). En Strix Halo hay que ajustar el limite GTT en Linux o la memoria grafica maxima en BIOS/AMD Software en Windows, dejando suficiente RAM al sistema.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, 128 GB de memoria unificada); NVIDIA DGX Spark (GB10) para las pruebas del autor.
- Cabe en GPU de consumo: si, en Strix Halo de 128 GB; no cabe en GPUs de consumo con 24 GB o menos.
- Despliegue: ROCmFPX (fork con backend Vulkan, compilado con `-DGGML_VULKAN=ON`), `llama-server` y `llama-bench`; requiere `-ngl 99 -c 65536 --jinja`. Para perplejidad sobre texto crudo hay que anadir `--override-kv tokenizer.ggml.add_bos_token=bool:true,tokenizer.ggml.bos_token_id=int:200034`.
- Latencia y throughput: 218 t/s de procesamiento de prompt en pp512 y 315 t/s para el build E89 en GB10; generacion tg128 de unos 12,6 t/s (cota inferior, con carga de CPU concurrente). No hay mediciones en Strix Halo; el autor solicita a la comunidad que publique velocidades. Advierte de que la velocidad inicial sera baja porque los kernels de expertos de 1 a 2 bits en Vulkan aun no estan optimizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad / GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-StrixHalo-GGUF (E93) | 313.211.018.421 totales (93/128 expertos por capa) | 64K | 61,96 / 95,5% | minimax-community | Hugging Face, GGUF |
| Unsloth UD-IQ1_M (sin podar) | 313.211.018.421 totales | no disponible | 52,02 / no disponible | minimax-community (base) | Hugging Face, 129,4 GB |
| Unsloth UD-IQ2_XXS (sin podar) | 313.211.018.421 totales | no disponible | no disponible | minimax-community (base) | Hugging Face, 135 GB |
| DeepSeek-V4.1-Flash-1214 (Strix Halo) | no disponible | no disponible | no disponible | no disponible | Hugging Face, ~21 t/s en Strix Halo segun la comunidad |

El autor menciona DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF como alternativa para 128 GB de Strix Halo, con vision y MTP y unos 21 tokens por segundo medidos por la comunidad.

## Limitaciones y advertencias

- Perdida de calidad por la poda: la perplejidad pasa de 52,02 a 61,96 (E93) y 62,11 (E89); el autor lo describe como el precio de caber en 128 GB.
- Solo texto: no incluye proyector de vision ni modelo borrador especulativo; esas capacidades del original no estan disponibles ni se probaron.
- Sensibilidad del router: el modelo podado tiene empates cercanos entre expertos, por lo que CUDA, Vulkan y CPU producen salidas distintas (82-83% de coincidencia en el token top); no esperar salidas identicas entre backends.
- Rendimiento en Vulkan sin optimizar: los kernels de expertos de 1 a 2 bits en Vulkan no estan ajustados, por lo que la velocidad inicial sera baja.
- Requisitos de memoria estrictos: necesita alrededor de 100 GiB de memoria de GPU y 64K de contexto consume parte del margen; cerrar otras aplicaciones de GPU.
- Modelo de razonamiento: necesita presupuesto amplio de tokens de salida; con poco presupuesto puede cortar respuestas (en E89 se cortaron 2 de 200 en GSM8K).
- Datos de rendimiento limitados: las pruebas se hicieron en GB10, no en Strix Halo; no hay mediciones de velocidad en el hardware objetivo ni comparacion del modelo sin podar en GSM8K con el mismo setup.
- Idiomas: no disponibles; no hay informacion sobre cobertura multilingue.
- Licencia: minimax-community (etiqueta `other`); hay que revisar el archivo LICENSE antes de uso comercial. No se detallan restricciones en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- El repositorio cita una correccion del 5 de diciembre en ROCmFPX `main` para el procesamiento lento de prompt; hay que hacer `git pull` y recompilar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/MiniMax-M3.1-Flash-StrixHalo-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Licencia: archivo LICENSE del repositorio (https://huggingface.co/Harsha001/MiniMax-M3.1-Flash-StrixHalo-GGUF/blob/main/LICENSE)
