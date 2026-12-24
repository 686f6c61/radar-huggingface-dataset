# kishor1123/docshred-dinov3

## Resumen
DocShred DINOv3 es una familia de modelos de visión por computador publicada por el usuario de Hugging Face kishor1123 (documentación adicional en el repositorio GitHub kishordgupta/docshred) que resuelve un problema muy concreto: identificar qué fragmentos de una página triturada son vecinos horizontales o verticales entre sí. Cada modelo convierte un fragmento en varios vectores unitarios (uno por lado) de forma que la puntuación de que el fragmento *j* esté a la derecha de *i* es un simple producto escalar, lo que permite puntuar la matriz completa de vecinos de una página con una única operación matricial.

La familia se construye sobre los ViT preentrenados DINOv3 de timm (`vit_small_patch16_dinov3.lvd1689m` y `vit_base_patch16_dinov3.lvd1689m`) y se adapta mediante fine-tuning contrastivo (InfoNCE) a tres tipos de trituradora: corte en tiras (strip-cut), corte cruzado (cross-cut) y micro-corte (micro-cut). El repositorio incluye además Shred-JEPA, un modelo de predicción en espacio latente sin negativos ni reconstrucción de píxeles.

Es relevante ahora porque plantea una alternativa basada en embeddings (tipo rompecabezas) frente a los enfoques clásicos de reconstrucción de documentos triturados basados en píxeles, y publica resultados sobre un conjunto de evaluación propio con 4.999 páginas, mostrando diferencias marcadas entre fragmentos planos y fragmentos curvados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-S/16 y ViT-B/16) con cabeza de attention pooling por lado de fragmento; variante Shred-JEPA de predicción latente |
| Parametros totales | No disponible de forma explícita; corresponden a ViT-S/16 (small) y ViT-B/16 (base). Tamaño del repositorio: 4,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por fragmento; entrada por parche de 16 px sobre lienzo normalizado) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles (modelo de visión; el desempeño depende de la tipografía y el idioma del documento, no se documenta por idioma) |
| Licencia | `other`, concretamente `dinov3-license` (archivo LICENSE.md) |
| Formato de pesos | safetensors (librería `timm`) |

## Arquitectura y entrenamiento
Los modelos parten de los pesos preentrenados DINOv3 ViT-S/16 y ViT-B/16 disponibles en timm y añaden una pequeña cabeza de attention pooling que produce un embedding por cada lado del fragmento (derecha y abajo). El entrenamiento es contrastivo con pérdida InfoNCE, optimizador AdamW y schedule coseno: los vecinos verdaderos de un fragmento se comparan contra todos los demás fragmentos del batch, la mayoría procedentes de la misma página.

El entrenamiento base se realizó durante 20.000 pasos con una mezcla equitativa de fragmentos planos y curvados. Las variantes `_long` continúan desde esos pesos durante 40.000 pasos adicionales; las `_long_c2` entrenan con dos tercios de páginas curvadas en lugar de la mitad; y las `_flat` se entrenan solo con fragmentos planos. Todo el entrenamiento usó el dataset `kishor1123/DocShred`.

Shred-JEPA (`jepa_s`) es un modelo distinto: no usa negativos ni reconstrucción de píxeles, sino que predice los latentes que una copia del encoder con movimiento lento asigna a los bordes planos del fragmento y de sus vecinos. Las variantes `jepa_s_ft` parten de esos pesos y se ajustan de forma supervisada con el mismo objetivo contrastivo.

## Capacidades
- Recuperación de vecinos horizontales (derecha) y verticales (abajo) entre fragmentos de una página triturada, mediante producto escalar de embeddings por lado.
- Puntuación de una página completa en una sola multiplicación de matrices, lo que permite escalar a páginas con 2.200 fragmentos (micro-corte).
- Manejo de fragmentos planos y curvados, con modelos específicos entrenados en cada régimen.
- Soporte para tres tipos de trituradora: tiras de 6 mm (unas 37 piezas por página), corte cruzado de 4 x 40 mm (unas 450 piezas) y micro-corte de 2 x 15 mm (unas 2.200 piezas).
- Predicción de apariencia del vecino en espacio latente mediante Shred-JEPA.
- Integración con el ecosistema timm y safetensors, más un paquete auxiliar `shredbench` para carga, preprocesado y evaluación.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión generalista, audio ni modo de pensamiento.

