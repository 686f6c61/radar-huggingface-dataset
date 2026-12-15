# mobilint/regnetz_040_h_ra3_in1k

## Resumen

`regnetz_040_h_ra3_in1k` es un modelo de clasificación de imágenes de la familia RegNetZ, publicado por Mobilint como una compilación en formato MXQv7 (propietario de Mobilint, orientado a su runtime y aceleradores) del checkpoint original de `timm` (`regnetz_040_h.ra3_in1k`). El modelo original se entrenó sobre ImageNet-1k con el esquema de aumento de datos RandAugment-3 (`ra3`) y procede del repositorio `pytorch-image-models` de Hugging Face.

El artefacto publicado no es un modelo de lenguaje ni un modelo generativo: es un clasificador de imágenes de tipo convolutional (RegNetZ, una variante de la familia RegNet con bloques residuales y ajustes de diseño de stage) que produce logits sobre las 1.000 clases de ImageNet. Su interés radica en que Mobilint distribuye una versión ya compilada y verificada (release check 1.5.1) con precisión top-1 de 0,84232 sobre las 50.000 imágenes de validación de ImageNet, lo que permite reproducir la evaluación sin reentrenar ni recompilar.

La ficha se centra en el artefacto tal como se publica: un binario MXQ de aproximadamente 402 MB (0,4 GB de repositorio) con modos de ejecución `single`, `multi`, `global4` y `global8`, licencia Apache-2.0 heredada del checkpoint de `timm` y sin datos de idiomas (no es un modelo de texto).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetZ (CNN de la familia RegNet, variante `040_h`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7; no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (código de `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (binario de 402.481.473 bytes); el checkpoint upstream de `timm` está en formato PyTorch/safetensors según `timm` |
| Tarea | Clasificación de imágenes (ImageNet-1k, 1.000 clases) |
| Resolución de entrada | no disponible |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Release check | 1.5.1, run `20261205T111608Z-1ff16190`, toolchain `2ce0bc8a4676` |
| SHA-256 | `2654e71de4f3f4fa2db7e9fc91d8a40eca79eb42cd058eaca2dad3e5f4f8e27e` |

## Arquitectura y entrenamiento

RegNetZ es una variante de la familia RegNet propuesta en el trabajo de diseño de espacios de búsqueda de redes (RegNet, Radosavovic et al.), en la que se fijan reglas de escalado de ancho y profundidad por stage y se añade un bloque de tipo "Z" con conexiones residuales y ajustes en la etapa final. El sufijo `040_h` identifica una configuración concreta de ancho/profundidad dentro de la familia, y `ra3` indica que el entrenamiento utilizó RandAugment con 3 operaciones de aumento por imagen. El sufijo `in1k` indica que el conjunto de entrenamiento es ImageNet-1k (1.000 clases).

No se dispone en la información proporcionada del número exacto de parámetros, del número de tokens/imágenes vistas durante el entrenamiento, ni de si hubo fases de preentrenamiento adicionales, destilación o ajuste fino. La model card indica únicamente que los datos de entrenamiento son `imagenet-1k` y que no se registró una finding de términos del dataset en el onboarding. El artefacto publicado por Mobilint es una compilación del checkpoint de `timm` a MXQv7, no un reentrenamiento: la evaluación reportada (top-1 0,84232) corresponde a una verificación de release sobre el modelo compilado, con una retención de precisión del 99,68 % respecto al checkpoint de referencia.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (predicción top-1 y top-k de logits).
- Extracción de características visuales intermedias (representaciones de capas convolucionales) para tareas downstream de visión.
- Ejecución en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint, orientados a distintos esquemas de paralelismo o agregación de inferencia.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción con aceleradores Mobilint: el artefacto MXQv7 está compilado para el runtime de Mobilint, por lo que se usaría directamente en inferencia sobre su hardware o toolchain, evitando recompilar el checkpoint de `timm`.
- Etiquetado automático de datasets de imágenes: usar el modelo para preetiquetar imágenes con las 1.000 clases de ImageNet y reducir el coste de anotación manual antes de un ajuste fino.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías de ImageNet para descartar o enrutar contenido antes de etapas posteriores del pipeline.
- Extracción de embeddings para búsqueda visual: usar las representaciones de las capas finales como features para indexar imágenes y construir un motor de búsqueda por similitud.
- Validación de pipelines de compilación: el release check 1.5.1 con top-1 0,84232 y retención del 99,68 % sirve como caso de regresión para verificar que una nueva versión del toolchain de Mobilint no degrada la precisión.
- Benchmark de referencia en visión: comparar la precisión del modelo compilado frente al checkpoint original de `timm` para medir el impacto de la cuantización/compilación en MXQv7.
- Clasificación en el borde (edge): al ser un CNN de tamaño moderado (~402 MB en MXQv7), puede desplegarse en dispositivos con recursos limitados para tareas de reconocimiento de objetos y escenas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,84232 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-1ff16190`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención de top-1 | 99,68 % | — | Respecto al checkpoint de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el binario MXQv7 ocupa 402.481.473 bytes (~384 MiB), por lo que el peso en memoria es del orden de 0,4 GB más activaciones.
- GPU recomendadas: no disponible. El artefacto está orientado al runtime de Mobilint (`aries-rb`), no a GPU de propósito general.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos sería viable en GPUs con ≥1 GB de VRAM, pero la ejecución requiere el runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint con formatos MXQv7 y modos `single`, `multi`, `global4`, `global8`; el checkpoint original de `timm` puede ejecutarse con PyTorch/timm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/regnetz_040_h_ra3_in1k` (MXQv7) | no disponible | no aplica | 0,84232 (release check) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `timm/regnetz_040_h.ra3_in1k` (checkpoint original) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes RegNetZ de `timm` | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas concretas; la comparativa se limita a la relación entre el artefacto MXQv7 de Mobilint y el checkpoint upstream de `timm`.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases de ImageNet; no es un modelo de lenguaje ni un modelo generativo, y no debe evaluarse con métricas de texto.
- Riesgo de sesgo heredado del dataset ImageNet-1k: las clases y la distribución de imágenes condicionan los errores del modelo.
- Riesgo de alucinación en el sentido de falsos positivos: el modelo siempre asigna una de las 1.000 clases, incluso ante imágenes fuera de dominio.
- No hay información sobre cuantización, resolución de entrada ni precisión en dominios distintos de ImageNet.
- La licencia Apache-2.0 del código de `timm` y la declaración `apache-2.0` del checkpoint son aplicables; no se registró una finding de términos del dataset de entrenamiento, lo que puede ser relevante para uso comercial según la jurisdicción.
- El artefacto está atado al runtime y toolchain de Mobilint (release check 1.5.1, toolchain `2ce0bc8a4676`); la portabilidad a otros runtimes no está garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se dispone de latencia, throughput ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnetz_040_h_ra3_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/regnetz_040_h.ra3_in1k/tree/ffc2e870c09aec5b5e6c5c81c0f98278a4b2d43c
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetz_040_h_ra3_in1k
