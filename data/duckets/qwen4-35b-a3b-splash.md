# Duckets/Qwen4-35B-A3B-Splash

## Resumen

Qwen4-35B-A3B-Splash es un empaquetado del checkpoint Qwen4-35B-A3B (un modelo multimodal de arquitectura MoE desarrollado por el equipo Qwen de Alibaba) preparado por el usuario Duckets para el motor de inferencia Splash de Inco AI. El modelo original es un transformer MoE de 40 capas con 256 expertos y 8 activos por token, convertido desde el checkpoint oficial BF16 mediante mlx_vlm 0.8.1 y el parche `patch_qwen4_moe()` de Unsloth. Este repositorio concreto contiene la cuantizacion MXFP4 (4,346 bits por peso, con routers y gates en 8-bit affine), lo que deja el paquete en 30,4 GB repartidos en 6 shards.

La relevancia del paquete es que adapta un modelo grande a hardware de consumo mediante cuantizacion agresiva y decodificacion especulativa. El repositorio no incluye pesos MTP: Splash empareja el modelo con un drafter externo (recomendado `incoai/Qwen4-35B-A3B-DFlash2`, afinado sobre datos de contexto largo), lo que acelera la generacion sin alterar la distribucion de salida del modelo objetivo. La licencia es Apache 2.0 y el formato de pesos es safetensors en layout mlx_vlm.

El modelo soporta modo de razonamiento configurable (low, high, xhigh, off) mediante su plantilla de prompt, y la model card documenta un problema conocido de bucle de repeticion en sesiones de agente largas cuando el historial reproduce razonamiento previo. El paquete esta pensado para servirse con Splash 1.7.6 o superior, y tambien funciona en LM Studio a partir del pack `@18` (basado en Splash 1.7.7).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-35B-A3B), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | 8 de 256 expertos por token (el nombre "A3B" sugiere ~3B activos; no confirmado de forma explicita en la informacion) |
| Longitud de contexto | 128k (mencionado en la seccion de bucles de repeticion) |
| Tipos de cuantizacion | MXFP4 (4,346 bits/peso; routers y gates en 8-bit affine). Existe version MXFP8 en repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout mlx_vlm, 6 shards, 30,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas, 256 expertos y 8 expertos activos por token, e incluye una torre de vision (333 claves de vision en el layout). Este paquete concreto no reentrena el modelo: parte del checkpoint oficial `Qwen/Qwen4-35B-A3B` en BF16 y lo convierte con mlx_vlm 0.8.1 y el parche `patch_qwen4_moe()` de Unsloth, aplicando cuantizacion MXFP4 a 4,346 bits por peso con routers y gates preservados en 8-bit affine para mantener estabilidad en el enrutamiento.

La innovacion tecnica del paquete es la integracion con decodificacion especulativa DFlash2 de Splash. El repositorio no lleva pesos MTP; en su lugar, Splash empareja el modelo objetivo con un drafter externo (`incoai/Qwen4-35B-A3B-DFlash2`, afinado por Inco sobre datos de contexto largo a partir de RadixArk Dflash2). La verificacion es sin perdida: el drafter propone tokens y el modelo objetivo verifica cada uno, de modo que la distribucion de salida es identica bit a bit con cualquier drafter (paridad del 100% medida entre los drafters incoai y RadixArk). No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable mediante plantilla: low, high, xhigh, off (sin nivel medium).
- Capacidades multimodales: el modelo base incluye torre de vision (333 claves de vision en el layout), por lo que procesa imagenes ademas de texto.
- Razonamiento multi-paso y modo "thinking" controlado por presupuesto de tokens (`--thinking-token-budget` en Splash).
- Decodificacion especulativa sin perdida mediante drafter DFlash2 externo, con aceleracion de generacion.
- Integracion con harnesses de agente (mencionados Hermes y grok-local), aunque con caveats documentados sobre bucles de repeticion.
- Sampling por defecto alineado con el generation_config del checkpoint: temperatura 1.0, top_p 0.95, top_k 20.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Idiomas soportados: no disponible.

## Casos de uso

