# BobMcoy/Minimax-H3-Temporal-Latent-Upscaler

## Resumen

El repositorio `BobMcoy/Minimax-H3-Temporal-Latent-Upscaler` (v3.0) contiene un node pack independiente para ComfyUI y un modelo afinado de reescalado temporal en espacio latente `4x`, pensado para corregir el efecto de "smear" y "rope" que produce la generación de vídeo de MiniMax H3. El desarrollador es el usuario BobMcoy, no el equipo de MiniMax: se distribuye como proyecto independiente publicado en Hugging Face el 21 de noviembre de 2026 y actualizado el 22 de diciembre de 2026.

El problema técnico que ataca es la compresión temporal `4x` del VAE 3D de MiniMax H3. Esa compresión provoca que miembros en movimiento rápido, armas giratorias, monopatines, volteretas y paneos de cámara se conviertan en estelas fantasmales. La propuesta es reparar el movimiento rápido directamente en el espacio latente, manteniendo los fondos estáticos nítidos, conservando relaciones de aspecto arbitrarias (`16:9`, `9:16`, `1:1`) y respetando el sincronismo labial de audio estéreo de la Pasada 1.

La relevancia de este repositorio viene de su enfoque: un puerto puro en PyTorch y operadores nativos de ComfyUI, sin extensiones compiladas, que funciona en Windows y Linux con GPUs de 8 GB a 48 GB, admite dimensiones latentes impares y procesa clips `4x` de 10 segundos con menos de 1,2 GB de VRAM. Incluye además un checkpoint experimental V3-B de flujo rectificado residual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red temporal de reescalado latente para difusión de vídeo: `MotionWarpTemporalResampler`, `DeGhostTemporalBridge` con GroupNorm en fp32 y atención 3D en ventanas, y cabecera lateral `C16MotionRefiner`; pasada 1 sobre el DiT de MiniMax H3 (`Sol-H3-VAE` o VAE causal estándar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se procesan bloques de 17 fotogramas; ventana de atención de aproximadamente ±64 px) |
| Tipos de cuantizacion | no disponible de forma explícita; el checkpoint principal se distribuye en `bf16` (`minimax_h3_temporal_upscaler_4x_desmear_v3_bf16.safetensors`) y el experimental V3-B en `bf16` |
| Idiomas soportados | no disponibles (el proyecto es de generación y reescalado de vídeo, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`bf16`) |

## Arquitectura y entrenamiento

El modelo es una red de reescalado temporal latente afinada sobre el espacio latente de MiniMax H3. Consta de tres componentes principales descritos en la model card. Primero, `MotionWarpTemporalResampler`, que predice desplazamientos ópticos 2D por píxel y una puerta de mezcla de oclusión mediante `F.grid_sample` antes de la fusión temporal, para alinear saltos entre fotogramas de 40 a 120 px. Segundo, un `DeGhostTemporalBridge` de campo amplio que cambia la normalización interna a `GroupNorm` en `fp32` y añade atención 3D en ventanas de forma arbitraria con `F.scaled_dot_product_attention` y relleno/recorte automático, para eliminar estelas en un rango aproximado de ±64 px a cualquier resolución. Tercero, una cabecera lateral dedicada a los canales `ch16..23` (`C16MotionRefiner`) que desacopla la síntesis de canales auxiliares de la Pasada 2 respecto de `ch0..15`, con anclaje condicionado al movimiento de suelo fijo, lo que mantiene bloqueados los fondos estáticos (`f4_bg = 0.1517`).

El entrenamiento es de ajuste fino sobre MiniMax H3: no se publican datos sobre número de tokens, composición del conjunto de datos ni uso de RLHF/DPO o DPO. Sí se documentan resultados de la propia evaluación del autor: controles de calidad que reportan una reducción del 12,9 % en error de velocidad vertical del modo retrato con Hybrid-DMAD y del 15,4 % con Base MiniMax H3 estándar. La v3 añade además un checkpoint experimental V3-B de flujo rectificado residual (`temporal_checkpoint.py` autodetecta stock, V1, V2, V3 y V3-B; se selecciona con el widget opcional `rf_steps`). Otra novedad es la compatibilidad con Pasada 2 de 1 paso (`distilled_1step_desmear`), que reduce casi a la mitad el tiempo de la Pasada 2.

