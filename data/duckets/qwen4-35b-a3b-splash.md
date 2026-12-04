# Duckets/Qwen4-35B-A3B-Splash

## Resumen

Qwen4-35B-A3B-Splash es un empaquetado del checkpoint Qwen4-35B-A3B preparado por el usuario Duckets para el runtime Splash de Inco AI. El modelo base es un transformer MoE multimodal de Qwen con 40 capas y 256 expertos (8 activos por token), convertido desde el checkpoint oficial BF16 mediante mlx_vlm 0.8.1 y el parche `patch_qwen4_moe()` de Unsloth, y cuantizado en MXFP4 (4,346 bits por peso, con routers y gates en 8-bit affine). El resultado ocupa 30,4 GB repartidos en 6 shards.

La particularidad de este repositorio no es el modelo en sí, sino el formato: los pesos están dispuestos en el layout de mlx_vlm (claves bajo `language_model.`, tensores de expertos apilados por capa en `switch_mlp`, 333 claves del torre de visión y sin pesos MTP) y se acompañan de un sidecar `splash-prep.json` que declara familia, draft y parámetros de muestreo. El modelo borrador asociado es RadixArk/Qwen4-35B-A3B-Dflash2, que Splash selecciona automáticamente para esta familia y que no se incluye en la carpeta.

