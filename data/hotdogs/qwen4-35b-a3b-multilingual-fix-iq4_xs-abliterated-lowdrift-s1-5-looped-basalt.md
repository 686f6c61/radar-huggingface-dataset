# hotdogs/Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Abliterated-LowDrift-s1.5-Looped-Basalt

## Resumen

Pack experimental de runtime para Qwen4-35B-A3B, publicado por el usuario hotdogs (comunidad, no afiliado a los autores originales). Combina una cuantización IQ4_XS del modelo base Qwen/Qwen4-35B-A3B, con correcciones multilingües y una variante abliterated LowDrift s1.5, más un adaptador de bucle (looped transformer) que se carga en tiempo de ejecución desde `loop_adapter/` y no modifica los pesos del pack. El objetivo es probar repetición de capas (recurrent-depth) con T=3 sobre un modelo MoE de 35B parámetros totales y 3B activos.

El pack está pensado para builds de Basalt con soporte de adaptador de bucle (PR #2534 y PR #2497, aún no en main). El adaptador es `sliderforthewin/Looped-Qwen4-35B-A3B` v2.2 (12,8M parámetros, 46 tensores bridge, MIT) y repite las capas 12–27 con mezcladores QSA en las fronteras 15, 19, 23 y 27. Con T=1 se ejecuta el camino stock; con T=3 se realizan 72 visitas de capa.

Es relevante ahora porque explora una técnica poco común en modelos abiertos (looped transformers aplicados en decode-time) y porque el propio autor advierte de que la interacción entre abliteration y bucle no está validada. No hay reclamación de calidad: el autor del adaptador reporta precisión estadísticamente empatada con stock-xhigh (82,57% frente a 81,98%, p=0,795) y ahorro de tokens think en tareas estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looped adapter (recurrent-depth) sobre capas 12–27 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (pack principal); adaptador en safetensors |
| Idiomas soportados | no disponible (tag multilingual; model card no detalla lista) |
| Licencia | apache-2.0 (adaptador de bucle: MIT) |
| Formato de pesos | `.basalt` (49.710.713.567 bytes / 46,297 GiB) + `loop_adapter/*.safetensors` (48,9 MiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos. Sobre él se aplican dos ediciones: primero una variante abliterated LowDrift s1.5 (rank 2 / alpha 2 sobre 78 targets en capas 8–33, fuerza efectiva 1,5) y una corrección multilingüe; después, en tiempo de ejecución, un adaptador de bucle que repite las capas 12–27 con mezcladores QSA en las fronteras 15, 19, 23 y 27. El adaptador tiene 12,8M parámetros, `lora_rank = 0`, 46 tensores bridge y licencia MIT. No es un LoRA ni una fusión de pesos: el pack subyacente permanece idéntico y el adaptador se carga aparte.

El adaptador fue entrenado sobre Qwen4 stock, no sobre la variante abliterated LowDrift, por lo que la interacción entre abliteration y bucle no ha sido validada. El pack usa cuantización IQ4_XS estándar desde BF16 con el mapa de tipos de alta precisión antiguo; no incluye GSQ-RCO. Los datos de entrenamiento del modelo base (tokens, composición, RLHF/DPO) no están disponibles en la información proporcionada. La recurrencia ocurre en decode-time: el prompt se ejecuta una vez y las pasadas adicionales añaden estados GDN y cachés QSA, con un sobrecoste reportado de ~1,6–1,9× en decode-ready según contexto.

## Capacidades

- Generación de texto y razonamiento (pipeline `text-generation`).
- Capacidad de visión (tag `vision`; flag `--vision dynamic` en el ejemplo de ejecución).
- Soporte multilingüe (tag `multilingual` y "Multilingual Fix" en el nombre; lista de idiomas no disponible).
- Decodificación especulativa vía ventanas de verificación del servidor (`--spec 8`), con fallback `--drafter mtp`.
- Modo de razonamiento con etiquetas think (el autor reporta ahorro de tokens think en tareas estructuradas).
- Soporte de agentes y planificación estructurada (tareas agentic structured reportadas como ~9% más rápidas en wall-clock con T=3).
- Bucle recurrente configurable (`--loop-passes 1` como control, `--loop-passes 3` como modo experimental).
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de investigación de looped transformers: comparar T=1 frente a T=3 en tareas de razonamiento para medir el efecto de la recurrencia en profundidad efectiva, usando `--loop-passes 1` como control.
- Planificación agéntica estructurada: el autor reporta ~9% de mejora en wall-clock en tareas agentic estructuradas porque el modelo emite menos tokens think; adecuado para pipelines de planificación multi-paso.
- Reparación de código estructurada: el ahorro de tokens think se concentra en planificación estructurada y code-repair, por lo que encaja en bucles de corrección automática de parches.
- Experimentos de abliteration: el pack permite estudiar el efecto de la abliteration LowDrift s1.5 sobre un modelo MoE de 35B, aunque el autor advierte de que la calidad no está validada.
- Inferencia multimodal experimental: el tag `vision` y el flag `--vision dynamic` permiten probar entrada de imagen en el servidor Basalt, siempre que el build lo soporte.
- Benchmarking de decodificación especulativa: comparar `--spec 8` frente a `--spec 0` y `--drafter mtp` en un build con soporte de loop token path.
- Despliegue local en GPU Blackwell: el pack está pensado para GPUs Blackwell con driver R580+, CUDA 13 y GCC 13+, útil para quienes ya tienen ese hardware y quieren probar el stack Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del pack en la información disponible. El autor del adaptador reporta precisión estadísticamente empatada con stock-xhigh (82,57% frente a 81,98%, p=0,795) y un sobrecoste de decode-ready de ~1,6–1,9× con T=3, con ~9% de mejora en wall-clock en tareas agentic estructuradas. No se especifican los benchmarks concretos ni el conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada: el pack pesa 46,297 GiB en disco (IQ4_XS); la VRAM de inferencia será del orden de esa cifra más estados GDN y cachés QSA adicionales con T=3.
- GPU recomendadas: Blackwell (requisito explícito del autor); driver R580+, CUDA 13.
- GPU consumer: no disponible; el requisito de Blackwell excluye generaciones anteriores.
- Opciones de despliegue: servidor Basalt (`bin/basalt serve`) con build que incluya los PR #2534 y #2497; no funciona con `basalt serve` de mainline.
- Software: GCC 13+, CMake 3.30+, Ninja; compilación con `-DBASALT_MODELS=qwen4exp`.
- Latencia y throughput: no disponibles cifras absolutas; sobrecoste relativo de T=3 reportado como ~1,6–1,9× en decode-ready según contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B IQ4_XS Looped Basalt) | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face (202 descargas, 1 like) | Experimental, requiere build Basalt con PR de loop |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | Hugging Face | Modelo base oficial |
| Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Looped-Basalt | 35B / 3B | no disponible | no disponible | Hugging Face | Variante no abliterated del mismo autor, reportada como funcional |
| Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt | 35B / 3B | no disponible | no disponible | Hugging Face | Contraparte GSQ IQ3, sin loop |

## Limitaciones y advertencias

- El adaptador de bucle no está fusionado en los pesos; es un adaptador de runtime, no un LoRA ni una fusión.
- El adaptador fue entrenado sobre Qwen4 stock; la interacción con la abliteration LowDrift s1.5 no ha sido validada y la calidad en este pack es desconocida.
- LowDrift s1.5 (capas 8–33) y el núcleo del bucle (capas 12–27) se solapan.
- Requiere un build de Basalt con soporte de loop (PR #2534 y #2497); el mainline actual no funciona con `--loop-adapter`.
- Si el loader rechaza el formato de checkpoint v2.2, el autor pide capturar el error y reportarlo, porque los PR se escribieron contra una revisión anterior.
- No hay reclamación de calidad; el autor reporta empate estadístico con stock-xhigh y comportamiento más lento en matemáticas y coding de competición.
- El pack no incluye GSQ-RCO; es IQ4_XS estándar.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia apache-2.0 en el pack, MIT en el adaptador; el autor indica que es un experimento comunitario no afiliado ni respaldado por los autores upstream.
- Uso comercial: la licencia apache-2.0 lo permite, pero el estado experimental y la falta de validación de calidad desaconsejan producción sin evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Abliterated-LowDrift-s1.5-Looped-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador de bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Pack base (sin loop): https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt
- Variante no abliterated con loop: https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Looped-Basalt
- Contraparte GSQ IQ3: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt
- PR de soporte de loop #2534: https://github.com/jesdga95/basalt/pull/2534
- PR de soporte de loop #2497: https://github.com/jesdga95/basalt/pull/2497
- Repositorio Basalt: https://github.com/jesdga95/basalt
