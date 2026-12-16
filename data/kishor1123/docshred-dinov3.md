# kishor1123/docshred-dinov3

## Resumen

DocShred DINOv3 es una familia de modelos de visión por computador desarrollada por kishor1123 que resuelve el problema de reconstrucción de documentos triturados: dado un conjunto de fragmentos de una página (tiras, cortes cruzados o micro-cortes), el modelo predice qué fragmentos son vecinos entre sí. Se basa en los pesos preentrenados DINOv3 de timm (ViT-S/16 y ViT-B/16) y se ha afinado de forma contrastiva sobre el dataset DocShred (4.999 páginas de test).

El repositorio incluye además Shred-JEPA, una variante entrenada con el paradigma JEPA (predicción en espacio latente sin negativos ni reconstrucción de píxeles). Cada fragmento se codifica en unos pocos vectores unitarios y la puntuación de vecindad se obtiene con un simple producto matricial, lo que permite puntuar una página completa con una única operación de matriz.

Es relevante porque aborda un caso práctico poco cubierto por los modelos generalistas: la reconstrucción forense o documental de papel triturado, con resultados medidos por tipo de trituradora y por estado del papel (plano o curvado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv3, con cabeza de attention pooling que produce un embedding por lado del fragmento |
| Parametros totales | No disponible de forma explícita; el modelo base es ViT-S/16 (≈21 M) y ViT-B/16 (≈86 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos en safetensors, sin cuantizaciones publicadas |
| Idiomas soportados | No disponibles (no es un modelo lingüístico; procesa imágenes de documentos en cualquier idioma) |
| Licencia | dinov3-license (etiquetada como "other") |
| Formato de pesos | safetensors (librería timm) |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados `timm/vit_small_patch16_dinov3.lvd1689m` y `timm/vit_base_patch16_dinov3.lvd1689m`. Sobre el encoder ViT se añade una pequeña cabeza de attention pooling que genera un embedding por cada lado del fragmento (derecha e inferior). La puntuación de que el fragmento *j* esté a la derecha (o debajo) del fragmento *i* es un producto escalar entre esos vectores, de modo que la matriz de puntuaciones de una página se calcula con un único producto matricial.

El entrenamiento es contrastivo con pérdida InfoNCE, optimizador AdamW y schedule coseno: los vecinos verdaderos de cada fragmento se comparan contra el resto de fragmentos del batch, la mayoría de la misma página. Los primeros runs se entrenaron 20.000 pasos con una mezcla equilibrada de fragmentos planos y curvados; los modelos `_long` parten de esos pesos y entrenan 40.000 pasos adicionales; los `_long_c2` vieron dos tercios de páginas curvadas; los `_flat` solo vieron fragmentos planos.

Shred-JEPA (`jepa_s`) se entrena sin negativos ni reconstrucción de píxeles: desde un fragmento plano o curvado predice los latentes que una copia de movimiento lento del encoder asigna a los bordes planos del propio fragmento y de sus vecinos. `jepa_s_ft` parte de su encoder y se afina después de forma contrastiva como el resto.

## Capacidades

- Predicción de vecindad entre fragmentos de documento triturado: identifica el vecino derecho y el inferior de cada pieza.
- Soporte de tres tipos de trituradora: strip-cut (tiras de 6 mm, ~37 piezas por página), cross-cut (4 x 40 mm, ~450 piezas) y micro-cut (2 x 15 mm, ~2.200 piezas).
- Manejo de fragmentos planos y curvados (papel doblado o arrugado), con modelos específicos entrenados para cada distribución.
- Puntuación eficiente: un producto matricial puntúa todos los pares de una página.
- Variante JEPA que predice el aspecto latente del vecino, útil como representación sin necesidad de negativos.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingües; es exclusivamente un modelo de visión para emparejamiento de fragmentos.

## Casos de uso

- Reconstrucción forense de documentos triturados: a partir de los fragmentos de una página, el modelo genera la matriz de puntuaciones de vecindad y un solucionador (por ejemplo, elkai) ordena las piezas; los resultados de cross-cut con `dinov3_b_long` alcanzan el 95,8 % de acierto de vecino derecho en papel plano.
- Digitalización de archivos dañados: para documentos cortados en tiras o micro-cortes, el modelo permite reordenar automáticamente antes de aplicar OCR, reduciendo el trabajo manual.
- Verificación de integridad documental: comprobar si un conjunto de fragmentos procede de una misma página comparando las puntuaciones de vecindad entre piezas.
- Automatización de pipelines de recuperación de papel: integrar el modelo en un flujo que segmenta, codifica y resuelve el puzzle, con modelos específicos por tipo de trituradora y por estado (plano/curvado).
- Búsqueda de vecinos en grandes conjuntos: al ser un producto matricial, se puede escalar a páginas con miles de piezas (micro-cut con ~2.200 piezas) usando el modelo `dinov3_b_long`, que obtiene 96,6 % de acierto de vecino derecho en plano.
- Investigación en representaciones visuales: Shred-JEPA permite estudiar aprendizaje auto-supervisado en espacio latente para tareas de emparejamiento sin negativos.
- Evaluación reproducible: el repositorio incluye `shredbench` para repetir los tests sobre el dataset DocShred con configuraciones y formas (plano/curvado) concretas.

## Benchmarks y rendimiento

Resultados en el split de test (4.999 páginas), en porcentaje. "Right" y "below": proporción de fragmentos cuyo vecino verdadero en ese lado obtiene la puntuación más alta entre todas las piezas de la página. "Perfect pages": proporción de páginas cuyas tiras quedaron en el orden correcto.

### Strip-cut (tiras de 6 mm, ~37 piezas por página)

| Carpeta | Modelo | Flat: right | Flat: perfect pages | Curled: right | Curled: perfect pages |
|---|---|---|---|---|---|
| `strip/dinov3_s` | DINOv3 ViT-S/16 | 99,6 | 70,9 | 31,3 | 1,5 |
| `strip/dinov3_s_long` | DINOv3 ViT-S/16, 40k pasos más | 99,7 | 84,3 | 39,3 | 7,3 |
| `strip/dinov3_s_flat` | DINOv3 ViT-S/16, solo planos | 100,0 | 99,4 | 4,1 | 0,0 |
| `strip/dinov3_b` | DINOv3 ViT-B/16 | 99,9 | 88,4 | 34,9 | 1,9 |
| `strip/dinov3_b_long` | DINOv3 ViT-B/16, 40k pasos más | 99,9 | 96,6 | 44,2 | 9,7 |
| `strip/dinov3_b_long_c2` | DINOv3 ViT-B/16, 40k pasos más, 2/3 curvadas | 99,8 | 94,7 | 44,6 | 12,1 |
| `strip/jepa_s` | Shred-JEPA (ViT-S/16) | 31,7 | 0,1 | 18,7 | 0,0 |
| `strip/jepa_s_ft` | Shred-JEPA, fine-tuned | 99,7 | 96,1 | 31,1 | 0,5 |
| `strip/jepa_s_ft_long` | Shred-JEPA, fine-tuned, 40k pasos más | 99,7 | 95,0 | 36,5 | 1,2 |

### Cross-cut (4 x 40 mm, ~450 piezas por página)

| Carpeta | Modelo | Flat: right | Flat: below | Curled: right | Curled: below |
|---|---|---|---|---|---|
| `cross/dinov3_s` | DINOv3 ViT-S/16 | 74,3 | 95,4 | 38,3 | 55,7 |
| `cross/dinov3_s_flat` | DINOv3 ViT-S/16, solo planos | 97,1 | 98,7 | 5,6 | 4,6 |
| `cross/dinov3_b` | DINOv3 ViT-B/16 | 87,0 | 97,6 | 53,4 | 63,5 |
| `cross/dinov3_b_long` | DINOv3 ViT-B/16, 40k pasos más | 95,8 | 98,9 | 69,8 | 72,4 |
| `cross/jepa_s` | Shred-JEPA (ViT-S/16) | 6,2 | 31,0 | 4,9 | 16,6 |
| `cross/jepa_s_ft` | Shred-JEPA, fine-tuned | 81,7 | 96,8 | 46,5 | 59,6 |
| `cross/jepa_s_ft_long` | Shred-JEPA, fine-tuned, 40k pasos más | 93,8 | 98,0 | 63,7 | 66,6 |

### Micro-cut (2 x 15 mm, ~2.200 piezas por página)

| Carpeta | Modelo | Flat: right | Flat: below | Curled: right | Curled: below |
|---|---|---|---|---|---|
| `micro/dinov3_s` | DINOv3 ViT-S/16 | 78,8 | 94,7 | 53,1 | 69,9 |
| `micro/dinov3_s_flat` | DINOv3 ViT-S/16, solo planos | 92,3 | 96,2 | 6,8 | 22,9 |
| `micro/dinov3_b` | DINOv3 ViT-B/16 | 90,8 | 97,2 | 70,8 | 76,0 |
| `micro/dinov3_b_long` | DINOv3 ViT-B/16, 40k pasos más | 96,6 | 98,6 | 84,9 | 80,8 |
| `micro/jepa_s` | Shred-JEPA (ViT-S/16) | 2,4 | 50,1 | 1,8 | 31,7 |
| `micro/jepa_s_ft` | Shred-JEPA, fine-tuned | 83,5 | 95,9 | 60,4 | 72,7 |
| `micro/jepa_s_ft_long` | Shred-JEPA, fine-tuned, 40k pasos más | 94,7 | 97,5 | 78,9 | 76,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de ViT-S/16 (≈21 M de parámetros) y ViT-B/16 (≈86 M), la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA; el código de ejemplo funciona también en CPU (`torch.device("cuda" if torch.cuda.is_available() else "cpu")`). Para páginas con miles de piezas (micro-cut) conviene una GPU con memoria suficiente para procesar el batch de fragmentos.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4090 y similares, dado el tamaño del encoder; no hay cifras publicadas de VRAM.
- Opciones de despliegue: `timm` + `torch` + `safetensors` (flujo oficial del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La única comparación interna es entre las variantes del propio repositorio (DINOv3 ViT-S/16, DINOv3 ViT-B/16 y Shred-JEPA, con y sin fine-tuning y con distintos regímenes de entrenamiento), cuyos resultados aparecen en la sección de benchmarks.

## Limitaciones y advertencias

- El rendimiento cae de forma notable con fragmentos curvados: por ejemplo, en strip-cut `dinov3_b_long` obtiene 99,9 % de acierto de vecino derecho en plano frente a 44,2 % en curvado.
- Los modelos `_flat` están especializados en papel plano y su rendimiento en curvado es muy bajo (4,1 % en strip-cut, 5,6 % en cross-cut).
- Shred-JEPA sin fine-tuning (`jepa_s`) tiene un rendimiento muy bajo en todas las configuraciones; solo es útil tras fine-tuning contrastivo.
- El modelo está especializado por tipo de trituradora (strip-cut, cross-cut, micro-cut); usar un modelo con el tipo equivocado degrada los resultados.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües en el sentido habitual.
- La licencia es `dinov3-license` (etiquetada como "other"); deben revisarse sus términos antes de uso comercial.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí existe riesgo de emparejamientos incorrectos en páginas con muchas piezas o fragmentos curvados.
- El repositorio ocupa 4,3 GB y contiene múltiples variantes; conviene descargar solo las carpetas necesarias (`allow_patterns` en `snapshot_download`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/docshred-dinov3
- Dataset DocShred: https://huggingface.co/datasets/kishor1123/DocShred
- Modelo base ViT-B/16 DINOv3: https://huggingface.co/timm/vit_base_patch16_dinov3.lvd1689m
- Modelo base ViT-S/16 DINOv3: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
