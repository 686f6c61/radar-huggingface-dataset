# fastforks/dfine-s-coco-fp16

## Resumen

dfine-s-coco-fp16 es una conversión a float16 de los pesos del modelo D-FINE (small, entrenado sobre COCO), publicado por el usuario fastforks. D-FINE es un detector de objetos basado en la familia DETR que redefine la tarea de regresión de cajas como un refinamiento fino de distribuciones (Fine-grained Distribution Refinement), trabajo presentado por Peng et al. en ICLR 2025. El modelo original en float32 lo publica ustc-community como port a transformers; este repositorio contiene únicamente el mismo state dict recasteado a float16, sin reentrenamiento.

El interés de esta ficha es acotado: no se trata de un modelo nuevo ni de un ajuste, sino de una variante de pesos más ligera (21,0 MB frente a 41,5 MB del original) pensada para reducir el uso de memoria y el ancho de banda en inferencia con la librería fastforks. La arquitectura subyacente es un detector DETR con backbone HGNetv2, y el modelo está especializado en detección de objetos sobre las 80 clases de COCO.

La relevancia práctica es la de un artefacto de despliegue: sirve para verificar que la conversión a float16 mantiene la precisión dentro de tolerancias aceptables (los tests reportados dan PASS en los modos portable y kernels) y para integrar el detector en pipelines donde el footprint de pesos importa. No aporta capacidades nuevas respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR con refinamiento fino de distribuciones (D-FINE), backbone HGNetv2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | float16 (esta variante); el original en float32 |
| Idiomas soportados | no disponible (modelo de vision, sin interfaz de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16, con tensores que se mantienen en float32) |

## Arquitectura y entrenamiento

El modelo base es D-FINE small, un detector de la familia DETR que sustituye la regresión directa de coordenadas por un refinamiento iterativo de distribuciones de probabilidad sobre las cajas (Fine-grained Distribution Refinement). El backbone es HGNetv2, preentrenado en ImageNet con PaddlePaddle (licencia Apache-2.0). El entrenamiento del checkpoint `-coco` usa COCO 2017 train, sin incluir Objects365 (a diferencia de las variantes `obj2coco`).

Esta variante no introduce cambios de arquitectura ni de entrenamiento: es una conversión determinista de float32 a float16. Según la model card, 161 de los 707 tensores en coma flotante pasan a float16; los 198 tensores de normalización y embeddings de posición/token, los 348 tensores de dimensión 0 o 1 (sesgos, afines de normalización, escalas) y cualquier matriz que float16 alteraría de forma apreciable se mantienen en float32. Los nombres de claves, las formas y los tensores enteros no cambian. El script de conversión es `convert_fp16.py`, incluido en el repositorio y correspondiente a `tools/convert_fp16.py` del proyecto fastforks.

## Capacidades

- Detección de objetos en imágenes sobre las 80 clases de COCO.
- Predicción de cajas delimitadoras con refinamiento iterativo de distribuciones.
- Salida de coordenadas de caja; la verificación reportada mide el error medio y máximo de las coordenadas de caja en píxeles.
- Inferencia en dos modos dentro de fastforks: `portable` y `kernels`.
- No incluye generación de texto, razonamiento, código, matemáticas, visión-lenguaje, tool calling ni capacidades de agente.
- No dispone de modo thinking ni de procesamiento de audio.
- Multilingüismo: no aplica; el modelo no procesa lenguaje.

## Casos de uso

- Detección de objetos en pipelines de visión por computador: el modelo puede localizar instancias de las 80 clases de COCO en imágenes, con un footprint de pesos de 21 MB que facilita su empaquetado en contenedores y su distribución.
- Preprocesado para sistemas de moderación de contenido visual: detección de personas, vehículos u objetos relevantes antes de etapas de clasificación más costosas, aprovechando el bajo coste de memoria del checkpoint float16.
- Análisis de imágenes en el borde o en dispositivos con VRAM limitada: al ocupar la mitad que el original en float32, encaja mejor en GPUs de gama de entrada y en entornos con restricciones de memoria.
- Automatización de anotación de datasets: generación de cajas candidatas sobre imágenes nuevas para revisión humana, usando el detector como preetiquetador.
- Verificación de pipelines de conversión de pesos: sirve como caso de prueba reproducible para validar que una conversión a float16 mantiene la precisión dentro de tolerancia (los tests reportados dan PASS).
- Integración en sistemas de conteo y seguimiento: detección por fotograma en vídeo como etapa base de conteo de objetos, siempre que se añada la lógica de seguimiento por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (COCO AP, mAP, etc.) en la información disponible. La model card solo incluye una verificación numérica del error de coordenadas de caja frente a la salida de referencia almacenada, comparando este archivo con el original float32:

| Modo | Este archivo (media / max, px) | Original (media / max, px) | Cota (media / max) | Este archivo vs original (media / max) | Resultado |
|---|---|---|---|---|---|
| portable | 0.0539 / 0.143 | 0.0769 / 0.204 | 0.2 / 1 | 0.0782 / 0.249 | PASS |
| kernels | 0.0538 / 0.202 | 0.0531 / 0.143 | 0.2 / 1 | 0.0652 / 0.164 | PASS |

La verificación se ejecutó en una RTX 5060 Ti con torch 2.14.1+cu130 el 2026-12-07, usando la entrada de test almacenada del modelo y la tolerancia de GPU de la suite de tests de fastforks (`tests/test_golden.py`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 21,0 MB, por lo que el consumo dominante será el de activaciones y el runtime, no los pesos.
- GPU recomendadas: no especificadas por el autor. La verificación se realizó en una RTX 5060 Ti.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño reducido de los pesos; la limitación vendrá de la resolución de entrada y del batch.
- Opciones de despliegue: la vía documentada es la librería fastforks (`fastforks.detection.load("dfine-s-coco", weights=path)`). Sin fastforks, es un safetensors estándar con las claves del autor y `load_state_dict` castea los tensores float16 al dtype del modelo original. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/dfine-s-coco-fp16 (este) | no disponible | no aplica | Deteccion de objetos COCO | Apache-2.0 | Hugging Face, requiere fastforks o carga manual |
| ustc-community/dfine-small-coco | no disponible | no aplica | Deteccion de objetos COCO | Apache-2.0 | Hugging Face (modelo base, float32) |
| D-FINE (otras variantes del paper) | no disponible | no aplica | Deteccion de objetos COCO | Apache-2.0 | Repositorio oficial del paper |

La comparación relevante es con el modelo base en float32: misma arquitectura y mismos resultados funcionales, con la mitad de tamaño en disco y una precisión de coordenadas dentro de la tolerancia de test. No se dispone de datos de otros detectores comparables (por ejemplo, variantes de RT-DETR o YOLO) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos escenarios es inadecuado.
- Es una conversión de precisión: la pérdida de exactitud frente al float32 es pequeña pero existe (errores de coordenadas de hasta 0,249 px frente al original en el modo portable).
- El modelo está entrenado solo con COCO 2017 train, sin Objects365; su cobertura se limita a las 80 clases de COCO.
- Riesgo de falsos negativos y positivos inherente a cualquier detector; no se documentan métricas de calibración ni umbrales recomendados.
- Sesgos: no documentados en la información disponible; los sesgos del dataset COCO (composición demográfica, vocabulario de clases) se heredan del entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión float16 es de los mantenedores de fastforks.
- fastforks no usa este repositorio por defecto: la model card de `dfine-s-coco` sigue apuntando al archivo float32 original, por lo que hay que pasar la ruta de pesos explícitamente.
- La carga con fastforks emite un aviso de "user-supplied weights"; conviene validar el SHA-256 del archivo en producción.
- Fecha de creación del repositorio: 2026-12-07; sin descargas ni likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/dfine-s-coco-fp16
- Modelo base: https://huggingface.co/ustc-community/dfine-small-coco
- Revisión concreta del modelo base: https://huggingface.co/ustc-community/dfine-small-coco/tree/f79e65b5fbb33ceb9d3ebba042955d7410c608f8
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Repositorio oficial de D-FINE: https://github.com/Peterande/D-FINE
- Licencia de D-FINE: https://github.com/Peterande/D-FINE/blob/master/LICENSE