## Capacidades

- Corrección de movimiento rápido en vídeo generado por MiniMax H3: elimina el jarrón/estela provocado por la compresión temporal `4x` del VAE 3D, en patinetas, lanzas giratorias, volteretas y cámara rápida.
- Reescalado temporal adaptativo por bloques de 17 fotogramas: los bloques tranquilos se quedan a `1x`, el movimiento moderado pasa a `2x`, la acción rápida a `3x` y los arranques extremos a `4x` en una sola pasada.
- Filtrado automático de cortes duros en el latente de la Pasada 1 antes de puntuar el movimiento.
- Mantenimiento del sincronismo de audio estéreo y de los fotogramas clave de la Pasada 1 al expandir la línea de tiempo.
- Recorte por ventana de movimiento (`MiniMax H3 Crop Motion Window`) para procesar solo el bloque activo más un bloque ancla de 17 fotogramas a cada lado, y fusionar el resultado.
- Procesado de relación de aspecto nativa (`16:9`, `9:16`, `1:1`) y de dimensiones latentes impares.
- Pasada 3 opcional de pulido espacial HD (TaoMate-RefVSR o LBH 3D) para subir de 384p/480p a 768p, 1088p o hasta `4.0x`, re-codificando fotogramas clave I2V/FL2V e imágenes Ref2V a la resolución destino real.
- Decodificación a `24 fps` exactos mediante `MiniMax H3 Temporal VAE Decode`, descargando antes el DiT, con recuperación del número exacto de fotogramas original mediante `hold_map` y remux del audio estéreo de la Pasada 1.
- No se documentan capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes ni visión de imágenes; el alcance es específicamente vídeo.

## Casos de uso

- Limpieza de clips de acción generados con MiniMax H3: reprocesar la salida de la Pasada 1 para recuperar detalle en patinetas y extremidades rápidas que aparecen emborronadas; adecuado porque el modelo opera directamente en latente sin re-generar el vídeo completo.
- Deportes y eventos de alta velocidad: clips de skate, parkour o artes marciales donde la compresión temporal `4x` rompe el detalle de las extremidades; el bloque de movimiento se reescala a 4x y luego se fusiona sin alterar los segmentos tranquilos.
- Contenido de armas giratorias y efectos de acción: lanzas, espadas o barras rotando a gran velocidad, donde la Pasada 1 las convierte en "fideos" curvos; la Pasada 2 repara la geometría y la cara del sujeto.
- Animes y animación 2D vertical: clips `9:16` con cortes rápidos de espada y resplandores luminosos; el modelo recupera trazos de línea, mechones de pelo y chispas conservando la relación de aspecto vertical.
- Flujos de trabajo en ComfyUI para creadores con entrada I2V/FL2V y Ref2V: el node pack incluye cinco flujos predefinidos, con pasos opcionales de HD espacial y remux de audio, útil para producción de vídeo con audio estéreo ya sincronizado.
- Optimización de render con GPU de gama consumidora: con una RTX 4060 de 8 GB, el modelo procesa clips de 10 segundos del segmento en 4x usando menos de 1,2 GB de VRAM y sin extensiones compiladas, lo que encaja en corpus Personal de clipes.
- Producción de contenido para redes sociales verticales (TikTok/Shorts): el tamaño `9:16` está entrenado y el reescalado opcional a 768p/1088p permite entregar clips verticales sin cambiar de pipeline.
- Restauración de clips ya renderizados: a partir de un MP4 de la Pasada 1 con su mapa de retención (`hold_map`), se vuelven a mapear fotogramas y audio para corregir artefactos temporales sin volver a muestrear el DiT.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Reducción de error de velocidad en vertical, Hybrid-DMAD | 12,9 % |
| Reducción de error de velocidad en vertical, Base MiniMax H3 | 15,4 % |
| Fondo estático (`f4_bg`) | 0,1517 |
| Pasada 2 de 1 paso | `distilled_1step_desmear`; se reporta cierre de brecha con `distilled_2step` en armas giratorias y acrobacias |