- Razonamiento asistido en local con hardware de consumo: el paquete MXFP4 de 30,4 GB permite ejecutar un MoE de 56B parametros totales en equipos Apple Silicon mediante MLX y Splash, con modo de razonamiento controlable por presupuesto de tokens.
- Analisis de documentos e imagenes: la torre de vision del modelo base permite procesar capturas, diagramas o PDFs renderizados junto con texto en una misma ventana de 128k tokens.
- Aceleracion de inferencia en produccion: el emparejamiento con el drafter DFlash2 reduce el coste por token generado sin alterar la distribucion de salida, adecuado para servir cargas interactivas donde la latencia importa.
- Experimentacion con decodificacion especulativa: el paquete sirve como banco de pruebas para comparar drafters (incoai frente a RadixArk) y medir tasas de aceptacion y throughput con paridad de salida garantizada.
- Prototipado de agentes con contexto largo: la ventana de 128k permite mantener historiales extensos, aunque requiere mitigaciones (presupuesto de thinking, eliminacion de razonamiento reproducido) para evitar bucles de repeticion.
- Despliegue en LM Studio: a partir del pack `@18` (Splash 1.7.7), el paquete se sirve directamente en LM Studio, util para evaluacion rapida por parte de desarrolladores sin infraestructura propia.
- Evaluacion comparativa de cuantizaciones: la existencia de la variante MXFP8 en repo hermano permite medir el compromiso entre calidad y memoria en la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 30,4 GB de pesos en MXFP4, mas overhead de KV cache para contexto de hasta 128k (el consumo de KV cache no se detalla en la informacion).
- El paquete esta orientado a MLX, lo que implica Apple Silicon (memoria unificada) como plataforma principal; no se confirma soporte CUDA en la informacion.
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en equipos con 32 GB o mas de memoria unificada (Mac Studio, MacBook Pro con M3/M4 Max de 36 GB o superior). No se confirma en la informacion el comportamiento en A100, H100 o RTX 4090.
- Cabe en consumer hardware de Apple Silicon con memoria suficiente; no se confirma para GPUs de consumo NVIDIA.
- Opciones de despliegue: Splash 1.7.6 o superior (`splash serve --model ...`), LM Studio con el pack `@18` (Splash 1.7.7), y la ruta GGUF de Qwen4-35B-A3B en LM Studio. vLLM, llama.cpp, Ollama y TGI no se mencionan para este paquete.
- Latencia y throughput: no disponibles como cifras; la model card solo indica que la decodificacion especulativa acelera la generacion y que el drafter afecta a la tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Splash (este) | 55,96B totales, 8/256 expertos activos | 128k | MXFP4 (4,346 bits/peso) | Apache 2.0 | Hugging Face, Splash, LM Studio |
| Qwen4-35B-A3B-Splash-8bit | mismos pesos base | 128k | MXFP8 | Apache 2.0 | Hugging Face (repo hermano) |
| Qwen4-35B-A3B-MLX-mxfp4 (base de este) | 55,96B totales | 128k | MXFP4 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (oficial BF16) | 55,96B totales | 128k | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, contexto, cuantizacion y licencia.

## Limitaciones y advertencias

- Bucle de repeticion en sesiones de agente largas: cuando el historial reproduce razonamiento previo del modelo, este puede entrar en un ciclo dentro del bloque de razonamiento y no emitir la etiqueta think de cierre, agotando tokens hasta el corte del harness (un caso observado genero 55.874 tokens de salida y lleno los 128k de contexto). Prompts cortos no lo disparan.
- El bucle no se corrige con ajustes de sampling: temperatura 0.6 falla, repetition_penalty 1.05 falla y 1.1 solo ayuda parcialmente. Tampoco lo corrige el drafter, ya que la decodificacion especulativa es sin perdida y la distribucion es la del modelo objetivo.
- Mitigacion recomendada: presupuesto de tokens de thinking (`--thinking-token-budget` con `--thinking-end-text`). En LM Studio este control estuvo roto hasta la version 0.4.30 (Bionic 1.2.5); es necesario actualizar si se sirve por esa via.
- Problema registrado en upstream: issues #1050 (mismo modelo, bucle presente en Splash 1.7.8) y #326 (reproducido tambien en llama.cpp), lo que indica que el origen esta en la distribucion del modelo objetivo, no en el motor.
- El repositorio no incluye pesos MTP ni el drafter; es necesario que Splash lo descargue o apuntar `--draft-model` a una copia local.
- LM Studio puede enrutar por defecto la carpeta al motor MLX en lugar del motor Splash; hay que forzar el runtime Splash.
- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: no cuantificado en la informacion; aplican los riesgos habituales de modelos generativos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base oficial de Qwen.
- Idiomas soportados: no disponible, lo que limita la evaluacion de cobertura multilingue para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash
- Version 8-bit: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-8bit
- Checkpoint base MLX MXFP4: https://huggingface.co/Duckets/Qwen4-35B-A3B-MLX-mxfp4
- Drafter recomendado: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter alternativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Splash: https://github.com/incoai/splash
