# Duckets/Qwen4-35B-A3B-Splash-4bit

## Resumen

Qwen4-35B-A3B-Splash-4bit es un empaquetado del checkpoint Qwen4-35B-A3B (un modelo MoE multimodal de la familia Qwen4) preparado por el usuario Duckets para el motor de inferencia Splash de Inco AI. El modelo original es un transformer MoE de 40 capas con 256 expertos (8 activos por token), convertido desde el checkpoint oficial en BF16 mediante mlx_vlm 0.8.1 y el parche `patch_qwen4_moe()` de Unsloth, y cuantizado a MXFP4 (4,346 bits por peso, con routers y gates en 8-bit afín). El resultado ocupa 30,4 GB en 6 shards.

El paquete no modifica los pesos: replica el layout de mlx_vlm (claves bajo `language_model.`, tensores de experto `switch_mlp` apilados por capa, 333 claves del torre de visión) y añade un sidecar `splash-prep.json` que declara la familia, el drafter y los parámetros de muestreo. No incluye los pesos del cabezal MTP: Splash empareja el modelo con un drafter externo (RadixArk/Qwen4-35B-A3B-Dflash2) para decodificación especulativa.

Es relevante porque demuestra un flujo de despliegue de un MoE multimodal de gran tamaño en hardware Apple Silicon con decodificación especulativa, alcanzando 202 tok/s sostenidos en un M5 Max con 40 núcleos GPU, y porque documenta con detalle las incompatibilidades actuales con LM Studio (pack de Splash 1.7.4 sin la familia Qwen4). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 55.964.637.075 (~56B segun safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1.024K (1M) tokens, segun la prueba de humo del autor |
| Tipos de cuantizacion | MXFP4 (4,346 bits/peso), routers y gates en 8-bit afín; existe variante MXFP8 en repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout mlx_vlm, 6 shards, 30,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos por capa, de los cuales 8 se activan por token, lo que da lugar a la denominación A3B (unos 3B parámetros activos). Es multimodal: incluye una torre de visión con 333 claves en el checkpoint. El paquete conserva el layout de mlx_vlm con los tensores de experto `switch_mlp` apilados por capa y las claves del modelo de lenguaje bajo el prefijo `language_model.`. No se incluyen los pesos del cabezal MTP (multi-token prediction).

La conversión parte del checkpoint oficial `Qwen/Qwen4-35B-A3B` en BF16 y se realiza con mlx_vlm 0.8.1 más el parche `patch_qwen4_moe()` de Unsloth. La cuantización es MXFP4 con routers y gates en 8-bit afín. El autor no documenta en esta ficha el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la información disponible. La innovación práctica del paquete es la integración con decodificación especulativa mediante el drafter Dflash2, con una tasa de aceptación de borradores de aproximadamente 2,5 tokens por ciclo.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante la plantilla del propio modelo: low, high, xhigh y off (no hay nivel medium).
- Razonamiento matemático: la prueba de humo del autor reporta 13 aciertos en una batería de matemáticas (391/13 correctos).
- Comprensión visual: la sonda de visión identifica correctamente el color de una imagen sólida ("light red").
- Decodificación especulativa: soporta el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para acelerar la generación.
- Contexto largo: servido a la ventana completa de 1M tokens en la verificación del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes: el autor advierte de un bucle de repetición dentro del bloque de razonamiento en sesiones largas con arneses de agente que reinyectan el razonamiento previo (por ejemplo, Hermes) sobre el serve DFlash.

## Casos de uso

- Inferencia local en Apple Silicon: el paquete está pensado para `splash serve` sobre Macs con chip M-series; el autor mide 202 tok/s sostenidos en un M5 Max con 40 núcleos GPU, lo que permite servir un MoE de ~56B en un equipo de sobremesa.
- Despliegue con decodificación especulativa: apuntando `--draft-model` al drafter pristine RadixArk/Qwen4-35B-A3B-Dflash2 se obtiene la ruta rápida (202,0 y 190,9 tok/s en dos ejecuciones), adecuada para aplicaciones interactivas que exigen baja latencia.
- Procesamiento de documentos largos: con 1M tokens de contexto, el modelo puede ingerir manuales, expedientes o bases de código completas en una sola pasada sin troceado.
- Tareas multimodales: la torre de visión permite clasificar o describir imágenes, útil en pipelines de moderación de contenido o etiquetado semiautomático.
- Razonamiento matemático asistido: los niveles de esfuerzo de razonamiento permiten ajustar el coste computacional según la dificultad de la consulta, desde respuestas rápidas (off) hasta análisis profundos (xhigh).
- Entornos sin conexión: el autor documenta un arranque totalmente local con `--model-dir` y `--draft-model`, sin contacto con el Hub, apto para despliegues air-gapped.
- Pruebas de integración con LM Studio: sirve como referencia para validar la familia Qwen4 en el motor Splash de LM Studio una vez que su pack incluya Splash 1.7.6 o posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de su prueba de humo y de rendimiento de decodificación:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion sostenida con drafter pristine | 202,0 y 190,9 tok/s | M5 Max 40 GPU, Splash 1.7.6, generaciones de 2.000 tokens, temp 1.0, top_p 0.95, top_k 20 |
| Decodificacion sostenida con drafter parcheado | 140,9 y 129,8 tok/s | Mismas condiciones; parche de config (`is_causal: false`, `num_target_layers: 40`) |
| Aceptacion de borradores | ~2,5 tok/ciclo | Con drafter pristine |
| Ráfaga de decodificacion | 194,6 tok/s | 400 tokens, 945 borradores / 255 aceptados; cifra de ráfaga, superada por las sostenidas |
| Bateria de matematicas | 391 / 13 correctos | Prueba de humo del autor |
| Sonda de vision | Correcta ("light red") | Imagen solida roja |

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 30,4 GB en 6 shards; en Apple Silicon unificado se necesita al menos esa cantidad de memoria unificada más el drafter y el overhead del motor.
- GPU recomendadas: el autor verifica funcionamiento en un M5 Max con 40 núcleos GPU; no hay datos de rendimiento en GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX, específico de Apple Silicon.
- GPU de consumo: cabe en equipos Apple con memoria unificada suficiente (Mac Studio, MacBook Pro de gama alta); no es ejecutable en GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: Splash 1.7.6 o posterior en modo standalone (`splash serve`); LM Studio no puede seleccionar este paquete actualmente porque su pack de Splash 1.7.4 no incluye la familia qwen4_moe. La ruta GGUF del mismo modelo sí carga en LM Studio.
- Latencia y throughput: 202 tok/s sostenidos con el drafter pristine; el uso de una copia parcheada del drafter reduce el rendimiento a ~130-141 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Splash-4bit (este) | ~56B totales, 3B activos | 1M | MXFP4 | Apache 2.0 | Splash standalone 1.7.6+; LM Studio pendiente |
| Duckets/Qwen4-35B-A3B-Splash-8bit | ~56B totales, 3B activos | 1M | MXFP8 | Apache 2.0 | Splash standalone 1.7.6+ |
| Duckets/Qwen4-35B-A3B-MLX-mxfp4 | ~56B totales, 3B activos | 1M | MXFP4 | Apache 2.0 | MLX genérico; LM Studio MLX pendiente de mlx-vlm 0.8.3 |
| Qwen/Qwen4-35B-A3B (BF16) | ~56B totales, 3B activos | 1M | BF16 | Apache 2.0 | Checkpoint oficial |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El paquete no incluye los pesos del cabezal MTP; requiere el drafter externo RadixArk/Qwen4-35B-A3B-Dflash2 para la decodificación especulativa, que Splash descarga automáticamente o se indica con `--draft-model`.
- Con el drafter parcheado (config `is_causal: false`, `num_target_layers: 40`) el rendimiento cae de ~200 a ~130-141 tok/s; el autor recomienda usar la copia pristine.
- En sesiones largas con arneses de agente que reinyectan el razonamiento previo (por ejemplo, Hermes) se ha verificado un bucle de repetición dentro del bloque de razonamiento sobre el serve DFlash; el serve GGUF con MTP activado no muestra este comportamiento.
- LM Studio no puede seleccionar este paquete con su pack de Splash 1.7.4 actual; se espera compatibilidad cuando el pack incluya Splash 1.7.6 o posterior.
- El modelo base MLX (Duckets/Qwen4-35B-A3B-MLX-mxfp4) no carga en el motor MLX de LM Studio hasta que este incorpore mlx-vlm 0.8.3 o posterior.
- Formato MLX: no es desplegable en GPUs NVIDIA ni en stacks de inferencia CUDA (vLLM, TGI) sin reconversión.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base oficial Qwen4-35B-A3B antes de producción.
- El nombre comercial (35B-A3B) no coincide con el recuento real de parámetros en safetensors (~56B), lo que puede confundir en la planificación de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-4bit
- Variante 8-bit: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-8bit
- Modelo base MLX: https://huggingface.co/Duckets/Qwen4-35B-A3B-MLX-mxfp4
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Splash (Inco AI): https://github.com/incoai/splash
- Checkpoint oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
