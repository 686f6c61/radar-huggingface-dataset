# duort/pi05-libero-dynamic-sota

## Resumen

`pi05-libero-dynamic-sota` es una conversión a `safetensors` en `BF16` del checkpoint `pi05/mixed_ft3000` afinado dinámicamente sobre el benchmark LIBERO-Dynamic, publicado originalmente por el autor `rsj2003` en el repositorio `rsj2003/libero-dynamic-paper-models`. El modelo pertenece a la familia de modelos visión-lenguaje-acción (VLA) de Physical Intelligence (`openpi`), pensados para control robótico de manipulación a partir de instrucciones en lenguaje natural y observaciones visuales.

El problema que resuelve es el despliegue eficiente de un VLA sobre hardware de consumo sin depender del stack JAX original. La conversión preserva los 811 tensores del checkpoint Orbax, las estadísticas de normalización de estado y acción (`norm_stats.json`) y la tokenización PaliGemma SentencePiece, de modo que puede servirse directamente con el runtime DuoRT.

Su relevancia actual radica en las cifras de rendimiento en tiempo real presentadas por el autor: sobre una única RTX 5090 a 20 Hz, el sistema sostiene 8 robots concurrentes con una tasa de éxito agregada del 52,3 % en 1.800 episodios oficiales, frente al 16,1 % de OpenPI JAX Async. El modelo tiene 3.353.433.872 parámetros y un repositorio de 6,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en PaliGemma, familia `pi05` de `openpi`; detalles internos de capas no disponibles |
| Parametros totales | 3.353.433.872 (3,35 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (chunk de acción de 10 pasos; `chunk_size = 10`) |
| Tipos de cuantizacion | pesos publicados en `BF16`; el runtime soporta `fast_precision="fp8"` |
| Idiomas soportados | no disponible (instrucciones en inglés en los ejemplos de la model card) |
| Licencia | Apache-2.0 (modelo base `openpi` Apache-2.0; fine-tuning LIBERO-Dynamic MIT) |
| Formato de pesos | `safetensors` (`BF16`), 811 tensores; tokenizer `tokenizer.json` y `norm_stats.json` incluidos |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia `pi05` construido sobre PaliGemma: combina dos vistas RGB de 256×256 (cámara principal y cámara de muñeca), un vector de estado de 8 dimensiones y una instrucción textual, y emite chunks de 10 acciones de 7 dimensiones. La tokenización emplea SentencePiece de PaliGemma con `<bos>` con id 2, y la entrada de estado es continua (`discrete_state_input = false`).

El entrenamiento parte de `openpi` de Physical Intelligence y aplica un fine-tuning dinámico sobre LIBERO-Dynamic, un benchmark de manipulación con velocidades variables (0,03–0,20 m/s). No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación destacable no está en el entrenamiento sino en el formato de servicio: la conversión sin pérdida a `safetensors` permite servir en PyTorch sin JAX, y el runtime DuoRT aplica un esquema asíncrono con `K = 4` y precisiones mixtas (`slow_every_steps = 2`, `fast_every_steps = 4`) para reducir la latencia de chunk.

## Capacidades

- Control robótico de manipulación guiado por lenguaje: genera trayectorias de acción de 7 grados de libertad a partir de instrucciones como "pick up the alphabet soup and place it in the basket".
- Percepción visual multi-vista: procesa simultáneamente imagen de cámara principal e imagen de muñeca a 256×256.
- Fusión de estado proprioceptivo: acepta un vector de estado de 8 dimensiones junto con las observaciones visuales.
- Salida en chunks de acción: produce bloques de 10 acciones (`[10, 7]`), lo que habilita control a alta frecuencia.
- Servicio multi-stream: el runtime soporta `num_streams = 8` para atender varios robots concurrentes en una sola GPU.
- Inferencia asíncrona con precisión mixta: opción `fast_precision="fp8"` para acelerar el camino rápido.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, matemáticas, código ni audio.

## Casos de uso

- Manipulación robótica en laboratorio: ejecutar tareas de pick-and-place sobre el benchmark LIBERO-Dynamic con instrucciones en lenguaje natural, usando las dos vistas RGB y el estado del robot como entrada.
- Despliegue multi-robot en una sola GPU: servir hasta 8 robots concurrentes con `num_streams = 8`, aprovechando la buenaput de 12,7 tareas/min medida por el autor para flotas de laboratorio o aulas.
- Evaluación comparativa de políticas VLA: reproducir los 1.800 episodios oficiales con el script `benchmarks.eval_libero_dynamic` para contrastar DuoRT frente a OpenPI JAX Async en condiciones idénticas.
- Investigación en control a alta frecuencia: emplear los chunks de 10 acciones y la latencia P50 de 23,7 ms para estudiar el efecto de la velocidad de la tarea (0,03–0,20 m/s) en la tasa de éxito.
- Prototipado en hardware de consumo: desplegar el modelo en una RTX 5090 sin infraestructura JAX, reduciendo la fricción de instalación a `pip install "duort[all]"`.
- Integración en pipelines de robótica con PyTorch: incorporar el modelo como política dentro de un stack de control existente gracias a la conversión a `safetensors` y a la API `Engine`/`ModelRegistry`.
- Benchmarking de runtimes de inferencia: usar el modelo como carga de trabajo de referencia para medir latencia P50/P99 y desbordamiento de cola en distintos backends.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (1× RTX 5090, 20 Hz):

| Sistema (8 robots/GPU) | Global (1.800 eps) | 0,03 / 0,06 / 0,09 m/s | spatial / object / goal / 10 | Latencia de chunk | Desbordamiento de cola |
|---|---|---|---|---|---|
| OpenPI JAX Async (K = 4) | 16,1 % (290/1.800) | 23,3 % / 14,7 % / 10,3 % | 27,8 % / 10,2 % / 24,4 % / 2,0 % | 280,5 ms media / 346,8 ms P90 | 63,2 % |
| DuoRT (K = 4) | 52,3 % (942/1.800) | 67,5 % / 52,5 % / 37,0 % | 45,1 % / 58,0 % / 73,1 % / 33,1 % | 26,7 ms media (23,7 P50 / 43,4 P99) | 0,15 % |

Con un solo robot, DuoRT iguala a OpenPI JAX Async (71,5 ms de media) en todas las franjas de velocidad: 73,3 % en estándar (0,03–0,09 m/s), 50,0 % en rápida (0,10–0,15 m/s) y 32,5 % en alta velocidad (0,15–0,20 m/s), reduciendo la latencia de chunk a 37,0 ms P50 (+34,1 puntos sobre PyTorch síncrono). No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 3,35 mil millones de parámetros en `BF16` el peso ronda los 6,7 GB, y el uso de `fp8` en el camino rápido reduce esa cifra.
- GPU recomendada por el autor: RTX 5090 (mediciones a 20 Hz con 8 streams).
- Cabe en GPU de consumo: sí, según las mediciones sobre RTX 5090; no se confirman otros modelos.
- Opciones de despliegue: runtime DuoRT (`pip install "duort[all]"`), con API `Engine` y `ModelRegistry`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,7 ms de media por chunk (23,7 P50 / 43,4 P99) con 8 robots; 37,0 ms P50 con un robot; buenaput de 12,7 tareas/min en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (8 robots) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `duort/pi05-libero-dynamic-sota` | 3,35 mil M | no disponible | 52,3 % (942/1.800) | Apache-2.0 | Hugging Face |
| OpenPI JAX Async (`pi05`, mismo checkpoint) | 3,35 mil M | no disponible | 16,1 % (290/1.800) | Apache-2.0 | `openpi` (GitHub) |
| `rsj2003/libero-dynamic-paper-models` (`pi05/mixed_ft3000`) | 3,35 mil M | no disponible | no disponible | MIT (fine-tuning) | Hugging Face |
| PyTorch síncrono (referencia del autor) | 3,35 mil M | no disponible | no disponible (latencia +34,1 pts peor) | no disponible | no disponible |

La comparativa se limita al mismo checkpoint servido con distintos runtimes, ya que no se dispone de datos de otros modelos VLA en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en manipulación robótica sobre LIBERO-Dynamic; no es un modelo de propósito general y carece de capacidades de texto, código o razonamiento verificadas.
- Las cifras de éxito son moderadas en alta velocidad: 37,0 % a 0,09 m/s y 32,5 % con un robot en la franja de 0,15–0,20 m/s, lo que limita su uso en tareas que exijan alta fiabilidad a velocidad elevada.
- Los benchmarks proceden del propio autor del repositorio y de una única GPU (RTX 5090); no se han replicado de forma independiente en la información disponible.
- Dependencia del runtime DuoRT: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que puede dificultar la integración en infraestructuras existentes.
- Idiomas soportados no documentados; los ejemplos de instrucción están en inglés, por lo que el comportamiento en castellano no está verificado.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al tratarse de un VLA, los fallos se manifiestan como acciones incorrectas o trayectorias inválidas, con riesgo físico en entornos reales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el fine-tuning upstream es MIT y conviene conservar la atribución a LIBERO-Dynamic y a Physical Intelligence.
- El modelo tiene 37 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/duort/pi05-libero-dynamic-sota
- Modelo base (fine-tuning): https://huggingface.co/rsj2003/libero-dynamic-paper-models/tree/main/pi05/mixed_ft3000
- Repositorio LIBERO-Dynamic: https://github.com/renshaojie233/LIBERO-Dynamic
- Runtime DuoRT: https://github.com/duort-project/duort
- OpenPI (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
