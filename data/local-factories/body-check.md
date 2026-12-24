# local-factories/body-check

## Resumen

body-check es un modelo de clasificación de imágenes desarrollado por Local Factories que detecta errores anatómicos en personas generadas por modelos de imagen y vídeo. Su propósito es actuar como filtro automático de control de calidad: señala brazos, piernas, pies, cabezas o miembros sobrantes mal dibujados para que la imagen se regenere antes de publicarse, sin supervisión humana.

Técnicamente es una red DINOv2 ViT-L/14 (transformer de visión) con capas de salida nuevas, guardada en safetensors de 16 bits y con un peso de repositorio de 0,6 GB (fichero `eyes.safetensors` de 616.770.152 bytes). Analiza la imagen completa y después cada persona en recortes de 616 x 616 píxeles, devolviendo para cada categoría de error una puntuación de 0 a 1 y la localización espacial, además de detección de personas y de sus articulaciones.

Es relevante porque cubre una necesidad concreta en pipelines de generación de imagen y vídeo (control de alucinaciones anatómicas, selección de la mejor variante entre varias generaciones y clasificación de carpetas masivas) con un coste bajo: unos 0,1 segundos por imagen o 0,12 segundos por fotograma de vídeo a 4 fps con unos 2 GB de VRAM. Su principal restricción es que no debe usarse con personas reales ni para juzgar salud, y falla de forma predecible cuando dos personas se tocan o en manos sobre animales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-L/14 (transformer de visión) con capas de salida nuevas |
| Parámetros totales | no disponible (peso de 616.770.152 bytes en safetensors de 16 bits) |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica (entrada de imagen a 616 x 616 píxeles por recorte) |
| Tipos de cuantización | 16 bits (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | safetensors (`auto_check/eyes.safetensors`) en PyTorch |

## Arquitectura y entrenamiento

El modelo parte de DINOv2 ViT-L/14, un transformer de visión preentrenado de forma auto-supervisada, al que Local Factories añadió capas de salida nuevas para la tarea de detección de artefactos anatómicos. La inferencia opera en dos niveles: primero analiza la imagen completa y después aplica recortes de cada persona a 616 x 616 píxeles. Además de las puntuaciones de error (arm, leg, extra, foot, head), el modelo devuelve las cajas de las personas detectadas y la posición de sus articulaciones, lo que permite localizar el fallo dentro de la imagen.

El entrenamiento se describe como derivado y «enseñado» con trabajo previo de terceros (cuyas atribuciones y licencias Apache-2.0 y MIT figuran en los ficheros `NOTICE`, `LICENSE-Apache-2.0` y `LICENSE-MIT`). No se indica el número de tokens ni la composición del dataset, ni si hubo RLHF o DPO (no aplicable en un modelo de visión). En vídeo, el modelo se aplica a 4 fotogramas por segundo y un error solo cuenta como tal si aparece en dos fotogramas consecutivos (medio segundo), lo que filtra deformaciones puntuales durante el movimiento.

## Capacidades

- Clasificación de imágenes generadas por IA con cuatro etiquetas de error: `arm`, `leg`, `extra`, `foot` y `head`, con puntuación de 0 a 1 y localización espacial para cada una.
- Detección de personas y estimación de la posición de sus articulaciones.
- Análisis de vídeo a 4 fps con lógica de persistencia de dos fotogramas consecutivos.
- Control de umbrales ajustable (modos «Strict» y «Fair») para intercambiar detección de errores por falsos positivos.
- Uso orientado a lotes y carpetas masivas de imágenes generadas.
- Selección de la mejor variante entre varias generaciones de la misma escena.
- No juzga dedos, no procesa animales ni personas con cabeza de animal y no está pensado para texto, código, audio ni interacción conversacional.

## Casos de uso

- Control de calidad en pipelines de generación de imagen: ejecutar el modelo como paso posterior a cada generación y regenerar automáticamente las imágenes con puntuación alta en `arm`, `leg`, `extra`, `foot` o `head`, eliminando la revisión manual.
- Filtrado de vídeo generado: procesar clips a 4 fps con la regla de dos fotogramas consecutivos para descartar tomas con anatomía corrupta, con un coste medido de unos 30 segundos por minuto de película 4K y unos 2 GB de VRAM.
- Selección de la mejor variante: generar N candidatas de una misma escena y elegir la de menor puntuación de error anatómico, útil para escenas con personas en plano medio o completo.
- Clasificación de carpetas grandes de imágenes generadas: ordenar lotes de miles de imágenes por severidad de artefactos y priorizar revisión humana solo en los casos dudosos.
- Ajuste de umbrales por caso de uso: emplear el modo «Strict» en escenas con errores claros y el modo «Fair» en escenas con errores pequeños o en fotografías de grupo, recalibrando el umbral sobre datos propios.
- Detección de personas y extracción de articulaciones: aprovechar las cajas y puntos articulares devueltos como entrada para etapas posteriores de segmentación, reencuadre o inpainting dirigido a la zona del fallo.
- Auditoría de modelos generativos: medir de forma sistemática la tasa de artefactos anatómicos de un modelo de imagen o vídeo comparando versiones sobre un mismo conjunto fijo de prompts.

## Benchmarks y rendimiento

Rendimiento reportado por el autor (diciembre de 2026). Los umbrales se eligieron con las tres primeras filas, por lo que esas tres muestran el modelo en su mejor caso; las dos últimas nunca se usaron para ajustar umbrales.

Métricas por categoría según umbral:

| Umbral | arm / leg / extra / foot / head |
|---|---|
| Strict | 0,117 / 0,117 / 0,100 / 0,153 / 0,278 |
| Fair | 0,328 / 0,246 / 0,100 / 0,520 / 0,313 |

Resultados sobre conjuntos con respuesta conocida:

| Conjunto de imágenes | Strict | Fair |
|---|---|---|
| 92 imágenes con error corporal claro: errores encontrados | 92 | 90 |
| 26 imágenes con error corporal, muchos muy pequeños: errores encontrados | 17 | 8 |
| 128 imágenes de escena correctas: marcadas como erróneas | 42 | 5 |
| 28 imágenes nuevas de personas, muchas tocándose: marcadas como erróneas | 16 | 14 (12 con dos personas tocándose) |
| 1.038 imágenes etiquetadas como correctas por el conjunto de entrenamiento: marcadas como erróneas | 238 | 95 (algunas realmente erróneas) |

Rendimiento de inferencia:

| Escenario | Resultado |
|---|---|
| Imagen suelta en RTX 5090 (móvil) | ~0,1 s por imagen, ~2 GB de VRAM |
| Vídeo 4K 3840 x 2160 con ~6 GB de GPU disponible | 986 fotogramas en 119 s (0,12 s/fotograma), ~2 GB de VRAM |
| Equivalencia en vídeo | ~30 s por minuto de película |

## Requisitos de hardware

- VRAM estimada: unos 2 GB en inferencia, tanto en imagen como en vídeo según las mediciones del autor.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; el autor midió en una RTX 5090 (móvil) y en una tarjeta con 6 GB libres para vídeo 4K.
- Cabe en GPU de consumo: sí, con holgura en GPUs de gama media y alta recientes (el límite práctico lo fija el poder de cómputo, no la memoria).
- Opciones de despliegue: al ser un modelo PyTorch en safetensors, se integra con PyTorch (scripts propios de inferencia); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que están orientadas a texto u otras arquitecturas.
- Latencia y throughput: ~0,1 s por imagen en RTX 5090; ~0,12 s por fotograma de vídeo 4K, lo que da unos 8,4 fotogramas por segundo en ese hardware.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la información disponible. No obstante, a nivel de arquitectura conviene tener en cuenta:

| Modelo | Tipo | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|
| body-check (Local Factories) | DINOv2 ViT-L/14 + cabezas nuevas | Detección de errores anatómicos en imagen y vídeo generados | CC BY 4.0 | Hugging Face (local-factories/body-check) |
| DINOv2 ViT-L/14 base | Transformer de visión auto-supervisado | Extracción de características generales, sin detección de artefactos | no disponible en esta ficha | Disponible como backbone de referencia |
| Detectores de pose humana (estimadores de articulaciones) | Redes específicas de keypoints | Estimación de articulaciones, sin clasificación de errores anatómicos | varía según implementación | Ecosistema abierto habitual |
| Clasificadores genéricos de calidad de imagen | CNN/transformers | Estimación de calidad estética o de compresión | varía según implementación | Disponible |

La diferencia principal de body-check es que combina detección de personas, articulaciones y clasificación semántica de cinco tipos concretos de error anatómico con un umbral configurable, algo que los estimadores de pose no hacen de forma directa.

## Limitaciones y advertencias

- Manos que se tocan: apretones de manos, manos cogidas, abrazos o una mano sobre un animal se clasifican a menudo como «un brazo de más». En escenas con dos personas en contacto hay que delegar la decisión a otro sistema o a revisión humana.
- Dedos: el modelo no evalúa la corrección de las manos a nivel de dedos.
- Animales y personas con cabeza de animal: no soportados; el modelo está entrenado con cuerpos humanos.
- Personas reales: el modelo está diseñado para imágenes generadas y no debe emplearse para juzgar el cuerpo ni la salud de una persona real.
- Falsos positivos: con umbral «Strict» se marcan como erróneas 42 de 128 escenas correctas; con «Fair», 5 de 128, pero se detectan solo 8 de 26 errores pequeños. Los umbrales se ajustaron sobre los primeros conjuntos, por lo que el rendimiento en datos nuevos (28 imágenes con personas tocándose: 14 falsos positivos con «Fair») es representativo de su comportamiento fuera de la distribución de calibración.
- Detección de errores pequeños: con umbral «Fair» se detectan 8 de 26 casos con errores muy pequeños, lo que supone una cobertura baja en ese escenario.
- Vídeo: los errores que solo duran un fotograma (deformación transitoria durante el movimiento) no se detectan por la regla de dos fotogramas consecutivos a 4 fps.
- Licencia: CC BY 4.0 permite uso comercial y obras derivadas siempre que se atribuya en los términos indicados por el autor («body-check by Local Factories - https://local-factories.com - CC BY 4.0»). Incluye componentes de terceros con licencias Apache-2.0 y MIT que deben consultarse en `NOTICE`.
- Sin garantía: el modelo se distribuye «AS IS», sin garantía de ningún tipo.
- No se documentan sesgos demográficos, cobertura de idiomas ni comportamiento con imágenes no generadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/local-factories/body-check
- Sitio del autor: https://local-factories.com
- Contacto de soporte: support@local-factories.com
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