Los benchmark citados son los del autor en la model card; no se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K o similares), que no aplican a un upscaler temporal de vídeo. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1,2 GB para clips `4x` de 10 segundos según la model card; el rango de GPUs soportado va de 8 GB a 48 GB.
- GPUs compatibles: no se listan modelos concretos; se indica funcionamiento en Windows y Linux con GPUs de 8 GB a 48 GB. El flujo de ejemplo reporta velocidades típicas en una RTX 4060 de 8 GB.
- GPU de gama consumidora: sí, cabe en una RTX 4060 de 8 GB según el autor.
- Formato de despliegue: node pack de ComfyUI con workflows en `workflows/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma cuantitativa; se dice que la Pasada 2 de 1 paso "reduce casi a la mitad" el tiempo de la Pasada 2 en armas giratorias y acrobacias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Temporal-Latent-Upscaler v3.0 | no disponible | no disponible (ventana de atención ±64 px) | reducción de 12,9 %/15,4 % de error de velocidad en vertical según el autor | no disponible | Hugging Face: `BobMcoy/Minimax-H3-Temporal-Latent-Upscaler` |
| MiniMax-H3-Temporal-Latent-Upscaler V3-B (experimental, mismo repo) | no disponible | no disponible | checkpoint rectificado residual, seleccionable con `rf_steps` | no disponible | incluido en el mismo repo |
| TaoMate-RefVSR | no disponible | no disponible | no disponible | no disponible | usado como opción de Pasada 3 HD en este node pack |
| LBH 3D | no disponible | no disponible | no disponible | no disponible | usado como opción de Pasada 3 HD en este node pack |

No se dispone de comparativa numérica con otros upscalers temporales en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible en el repositorio: no se puede asumir uso comercial sin contacto previo con el autor.
- Es un proyecto de un desarrollador independiente (BobMcoy) y no un modelo oficial de MiniMax; el autor lo publica como node pack y checkpoint fine-tuned para MiniMax H3.
- No se distribuyen datos sobre composición del conjunto de entrenamiento, número de tokens, sesgos ni evaluación independiente.
- El rendimiento reportado se basa en métricas internas del autor (error de velocidad, f4_bg) y en comparaciones visuales; no hay evaluación por terceros.
- El modelo depende del ecosistema ComfyUI y de los nodos y workflows incluidos; no es un modelo de inferencia autónomo.
- La Pasada 3 HD requiere modelos externos (TaoMate-RefVSR o LBH 3D), con sus propias dependencias y licencias.
- La Pasada 2 con `distilled_1step_desmear` es más rápida pero la model card solo garantiza calidad comparable en algunos casos (armas giratorias y acrobacias); en casos concretos puede dejar detalles.
- El checkpoint V3-B está marcado como experimental y no se recomienda como opción por defecto.
- El número de descargas es 0 y el tamaño del repositorio aparece como 0,0 GB en los metadatos, lo que sugiere que los pesos pueden no estar accesibles o que el repositorio está incompleto en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/BobMcoy/Minimax-H3-Temporal-Latent-Upscaler
- Repo de demos citado en la model card: `demos/` (README) y archivos en `demos/`
- Workflows citados: `workflows/` (con `01_Tempora` truncado en la información disponible)
- Script de carga citado: `temporal_checkpoint.py`
- Checkpoint experimental citado: `minimax_h3_temporal_upscaler_4x_desmear_v3b_rf_exp_bf16.safetensors`
- Checkpoint principal citado: `minimax_h3_temporal_upscaler_4x_desmear_v3_bf16.safetensors`
