# Lucasgitguy-co/LvW-Dictate-1.5B-MLX-4bit

## Resumen

LvW-Dictate-1.5B-MLX-4bit es una cuantizacion en 4 bits del modelo LvW-Dictate-1.5B, publicada por el usuario Lucasgitguy-co en Hugging Face. Se trata de una conversion realizada con `mlx_lm.convert`, la herramienta oficial de Apple MLX, y distribuida en formato MLX para su ejecucion eficiente en hardware Apple Silicon. El modelo base es un transformer tipo Llama de aproximadamente 1.080 millones de parametros reales (1.078.285.824 segun los safetensors), lo que lo situa en la gama de modelos pequenos orientados a tareas de dictado y transcripcion de voz, a juzgar por su nombre.

Su relevancia actual radica en dos factores: por un lado, permite ejecutar un modelo de 1.5B en equipos de consumo con GPU integrada de Apple (el smoke test reporta 0,767 GB de memoria pico y 176 tok/s de generacion en un M4 de 16 GB); por otro, el autor publica una evaluacion rigurosa de la degradacion por cuantizacion mediante divergencia KL frente al modelo BF16, algo poco habitual en repositorios de cuantizacion de modelos pequenos. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos derivados.

El modelo esta pensado para escenarios de inferencia local en macOS, donde el backend MLX ofrece mejor rendimiento que las alternativas en CPU. No obstante, la cuantizacion a 4 bits introduce una degradacion medible (KLD medio de 0,2803 frente a 0,0030 del 8 bits), lo que condiciona su uso en tareas que requieran alta fidelidad respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (inferido de los tags `llama` y del modelo base) |
| Parametros totales | 1.078.285.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base dispone de variantes MLX 8 bits, GGUF y OpenVINO int8/int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo base LvW-Dictate-1.5B es un transformer de tipo Llama con aproximadamente 1.080 millones de parametros, segun los pesos publicados. La model card de esta variante cuantizada no detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; unicamente remite a la carpeta `training/` del repositorio base para explicar como se entreno y como reentrenarlo. Tampoco se especifica el numero de tokens de entrenamiento ni la ventana de contexto nativa.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion y su evaluacion. La conversion se realizo con `mlx_lm.convert` y el autor publica un conjunto de calibracion (`calibration/`) con un fichero de validacion (`heldout.txt`) sobre el que mide la divergencia KL respecto al modelo BF16, siguiendo la metodologia de `llama-perplexity` para GGUF: 32 fragmentos de 512 tokens, puntuando la segunda mitad de cada uno (8.160 tokens en total). Ademas, el autor mantiene herramientas propias (`lvw-calibrate`, `lvw-clone`) para generar cuantizaciones dinamicas y reproducir los benchmarks.

## Capacidades

- Generacion de texto autoregresiva con un modelo de 1,5B parametros, adecuado para tareas de lenguaje natural de complejidad baja o media.
- El nombre del modelo ("Dictate") sugiere un entrenamiento orientado a tareas de dictado o transcripcion, aunque la model card no documenta explicitamente capacidades de voz; no disponible la confirmacion de entrada o salida de audio.
- Inferencia local en Apple Silicon mediante la libreria MLX, con soporte de generacion greedy y muestreo estandar.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues no documentadas; el smoke test se realiza en ingles.
- No se documentan modos especiales (thinking mode, vision, audio) en la model card.

## Casos de uso

- Dictado y transcripcion asistida en local: si el modelo base esta entrenado para tareas de dictado, esta variante permite ejecutarlo en un Mac sin conexion a internet, con 0,767 GB de memoria pico y mas de 170 tok/s de generacion en un M4 de 16 GB, lo que lo hace viable para procesar audio transcrito en tiempo casi real.
- Prototipado rapido en macOS: desarrolladores que quieran validar un pipeline de generacion de texto en un portatil Apple pueden usar este modelo con `mlx_lm.generate` sin necesidad de GPU dedicada ni servicios en la nube.
- Aplicaciones de escritorio con privacidad por diseno: al ejecutarse integramente en el dispositivo, el modelo es adecuado para herramientas de correccion, resumen o reescritura de texto donde los datos no deben salir del equipo del usuario.
- Educacion e investigacion: su tamano reducido y su licencia Apache 2.0 lo hacen util para experimentar con cuantizacion, medir degradacion (KLD) y comparar backends (MLX frente a OpenVINO o llama.cpp) en trabajos academicos o docentes.
- Generacion de texto de bajo coste en produccion ligera: para tareas de clasificacion, extraccion de entidades o generacion de respuestas cortas en un servicio macOS, el modelo ofrece 125 tok/s en 4 bits con un consumo de memoria inferior a 1 GB.
- Base para fine-tuning local: la carpeta `training/` del repositorio base documenta como reentrenar el modelo, de modo que equipos pequenos pueden adaptarlo a dominios especificos (legal, medico, atencion al cliente) sin infraestructura de GPU dedicada.
- Evaluacion de cuantizaciones: el conjunto de calibracion y los scripts publicados permiten reproducir la comparativa entre MLX 8 bits, MLX 4 bits, OpenVINO int8/int4 y GGUF Q4_K_M, util para ingenieros que necesiten elegir el formato optimo para su despliegue.