Es relevante ahora porque permite ejecutar un MoE multimodal de gran tamaño en hardware Apple Silicon con decodificación especulativa activa, algo que los backends convencionales todavía no soportan: la propia model card documenta que la versión de mlx-vlm incluida en LM Studio a fecha de diciembre de 2026 no puede cargar `qwen4_moe` por falta del módulo `mlx_vlm.speculative.drafters.qwen4_moe`. El paquete está pensado para Splash 1.7.6 o superior, la primera release cuyo motor y tabla de familias incluyen este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 40 capas, 256 expertos con 8 activos por token |
| Parametros totales | 55.964.637.075 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4,346 bits/peso, routers y gates en 8-bit affine); existe variante MXFP8 en Duckets/Qwen4-35B-A3B-Splash-8bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos sujetos a licencia Qwen; el draft DFlash2 es de RadixArk) |
| Formato de pesos | safetensors en layout mlx_vlm (6 shards, 30,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, de los cuales se activan 8 por token, lo que da lugar a la denominación A3B (aproximadamente 3B de parámetros activos). Incluye una torre de visión con 333 claves en el checkpoint, por lo que se trata de un modelo multimodal. El checkpoint de este repositorio no incorpora la cabeza MTP (multi-token prediction): las claves `mtp` están ausentes y Splash empareja su propio modelo borrador para la decodificación especulativa.

La conversión se realizó desde el checkpoint oficial BF16 `Qwen/Qwen4-35B-A3B` con mlx_vlm 0.8.1 y el parche `patch_qwen4_moe()` de Unsloth. La cuantización MXFP4 deja los pesos en 4,346 bits de media y mantiene routers y gates en 8-bit affine para preservar la calidad del enrutamiento de expertos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica del paquete es la integración con el motor de decodificación especulativa de Splash, que combina el modelo objetivo con el draft DFlash2 de RadixArk.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante la plantilla del propio modelo: low, high, xhigh y off (no existe nivel medium).
- Procesamiento de imagen: la torre de visión está presente en el checkpoint y la prueba de humo documentada responde correctamente a una sonda visual con una imagen de color rojo sólido.
- Razonamiento matemático: la model card reporta una batería de matemáticas con 391 aciertos sobre 13 (dato tal cual aparece en la documentación del autor).
- Decodificación especulativa con el draft DFlash2, que acelera la generación manteniendo la distribución del modelo objetivo.
- Muestreo por defecto alineado con `generation_config`: temperatura 1.0, top_p 0.95, top_k 20.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el paquete está diseñado para ejecutarse con `splash serve` sobre Metal, lo que permite servir un MoE multimodal de 30,4 GB en un Mac con memoria unificada suficiente, sin depender de GPUs dedicadas.
- Generación de texto interactiva de baja latencia: con la decodificación especulativa activa, la model card reporta 194,6 tok/s en decodificación en streaming sobre 400 tokens (945 tokens borrador generados, 255 aceptados), lo que lo hace adecuado para asistentes conversacionales en local.
- Procesamiento de documentos con componente visual: la torre de visión permite describir o interpretar imágenes junto con texto, útil para tareas de extracción de información de capturas o diagramas.
- Razonamiento matemático asistido: los niveles de esfuerzo de razonamiento (high, xhigh) permiten ajustar el coste computacional según la dificultad del problema, útil en entornos educativos o de verificación de cálculos.
- Experimentación con decodificación especulativa: investigadores que quieran evaluar el impacto del draft DFlash2 sobre un MoE de 256 expertos pueden usar este paquete como banco de pruebas reproducible con Splash 1.7.6.
- Despliegue en pipelines de MLX: al mantener el layout de mlx_vlm, el checkpoint puede cargarse también en el motor MLX de Unsloth Studio y en generación MLX estándar, lo que facilita integrarlo en flujos de experimentación ya existentes.
- Servicio concurrente en estación de trabajo: la prueba de humo documentada se realizó mientras Unsloth Studio tenía el mismo modelo cargado para otras aplicaciones, lo que sugiere que el paquete tolera convivencia con otros procesos que consumen memoria unificada.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| Batería de matemáticas | 391 / 13 correctos | Prueba de humo del autor, Splash 1.7.6, 2026-12-04 |
| Sonda visual | Correcta ("light red" sobre imagen roja sólida) | Prueba de humo del autor |
| Decodificación en streaming | 194,6 tok/s sobre 400 tokens | Con especulación activa: 945 borradores, 255 aceptados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son pruebas de humo del autor y no constituyen una evaluación comparativa rigurosa.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 30,4 GB solo para los pesos en MXFP4, más overhead del runtime, del draft DFlash2 y de la caché KV; se recomienda un mínimo de 48 GB de memoria unificada y 64 GB o más para contexto largo.
- GPU recomendadas: el paquete está orientado a Apple Silicon con Metal; no se documentan requisitos para GPUs NVIDIA o AMD en la información disponible.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con memoria unificada de 64 GB o superior (Mac Studio, MacBook Pro de gama alta); en GPUs de consumo tipo RTX 4090 (24 GB) no cabe en esta cuantización.
- Opciones de despliegue: Splash 1.7.6 o superior (`splash serve`), motor MLX de Unsloth Studio y generación MLX estándar. LM Studio no puede cargar `qwen4_moe` a fecha de 2026-12-04 por falta del módulo de drafters en su backend mlx-vlm.
- Latencia y throughput: 194,6 tok/s en decodificación en streaming sobre 400 tokens con especulación activa, según la prueba de humo del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Splash (este) | 55,96B totales, ~3B activos | no disponible | MXFP4 | Apache-2.0 | Hugging Face, runtime Splash |
| Duckets/Qwen4-35B-A3B-MLX-mxfp4 | mismos pesos | no disponible | MXFP4 | Apache-2.0 | Hugging Face, MLX |
| Duckets/Qwen4-35B-A3B-Splash-8bit | mismos pesos | no disponible | MXFP8 | Apache-2.0 | Hugging Face, runtime Splash |
| RadixArk/Qwen4-35B-A3B-Dflash2 | modelo borrador | no disponible | no disponible | de RadixArk | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. Las alternativas listadas comparten los mismos pesos base y difieren en cuantización, layout y empaquetado para el runtime.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-04): es un artefacto reciente y sin validación comunitaria.
- La prueba de matemáticas reportada (391/13) es un dato de la model card que no se corresponde con un formato estándar de evaluación; no debe interpretarse como una métrica de calidad comparable.
- LM Studio no puede cargar este modelo a fecha de la publicación por una carencia de su backend mlx-vlm; solo funciona con Splash 1.7.6 o superior.
- El modelo borrador DFlash2 no está incluido en la carpeta y debe descargarse por separado o indicarse con `--draft-model`; sin él no hay decodificación especulativa.
- No se incluyen los pesos MTP, por lo que cualquier flujo que dependa de la cabeza de multi-token prediction del modelo original no funcionará con este paquete.
- La licencia Apache-2.0 del empaquetado no sustituye a la licencia de los pesos originales de Qwen ni a la del draft de RadixArk; conviene revisar ambas antes de un uso comercial.
- No hay información sobre sesgos, tasas de alucinación, idiomas soportados ni comportamiento en contextos largos.
- El rendimiento de 194,6 tok/s se midió en un equipo concreto y con el modelo conviviendo con otro proceso; no es una cifra garantizada en otros hardware.
- El nombre comercial (35B-A3B) no coincide con el recuento real de safetensors (55,96B parámetros totales); conviene tenerlo en cuenta al planificar memoria.

## Enlaces

- [Duckets/Qwen4-35B-A3B-Splash en Hugging Face](https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash)
- [Duckets/Qwen4-35B-A3B-MLX-mxfp4](https://huggingface.co/Duckets/Qwen4-35B-A3B-MLX-mxfp4)
- [Duckets/Qwen4-35B-A3B-Splash-8bit](https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-8bit)
- [RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Repositorio de Splash (Inco AI)](https://github.com/incoai/splash)
