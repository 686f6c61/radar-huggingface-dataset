# Lanilen/Qwen3.8-Flash-Next-Expert-Predictor

## Resumen

Qwen3.8-Flash-Next-Expert-Predictor no es un modelo de lenguaje, sino un fichero auxiliar de 47,5 MiB (float32) desarrollado por Lanilen para el motor de inferencia llama.cpp en su fork Polaris. Su funcion es predecir, a partir del estado oculto y de mapas de conteo de selecciones previas, que expertos de la arquitectura MoE de Qwen3.8-Flash-Next se van a activar en los proximos 128 y 512 tokens, de modo que la cache "hot spare" pueda precargar en VRAM los expertos mas probables.

El modelo objetivo, Qwen3.8-Flash-Next (arquitectura `qwen4exp`), tiene 48 capas y 512 expertos enrutados con 10 activos por token. Cuando la GPU no puede alojar todos los expertos, el fork los mantiene en RAM del sistema y calcula en CPU los que faltan en VRAM; cada fallo de cache cuesta tiempo de CPU. El predictor reduce esos fallos ordenando los expertos por frecuencia esperada de uso en lugar de por frecuencia reciente.

Es relevante porque permite ejecutar modelos MoE de gran tamano en GPUs de gama profesional (por ejemplo, una Radeon AI PRO R9700 de 32 GB) con una fraccion de los expertos en VRAM, a cambio de una latencia de prediccion de 3,2 ms en GPU. La version 4 (2026-12-03) usa la arquitectura `moe_predictor.version 2` y solo funciona con builds del fork Polaris posteriores a esa fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas (768 → 128, GELU) con una cabeza por horizonte; `moe_predictor.version 2` |
| Parametros totales | no disponible (47,5 MiB en float32 para el predictor principal; 36,4 MiB para el predictor de inicio opcional) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo objetivo; el ejemplo de uso emplea `-c 65536`) |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF con `general.architecture = moe-predictor` (version 2), extension `.moepred` |

## Arquitectura y entrenamiento

El predictor lee tres grupos de entradas: el estado oculto del modelo en el token mas reciente (media de los flujos de hyper-connection que entran en las capas 16 y 32, 2 × 2560 floats); nueve mapas de conteo de selecciones acumuladas (decaimiento con semividas 64 y 512, conversacion, prompt del turno actual, respuesta anterior, respuesta en curso completa y con semividas 32 y 8, y un prior fijo), representados en base dual (`log(p + 1e-4)` y `sqrt(p)`); y estadisticas resumen de esos mapas (masa logaritmica de tokens, flags de no vacio, entropia normalizada por mapa y 8 solapamientos de Bhattacharyya por pares), ademas de una proyeccion compartida de rango 64 sobre `[live64, turn, prev_answer, answer8]` y 13 cubos de posicion (0 a 1024 tokens).

La salida son logits por capa y experto: un sesgo, pesos dinamicos condicionados por la entrada `(w[b] + dw(z))` sobre los 18 canales de conteo en base dual y una proyeccion de rango 128 de la salida del MLP. Un softmax sobre los 512 expertos de cada capa produce la prediccion. El predictor se ejecuta cada 16 tokens generados y al inicio de cada respuesta. Se entreno sobre el enrutamiento de la cuantizacion `UD-Q4_K_XL` de `unsloth/Qwen3.8-Flash-Next-GGUF` y se verifico sobre `UD-Q6_K_XL`. El predictor de inicio opcional alcanza un 85,2 % offline frente al 84,5 % de la version 3.

## Capacidades

- Prediccion de enrutamiento de expertos por capa para horizontes de 128 y 512 tokens.
- Estimacion de frecuencia esperada de seleccion de cada uno de los 512 expertos en cada una de las 48 capas.
- Funcionamiento en GPU (3,2 ms por prediccion) o en CPU (3,8 ms en un 14600KF, 5,2 ms en un Threadripper 1920X).
- Predictor de inicio opcional que predice a partir del texto del turno y los conteos previos antes de ejecutar el prompt.
- Integracion con el modo `hot-spare` del fork Polaris de llama.cpp mediante `--moe-cache-predictor`.
- No genera texto, no admite chat, no se puede fusionar ni afinar, y no funciona con llama.cpp upstream, Ollama, LM Studio ni con otros modelos Qwen MoE.

## Casos de uso

