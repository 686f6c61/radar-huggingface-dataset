# mobilint/dla60_in1k

## Resumen

`dla60_in1k` es un modelo de clasificación de imágenes publicado por Mobilint que empaqueta el checkpoint `dla60.in1k` de la librería `timm` (PyTorch Image Models) en formato MXQv7, el formato propio de Mobilint para su cadena de herramientas de compilación e inferencia sobre aceleradores Aries-RB. La arquitectura subyacente es DLA (Deep Layer Aggregation), una red convolucional con agregación jerárquica de capas, entrenada sobre ImageNet-1k. El modelo no es un transformer ni un modelo generativo: es un clasificador de imágenes de propósito general.

Su relevancia es de nicho: no compite en capacidad con los modelos de visión-lenguaje actuales, sino que sirve como artefacto listo para desplegar en hardware de Mobilint. El repositorio incluye resultados de verificación de la release 1.5.1 con una precisión top-1 de 0,76946 sobre las 50.000 imágenes de validación de ImageNet, y una retención del 99,89 % respecto al modelo de referencia. El tamaño del artefacto es de 23.585.795 bytes (aproximadamente 22,5 MiB), lo que lo hace muy ligero para despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA (Deep Layer Aggregation), red convolucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en formato MXQv7) |
| Idiomas soportados | no aplica (vision) |
| Licencia | BSD-3-Clause (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado); origen en timm/PyTorch |

## Arquitectura y entrenamiento

DLA (Deep Layer Aggregation) es una familia de redes convolucionales que agrega características a lo largo de la profundidad de la red mediante bloques de agregación jerárquica (IDA e HDA), combinando información de múltiples escalas y niveles en lugar de encadenar bloques de forma puramente secuencial. La variante `dla60` corresponde a la configuración de 60 capas con agregación de bloques residuales. El modelo fue entrenado sobre ImageNet-1k, el conjunto estándar de 1.000 clases y aproximadamente 1,28 millones de imágenes de entrenamiento.

El artefacto publicado por Mobilint no contiene el checkpoint original de PyTorch, sino una versión compilada en MXQv7 mediante su cadena de herramientas (release 1.5.1, run `20261205T111608Z-fa7163d6`, toolchain `2ce0bc8a4676`). El esquema de inferencia compilado es `all` y se admiten los modos de núcleo `single`, `multi`, `global4` y `global8`, lo que permite repartir la carga entre distintos números de núcleos del acelerador. No se documentan en la información disponible detalles sobre recetas de aumento de datos, optimizador, número de épocas ni técnicas de regularización empleadas durante el entrenamiento.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada para aceleradores Aries-RB de Mobilint mediante el formato MXQv7.
- Selección de modo de ejecución según recursos del acelerador (`single`, `multi`, `global4`, `global8`).
- Verificación reproducible mediante SHA-256 del artefacto y hashes de los conjuntos de evaluación.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión generativa ni descripción de imágenes: solo etiquetado de clase.

## Casos de uso

- Clasificación de imágenes en el borde con aceleradores Aries-RB: el artefacto MXQv7 está precompilado para los modos de núcleo del dispositivo, de modo que la integración se reduce a cargar el fichero y ejecutar la inferencia sin conversión adicional.
- Filtrado previo en pipelines de visión: con 1.000 clases y una precisión top-1 del 76,9 %, el modelo puede actuar como primera etapa para descartar o enrutar imágenes antes de modelos más costosos.
- Moderación de contenido basada en categorías ImageNet: útil para detectar clases sensibles (armas, contenido no apto) en flujos de subida de usuario, siempre que las clases relevantes estén representadas en ImageNet-1k.
- Etiquetado automático de conjuntos de datos internos: generación de etiquetas preliminares a escala sobre imágenes de dominio cercano a ImageNet, con revisión humana posterior.
- Monitorización industrial sencilla: clasificación de piezas o estados visuales cuando las categorías de interés se mapean a clases de ImageNet o se reentrena la cabeza clasificadora.
- Demostraciones y validación de la cadena de herramientas de Mobilint: el repositorio incluye el JSON de verificación de release, por lo que sirve como caso de prueba reproducible para comprobar que el toolchain produce resultados equivalentes al modelo de referencia.
- Sistemas embebidos con presupuesto de memoria reducido: el artefacto ocupa unos 22,5 MiB, adecuado para dispositivos con memoria limitada donde no cabe un modelo de visión-lenguaje.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,76946 | ImageNet (validacion) | 50.000 |
| Retencion top-1 | 99,888 % | ImageNet (validacion) | 50.000 |

Los datos provienen de la verificación de release 1.5.1 (`20261205T111608Z-fa7163d6`, toolchain `2ce0bc8a4676`). El protocolo es `imagenet/imagenet-top1@1` sobre `imagenet/val/all-50000`. No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, ImageNet-ReaL, ImageNet-V2 o robustez ante corrupción) ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 23.585.795 bytes (unos 22,5 MiB), pero el consumo en memoria del acelerador depende del modo de núcleo seleccionado y no se detalla.
- GPU recomendadas: el artefacto está compilado para aceleradores Aries-RB de Mobilint; no se indica compatibilidad con GPU NVIDIA o AMD en la información proporcionada.
- Cabe en GPU de consumo: no disponible; la ejecución está orientada al hardware Aries-RB, no a GPU estándar.
- Opciones de despliegue: cadena de herramientas de Mobilint con el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje y no aplican a este clasificador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dla60_in1k (Mobilint, MXQv7) | DLA convolucional | no disponible | no aplica | 0,76946 | BSD-3-Clause | Hugging Face (mobilint) |
| dla60.in1k (timm, PyTorch) | DLA convolucional | no disponible | no aplica | no disponible en esta ficha | BSD-3-Clause | Hugging Face (timm) |
| Otras CNN de timm (p. ej. ResNet-50) | ResNet convolucional | no disponible | no aplica | no disponible | variable | Hugging Face (timm) |

La comparativa se limita al modelo original de timm del que deriva este artefacto. No se dispone de resultados de benchmarks de alternativas en la información proporcionada, por lo que no se incluyen cifras comparativas que no estén verificadas.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; cualquier categoría fuera de ese conjunto no se reconoce.
- Riesgo de alucinación de clase: el modelo siempre asigna una de las 1.000 etiquetas, incluso ante imágenes fuera de distribución o ambiguas, sin mecanismo de abstención.
- Precisión top-1 del 76,9 %: insuficiente para aplicaciones críticas sin revisión humana o umbrales de confianza.
- Sesgos heredados de ImageNet-1k: desequilibrios de clase, sesgos geográficos y culturales en las anotaciones originales.
- Restricciones de licencia: el checkpoint declara BSD-3-Clause y el código de timm es Apache-2.0; la publicación no concede derechos adicionales. El uso comercial está permitido por BSD-3-Clause, pero conviene verificar los términos del conjunto de datos de entrenamiento (ImageNet-1k), para el que no se registró un hallazgo de términos en el onboarding.
- Dependencia de hardware: el artefacto MXQv7 está compilado para aceleradores Aries-RB; no es portable a GPU estándar sin volver al checkpoint original de timm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se documentan detalles de cuantización ni de precisión numérica del artefacto compilado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/dla60_in1k
- Checkpoint original en timm: https://huggingface.co/timm/dla60.in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dla60_in1k