## Benchmarks y rendimiento

La model card publica una comparativa de divergencia KL frente al modelo BF16 sobre el texto de validacion del autor (8.160 tokens puntuados) y velocidad de generacion en un Apple M4 con 16 GB:

| Variante | KLD medio | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8 bits | 0,0030 | 0,015 | 96,9% | 75,0 |
| MLX 4 bits (este repo) | 0,2803 | 1,640 | 72,3% | 125,1 |
| OpenVINO int8 (CPU) | 0,0076 | 0,036 | 94,6% | 30,5 |
| OpenVINO int4 (CPU) | 0,1377 | 0,806 | 80,7% | 21,0 |
| GGUF Q4_K_M (referencia) | 0,1144 | no disponible | no disponible | no disponible |
| GGUF Q4_K_M dinamico (referencia) | 0,0221 | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de calidad es la divergencia KL y la coincidencia del token mas probable frente al modelo BF16.

## Requisitos de hardware

- VRAM estimada: 0,767 GB de memoria pico durante la generacion en el smoke test (modelo de 0,6 GB en disco). En la practica, menos de 1 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con backend MLX en la GPU. El benchmark se realizo en un M4 de 16 GB.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada. No esta pensado para GPUs NVIDIA o AMD, ya que el formato es MLX.
- Opciones de despliegue: `mlx_lm` (libreria oficial de Apple MLX), `mlx_lm.generate` para CLI y `mlx_lm.server` para servir el modelo por HTTP. Para otros backends existen las variantes GGUF (llama.cpp, Ollama) y OpenVINO del mismo modelo base.
- Latencia y throughput: 125,1 tok/s en generacion (128 tokens nuevos, greedy, M4 de 16 GB); 40,8 tok/s en procesamiento de prompt segun el smoke test. El modelo 8 bits baja a 75,0 tok/s; OpenVINO int8 en CPU rinde 30,5 tok/s e int4 21,0 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Dictate-1.5B MLX 4 bits (este) | 1,08B | no disponible | 0,2803 | Apache 2.0 | MLX, safetensors |
| LvW-Dictate-1.5B MLX 8 bits | 1,08B | no disponible | 0,0030 | Apache 2.0 | MLX, safetensors |
| LvW-Dictate-1.5B GGUF Q4_K_M dinamico | 1,08B | no disponible | 0,0221 | Apache 2.0 | GGUF (llama.cpp, Ollama) |
| LvW-Dictate-1.5B OpenVINO int8 | 1,08B | no disponible | 0,0076 | Apache 2.0 | OpenVINO (CPU) |

No se dispone de informacion sobre modelos comparables de otros autores (por ejemplo, Qwen2.5-1.5B o Llama-3.2-1B en sus variantes MLX) dentro de la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base. En terminos de calidad por bit, el GGUF dinamico y el OpenVINO int8 superan claramente al MLX 4 bits en KLD, aunque a costa de menor velocidad en el caso de OpenVINO.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion notable: KLD medio de 0,2803 y coincidencia del token top del 72,3% frente al BF16, muy por encima del 0,0030 del MLX 8 bits. Para tareas sensibles a la fidelidad, se recomienda la variante de 8 bits o el GGUF dinamico.
- Riesgo de alucinacion: al ser un modelo de 1,5B, su capacidad de razonamiento y su fiabilidad factual son limitadas; no se han publicado evaluaciones de alucinacion.
- Sesgos conocidos: no documentados en la model card; al no detallarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, raza o idioma.
- Limitaciones de contexto e idioma: la longitud de contexto no esta especificada y no se documentan los idiomas soportados; el unico ejemplo publicado esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero conviene verificar la licencia del modelo base y de los datos de calibracion incluidos en el repositorio.
- Dependencia de hardware Apple: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; en otros entornos hay que recurrir a las variantes GGUF u OpenVINO.
- Madurez del proyecto: el repositorio tiene 46 descargas y 0 likes en el momento de la consulta, y el autor es un particular, no una organizacion consolidada; conviene tratar la documentacion y el soporte como propios de un proyecto personal.
- Fecha de creacion futura (2026-12-06) segun los metadatos de Hugging Face, lo que puede indicar un error de reloj o una publicacion programada; no afecta al contenido pero si a la trazabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