- Inferencia de Qwen3.8-Flash-Next en GPU con VRAM limitada: el predictor permite que la cache hot spare precargue los expertos mas probables para los proximos 128 y 512 tokens, reduciendo los fallos de cache que se calculan en CPU.
- Despliegue en estaciones de trabajo con GPU profesional de 32 GB (por ejemplo, Radeon AI PRO R9700) y CPU multinucleo: el ejemplo de la model card usa `--moe-cache-mib 20900` y `--moe-cache-budget 10` con `UD-Q4_K_XL`, y `--moe-cache-budget 20` con `UD-Q6_K_XL`.
- Servicio de un unico usuario o conversacion (`-np 1`) con contexto de 65 536 tokens: el predictor se ejecuta cada 16 tokens y al inicio de cada respuesta, por lo que el coste de prediccion es despreciable frente a la generacion.
- Ajuste de presupuesto de VRAM en produccion: variando `--moe-cache-budget` y `--moe-cache-mib` se tradea memoria de GPU por tasa de acierto de cache, y el predictor mejora la ordenacion frente a la frecuencia reciente.
- Evaluacion comparativa de estrategias de offloading: los vectores de prueba `checks/pred-v4.vec` y `checks/start-v4.vec` permiten validar que la implementacion en C++ reproduce las salidas de los modelos PyTorch originales.
- Experimentacion con decodificacion especulativa: el ejemplo de la model card combina el predictor con `--spec-type draft-mtp` y un modelo borrador `mtp-Qwen3.8-Flash-Next-Q8_0.gguf` en la misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son los tiempos de prediccion (3,2 ms en GPU, 3,8 ms en CPU 14600KF, 5,2 ms en CPU Threadripper 1920X) y la tasa de acierto offline del predictor de inicio (85,2 % en la version 4 frente a 84,5 % en la version 3).

## Requisitos de hardware

- VRAM del predictor: 47,5 MiB para el predictor principal y 36,4 MiB para el de inicio, ambos en float32; se puede ejecutar en GPU (`--moe-cache-predictor-device`) o en CPU (4 hilos por defecto, configurable con `LLAMA_MOE_PREDICTOR_THREADS`).
- VRAM del modelo objetivo: depende de la cuantizacion y del presupuesto de cache; el ejemplo de la model card reserva 20 900 MiB (`--moe-cache-mib 20900`) en una GPU de 32 GB.
- GPU recomendadas: el ejemplo validado usa una AMD Radeon AI PRO R9700 (32 GB) con backend Vulkan; no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el modelo objetivo con 512 expertos y 48 capas no cabe completo en GPUs de consumo, y el predictor solo ocupa decenas de MiB.
- Opciones de despliegue: exclusivamente el fork Polaris de llama.cpp (rama `polaris`, build del 2026-12-03 o posterior) mediante `llama-server` con `--moe-cache-mode hot-spare`, `--moe-cache-predictor` y, opcionalmente, `--moe-cache-predictor-start`. No funciona con llama.cpp upstream, Ollama, LM Studio ni TGI.
- Latencia y throughput: la prediccion cuesta 3,2 ms en GPU; no se han publicado cifras de throughput de generacion.

## Comparativa con modelos similares

No disponible. No se conocen predictores de enrutamiento de expertos comparables en la informacion proporcionada. Como referencia, la version 3 del mismo predictor queda en el historial del repositorio y el predictor de inicio de la version 4 mejora su tasa de acierto offline (85,2 % frente a 84,5 %).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no se puede ejecutar por si solo, ni chatear, fusionar o afinar con el.
- Solo funciona con el fork Polaris de llama.cpp (rama `polaris`, build del 2026-12-03 o posterior) y con el modelo Qwen3.8-Flash-Next; no funciona con otros modelos Qwen MoE.
- Los ficheros de version 2 son rechazados por builds anteriores del fork; la version 3 permanece en el historial del repositorio.
- Asume una conversacion a la vez (`-np 1`); el comportamiento con peticiones concurrentes no esta documentado.
- El predictor de inicio opcional midio tiempos peores en la R9700 segun la documentacion del fork, por lo que se recomienda omitirlo salvo que se mida una ganancia.
- La licencia MIT cubre el predictor, pero el uso del modelo objetivo Qwen3.8-Flash-Next depende de su propia licencia, no disponible en la informacion proporcionada.
- No hay datos publicados de sesgos, alucinacion ni idiomas, al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/Lanilen/Qwen3.8-Flash-Next-Expert-Predictor
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizaciones GGUF del modelo objetivo: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Fork Polaris de llama.cpp: https://github.com/Lanilen/llama.cpp (rama `polaris`)
- Documentacion del predictor en el fork: https://github.com/Lanilen/llama.cpp/blob/polaris/docs/moe-predictor.md
- Implementacion del formato y contrato: https://github.com/Lanilen/llama.cpp/blob/polaris/src/llama-moe-predictor.cpp
- Configuracion de entornos de prueba: https://github.com/Lanilen/llama.cpp/blob/polaris/FORK.md#setups
