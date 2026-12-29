# hotdogs/Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Looped-Basalt

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Looped-Basalt es un paquete de pruebas de ejecución experimental publicado por el usuario `hotdogs` sobre el modelo base Qwen/Qwen4-35B-A3B. El paquete combina una cuantización IQ4_XS del modelo Multilingual Fix en formato `.basalt` (42,767 GiB) con un adaptador de bucle recurrente (`loop_adapter/ckpt_best_alesha_v3.safetensors`, 48,9 MiB) que se carga en tiempo de ejecución y no se fusiona con los pesos.

El objetivo es validar el soporte de adaptadores de tipo "looped transformer" en el runtime Basalt: el adaptador repite las capas 12 a 27 (con mezcladores de frontera QSA en 15, 19, 23 y 27) hasta T=3 pasadas, lo que se traduce en 72 visitas a capas en lugar de las del camino estándar. Es relevante ahora porque el soporte de bucles en Basalt aún no está en la rama principal (requiere PRs abiertos) y por el auge de arquitecturas con profundidad recurrente como alternativa a escalar parámetros.

El autor advierte que no se ha validado la calidad del adaptador sobre este paquete concreto (el adaptador se entrenó sobre Qwen4 estándar, sin el Multilingual Fix ni el suelo IQ4_XS) y que no se emite ninguna afirmación de calidad. Se trata de un experimento comunitario no afiliado a los autores originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador de bucle recurrente (recurrent-depth); el adaptador repite capas 12–27 con mezcladores QSA |
| Parámetros totales | No disponible para el paquete cuantizado; el modelo base es Qwen4-35B-A3B (35B totales según nomenclatura); adaptador: 12,8M |
| Parámetros activos | No disponible explícitamente; la nomenclatura "A3B" indica ~3B activos (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_XS (protocolo DFlash2, grupo `ple-q8_0`); KV cache en `int8` en la configuración de ejemplo |
| Idiomas soportados | No disponible (el paquete se etiqueta como "multilingual", sin listado explícito) |
| Licencia | Apache 2.0 (modelo base y paquete); adaptador MIT |
| Formato de pesos | `.basalt` (formato propio del runtime Basalt) + adaptador en `safetensors` (JSON de metadatos asociado) |

## Arquitectura y entrenamiento

El paquete se apoya en el modelo base Qwen4-35B-A3B, un MoE (35B totales, ~3B activos según la nomenclatura) sobre el que se aplica una cuantización IQ4_XS generada a partir de BF16, conservando el mapa de tipos de alta precisión original. Se etiqueta como "Multilingual Fix" y como protocolo DFlash2 (sección de decodificación especulativa) con `ple-q8_0` y soporte de visión. El runtime utilizado es Basalt, con opciones de KV en `int8`, ventana especulativa (`--spec 8`) y selección dinámica de visión.

El elemento diferencial es el adaptador de bucle: `sliderforthewin/Looped-Qwen4-35B-A3B` v2.2, con 12,8M parámetros, `lora_rank = 0` y 46 tensores puente. En lugar de modificar la geometría física del paquete, repite en tiempo de decodificación las capas 12–27 (con QSA en 15, 19, 23 y 27). Con `--loop-passes 3` se ejecutan 72 visitas a capas; `--loop-passes 1` equivale al camino estándar y sirve como control. No hay datos de entrenamiento (tokens, composición, RLHF/DPO) disponibles del modelo base en la información proporcionada. El adaptador se entrenó sobre Qwen4 estándar, no sobre este paquete.

## Capacidades

- Generación de texto con capacidad multilingüe (etiquetado por el autor como "multilingual", sin listado de idiomas).
- Soporte de visión (`--vision dynamic` en la configuración de despliegue).
- Decodificación especulativa mediante DFlash2 y fallback MTP (`--drafter mtp`).
- Razonamiento con modo think: el adaptador reduce la emisión de tokens think en tareas estructuradas de planificación y reparación de código.
- Tareas agénticas estructuradas: el bucle produce una ligera mejora en tiempo de reloj (~9% más rápido) en tareas agénticas estructuradas porque emite menos tokens think.
- Repetición de capas como mecanismo de cómputo adicional en tiempo de decodificación sin aumentar los pesos del paquete.

## Casos de uso

- Validación de soporte de adaptadores de bucle en Basalt: comparar `--loop-passes 1` (camino estándar) frente a `--loop-passes 3` en un servidor Basalt con soporte de bucle para medir latencia, memoria y calidad en tareas de razonamiento estructurado.
- Investigación sobre recurrent-depth y looped transformers: usar el paquete como banco de pruebas para estudiar cómo la profundidad recurrente en inferencia afecta a tareas de planificación y matemáticas, dados los datos del autor (82,57% vs 81,98% en precisión, sin mejora estadísticamente significativa).
- Agentes estructurados con ahorro de tokens think: en pipelines agénticos que requieren planificación multiescalón, el bucle genera menos tokens think (hasta ~9% menos tiempo de reloj en tareas agénticas estructuradas), reduciendo coste de salida.
- Reparación de código como agente: el adaptador presenta comportamiento favorable en code-repair según las notas del autor, pero con la advertencia de que la calidad en este paquete concreto no está validada.
- Pruebas de despliegue con cuantización IQ4_XS y KV en int8: evaluar el equilibrio entre memoria y calidad en un servidor Basalt con `--kv int8` antes de comprometerse a un despliegue de mayor tamaño.
- Evaluación comparativa de cuantizaciones (IQ4_XS frente a GSQ IQ3 y frente al paquete Multilingual Fix sin bucle) para decidir el formato de decodificación en función de la GPU disponible.
- Investigación en decodificación especulativa: usar `--spec 8` vs `--spec 0` en un servidor con soporte de bucle para medir el efecto de la ventana especulativa sobre el token path del bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sistemáticos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica citada por el autor del adaptador es una precisión en tarea de razonamiento de 82,57% frente a 81,98% (p = 0,795), lo que indica ausencia de mejora estadísticamente significativa; además, el autor indica que el comportamiento empeora en matemáticas y programación competitiva. No deben extrapolarse estos datos a este paquete concreto, cuya calidad en el adaptador no ha sido validada.

## Requisitos de hardware

- GPU: requiere GPU Blackwell con driver R580+ y CUDA 13 (según las notas de instalación del runtime Basalt).
- Espacio en disco: el paquete ocupa ~42,8 GiB (45.921.151.513 bytes); más ~48,9 MiB para el adaptador. Se puede ejecutar con cuantización IQ4_XS, pero no se han publicado requisitos de VRAM mínimos.
- Memoria en inferencia: el paquete IQ4_XS más KV en `int8` y el adaptador de bucle (que añade estados GDN y cachés QSA con cada pasada extra) consumen más memoria con `--loop-passes 3`. El autor estima un sobrecoste de decodificación-ready de ~1,6–1,9× según el contexto.
- Despliegue: Basalt (no vLLM, llama.cpp ni Ollama). Se necesita una compilación de Basalt con soporte de adaptador de bucle (PR #2534 o #2497 en el repositorio `jesdga95/basalt`); la rama principal no lo soporta.
- Otras dependencias: GCC 13+, CMake 3.30+ y Ninja.
- Latencia y throughput: no disponibles. Los datos del autor apuntan a un empeoramiento de tiempos en matemáticas y programación competitiva y a ~9% de mejora en tareas agénticas estructuradas (por menor emisión de tokens think).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modificaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Multilingual Fix + Looped T=3, IQ4_XS) | Modelo base 35B-A3B; adaptador 12,8M | No disponible | IQ4_XS + adaptador de bucle runtime | Apache 2.0 + MIT (adaptador) | Basalt con PR de bucle; requiere Blackwell |
| `Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Abliterated-LowDrift-s1.5-Looped-Basalt` | Igual al anterior | No disponible | Variante abliterated + LowDrift s1.5 | Apache 2.0 | Mismo entorno Basalt con PR de bucle |
| `Qwen4-35B-A3B-Multilingual-Fix-Basalt` (paquete base) | 35B-A3B | No disponible | IQ4_XS sin adaptador | Apache 2.0 | Basalt estándar |
| `Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt` | 35B-A3B | No disponible | GSQ-RCO IQ3 | Apache 2.0 | Basalt |

## Limitaciones y advertencias

- No es un LoRA ni una fusión de pesos: es un adaptador en tiempo de ejecución. El paquete no contiene los pesos del adaptador fusionados.
- El adaptador se entrenó sobre Qwen4 estándar, sin Multilingual Fix, sin suelo IQ4_XS y sin LowDrift. La calidad sobre este paquete es desconocida.
- No se emite ninguna afirmación de calidad: el autor del adaptador reporta precisión estadísticamente empatada con stock-xhigh (82,57% vs 81,98%, p = 0,795), y un empeoramiento en matemáticas y programación competitiva.
- Requiere una compilación de Basalt con soporte de bucle (PRs #2534 y #2497). `basalt serve --loop-adapter` sobre la rama principal fallará.
- Requiere GPU Blackwell, driver R580+ y CUDA 13; no hay despliegue en GPUs consumer usuales (RTX 4090, etc.) descrito en la información.
- Si el cargador rechaza el formato de checkpoint v2.2, hay que capturar el error y reportarlo, porque los PRs de Basalt se escribieron contra una revisión anterior del checkpoint.
- El paquete no contiene GSQ-RCO; los archivos GSQ IQ3 están en un repositorio separado.
- Es un experimento comunitario no afiliado ni respaldado por los autores originales de Qwen4 ni de Basalt.
- No hay listado de idiomas soportados ni datos de sesgos ni de riesgo de alucinación en la información proporcionada; al ser un experimento, debe validarse antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Looped-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Paquete base (Multilingual Fix Basalt): https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Paquete GSQ IQ3: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt
- Variante abliterated LowDrift: https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Abliterated-LowDrift-s1.5-Looped-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR de soporte de bucle #2534: https://github.com/jesdga95/basalt/pull/2534
- PR de soporte de bucle #2497: https://github.com/jesdga95/basalt/pull/2497
- Licencia del adaptador (LICENSE-Looped en el repo): https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Looped-Basalt/blob/main/LICENSE-Looped
