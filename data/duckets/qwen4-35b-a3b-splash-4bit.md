# Duckets/Qwen4-35B-A3B-Splash-4bit

## Resumen

Qwen4-35B-A3B-Splash-4bit es un empaquetado cuantizado en 4 bits (MXFP4) del modelo multimodal Qwen4-35B-A3B, preparado por el usuario Duckets para el motor de inferencia Splash de Inco AI. El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos (8 activos por token), convertido desde el checkpoint oficial en BF16 mediante mlx_vlm 0.8.1 y el parche `patch_qwen4_moe()` de Unsloth. El resultado ocupa 30,4 GB repartidos en 6 shards, con los routers y compuertas en precisión afín de 8 bits y un promedio de 4,346 bits por peso.

La relevancia de este paquete reside en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware Apple Silicon mediante MLX, combinando cuantizacion agresiva con decodificacion especulativa sin perdida (DFlash2). El paquete no incluye los pesos del cabezal MTP: Splash empareja su propio modelo borrador, recomendandose el checkpoint oficial `incoai/Qwen4-35B-A3B-DFlash2`, afinado sobre datos de contexto largo.

La model card documenta un problema relevante en produccion: un bucle de repeticion en sesiones de agente largas cuando el harness reinyecta el razonamiento previo del modelo en el historial. El fallo se ha verificado de forma independiente y persiste en Splash 1.7.8; la mitigacion recomendada es un presupuesto de tokens de razonamiento (`--thinking-token-budget`), no el cambio de borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-35B-A3B), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 55.964.637.075 (55,96 mil millones, segun safetensors) |
| Parametros activos | 8 de 256 expertos por token (total activo no disponible) |
| Longitud de contexto | 128k tokens (mencionado en la seccion de bucle de repeticion; contexto nativo del modelo base no confirmado) |
| Tipos de cuantizacion | MXFP4 (4,346 bits/peso; routers y compuertas en afín de 8 bits); existe variante MXFP8 en repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout mlx_vlm, 6 shards, 30,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos, de los cuales se activan 8 por token, e incluye una torre de vision (333 claves en el layout de pesos). Este paquete concreto no entrena el modelo: es una conversion y cuantizacion del checkpoint oficial BF16 `Qwen/Qwen4-35B-A3B` realizada con mlx_vlm 0.8.1 y el parche `patch_qwen4_moe()` de Unsloth. La cuantizacion MXFP4 aplica 4,346 bits por peso, manteniendo routers y compuertas en afín de 8 bits para preservar la calidad del enrutamiento de expertos.

