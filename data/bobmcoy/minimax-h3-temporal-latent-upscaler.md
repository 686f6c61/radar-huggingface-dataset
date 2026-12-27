# BobMcoy/Minimax-H3-Temporal-Latent-Upscaler

## Resumen

Minimax H3 Temporal Latent Upscaler (De-Smear / De-Rope) v3.0 es un paquete de nodos para ComfyUI y un modelo de reescalado temporal latente 4x afinado sobre MiniMax H3. Lo publica el usuario BobMcoy y aborda un problema concreto del VAE 3D de MiniMax H3: la compresión temporal 4x provoca que el movimiento rápido (miembros, armas en rotación, monopatines, giros, paneos de cámara) se emborrone o deje estelas fantasma en la primera pasada. El modelo repara ese movimiento directamente en espacio latente, manteniendo los fondos estáticos nítidos y conservando la sincronía labial del audio estéreo original.

La versión 3.0 no es un modelo de lenguaje sino un componente de difusión vídeo: introduce alineamiento con deformación de movimiento (`MotionWarpTemporalResampler`), un puente de temporal de-ghosting en fp32 con atención 3D ventaneada de forma arbitraria (`DeGhostTemporalBridge`), una cabeza lateral dedicada para los canales auxiliares `ch16..23` (`C16MotionRefiner`) y soporte para pasada 2 en un solo paso. Todo está implementado en PyTorch nativo y operaciones de ComfyUI, sin extensiones compiladas, y se distribuye como checkpoint safetensors bf16 junto con seis flujos de trabajo de ComfyUI.

Es relevante porque ataca uno de los cuellos de botella más visibles de pipelines de generación de vídeo con compresión temporal agresiva: la pérdida de detalle en movimiento rápido, sin tener que regenerar el vídeo completo ni degradar el audio ni el resto de la escena.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red temporal latente sobre MiniMax H3 (resampler temporal con deformación de movimiento, puente de de-ghosting con atención 3D ventaneada, cabeza lateral C16MotionRefiner); variante experimental V3-B con flujo rectificado residual |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa bloques de 17 fotogramas y ventanas de la ráfaga activa con un bloque ancla de 17 fotogramas a cada lado |
| Tipos de cuantización | bf16 (checkpoint por defecto `minimax_h3_temporal_upscaler_4x_desmear_v3_bf16.safetensors`); checkpoint experimental V3-B RF en bf16 |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente es un ampliador temporal latente nativo 4x optimizado específicamente sobre los latentes de la pasada 1 de MiniMax H3. La primera pieza es `MotionWarpTemporalResampler`, que predice desplazamientos ópticos 2D por píxel y una puerta de mezcla de oclusión mediante `F.grid_sample` antes de la fusión temporal, de modo que saltos inter-fotograma grandes (40–120 px) se alinean correctamente. La segunda es `DeGhostTemporalBridge`, que conmuta la normalización interna a `GroupNorm` en fp32 y añade atención 3D ventaneada de forma arbitraria usando `F.scaled_dot_product_attention` con padding y unpadding automáticos, cubriendo un radio de de-ghosting de aproximadamente ±64 px a cualquier resolución. La tercera es `C16MotionRefiner`, una cabeza lateral sobre los canales auxiliares `ch16..23` que desacopla la síntesis de la pasada 2 de `ch0..15` con anclaje condicionado por movimiento de suelo fijo.

El flujo de trabajo puntúa el movimiento de cada bloque de 17 fotogramas directamente sobre el latente de la pasada 1, filtrando cortes duros automáticamente, y asigna un factor de ampliación creciente: bloques calmos a 1x, movimiento moderado a 2x, acción rápida a 3x y ráfagas extremas a 4x en una sola pasada. Solo se expanden las ráfagas rápidas, recortando una ventana de movimiento activa que se repara en una o dos pasos de difusión (`distilled_1step_desmear` o `distilled_2step`) y se fusiona de nuevo en la línea de tiempo. La pasada 3 opcional aplica un pulido espacial HD desacoplado con TaoMate-RefVSR o LBH 3D, y la decodificación temporal del VAE recupera el recuento exacto de fotogramas original mediante `hold_map` y vuelve a empaquetar el audio estéreo de la pasada 1.

Los detalles de entrenamiento (número de tokens, composición del conjunto de datos, uso de RLHF o DPO) no están disponibles en la información proporcionada. El modelo se publica con una variante experimental V3-B basada en flujo rectificado residual, seleccionable mediante el widget opcional `rf_steps`.

## Capacidades

- Ampliación temporal latente 4x de vídeo generado por MiniMax H3, con reparación de motion smear y ghost trails en espacio latente.
- Puntuación automática de movimiento por bloques de 17 fotogramas con filtrado de cortes duros.
- Alineamiento con deformación de movimiento para saltos inter-fotograma de 40 a 120 px.
- De-ghosting en radio aproximado de ±64 px a cualquier resolución mediante atención 3D ventaneada.
- Soporte de relaciones de aspecto arbitrarias: 16:9, 9:16 y 1:1, además de dimensiones latentes impares.
- Sincronización labial y audio estéreo de la pasada 1 preservados sin recodificar.
- Reparación de movimiento en rápido: pasada 2 en uno o dos pasos de distribución destilada.
- Pulido espacial HD opcional (pasada 3) con TaoMate-RefVSR o LBH 3D hasta 4,0x.
- Recuperación del número exacto de fotogramas originales por `hold_map` en la decodificación del VAE temporal.
- Integración con ComfyUI mediante paquete de nodos y seis flujos de trabajo incluidos.
- Ejecución multiplataforma en Windows y Linux con PyTorch nativo, sin extensiones compiladas.

