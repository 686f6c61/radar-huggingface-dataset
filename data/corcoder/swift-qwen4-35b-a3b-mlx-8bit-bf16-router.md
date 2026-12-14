# corcoder/Swift-Qwen4-35B-A3B-MLX-8bit-BF16-router

## Resumen

Swift-Qwen4-35B-A3B-MLX-8bit-BF16-router es una variante parcheada de la cuantizacion MLX en 8 bits de Swift-Qwen4-35B-A3B, un modelo MoE multimodal de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario corcoder con el objetivo de que el modelo cargue correctamente en el motor de inferencia incoai/splash, manteniendo el cuerpo en cuantizacion afin de 8 bits y promoviendo el router MoE a BF16.

El cambio principal respecto al modelo base es de precision: los 40 tensores del router MoE (`mlp.gate`) pasan de 8 bits a BF16, las escalas y sesgos de cuantizacion se convierten de F16 a BF16 (conversion sin perdida, verificada sobre 7,9 millones de valores) y se relabelan las formas de los pesos conv1d para adaptarse al layout que espera splash. El resto de pesos es identico byte a byte al build original de 8 bits.

Es relevante porque ejemplos como este muestran el ecosistema de parches de compatibilidad entre motores MLX (splash, mlx-lm, mlx-vlm), y porque el router en BF16 es una practica habitual para reducir la degradacion de enrutamiento en modelos MoE cuantizados. El modelo esta orientado a Apple Silicon via MLX y soporta entrada de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision, GDN/attention, hyper-connections e indexer; router MoE en BF16 |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (grupos de 64) en cuerpo; BF16 en router, escalas/sesgos, normas, parametros de estado GDN y torre de vision |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX); el repo incluye tambien tag GGUF |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos. Incluye una torre de vision, mecanismos GDN/attention, hyper-connection mixes, un indexer y una tabla PLE/n-gram engram. El pipeline declarado es `image-text-to-text`.

Esta variante no entrena nada nuevo: parte de `ukisai/Swift-Qwen4-35B-A3B-MLX-8bit` y aplica tres cambios de formato y precision para compatibilidad con splash. El router MoE (`mlp.gate`, 40 tensores) se toma del modelo BF16 original (`ukisai/Swift-Qwen4-35B-A3B`), identico byte a byte al `Qwen/Qwen4-35B-A3B` de stock, porque el post-entrenamiento de Swift no modifico el router. Las escalas y sesgos se convierten de F16 a BF16 en un archivo lateral `scales-bf16.safetensors` (1.708 tensores), y las formas de los pesos conv1d pasan de `[8192, 1, 4]` a `[8192, 4, 1]` (31 tensores, solo cambio de cabecera). No se dispone de datos de entrenamiento, numero de tokens ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`, torre de vision presente).
- Razonamiento y generacion en ingles y chino.
- Enrutamiento MoE en BF16, que reduce la perdida de precision del router frente a un router cuantizado a 8 bits.
- Compatibilidad con el motor de inferencia incoai/splash y, segun el autor, con convenciones de mlx-lm.
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en MLX y pensado para ejecutarse en equipos con chip de Apple mediante splash, aprovechando que solo se activan 3B de parametros por token.
- Investigacion de cuantizacion MoE: permite comparar el efecto de mantener el router en BF16 frente a un router en 8 bits sobre la calidad de enrutamiento.
- Desarrollo de motores de inferencia: sirve como caso de prueba para validar cargadores MLX que exigen escalas en BF16 y layouts conv1d especificos, como splash.
- Asistentes conversacionales bilingues (ingles/chino) con entrada de imagen, por ejemplo para descripcion de imagenes o preguntas sobre capturas.
- Prototipado de aplicaciones multimodales en local sin depender de APIs en la nube, dado que la licencia Apache-2.0 permite uso comercial.
- Evaluacion comparativa de builds cuantizados: al ser identico byte a byte al original salvo el router y las escalas, es util para aislar el impacto de esos cambios en benchmarks internos.
- Reproduccion de pipelines de parcheo de pesos safetensors (reindexado, conversion F16 a BF16, relabel de formas) como referencia tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 124,1 GB en disco; el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir del recuento de parametros sin verificar.
- VRAM/unified memory estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: el modelo esta orientado a Apple Silicon via MLX; no hay datos para GPU NVIDIA/AMD.
- Compatibilidad con GPU de consumo: no disponible; requiere hardware Apple Silicon por el formato MLX.
- Opciones de despliegue: `splash serve --model corcoder/Swift-Qwen4-35B-A3B-MLX-8bit-BF16-router --model-dir <directorio>`. El autor indica que el draft DFlash2 se empareja automaticamente. La compatibilidad con mlx-vlm, LM Studio u oMLX no esta verificada por el relabel de conv1d.
- Latencia y throughput: no disponibles. El autor senala que el modelo no se ha ejecutado aun con un `splash serve` real (no habia Apple Silicon en el entorno de parcheo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Router | Licencia | Notas |
|---|---|---|---|---|---|
| corcoder/Swift-Qwen4-35B-A3B-MLX-8bit-BF16-router | 35B totales / 3B activos (no verificado) | no disponible | BF16 | Apache-2.0 | Parche para splash; escalas BF16; conv1d relabelado |
| ukisai/Swift-Qwen4-35B-A3B-MLX-8bit | 35B totales / 3B activos (no verificado) | no disponible | 8-bit | Apache-2.0 | Modelo base; escalas F16; layout conv1d original |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | BF16 | Apache-2.0 | Build BF16 sin cuantizar; fuente del router |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | BF16 | no disponible en la informacion | Modelo de stock de Qwen; router identico al usado aqui |

## Limitaciones y advertencias

- El autor no ha ejecutado el modelo con un `splash serve` real; el primer arranque es la prueba de fuego.
- El relabel de formas conv1d es especifico de splash y no esta probado en mlx-vlm, LM Studio u oMLX, que fueron verificados con el layout original `[8192, 1, 4]`.
- El recuento de parametros del nombre (35B/3B) no esta verificado; no debe usarse para estimar VRAM.
- El modelo solo declara soporte para ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los riesgos generales de modelos de lenguaje.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 si se redistribuye.
- Al ser una cuantizacion de 8 bits, puede haber degradacion de calidad frente al modelo BF16 original, aunque el router se mantiene en BF16.
- El modelo esta atado al ecosistema MLX/Apple Silicon; no es directamente desplegable en vLLM, TGI o llama.cpp con estos pesos.

## Enlaces

- Hugging Face: https://huggingface.co/corcoder/Swift-Qwen4-35B-A3B-MLX-8bit-BF16-router
- Modelo base (8-bit MLX): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Modelo BF16 fuente del router: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Motor splash: https://github.com/incoai/splash
- Issue de referencia del parche: https://github.com/incoai/splash/issues/1172
- Perfil del autor del modelo base: https://huggingface.co/ukisai