El paquete se disena para funcionar con decodificacion especulativa DFlash2, que es sin perdida: el borrador propone tokens y el modelo objetivo verifica cada uno, de modo que la distribucion de salida coincide bit a bit con la del objetivo independientemente del borrador adjunto. El borrador recomendado es `incoai/Qwen4-35B-A3B-DFlash2`, afinado por Inco sobre datos de contexto largo a partir del Dflash2 de RadixArk; no se incluye en el repositorio y Splash lo descarga automaticamente o se apunta con `--draft-model`. Los pesos no incluyen el cabezal MTP. La configuracion de muestreo por defecto es temperatura 1.0, top_p 0.95 y top_k 20, y el esfuerzo de razonamiento se controla mediante la plantilla del modelo con los niveles low, high, xhigh y off (sin medium).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (low, high, xhigh, off).
- Procesamiento multimodal: incluye torre de vision con 333 claves en el layout de pesos.
- Razonamiento multi-paso y uso en agentes, con advertencia de bucle de repeticion en sesiones largas.
- Decodificacion especulativa sin perdida mediante DFlash2 (borrador externo).
- Integracion con el motor Splash y con LM Studio (a partir del pack `@18`, basado en Splash 1.7.7).
- Soporte de presupuesto de tokens de razonamiento (`--thinking-token-budget`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el paquete MXFP4 de 30,4 GB esta pensado para ejecutarse con MLX en equipos con memoria unificada suficiente, permitiendo servir un MoE multimodal sin GPU dedicada.
- Sesiones de agente de contexto largo: con 128k tokens de ventana, el modelo puede mantener historiales extensos, siempre que se aplique un presupuesto de tokens de razonamiento para evitar el bucle de repeticion documentado.
- Tareas multimodales: la torre de vision incluida permite procesar imagenes junto con texto en pipelines de analisis de documentos o descripcion de contenido visual.
- Despliegue con decodificacion especulativa: emparejando el modelo con el borrador `incoai/Qwen4-35B-A3B-DFlash2` se acelera la generacion manteniendo paridad exacta de salida, adecuado para entornos interactivos.
- Prototipado en LM Studio: el pack `@18` de LM Studio permite cargar y servir el paquete directamente, util para evaluacion rapida sin montar infraestructura propia.
- Razonamiento con esfuerzo configurable: los niveles low, high y xhigh permiten ajustar el coste computacional segun la tarea, desde respuestas rapidas hasta razonamiento profundo.
- Evaluacion comparativa de cuantizaciones: disponer de variantes MXFP4 y MXFP8 en repos hermanos facilita medir el compromiso entre tamano y calidad en hardware MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 30,4 GB de pesos en MXFP4; se necesita memoria unificada o VRAM suficiente para cargar los 6 shards mas el borrador DFlash2.
- Hardware objetivo: Apple Silicon con MLX (memoria unificada); el paquete esta empaquetado para el motor Splash, no para CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no disponible en la informacion proporcionada; el layout mlx_vlm apunta a ejecucion en Apple Silicon.
- Cabe en consumer GPU: no confirmado; en equipos Apple con memoria unificada de 32 GB o superior es el escenario plausible segun el tamano del repo.
- Opciones de despliegue: Splash 1.7.6 o superior (`splash serve`), LM Studio con el pack `@18` (Splash 1.7.7), y la ruta GGUF de Qwen4-35B-A3B en LM Studio.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash2 mejora la velocidad respecto a la decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Splash-4bit (este) | 55,96 mil millones totales, MoE 8/256 | 128k | MXFP4 | Apache 2.0 | Hugging Face, Splash, LM Studio |
| Qwen4-35B-A3B-Splash-8bit | mismo modelo base | 128k | MXFP8 | Apache 2.0 | Hugging Face (repo hermano de Duckets) |
| Qwen4-35B-A3B-MLX-mxfp4 | mismo modelo base | no disponible | MXFP4 | Apache 2.0 | Hugging Face (repo base de Duckets) |
| Qwen4-35B-A3B (BF16 oficial) | mismo modelo base | no disponible | BF16 | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Bucle de repeticion en sesiones de agente largas: cuando el harness reinyecta el razonamiento previo en el historial, el modelo puede entrar en un ciclo dentro del bloque de razonamiento y no emitir la etiqueta de cierre think, agotando el contexto (se observo una ejecucion de 55.874 tokens de salida que lleno los 128k). Verificado de forma independiente y presente en Splash 1.7.8.
- El cambio de borrador no corrige el bucle: la decodificacion especulativa es sin perdida y la salida coincide bit a bit con la del objetivo; solo afecta a velocidad y tasa de aceptacion.
- Los ajustes de muestreo no resuelven el bucle: temperatura 0.6 falla, repetition_penalty 1.05 falla y 1.1 solo ayuda parcialmente. La mitigacion recomendada es el presupuesto de tokens de razonamiento.
- En LM Studio, el control de presupuesto de razonamiento estuvo roto para Splash hasta la version 0.4.30 (Bionic 1.2.5); es necesario actualizar si se sirve por esa via.
- LM Studio puede enrutar por defecto la carpeta al motor MLX en lugar del motor Splash; hay que seleccionar el runtime Splash manualmente.
- Los pesos no incluyen el cabezal MTP; es necesario emparejar un borrador externo.
- Idiomas soportados y sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del borrador DFlash2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-4bit
- Variante 8 bits: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-8bit
- Modelo base MLX: https://huggingface.co/Duckets/Qwen4-35B-A3B-MLX-mxfp4
- Borrador recomendado: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Borrador RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Splash (Inco AI): https://github.com/incoai/splash
- Issue #1050 de incoai/splash (bucle de repeticion en este modelo): https://github.com/incoai/splash/issues/1050
- Issue #326 de incoai/splash (reproduccion del bucle en llama.cpp): https://github.com/incoai/splash/issues/326
