# infosave/Looped-Qwen4-35B-A3B-cmf

## Resumen
Looped-Qwen4-35B-A3B-cmf es un adaptador de profundidad recurrente (recurrent-depth) empaquetado en formato CMF para el motor de inferencia cortiq, publicado por el usuario infosave. Se monta sobre el modelo base Qwen4-35B-A3B (MoE de ~35B parámetros totales y ~3B activos, según la nomenclatura A3B) y su variante ya adaptada sliderforthewin/Looped-Qwen4-35B-A3B. El adaptador no modifica los pesos del modelo original: hace que las capas 12 a 27 se ejecuten dos o tres veces por token, inyectando estado entre pasadas mediante proyecciones de rango 128.

El problema que resuelve es el de mejorar el rendimiento en razonamiento sin reentrenar el modelo completo, con un fichero de tan solo 54 MB. Según las mediciones del autor en una NVIDIA L4 de 24 GB, una segunda pasada reduce la log-verosimilitud negativa por token un 5,9 % sobre 156 trazas de razonamiento propias. Es relevante ahora porque permite aplicar inferencia con profundidad variable a un MoE grande en tarjetas de gama media-alta, con dos backends (CUDA y Vulkan) desde un runtime escrito en Rust sin dependencias de Python.

La ficha se centra en lo que está publicado: no hay datos de benchmarks de tarea (MMLU, HumanEval, GSM8K accuracy) en la información disponible, solo métricas de log-verosimilitud y velocidades de decodificación.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de profundidad recurrente (looped-transformer); capas 12–27 repetidas 2 o 3 veces por token |
| Parametros totales | 35B (según nomenclatura Qwen4-35B-A3B; no se detalla desglose) |
| Parametros activos | ~3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la model card (el modelo base no publica ventana aquí) |
| Tipos de cuantizacion | CMF en q2tp, q4tp y q8_2f (el adaptador se guarda siempre en f32) |
| Idiomas soportados | en, ru, zh |
| Licencia | MIT |
| Formato de pesos | CMF (.loop.cmf, sidecar de 54,4 MB) sobre el fichero CMF del modelo base; pesos originales Qwen4 en formato nativo del modelo base |

Otros datos del repositorio: tamaño total 0,1 GB, 507 descargas, 4 me gusta, creado el 2026-12-05 y actualizado el 2026-12-27. Librería: cortiq. Pipeline: text-generation.

## Arquitectura y entrenamiento
El adaptador implementa un esquema de profundidad recurrente sobre Qwen4-35B-A3B: las capas 0–11 se ejecutan una vez, las capas 12–27 una vez por pasada (dos o tres pasadas) y las capas 28–39 una vez, para cada token. Al entrar en la segunda o tercera pasada (antes de la capa 12) se combina el estado de entrada a la primera pasada con la salida de la pasada anterior mediante una proyección de rango 128. Antes de las capas 15, 19, 23 y 27 de esas pasadas se añade otra proyección de rango 128 de la salida previa al estado. Los pesos de cada capa son los del modelo original: los factores LoRA del checkpoint publicado están a cero.

Cada pasada mantiene su propia caché de atención y estado DeltaNet (controlado con `--kv-cache per_loop`; existe la opción `--kv-cache last_loop` para compartir un único conjunto). El adaptador original fue entrenado con PyTorch y su variante en bf16 reduce la log-verosimilitud un 5,7 % sobre los mismos textos, según se cita. No se detallan la composición del conjunto de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO. El adaptador se ha convertido al formato CMF con `cortiq convert --loop-sidecar` a partir de `ckpt_best.safetensors` (revisión `7b08957d` de sliderforthewin/Looped-Qwen4-35B-A3B).