## Casos de uso
- Reconstrucción forense de documentos triturados: con un modelo por tipo de trituradora, se calcula la matriz de vecinos de una página y se resuelve el orden con un solver tipo elkai; es adecuado porque el coste de puntuar 37 o 450 fragmentos se reduce a un producto matricial.
- Digitalización de archivos dañados por accidente: páginas parcialmente destruidas en una oficina pueden reordenarse antes de aplicar OCR, y la variante ViT-B/16 con entrenamiento prolongado obtiene hasta un 96,6 % de páginas perfectas en tiras planas.
- Auditoría de seguridad de destructoras: permite evaluar objetivamente el riesgo residual de distintos cortes (tira, cruzado, micro) midiendo qué porcentaje de vecinos se recupera.
- Investigación en visión auto-supervisada: el repositorio ofrece comparativa directa entre fine-tuning contrastivo (DINOv3) y predicción latente (Shred-JEPA), útil como banco de pruebas de métodos JEPA.
- Análisis de documentos con fragmentos curvados: escenarios donde los papeles se arrugan al cortarse se abordan con los modelos `_long_c2`, entrenados con dos tercios de páginas curvadas.
- Evaluación comparativa de modelos de representación visual: el paquete `shredbench` permite descargar pesos, ejecutar la matriz de puntuaciones y reproducir los resultados sobre las 4.999 páginas de test.

## Benchmarks y rendimiento
Los datos provienen del split de test del dataset DocShred (4.999 páginas), en porcentaje. "Right" y "below" indican la proporción de fragmentos cuyo vecino verdadero en ese lado es el mejor puntuado entre todos los fragmentos de la página. "Perfect pages" indica la proporción de páginas reconstruidas por completo en el orden correcto.

Tiras (6 mm, unas 37 piezas por página):

| Modelo | Plano: right | Plano: páginas perfectas | Curvado: right | Curvado: páginas perfectas |
|---|---|---|---|---|
| DINOv3 ViT-S/16 | 99,6 | 70,9 | 31,3 | 1,5 |
| DINOv3 ViT-S/16, 40k pasos más | 99,7 | 84,3 | 39,3 | 7,3 |
| DINOv3 ViT-S/16, solo planos | 100,0 | 99,4 | 4,1 | 0,0 |
| DINOv3 ViT-B/16 | 99,9 | 88,4 | 34,9 | 1,9 |
| DINOv3 ViT-B/16, 40k pasos más | 99,9 | 96,6 | 44,2 | 9,7 |
| DINOv3 ViT-B/16, 40k pasos más, 2/3 curvadas | 99,8 | 94,7 | 44,6 | 12,1 |
| Shred-JEPA (ViT-S/16) | 31,7 | 0,1 | 18,7 | 0,0 |
| Shred-JEPA, fine-tuned | 99,7 | 96,1 | 31,1 | 0,5 |
| Shred-JEPA, fine-tuned, 40k pasos más | 99,7 | 95,0 | 36,5 | 1,2 |

Corte cruzado (4 x 40 mm, unas 450 piezas por página):

| Modelo | Plano: right | Plano: below | Curvado: right | Curvado: below |
|---|---|---|---|---|
| DINOv3 ViT-S/16 | 74,3 | 95,4 | 38,3 | 55,7 |
| DINOv3 ViT-S/16, solo planos | 97,1 | 98,7 | 5,6 | 4,6 |
| DINOv3 ViT-B/16 | 87,0 | 97,6 | 53,4 | 63,5 |
| DINOv3 ViT-B/16, 40k pasos más | 95,8 | 98,9 | 69,8 | 72,4 |
| Shred-JEPA (ViT-S/16) | 6,2 | 31,0 | 4,9 | 16,6 |
| Shred-JEPA, fine-tuned | 81,7 | 96,8 | 46,5 | 59,6 |
| Shred-JEPA, fine-tuned, 40k pasos más | 93,8 | 98,0 | 63,7 | 66,6 |

Micro-corte (2 x 15 mm, unas 2.200 piezas por página):

