# mobilint/seresnext26d_32x4d_bt_in1k

## Resumen

`seresnext26d_32x4d_bt_in1k` es un modelo de clasificación de imágenes publicado por Mobilint, derivado del checkpoint `seresnext26d_32x4d.bt_in1k` de la librería `timm` (PyTorch Image Models). Se trata de una red convolucional SE-ResNeXt-D de 26 bloques con factor de cardinalidad 32 y ancho de canal 4d, entrenada sobre ImageNet-1k con el recetario de entrenamiento de `timm` (prefijo `bt_`, correspondiente al esquema de entrenamiento con optimizador LAMB y aumento de datos de la serie B de `timm`).

La contribución de Mobilint no es un modelo nuevo, sino una reempaquetado y verificación del checkpoint original en su formato propietario MXQv7, orientado a su plataforma de aceleración Aries-RB. El paquete incluye una comprobación de release con evaluación completa sobre las 50.000 imágenes de validación de ImageNet, reportando una precisión top-1 de 0,78568 y una retención del 99,71 % respecto al modelo de referencia.

Es relevante porque documenta de forma trazable la conversión de un clasificador convolucional estándar de `timm` a un formato de despliegue concreto, con hashes, modos de ejecución soportados y protocolo de evaluación explícito. No es un modelo de lenguaje: no genera texto, no razona y no tiene ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNeXt-D (CNN con bloques residuales agrupados y Squeeze-and-Excitation), 26 bloques, cardinalidad 32, ancho 4d |
| Parametros totales | no disponible (el artefacto MXQv7 ocupa 42.514.402 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el formato MXQv7 es un contenedor compilado para el runtime de Mobilint |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 (checkpoint de `timm`; el código de `timm` también es Apache-2.0) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); checkpoint original en formato `timm`/PyTorch |
| Entrada | imagen (clasificación de 1.000 clases de ImageNet-1k) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Tamaño del artefacto | 42.514.402 bytes |
| SHA-256 | `48bea0bd837429b2d75d835dc306cf2496fb78f33c9d9d08f97769baaa9981c1` |

## Arquitectura y entrenamiento

La arquitectura es una SE-ResNeXt-D, variante de ResNeXt que incorpora módulos Squeeze-and-Excitation para recalibración de canales y una profundidad de 26 bloques con cardinalidad 32 y ancho de canal 4d. Es una red convolucional pura, sin mecanismos de atención tipo transformer ni componentes recurrentes, diseñada para clasificación de imágenes a resolución estándar de ImageNet.

El entrenamiento se corresponde con el del checkpoint `seresnext26d_32x4d.bt_in1k` de `timm`, realizado sobre ImageNet-1k (1.000 clases). El sufijo `bt_` indica el uso de la receta de entrenamiento B de `timm`, que emplea optimizador LAMB, programación de tasa de aprendizaje con calentamiento y un conjunto de aumentos de datos (RandomErasing, Mixup/CutMix, entre otros) documentado en el repositorio `pytorch-image-models`. No se dispone de información sobre el número exacto de épocas, el tamaño de lote ni la composición detallada del dataset más allá de la referencia a ImageNet-1k.

La innovación técnica del artefacto publicado por Mobilint es la compilación a MXQv7 con esquema de inferencia `all` y la verificación de release 1.5.1 (run `20261205T111608Z-d5f91f36`, toolchain `2ce0bc8a4676`), que evalúa el modelo compilado sobre las 50.000 muestras de validación de ImageNet y reporta la retención de precisión frente al modelo de referencia.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales mediante la red troncal convolucional (útil para transferencia a otras tareas de visión).
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) sobre la plataforma Aries-RB de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo de pensamiento, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo se despliega en el formato MXQv7 con los modos `single`, `multi`, `global4` o `global8` según el presupuesto de latencia y el número de aceleradores disponibles, y devuelve la clase ImageNet más probable para cada imagen.
- Etiquetado automático de conjuntos de imágenes: al estar entrenado sobre ImageNet-1k, puede usarse para preetiquetar imágenes en las 1.000 categorías y reducir el coste de anotación manual antes de un ajuste fino.
- Filtrado y moderación de contenido visual: la red puede actuar como primer filtro para detectar categorías sensibles entre las clases de ImageNet antes de pasar a un modelo más específico.
- Extracción de características para búsqueda visual: las activaciones de la red troncal sirven como embeddings para indexar imágenes y recuperar vecinos cercanos en un motor de búsqueda.
- Transferencia a tareas downstream: el checkpoint original de `timm` puede ajustarse fino para clasificación de dominios específicos (defectos industriales, especies, productos) partiendo de pesos preentrenados en ImageNet.
- Validación de pipelines de compilación: el artefacto incluye un protocolo de evaluación reproducible (50.000 muestras, SHA-256 de anotaciones y lista de muestras) que permite verificar que una nueva versión del toolchain no degrada la precisión.
- Benchmark de referencia en el borde: con 42,5 MB de artefacto, es adecuado para medir latencia y throughput de la plataforma Aries-RB en una carga de clasificación estándar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (validación, 50.000 muestras) |
| Protocolo | `imagenet/imagenet-top1@1` |
| Top-1 accuracy | 0,78568 |
| Retención top-1 | 99,71064521041679 % |
| Release check | 1.5.1, run `20261205T111608Z-d5f91f36` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 ocupa 42,5 MB, lo que sugiere un requisito de memoria muy reducido, pero no se especifica el consumo real en runtime.
- GPU recomendadas: la publicación está orientada a la plataforma Aries-RB de Mobilint; no se indican GPU de propósito general compatibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime de Mobilint para el formato MXQv7; el checkpoint original de `timm` puede ejecutarse con PyTorch en cualquier GPU compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `seresnext26d_32x4d_bt_in1k` (Mobilint) | SE-ResNeXt-D | no disponible (artefacto 42,5 MB) | no aplica | 0,78568 (verificado en MXQv7) | Apache-2.0 | Hugging Face, formato MXQv7 |
| `seresnext26d_32x4d.bt_in1k` (timm) | SE-ResNeXt-D | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face, formato PyTorch |
| Otras variantes SE-ResNeXt de `timm` | SE-ResNeXt | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo solo clasifica imágenes en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto sin ajuste fino.
- No procesa texto ni otras modalidades; cualquier uso que requiera lenguaje, razonamiento o generación queda fuera de su alcance.
- El artefacto publicado está compilado para el runtime de Mobilint (MXQv7) y la plataforma Aries-RB; no es directamente ejecutable en frameworks estándar sin el toolchain correspondiente.
- La licencia Apache-2.0 del checkpoint de `timm` se mantiene; la publicación de Mobilint no otorga derechos adicionales. No se registró una comprobación de términos del dataset de entrenamiento (ImageNet-1k), por lo que el uso comercial debe evaluarse frente a los términos de ImageNet.
- No se han publicado métricas de sesgo, robustez ante perturbaciones ni comportamiento en dominios fuera de distribución.
- El tamaño del repositorio en Hugging Face se reporta como 0.0 GB, lo que puede indicar que los pesos no están alojados directamente en el repositorio o que la métrica no se ha actualizado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/seresnext26d_32x4d_bt_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/seresnext26d_32x4d.bt_in1k/blob/1214c4b9e7470f613b1ffb1f3c0243ce2736b925/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnext26d_32x4d_bt_in1k