## Capacidades
- Generación de texto y razonamiento multi-paso con "thinking mode" activado por defecto (la ganancia del adaptador se mide con el razonamiento activado).
- Profundidad de cálculo configurable mediante el flag `--loops` (1 = modelo plano, 2 = valor medido, 3 = profundidad de entrenamiento).
- Mejora de la verosimilitud en trazas de razonamiento (GSM8K y HumanEvalFix), medido en cortiq sobre 73 939 tokens.
- Soporte de decodificación especulativa con la cabeza `.mtp.cmf` del modelo base: una pasada en bucle verifica sus propios borradores.
- Multilingüe limitado a inglés, ruso y chino.
- Compatible con API OpenAI en modo servidor (`cortiq serve`), heredada de la integración del modelo base.
- Capacidad de ejecución en CUDA y en Vulkan/DX12/Metal (sin CUDA) desde el mismo runtime.

## Casos de uso
- Resolución de problemas matemáticos con razonamiento en producción: el adaptador reduce la log-verosimilitud en trazas GSM8K un 16,6 % frente al modelo sin bucle, lo que se traduce en razonamientos más coherentes en tareas aritméticas con varios pasos.
- Depuración y reparación de código dentro de pipelines CI/CD: el aumento del 4,5 % en verosimilitud sobre tareas HumanEvalFix sugiere respuestas más consistentes al generar parches, útil cuando se integra como paso de revisión automática.
- Despliegue en tarjetas de gama media (L4 de 24 GB, también RTX 4090 con al menos 24 GB de VRAM): el modelo completo con adaptador ocupa 21,3 GB según la medición del autor, lo que permite servir en una única GPU no de centro de datos.
- Servidores privados sin Python ni framework de ML: cortiq es un binario Rust con endpoint OpenAI-compatible; el caso encaja en entornos regulados o con contenedores mínimos donde no se quiere instalar PyTorch.
- Evaluación e investigación de profundidad recurrente: comparar `--loops 1`, `--loops 2` y `--loops 3` sobre un mismo modelo base es un experimento directo sobre la relación coste/calidad en inferencia.
- Ejecución en portátiles o máquinas sin CUDA mediante Vulkan: el autor mide 43–53 tok/s con dos pasadas en la misma L4 usando la ruta Vulkan, lo que da una alternativa viable para escritorio.
- Atención o asistencia multilingüe en inglés, ruso y chino para tareas técnicas, aprovechando el modo razonamiento y la API OpenAI para integrarlo en un backend conversacional.

## Benchmarks y rendimiento
No hay resultados de benchmarks de tarea (MMLU, GSM8K accuracy, HumanEval pass@1) publicados en la información disponible. Se presentan en su lugar las métricas de log-verosimilitud y velocidad medidas por el autor en NVIDIA L4 (24 GB) con el fichero `q4tp`.

| Medida | Con 1 pasada | Con 2 pasadas | Notas |
|---|---:|---:|---|
| Log-verosimilitud negativa por token (156 textos, 73 939 tokens) | 0,272 | 0,256 | −5,9 %; en 155 de 156 textos |
| Log-verosimilitud en trazas GSM8K | — | — | −16,6 % |
| Log-verosimilitud en trazas HumanEvalFix | — | — | −4,5 % |
| Decodificación (CUDA, L4) | 80–110 tok/s | 62–85 tok/s | 21,3 GB de VRAM en ambos |
| Lectura de prompt de 5 288 tokens (CUDA) | 2,6 s | 3,7 s | — |
| Decodificación (Vulkan, L4) | 52–74 tok/s | 43–53 tok/s | — |
| Lectura de prompt de 5 288 tokens (Vulkan) | 8,4 s | 12,0 s | — |

Con `--loops 3` (la profundidad de entrenamiento), el autor indica que la verosimilitud es la misma que con dos pasadas pero la velocidad de decodificación es un 25 % menor. Con `--loops 3` se ejecuta sin especificar flag. En la variante `q2tp`, la segunda pasada reduce la pérdida un 1,4 % únicamente, por lo que el autor desaconseja su uso para este adaptador.