## Casos de uso

- Postprocesado de clips con acción rápida generados por MiniMax H3 (monopatines, flips, artes marciales): puntuar el movimiento y reparar solo la ráfaga activa mediante `MiniMax H3 Crop Motion Window` y la pasada 2, manteniendo el resto del clip sin recomputar.
- Limpieza de estelas fantasma en armas o herramientas en rotación: el radio de de-ghosting de ±64 px de `DeGhostTemporalBridge` recupera bordes sólidos de objetos con movimiento angular extremo.
- Consistencia de fondos en fondos estáticos: la pasada 2 de-ghost mantiene el fondo anclado (métrica reportada f4_bg = 0,1517) mientras mejora el detalle en primer plano.
- Restauración de vídeo anime con linea de dibujo fina: las comparativas de corte de espada en 9:16 muestran recuperación de trazo, mechones de pelo, brillos de hoja y chispas en un plano de ráfaga 4x.
- Aceleración de flujos de generación en GPUs modestas: con soporte en GPUs de 8 GB a 48 GB y latente de 10 segundos en 4x bajo 1,2 GB de VRAM, permite iterar en un equipo de consumo.
- Pulido HD de entregables en 384p o 480p: la pasada 3 con TaoMate-RefVSR o LBH 3D lleva el resultado a 768p, 1088p o hasta 4,0x, recodificando keyframes I2V/FL2V y Ref2V a la resolución objetivo real.
- Preservación de audio y sincronía en vídeos con diálogo: la decodificación temporal del VAE unloads el DiT primero y remuxea el audio estéreo de la pasada 1 para evitar desalineación labial.
- Experimentación en pipelines de investigación de vídeo generativo: la variante V3-B con flujo rectificado residual permite comparar un modelo de difusión estándar frente a un flujo rectificado mediante `rf_steps`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye métricas relativas del autor, que no son benchmarks estándar: mejora de Hybrid-DMAD con reducción del 12,9 % de error de velocidad en orientación vertical y mejora de Base MiniMax H3 estándar con reducción del 15,4 % de error de velocidad en orientación vertical. El anclaje de fondo estático se reporta en un valor de f4_bg de 0,1517. No se detallan los conjuntos de evaluación ni las condiciones de medición.

## Requisitos de hardware

- VRAM: el autor declara soporte en GPUs de 8 GB a 48 GB; un clip de 10 segundos en ampliación 4x ocupa menos de 1,2 GB de VRAM en la pasada temporal.
- GPU recomendadas: no se listan modelos concretos; en la tabla de flujos se ofrece un tiempo típico en una RTX 4060 de 8 GB (el valor concreto no aparece en el fragmento disponible).
- Cabe en GPU de consumo: sí, según el autor, desde 8 GB; la RTX 4060 de 8 GB se usa como referencia en los flujos.
- Opciones de despliegue: paquete de nodos de ComfyUI con PyTorch nativo y operaciones de ComfyUI, sin extensiones compiladas; Windows y Linux.
- Latencia y throughput: la pasada de puntuación y expansión de ráfagas rápidas se declara en aproximadamente 1 a 10 segundos; la pasada 2 en un solo paso casi duplica la velocidad frente a la pasada 2 en dos pasos; los bloques calmos se omiten con 0 pasos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Los componentes citados en la model card (TaoMate-RefVSR y LBH 3D) intervienen como etapas opcionales de reescalado espacial de la pasada 3, no como alternativas directas al ampliador temporal latente.

| Modelo | Tipo | Parametros | Contexto / bloque temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax H3 Temporal Latent Upscaler v3.0 | Ampliador temporal latente 4x para MiniMax H3 | no disponible | bloques de 17 fotogramas, ventana de ráfaga + ancla | no disponible | Hugging Face, safetensors + nodos ComfyUI |
| TaoMate-RefVSR | Reescalado espacial de referencia (etapa opcional de la pasada 3) | no disponible | no disponible | no disponible | integrado como opción en los flujos |
| LBH 3D | Reescalado espacial 3D (etapa opcional de la pasada 3) | no disponible | no disponible | no disponible | integrado como opción en los flujos |

## Limitaciones y advertencias

- Licencia no disponible: aunque el README no impone restricciones explícitas, no se puede confirmar el uso comercial sin consultar la información del repositorio.
- El modelo está condicionado a los latentes de MiniMax H3: no es un ampliador temporal genérico para cualquier vídeo.
- El tamaño del repositorio se reporta como 0,0 GB, lo que sugiere que los pesos y las demos podrían no estar presentes o no ser accesibles en el snapshot indexado en el momento de la consulta.
- Dependencia de los flujos de ComfyUI y de los nodos proporcionados; la selección de pasadas y la cuantización no se describen fuera de la model card.
- Las métricas de mejora son autorreportadas y no se detallan los conjuntos de prueba ni el protocolo de evaluación.
- El checkpoint V3-B de flujo rectificado se marca como experimental, por lo que su comportamiento en producción no está validado.
- No se proporcionan datos de sesgos, idiomas ni comportamiento en dominios fuera de vídeo generado por MiniMax H3.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BobMcoy/Minimax-H3-Temporal-Latent-Upscaler