| Modelo | Plano: right | Plano: below | Curvado: right | Curvado: below |
|---|---|---|---|---|
| DINOv3 ViT-S/16 | 78,8 | 94,7 | 53,1 | 69,9 |
| DINOv3 ViT-S/16, solo planos | 92,3 | 96,2 | 6,8 | 22,9 |
| DINOv3 ViT-B/16 | 90,8 | 97,2 | 70,8 | 76,0 |
| DINOv3 ViT-B/16, 40k pasos más | 96,6 | 98,6 | 84,9 | 80,8 |
| Shred-JEPA (ViT-S/16) | 2,4 | 50,1 | 1,8 | 31,7 |
| Shred-JEPA, fine-tuned | 83,5 | 95,9 | 60,4 | 72,7 |
| Shred-JEPA, fine-tuned, 40k pasos más | 94,7 | 97,5 | 78,9 | 76,7 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el modelo no es de propósito general textual. Los únicos datos numéricos publicados son los de la tabla anterior.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Por tamaño de los backbones, ViT-S/16 ronda decenas de millones de parámetros y ViT-B/16 alrededor de 86 millones solo en el encoder, pero no se documenta el coste exacto con cabeza de pooling y preprocesado.
- GPU recomendadas: no se enumeran; el código de ejemplo elige automáticamente CUDA si está disponible y CPU en caso contrario.
- GPU de consumo: el código soporta ejecución en CPU y en GPU consumer; no se indica una GPU mínima concreta.
- Opciones de despliegue: `torch`, `timm`, `safetensors`, `huggingface_hub`, `pyarrow`, `pillow`, `numpy` y `elkai` (resolución del orden). El código y las métricas de evaluación viven en el repositorio GitHub referenciado.
- Latencia y throughput: no disponibles; no se publican mediciones. Se menciona que la puntuación de una página completa se reduce a un único producto matricial, lo cual facilita el escalado a las 2.200 piezas del micro-corte, pero sin cifras de latencia.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables publicados con la misma tarea (reconstrucción de documentos triturados por embeddings). La comparativa interna se basa en los propios resultados del repositorio:

| Modelo | Backbone | Páginas perfectas (tiras, plano) | Vecino derecho curvado (micro-corte) | Licencia |
|---|---|---|---|---|
| DocShred DINOv3 ViT-B/16 long | ViT-B/16 DINOv3 | 96,6 % | 84,9 % | dinov3-license |
| DocShred DINOv3 ViT-S/16 long | ViT-S/16 DINOv3 | 84,3 % | 53,1 % (DINOv3 S sin extensión) | dinov3-license |
| Shred-JEPA fine-tuned long | ViT-S/16 | 95,0 % | 78,9 % | dinov3-license |

Comparativas frente a modelos externos: no disponible.

## Limitaciones y advertencias
- El rendimiento cae drásticamente con fragmentos curvados: en tiras, el mejor modelo apenas alcanza un 12,1 % de páginas perfectas en curvado frente al 96,6 % en plano. Es el principal punto débil documentado.
- Los modelos `_flat` fracasan en curvados (por ejemplo, 4,1 % de acierto de vecino derecho en tiras curvadas), por lo que la elección de variante debe alinearse con el escenario real.
- Shred-JEPA sin fine-tuning obtiene resultados muy bajos (31,7 % de vecino derecho en tiras planas y 0,1 % de páginas perfectas), por lo que es un modelo de preentrenamiento, no de uso directo.
- No hay datos sobre sesgos por idioma, tipografía o tipo de documento; la generalización fuera del conjunto DocShred no está documentada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí de emparejamientos incorrectos cuando la puntuación de vecinos es ambigua, especialmente en páginas grandes (micro-corte, 2.200 piezas).
- Licencia `dinov3-license` con efectos hereditarios potenciales del backbone DINOv3: antes de uso comercial debe revisarse LICENSE.md, ya que el propio campo de licencia está marcado como "other".
- Modelo con 0 descargas y 0 likes en el momento de redactar la ficha; no hay comunidad que haya validado el uso en producción.
- El tamaño del repositorio (4,3 GB) incluye varios modelos y el paquete de evaluación; no se recomienda descargar la totalidad si solo se necesita una variante.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kishor1123/docshred-dinov3
- Dataset DocShred: https://huggingface.co/datasets/kishor1123/DocShred
- Repositorio de código, resultados y white paper: https://github.com/kishordgupta/docshred
- Backbone DINOv3 ViT-S/16 en timm: `timm/vit_small_patch16_dinov3.lvd1689m`
- Backbone DINOv3 ViT-B/16 en timm: `timm/vit_base_patch16_dinov3.lvd1689m`
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
