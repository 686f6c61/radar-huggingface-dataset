# hotic/Qwen4-35B-A3B-Beryl-Overthink-Probe

## Resumen

`hotic/Qwen4-35B-A3B-Beryl-Overthink-Probe` no es un modelo de lenguaje en sentido estricto, sino un sidecar de 48,2 KiB en formato Beryl `.bga` (`BOP1`) que se acopla en tiempo de ejecucion a los pesos originales de `Qwen/Qwen4-35B-A3B` para detectar bucles de razonamiento circular durante la generacion dentro de bloques think y aplicar un sesgo creciente al logit de cierre de dicho bloque. Lo desarrolla el usuario hotic y se publica bajo licencia Apache 2.0.

El artefacto resuelve un problema concreto de los modelos con modo de razonamiento extendido: el sobrepensamiento (overthinking), es decir, cadenas de pensamiento que se alargan sin mejorar la respuesta final y que disparan el coste de inferencia. La propuesta es un probe de solo lectura que monitoriza las salidas de 6 subcapas de atencion y, cuando detecta un patron circular sostenido, empuja suavemente el modelo a cerrar el bloque think.

Su relevancia practica es que no modifica pesos, no reescribe el estado oculto ni toca la cache KV, y las peticiones sin modo think pasan sin alteracion alguna (`0-ULP`). Ademas es portable entre formatos de cuantizacion (`BF16`, `FP8`, `NVFP4`, `AWQ`, `GGUF`, `MLX`), porque engancha la salida del residual stream (40 capas x 2048 dimensiones ocultas) en lugar de depender de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de activacion (probe de solo lectura `.bga` / `BOP1`) sobre el transformer MoE `Qwen4-35B-A3B` |
| Parametros totales | 35B en el modelo base; el sidecar ocupa 49.344 B (48,2 KiB) |
| Parametros activos | A3B (aproximadamente 3B activos en el modelo base, segun la nomenclatura del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compatible con `BF16`, `FP8`, `NVFP4`, `AWQ`, `GGUF` y `MLX` (independiente del formato de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (el modelo base conserva su licencia upstream) |
| Formato de pesos | `.bga` (Beryl `BOP1`); el modelo base en safetensors/GGUF/MLX segun distribucion |

## Arquitectura y entrenamiento

El artefacto es un probe de solo lectura embebido en un contenedor `.bga` con chunk `BOP1`, una geometria de `40L × 2048D` y 6 sitios activos de atencion en las capas `L1, L2, L5, L10, L17 y L22` (indices `[2, 4, 10, 20, 34, 44]`). No escribe en el estado oculto ni modifica la cache KV o de prefijo: unicamente lee las salidas de esas subcapas y, si se activa, aplica un sesgo aditivo al logit de la etiqueta de cierre think.

Los parametros del controlador se calibraron mediante validacion cruzada de 5 folds con prediccion fuera de fold (OOF AUROC = 0,9796). Los valores publicados son `ema_alpha = 0.10`, `thresh = 2.20`, `k_consec = 32`, `min_think_toks = 384`, `bias_init = 2.0`, `bias_step = 0.08`, `max_bias = 12.0` y `decay_rate = 2.0`. El mecanismo combina una media movil exponencial sobre la senal del probe, un umbral y un requisito de 32 pasos consecutivos por encima del umbral antes de disparar el sesgo, con un minimo de 384 tokens de razonamiento para evitar activaciones prematuras. El sesgo crece de forma escalonada hasta un maximo de 12,0 y decae con tasa 2,0.

## Capacidades

- Deteccion de bucles de razonamiento circular durante la generacion dentro de bloques think.
- Aplicacion de un sesgo progresivo al logit de cierre de bloque think para forzar la salida del bucle.
- Funcionamiento de solo lectura: sin mutacion de pesos ni escrituras en el estado oculto.
- Paso transparente (`0-ULP`) para peticiones que no activan modo think.
- Portabilidad entre formatos de cuantizacion al operar sobre la salida del residual stream.
- Control por peticion mediante la cabecera `X-Beryl-Gate` o el campo JSON `"beryl_gate"` cuando se activa `BERYL_PER_REQUEST=1`.
- Composicion con otros ejes mediante `beryl pack` para generar un `.bga` combinado.
- No aporta capacidades generativas propias: hereda las del modelo base `Qwen/Qwen4-35B-A3B`.

## Casos de uso

- Reduccion de coste en inferencia con razonamiento extendido: en tareas de razonamiento dificil con muestreo (`temp=0.6`) el probe reduce los tokens de razonamiento medios un 55,5% (de 1.705,2 a 758,5) manteniendo la precision en el 86,7%, lo que se traduce en un 1,66x de velocidad.
- Servicio con vLLM v1 en produccion: se carga como plugin sin fork mediante `BERYL_BGA_PATH` y `vllm serve Qwen/Qwen4-35B-A3B`, con conmutacion por peticion para aplicar el probe solo a consultas de razonamiento.
- Despliegue con SGLang: se integra con un hook `sitecustomize` sin modificar el codigo del motor, util para entornos que ya sirven el modelo base con SGLang.
- Inferencia local en Apple Silicon: con `mlx-lm` u `oMLX` se aplica sobre checkpoints cuantizados en MLX, manteniendo la portabilidad entre cuantizaciones.
- Investigacion sobre sobrepensamiento: permite medir el efecto del sesgo de cierre en la precision y en el numero de tokens de razonamiento sin reentrenar el modelo, con los parametros del controlador expuestos y documentados.
- Pipelines de evaluacion con Transformers/PyTorch: el backend Triton permite integrar el probe en scripts de evaluacion existentes y comparar configuraciones stock frente a configuracion con probe en el mismo conjunto de tareas.
- Optimizacion de latencia en entornos interactivos: en tareas de razonamiento estandar la reduccion es menor (4,6% de tokens, 1,08x), pero en tareas dificiles en modo greedy se logra un 39,8% menos de tokens y 1,42x de velocidad sin perder precision (93,3% en ambos casos).

## Benchmarks y rendimiento

Resultados medidos en `Qwen4-35B-A3B` sobre RTX 5090 D, segun el informe empirico del autor:

| Suite de evaluacion | Configuracion | Precision | Tokens de razonamiento medios | Latencia media | Aceleracion |
|---|---|---:|---:|---:|---:|
| Razonamiento dificil (15 tareas, greedy) | Stock | 93,3% | 1.058,3 | 4,645 s | 1,00x |
| Razonamiento dificil (15 tareas, greedy) | Este `.bga` (48 KB) | 93,3% | 636,7 (-39,8%) | 3,278 s | 1,42x |
| Razonamiento estandar (20 tareas, greedy) | Stock | 100,0% | 169,6 | 1,317 s | 1,00x |
| Razonamiento estandar (20 tareas, greedy) | Este `.bga` (48 KB) | 100,0% | 161,8 (-4,6%) | 1,217 s | 1,08x |
| Razonamiento dificil (15 tareas, sampling `temp=0.6`) | Stock | 86,7% | 1.705,2 | 6,268 s | 1,00x |
| Razonamiento dificil (15 tareas, sampling `temp=0.6`) | Este `.bga` (48 KB) | 86,7% | 758,5 (-55,5%) | 3,769 s | 1,66x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La metrica OOF AUROC del probe es 0,9796.

## Requisitos de hardware

- El sidecar ocupa 48,2 KiB, por lo que su huella en VRAM es despreciable frente al modelo base.
- Los requisitos de VRAM vienen determinados por `Qwen4-35B-A3B` (35B totales, aproximadamente 3B activos) y la cuantizacion elegida; no se detallan cifras en la informacion disponible.
- GPU de referencia en las mediciones del autor: RTX 5090 D.
- No se especifica si cabe en GPUs de consumo distintas de la RTX 5090 D; depende del formato de cuantizacion del modelo base.
- Motores soportados: vLLM v1 (plugin sin fork), SGLang (hook `sitecustomize`), HF Transformers/PyTorch (backend Triton), `mlx-lm`/`mlx-vlm`/`oMLX` (backend MLX) y Basalt CUDA.
- `llama.cpp`/Ollama y Metal standalone estan planificados y fallan de forma cerrada (fails closed) por ahora.
- Latencia y throughput: segun la tabla anterior, entre 1,08x y 1,66x de aceleracion segun la suite y el modo de muestreo.

## Comparativa con modelos similares

No se han identificado sidecars comparables publicados en la informacion disponible. La comparativa natural es frente al propio modelo base sin probe:

| Aspecto | Qwen4-35B-A3B (stock) | Qwen4-35B-A3B + Beryl Overthink Probe |
|---|---|---|
| Parametros | 35B totales, A3B activos | 35B totales, A3B activos + 48,2 KiB de sidecar |
| Contexto | no disponible | no disponible |
| Precision en razonamiento dificil (greedy) | 93,3% | 93,3% |
| Tokens de razonamiento medios (dificil, greedy) | 1.058,3 | 636,7 (-39,8%) |
| Aceleracion (dificil, greedy) | 1,00x | 1,42x |
| Licencia | upstream de Qwen | Apache 2.0 (sidecar) |

## Limitaciones y advertencias

- Calibrado especificamente para la familia de checkpoints `Qwen/Qwen4-35B-A3B` (`40L × 2048D`); no se soporta su reutilizacion en otras familias de modelos ni en fine-tunes muy desplazados.
- Solo se activa dentro de bloques think y a partir de `min_think_toks = 384` tokens de razonamiento; las consultas sin modo think se omiten sin escrituras.
- Los backends `llama.cpp`/Ollama y Metal standalone estan planificados y fallan de forma cerrada, por lo que no estan disponibles para produccion.
- El modelo base conserva su licencia upstream, distinta de la Apache 2.0 del sidecar.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la informacion disponible.
- El artefacto no mejora la precision: solo reduce tokens de razonamiento y latencia; la precision se mantiene identica en todas las configuraciones medidas.
- La activacion por peticion requiere configurar `BERYL_PER_REQUEST=1` y `BERYL_DEFAULT_GATE=0`; sin ello el comportamiento por defecto puede no ser el esperado en lotes mixtos.
- No hay informacion sobre el impacto del probe en tareas fuera del conjunto de evaluacion del autor (35 tareas de razonamiento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hotic/Qwen4-35B-A3B-Beryl-Overthink-Probe
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Beryl: https://github.com/hotic/beryl
- Informe empirico: https://github.com/hotic/beryl/blob/main/benchmarks/EMPIRICAL_REPORT.md
- Checksums: https://huggingface.co/hotic/Qwen4-35B-A3B-Beryl-Overthink-Probe/blob/main/SHA256SUMS.txt