## Requisitos de hardware
- VRAM estimada: 21,3 GB en la cuantización q4tp con el modelo completo y el adaptador cargados (dato medido en L4 de 24 GB).
- GPU recomendadas según las pruebas: NVIDIA L4 (gama de centro de datos económica) y tarjetas con al menos 24 GB de VRAM para la variante q4tp. No se han publicado pruebas con A100, H100 u otras.
- Cabe en GPU de consumo tipo RTX 4090 (24 GB) siempre que el fichero q4tp quepa en la memoria del dispositivo; el q8_2f no cabe en la L4 de 24 GB según el autor.
- Opciones de despliegue: `cortiq` 0.9.32 o superior; `cargo install cortiq-cli --features cuda` para CUDA o `cargo install cortiq-cli` para Vulkan/DX12/Metal. Modo servidor con `cortiq serve`, compatible con la API OpenAI.
- Latencia y throughput medidos: decodificación de 62–85 tok/s con dos pasadas en CUDA y 43–53 tok/s en Vulkan; lectura de prompt de 5 288 tokens en 3,7 s (CUDA) o 12,0 s (Vulkan).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Profundidad | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| Looped-Qwen4-35B-A3B-cmf | ~35B totales / ~3B activos | No disponible | 2–3 pasadas sobre capas 12–27 | Log-verosimilitud −5,9 % vs 1 pasada | MIT | HF (adaptador CMF 54 MB) |
| Qwen/Qwen4-35B-A3B | ~35B / ~3B activos | No disponible | 1 pasada | Base de referencia | No disponible | HF |
| sliderforthewin/Looped-Qwen4-35B-A3B | ~35B / ~3B activos | No disponible | 2–3 pasadas | Benchmark del autor (no reproducido aquí) | No disponible | HF |
| infosave/Qwen4-35B-A3B-cmf | ~35B / ~3B activos | No disponible | 1 pasada | Log-verosimilitud de referencia 0,272 | MIT (empaquetado) | HF (ficheros q2tp, q4tp, q8_2f y .mtp) |

La comparativa no incluye números de MMLU, HumanEval o GSM8K del modelo base ni de los adaptadores, porque no se han publicado en la información disponible.

## Limitaciones y advertencias
- Sin resultados de benchmarks de tarea publicados: el autor no ha medido MMLU, HumanEval pass@1 ni accuracy en GSM8K; solo log-verosimilitud sobre trazas autocreadas y velocidades.
- El conjunto de evaluación (156 trazas) lo generó el propio modelo, por lo que está sesgado hacia su distribución y no equivale a una evaluación independiente.
- Ganancia dependiente de la cuantización: en q4tp la mejora es del 5,9 %, pero en q2tp baja al 1,4 %; el adaptador no aporta mejoras apreciables con `--loops 3` sobre `--loops 2` salvo mayor log-verosimilitud de la reportada.
- Idiomas soportados solo en inglés, ruso y chino; el rendimiento en español no está evaluado.
- Experimento restringido a GPU NVIDIA L4: no hay pruebas de latencia ni estabilidad en A100, H100, RTX 4090 u otros dispositivos; Vulkan funciona pero es considerablemente más lento (lectura de prompt de 5 288 tokens: 12,0 s frente a 3,7 s en CUDA).
- Tamaño de la ventana de contexto no documentado en la model card; no se puede asegurar cuánto estado por pasada soporta en contextos muy largos.
- La versión mínima de cortiq exigida es 0.9.32; versiones anteriores no cargarán el adaptador.
- La licencia MIT cubre el adaptador y el repackaging; los pesos originales de Qwen4-35B-A3B pueden tener condiciones propias no detalladas en la información disponible.
- Alucinación: el modelo base es un MoE grande con razonamiento; no hay mediciones de tasa de alucinación específicas para este adaptador.
- Sesgos conocidos no documentados en la model card.
- Recomendación operativa: el modo de razonamiento debe dejarse activo, ya que las mediciones de mejora se realizaron con él encendido.

## Enlaces
- Repositorio Hugging Face del adaptador: https://huggingface.co/infosave/Looped-Qwen4-35B-A3B-cmf
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador original (PyTorch): https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Revisión concreta del adaptador usada en la conversión: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B/tree/7b08957d6bf36562a825e3c248285c37f6c361b6
- Empaquetado CMF del modelo base: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Documentación del servidor del modelo base CMF: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf#server
- Repositorio GitHub del proyecto cortiq/cmf: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Página del autor en Hugging Face: https://huggingface.co/infosave
