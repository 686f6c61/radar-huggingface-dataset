# mobilint/efficientnet_b1_pruned_in1k

## Resumen

`mobilint/efficientnet_b1_pruned_in1k` es un modelo de clasificación de imágenes derivado de la arquitectura EfficientNet-B1 en su variante podada (*pruned*), originalmente publicada por el equipo de `pytorch-image-models` (timm) de Hugging Face. Mobilint redistribuye este checkpoint compilado en su formato propietario MXQv7 para su plataforma de aceleración ARIES-RB, manteniendo la licencia Apache-2.0 del original.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases (ImageNet-1k) con un equilibrio entre precisión y coste computacional: la poda reduce el número de parámetros y operaciones respecto al EfficientNet-B1 completo, lo que lo hace adecuado para despliegue en dispositivos con recursos limitados. Según la verificación de release publicada, alcanza un 77,37 % de top-1 accuracy sobre las 50.000 imágenes de validación de ImageNet.

Su relevancia radica en que ofrece un artefacto ya compilado y verificado (SHA-256, tamaño de 9,1 MB) para el runtime de Mobilint, lo que simplifica la integración en pipelines de inferencia en hardware específico sin necesidad de reconvertir el checkpoint original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B1 podado (CNN, familia EfficientNet) |
| Parametros totales | no disponible (el artefacto MXQv7 ocupa 9.095.457 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el original de timm está en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo pertenece a la familia EfficientNet, una arquitectura de red neuronal convolucional que escala de forma compuesta profundidad, anchura y resolución de entrada mediante coeficientes fijos. La variante B1 corresponde al escalado compuesto con coeficiente φ=1,0. La versión *pruned* aplica poda estructurada sobre el checkpoint original, eliminando canales o bloques con baja contribución para reducir el coste de inferencia manteniendo una precisión cercana a la del modelo sin podar; según los datos de release, la retención de top-1 accuracy es del 98,87 % respecto al modelo de referencia.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento y 50.000 de validación). No se dispone de información sobre el número exacto de tokens o épocas, la composición detallada del dataset ni si se aplicaron técnicas de ajuste fino adicionales. Mobilint no modifica los pesos del modelo: compila el checkpoint de timm a su formato MXQv7 y lo valida con su toolchain (release 1.5.1, run `20261205T111608Z-40803a24`, hash de toolchain `2ce0bc8a4676`). El artefacto soporta los modos de ejecución `single`, `multi`, `global4` y `global8` del runtime ARIES-RB.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia en modo single y en modos multi/global4/global8 del runtime ARIES-RB.
- Ejecución compilada para el acelerador ARIES-RB de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es un modelo multilingüe ni de propósito general: su única tarea es la clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con acelerador ARIES-RB: el modelo compilado en MXQv7 (9,1 MB) se carga directamente en el runtime de Mobilint y ejecuta inferencia de bajo coste en hardware dedicado, sin necesidad de reconvertir el checkpoint original.
- Filtrado y moderación de contenido visual en pipelines de ingestión: al clasificar en 1.000 categorías con un 77,37 % de top-1, puede usarse como primera etapa para etiquetar o descartar imágenes antes de modelos más costosos.
- Etiquetado automático de catálogos de producto: la salida de 1.000 clases permite asignar categorías gruesas a imágenes de inventario en procesos de carga masiva.
- Clasificación de imágenes en sistemas de visión industrial: con entrada de imagen estándar y un modelo de 9 MB, es adecuado para inspección visual en líneas de producción donde el presupuesto de cómputo es reducido.
- Prototipado rápido de pipelines de visión: al estar disponible en timm y en formato MXQv7, permite comparar el rendimiento entre la implementación de referencia y la compilada para el acelerador.
- Benchmarking de la plataforma ARIES-RB: el modelo sirve como referencia reproducible (SHA-256 y run de release documentados) para medir latencia y throughput del runtime de Mobilint.
- Componente de un sistema de búsqueda visual: combinado con un índice de características, la clasificación previa reduce el espacio de búsqueda a las clases más probables.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,7737 (77,37 %) |
| Retencion respecto al modelo de referencia | Top-1 accuracy | 98,87 % |

Datos de la verificación de release 1.5.1 (run `20261205T111608Z-40803a24`, toolchain `2ce0bc8a4676`) sobre el conjunto `imagenet/val/all-50000`. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 ocupa 9,1 MB, por lo que el modelo es muy ligero en memoria.
- GPU recomendadas: el artefacto está compilado para el acelerador ARIES-RB de Mobilint; no se especifican GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es propietario y no se indica soporte para CUDA.
- Opciones de despliegue: runtime de Mobilint (modos `single`, `multi`, `global4`, `global8`). El checkpoint original de timm puede ejecutarse con PyTorch/timm en GPU o CPU, pero no se documenta en esta ficha su conversión a ONNX, GGUF, vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet_b1_pruned_in1k (este) | no disponible (MXQv7 de 9,1 MB) | imagen | 77,37 % | Apache-2.0 | Hugging Face (mobilint) |
| EfficientNet-B1 (timm, sin podar) | no disponible en la información | imagen | no disponible | Apache-2.0 | Hugging Face (timm) |
| EfficientNet-B0 (timm) | no disponible en la información | imagen | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos comparativos de benchmarks de los modelos alternativos en la información proporcionada; la comparación se limita a la familia y la licencia.

## Limitaciones y advertencias

- El artefacto está compilado en MXQv7, un formato propietario de Mobilint; no es portable a runtimes estándar sin el toolchain del fabricante.
- La precisión top-1 del 77,37 % es inferior a la de modelos de visión más grandes; para tareas de clasificación fina puede ser insuficiente.
- El modelo está entrenado exclusivamente sobre ImageNet-1k; no generaliza a dominios fuera de esas 1.000 clases sin ajuste fino.
- Riesgo de sesgo heredado del dataset ImageNet-1k (sesgos de representación y etiquetado de las clases).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del dataset ImageNet-1k, ya que el model card indica que no se registró un hallazgo de términos del dataset en el onboarding.
- No se documentan métricas de latencia ni throughput en el hardware objetivo, por lo que el rendimiento en producción debe medirse directamente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientnet_b1_pruned_in1k
- Checkpoint original de timm: https://huggingface.co/timm/efficientnet_b1_pruned.in1k/blob/fe6043b912b98d991a070f3070b924ee799694f5/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnet_b1_pruned_in1k
