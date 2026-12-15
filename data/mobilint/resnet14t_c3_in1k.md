# mobilint/resnet14t_c3_in1k

## Resumen

`resnet14t_c3_in1k` es una conversión y empaquetado del checkpoint `timm/resnet14t.c3_in1k` de la librería PyTorch Image Models (timm), publicado por Mobilint en su formato propietario MXQv7 bajo la etiqueta `aries-rb`. Se trata de un clasificador de imágenes ResNet de la familia "ResNet-T" (variante con bloques de cuello de botella modificados), entrenado sobre ImageNet-1k y destinado a ejecutarse sobre el acelerador NPU ARIES de Mobilint.

El modelo no es una aportación arquitectónica nueva: es un artefacto de despliegue que traduce un checkpoint de timm a un formato compilado para inferencia en hardware específico, con modos de ejecución `single`, `multi`, `global4` y `global8`. Su relevancia es operativa: permite reproducir sobre NPU un clasificador de imagen ligero (~10,6 MB de pesos compilados) con una precisión top-1 de 0,71928 sobre las 50.000 imágenes de validación de ImageNet, lo que supone una retención del 99,57 % respecto al modelo de referencia.

La ficha se dirige a desarrolladores que evalúan modelos para integración en pipelines de visión por computador sobre hardware Mobilint; para uso en GPU o CPU convencionales conviene recurrir al checkpoint original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-T (CNN con bloques residuales, variante `c3`, entrenamiento `in1k`) |
| Parametros totales | no disponible (el repositorio declara 0,0 GB; el artefacto MXQ ocupa 10.631.262 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; no se documentan niveles de cuantización) |
| Idiomas soportados | no disponible (tarea de visión; sin etiquetas de idioma) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado para ARIES); upstream en safetensors vía timm |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet de la serie "T" de timm, una familia de redes residuales con configuraciones de canales y profundidad ajustadas para obtener una buena relación precisión/coste. El sufijo `c3` indica la configuración de canales del bloque y `in1k` que el entrenamiento se realizó sobre ImageNet-1k (1.000 clases). No se documenta en la información disponible el número exacto de capas, el número de parámetros ni la receta de entrenamiento (épocas, aumentos de datos, optimizador).

El artefacto publicado no contiene el grafo de PyTorch, sino un binario MXQv7 compilado con el toolchain de Mobilint (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-fb364550`). El esquema de inferencia compilado es `all` y se admiten cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, que corresponden a distintas estrategias de reparto de la carga entre los núcleos del NPU ARIES. El SHA-256 del artefacto es `56129a5c71a305647d13fe935b9b4726e2e11f4ea1d590b4091f61a1eb35b28a`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia compilada para el acelerador NPU ARIES de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- Extracción de características potencialmente reutilizable como backbone, aunque no se documenta en la model card.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente discriminativo de visión.
- No se documentan capacidades de detección, segmentación ni visión-lenguaje.

## Casos de uso

- Clasificación de imágenes en producción sobre NPU ARIES: el artefacto MXQv7 está compilado específicamente para este acelerador, por lo que se integra directamente en el runtime de Mobilint sin conversión adicional, con 0,71928 de top-1 sobre ImageNet.
- Filtrado y moderación de contenido visual: un clasificador ImageNet de ~10 MB puede actuar como primera etapa para descartar o etiquetar imágenes en pipelines de subida de contenido, con coste computacional bajo.
- Etiquetado automático de catálogos de producto: asignación de categorías genéricas (objetos, animales, vehículos) a imágenes de inventario antes de un clasificador específico de dominio.
- Preprocesado en sistemas de visión embebidos: al ser un modelo pequeño y compilado para NPU, encaja en dispositivos con presupuesto de memoria y energía reducido donde no cabe un ViT grande.
- Benchmark de referencia para validar el toolchain de Mobilint: el par (top-1 0,71928, retención 99,57 %) sirve como test de regresión al actualizar el compilador o el runtime.
- Prototipado de pipelines de clasificación en investigación: punto de partida rápido para comparar arquitecturas CNN pequeñas frente a ViT en tareas de clasificación genérica.
- Extracción de embeddings para búsqueda visual: usando la penúltima capa como descriptor, aunque esta capacidad no está documentada oficialmente y requeriría acceso al grafo intermedio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,71928 | val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-fb364550` |
| ImageNet-1k | Retención top-1 | 99,568 % | val, 50.000 muestras | Respecto al checkpoint upstream |
| ImageNet-1k | Top-5 accuracy | no disponible | — | No reportado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto MXQv7 ocupa 10.631.262 bytes (~10,6 MB), por lo que el peso en memoria es mínimo; el consumo real depende del runtime de ARIES y de los buffers de activación, no documentados.
- GPU recomendadas: no aplica; el artefacto está compilado para NPU ARIES de Mobilint. Para GPU convencional debe usarse el checkpoint original `timm/resnet14t.c3_in1k`.
- Compatibilidad con GPU de consumo: no disponible para el artefacto MXQ; el modelo upstream de timm, por su tamaño, cabría en cualquier GPU de consumo, pero no se documenta aquí.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/resnet14t_c3_in1k | no disponible | imagen 224x224 (estándar timm, no confirmado) | 0,71928 (val 50k) | Apache-2.0 | MXQv7 |
| timm/resnet14t.c3_in1k | no disponible | imagen (estándar timm) | ~0,722 (implícito por retención 99,57 %) | Apache-2.0 | safetensors |
| Otras ResNet-T de timm (p. ej. resnet10t, resnet18t) | no disponible | imagen | no disponible | Apache-2.0 | safetensors |
| ViT pequeños (p. ej. ViT-Tiny) | no disponible | imagen | no disponible | Apache-2.0 (según checkpoint) | safetensors |

La comparativa se limita al ecosistema timm porque no se dispone de datos de benchmarks de alternativas en la información proporcionada. La diferencia clave frente al checkpoint original es el formato: MXQv7 para NPU ARIES frente a safetensors para PyTorch.

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para el NPU ARIES de Mobilint; no es portable a GPU, CPU ni otros aceleradores sin volver al checkpoint upstream.
- No se documentan los detalles de cuantización del formato MXQv7, por lo que no se puede evaluar la pérdida de precisión más allá del 0,43 % de retención reportado.
- Sesgos conocidos: hereda los sesgos de ImageNet-1k (clases sesgadas hacia objetos y escenas de países occidentales, infrarrepresentación de contextos no occidentales), aunque no se documentan análisis específicos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de distribución.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; el aviso de la model card indica que la publicación no concede derechos adicionales sobre el checkpoint upstream.
- Caveat de producción: el repositorio declara 0 descargas y 0 likes y un tamaño de 0,0 GB, lo que sugiere un artefacto recién publicado y sin validación comunitaria; conviene verificar el SHA-256 antes de desplegar.
- La entrada esperada (resolución, normalización) no se documenta en la model card; debe inferirse del checkpoint original de timm.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet14t_c3_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/resnet14t.c3_in1k
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet14t_c3_in1k
