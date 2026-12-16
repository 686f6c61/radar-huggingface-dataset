# mobilint/YOLOv5s-cls

## Resumen

YOLOv5s-cls es la variante de clasificación de imágenes del modelo YOLOv5s de Ultralytics, publicada por Mobilint como un artefacto cuantizado en formato MXQv7 para su ejecución en el acelerador de inferencia ARIES-RB. No es un modelo entrenado desde cero por Mobilint: se trata de una conversión y cuantización del modelo base `Ultralytics/YOLOv5`, orientada a despliegue en hardware propio de la compañía.

El artefacto ocupa aproximadamente 6 MB (0,1 GB el repositorio completo) y declara una precisión top-1 de 0,70768 sobre las 50.000 muestras de validación de ImageNet, medida con la release check 1.5.1 de la toolchain de Mobilint. El dato de retención de precisión respecto al modelo original es del 99,76 %, lo que indica una pérdida mínima por la cuantización.

Su relevancia es acotada: no es un modelo de propósito general para desarrolladores que buscan un clasificador de imágenes de última generación, sino un paquete de despliegue específico para el runtime `mobilint` y el hardware ARIES-RB. Resulta útil si ya se trabaja con ese ecosistema y se necesita un clasificador ligero con modos de ejecución predefinidos (`single`, `multi`, `global4`, `global8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional YOLOv5s en modo clasificación (cabecera de clasificación de Ultralytics YOLOv5) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | Cuantización asimétrica (variante `c0923-asym`), formato MXQv7 |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); el modelo base está en el formato de Ultralytics YOLOv5 |
| Tamano del artefacto | 6.025.166 bytes (~6 MB) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `697f123d933216e3153eefb75dec125e1c7be2fe11741d462ab8fb2fb4381aa3` |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv5s en su configuración de clasificación de imágenes, es decir, el backbone convolucional de YOLOv5s con una cabeza de clasificación en lugar de la cabeza de detección. Mobilint no ha entrenado el modelo: parte de `Ultralytics/YOLOv5` y genera un artefacto cuantizado en formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1).

La cuantización aplicada es asimétrica, identificada como variante `c0923-asym`, y el esquema de inferencia compilado es `all`. El artefacto admite cuatro modos de ejecución en el acelerador ARIES-RB: `single`, `multi`, `global4` y `global8`, que corresponden a distintas configuraciones de paralelismo o reparto de cómputo en el chip. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino, ya que el modelo hereda el entrenamiento original de Ultralytics YOLOv5.

## Capacidades

- Clasificación de imágenes en un conjunto cerrado de clases (ImageNet, 1.000 clases en la evaluación reportada).
- Inferencia optimizada para el acelerador ARIES-RB de Mobilint mediante el runtime `mobilint`.
- Cuatro modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) para adaptar el reparto de cómputo en el hardware.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos con acelerador ARIES-RB: el modelo está compilado específicamente para ese hardware y se ejecuta a través del runtime `mobilint`, por lo que es adecuado cuando el despliegue objetivo ya es un dispositivo con ese acelerador.
- Filtrado previo en pipelines de visión: con 6 MB de peso y una precisión top-1 del 70,8 % en ImageNet, puede usarse como primera etapa de clasificación para descartar o enrutar imágenes antes de un modelo más pesado.
- Clasificación en el borde con restricciones de memoria: el tamaño reducido del artefacto permite cargarlo en dispositivos con poca memoria, siempre que el runtime y el hardware sean compatibles.
- Prototipado de aplicaciones de clasificación de imágenes: sirve para validar el flujo completo de compilación, carga y ejecución con la toolchain de Mobilint antes de pasar a modelos mayores.
- Benchmarking de cuantización: el par de métricas top-1 (0,70768) y retención (99,76 %) permite comparar el impacto de la cuantización asimétrica frente al modelo base en el mismo hardware.
- Evaluación de modos de ejecución: los modos `single`, `multi`, `global4` y `global8` permiten medir latencia y throughput en distintas configuraciones de reparto de cómputo sobre ARIES-RB.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,70768 | ImageNet (validación) | 50.000 |
| Retención de top-1 accuracy | 99,763 % | ImageNet (validación) | 50.000 |

Los datos proceden de la release check 1.5.1, run `20261205T101842Z-53853356`, toolchain `2ce0bc8a4676`. No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto pesa ~6 MB, por lo que el requisito de memoria es muy bajo, pero no se especifica el consumo exacto del runtime.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está compilado para el acelerador ARIES-RB de Mobilint, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: runtime `mobilint` con el artefacto MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv5s-cls | no disponible | no aplica | Top-1 0,70768 en ImageNet | GPL-3.0 | Hugging Face, formato MXQv7 para ARIES-RB |
| Ultralytics/YOLOv5 (base, clasificación) | no disponible | no aplica | No disponible en la información proporcionada | GPL-3.0 | Repositorio Ultralytics |
| Otros clasificadores ligeros (p. ej. ResNet-50, EfficientNet-B0) | no disponible | no aplica | No disponible en la información proporcionada | Variable | No disponible en la información proporcionada |

La comparación directa con alternativas no es posible con los datos disponibles: no se han proporcionado métricas de otros modelos ni detalles de parámetros. La única referencia sólida es el propio modelo base `Ultralytics/YOLOv5`, del que este artefacto es una versión cuantizada con una retención del 99,76 % en top-1.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere revisión legal, ya que la GPL-3.0 exige distribuir el código fuente de las obras derivadas bajo la misma licencia.
- Dependencia de hardware propietario: el artefacto MXQv7 está compilado para el acelerador ARIES-RB y el runtime `mobilint`; no es portable a GPU convencionales sin reconversión.
- Precisión moderada: un top-1 del 70,8 % en ImageNet es inferior al de clasificadores modernos de mayor tamaño; puede no ser suficiente para tareas con clases difíciles o dominios alejados de ImageNet.
- Sesgos: no se documentan sesgos conocidos, pero al heredar el entrenamiento de YOLOv5 sobre ImageNet, arrastra los sesgos de ese dataset (predominio de clases occidentales, desbalance de categorías).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Idiomas: no aplica; el modelo no procesa texto.
- Caveats de producción: no se documentan latencias, throughput ni consumo energético; la evaluación se limita a top-1 en ImageNet con un único run de release check. No se especifica el número de parámetros ni la arquitectura exacta de la cabeza de clasificación.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5s-cls
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLOv5s_cls
- Repositorio de Ultralytics YOLOv5 (modelo base): https://github.com/ultralytics/yolov5
