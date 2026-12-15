# mobilint/cspresnext50_ra_in1k

## Resumen

`cspresnext50_ra_in1k` es una red neuronal convolucional de clasificación de imágenes publicada por Mobilint, derivada del checkpoint `cspresnext50.ra_in1k` del repositorio `pytorch-image-models` (timm) de Hugging Face. El modelo no es una creación original de Mobilint: es una conversión y empaquetado del checkpoint de timm en el formato propietario MXQv7, orientado a la aceleración NPU de la familia Aries-RB de Mobilint.

La arquitectura es una CSP-ResNeXt-50 (variante de ResNeXt con Cross Stage Partial connections), un clasificador convolucional clásico entrenado con receta de aumento de datos RandAugment sobre ImageNet-1k. Con aproximadamente 25 millones de parámetros y una entrada estándar de 224x224 píxeles, alcanza un 80,14 % de top-1 accuracy sobre las 50 000 imágenes de validación de ImageNet, con una retención del 99,48 % respecto al checkpoint original tras la conversión.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de despliegue para entornos de inferencia en hardware específico. Resulta útil para desarrolladores que necesiten ejecutar clasificación de imágenes en NPUs Aries-RB de Mobilint con un modelo de licencia permisiva y un formato ya compilado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CSP-ResNeXt-50 (CNN con Cross Stage Partial connections) |
| Parametros totales | Aproximadamente 25 M (no explicitado en la ficha; dato estándar de la arquitectura CSPResNeXt-50) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224x224 típica) |
| Tipos de cuantizacion | No disponible (formato MXQv7 propietario; modos single, multi, global4, global8) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (propietario de Mobilint), 64 380 986 bytes |
| Tarea | Clasificación de imágenes (ImageNet-1k, 1000 clases) |
| Dataset de entrenamiento | ImageNet-1k |
| SHA-256 | `0e2b9fb6d4909fe2ee4313dfb2ba610bbf013eb8222da702caa323ea7b6ea5fb` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CSPResNeXt-50, una red convolucional que combina las Cross Stage Partial connections (CSPNet) con el bloque ResNeXt de convoluciones agrupadas. Esta combinación reduce el coste computacional y la memoria intermedia respecto a un ResNet-50 estándar manteniendo una capacidad representacional similar. La receta de entrenamiento corresponde al sufijo `ra_in1k`, es decir, entrenamiento sobre ImageNet-1k con RandAugment y las recetas estándar de timm (optimizador, schedule y regularización propios de la librería).

Mobilint no ha entrenado el modelo: parte del checkpoint público de timm, lo convierte al formato MXQv7 y lo compila para su toolchain (release 1.5.1, toolchain hash `2ce0bc8a4676`, run `20261205T111608Z-4f7c75f8`). La conversión admite cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, que corresponden a distintas configuraciones de paralelismo o reparto de trabajo en el acelerador. No se documenta en la ficha información sobre técnicas de destilación, poda o cuantización aplicadas más allá de la propia compilación al formato MXQ.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Inferencia optimizada para NPUs Aries-RB de Mobilint mediante el formato MXQv7.
- Cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) seleccionables según el reparto de recursos del acelerador.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (thinking) ni de entrada de audio o vídeo.

## Casos de uso

- Clasificación de imágenes en producción sobre NPU Aries-RB: el modelo se carga en formato MXQv7 y se ejecuta con la toolchain de Mobilint, ofreciendo una alternativa lista para desplegar sin necesidad de compilar desde PyTorch.
- Etiquetado automático de datasets: para conjuntos de imágenes que deban anotarse con las 1000 clases de ImageNet, el modelo sirve como etiquetador previo antes de una revisión humana, con un 80,14 % de top-1 que reduce el trabajo manual.
- Filtrado y moderación de contenido visual: en pipelines que necesiten descartar o priorizar imágenes por categoría (por ejemplo, detectar objetos o escenas no permitidas), el modelo actúa como primer clasificador rápido y barato.
- Sistemas de recuperación de imágenes por similitud: los embeddings de la penúltima capa pueden extraerse para indexar y buscar imágenes por contenido en un motor vectorial, usando la clasificación como capa auxiliar.
- Monitorización industrial y control de calidad: en líneas de producción donde las piezas deban clasificarse en categorías visuales, el modelo puede ejecutarse en hardware embebido con NPU Aries-RB para inspección en tiempo real.
- Prototipado de pipelines de visión en entornos con hardware Mobilint: como punto de partida para validar la toolchain, los modos de ejecución y el rendimiento antes de sustituir el modelo por uno propio ajustado a un dominio concreto.
- Investigación en eficiencia de inferencia: el modelo permite comparar el rendimiento de los modos `single`, `multi`, `global4` y `global8` sobre el mismo checkpoint y medir el impacto de la compilación en la precisión (retención del 99,48 %).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet (val, 50 000 muestras) | Top-1 accuracy | 0,8014 (80,14 %) |
| ImageNet (val, 50 000 muestras) | Retención respecto al checkpoint original | 99,48 % |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del artefacto MXQv7 es de 64 380 986 bytes (aproximadamente 61 MiB), lo que sugiere un modelo muy ligero, pero no se detalla el consumo de memoria en ejecución.
- GPU recomendadas: el modelo está compilado para NPUs Aries-RB de Mobilint, no para GPU genéricas. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 es propietario y no se indica si puede ejecutarse fuera de la NPU Aries-RB.
- Opciones de despliegue: toolchain de Mobilint (release 1.5.1) con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador CNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cspresnext50_ra_in1k (Mobilint, MXQv7) | ~25 M | Imagen 224x224 | 80,14 % (medido en release check) | Apache-2.0 | Hugging Face, formato MXQv7 para NPU Aries-RB |
| cspresnext50.ra_in1k (timm, PyTorch) | ~25 M | Imagen 224x224 | No disponible en la información | Apache-2.0 | Hugging Face, pesos PyTorch/safetensors |
| Otras CNN de timm (ResNet-50, ResNeXt-50) | ~25 M | Imagen 224x224 | No disponible en la información | Apache-2.0 (timm) | Hugging Face |

La comparativa se limita al checkpoint original de timm, del que este modelo es una conversión. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y de representación de ese dataset; no se documenta un análisis específico de sesgos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de ImageNet-1k (clases no cubiertas, dominios visuales distintos).
- Limitaciones de contexto o idioma: el modelo solo clasifica en las 1000 clases de ImageNet-1k; no admite prompts, texto ni instrucciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la ficha advierte de que la licencia del código de timm y la del checkpoint son ambas Apache-2.0 y que la publicación no otorga derechos adicionales. No se registró un análisis de los términos del dataset ImageNet-1k, por lo que el uso comercial de los pesos debe verificarse con la licencia del dataset de entrenamiento.
- Caveat para producción: el formato MXQv7 es propietario de Mobilint y requiere su toolchain; no es portable a otros runtimes sin reconversión. El modelo está atado al hardware Aries-RB.
- La retención del 99,48 % implica una pérdida de precisión de aproximadamente 0,5 puntos porcentuales respecto al checkpoint original tras la conversión.
- No se documentan métricas de latencia, throughput ni consumo energético, imprescindibles para dimensionar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/cspresnext50_ra_in1k
- Checkpoint original en timm: https://huggingface.co/timm/cspresnext50.ra_in1k/blob/de835bd6e4a2a63f76709933b72efe72aed3485b/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cspresnext50_ra_in1k
