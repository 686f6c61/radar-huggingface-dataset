# mobilint/tf_efficientdet_lite3x

## Resumen

`tf_efficientdet_lite3x` es un detector de objetos EfficientDet-Lite publicado por Mobilint dentro de su colección de modelos compilados para sus aceleradores (tag `aries-rb`). No es un modelo de lenguaje, sino una red de detección de objetos en imágenes derivada de la implementación de referencia de Ross Wightman (`rwightman/efficientdet-pytorch`), distribuida en formato MXQv7, el formato propietario de Mobilint para su toolchain.

La ficha resulta relevante para desarrolladores que despliegan detección de objetos sobre hardware Mobilint (NPU Aries): el repositorio incluye pesos compilados listos para inferencia en varios modos de ejecución (`single`, `multi`, `global4`, `global8`) junto con una verificación de precisión reproducible sobre COCO val2017 (5000 muestras), que reporta un mAP@[0.5:0.95] de 0,43325 y una retención del 99,40 % respecto al modelo de referencia.

Se trata de un artefacto pequeño (23.073.995 bytes, unos 22 MiB) con licencia Apache 2.0, sin datos de descargas ni likes en el momento de la consulta y con fecha de creación futura (2026-12-15) en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite (familia EfficientDet, backbone EfficientNet-Lite); variante `lite3x` |
| Parametros totales | no disponible (el tamaño del artefacto es de 23.073.995 bytes en formato MXQv7) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, detección de objetos) |
| Tipos de cuantizacion | no disponible (artefacto precompilado MXQv7; no se documenta el esquema de cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (formato de Mobilint); el repo también etiqueta `onnx` |

## Arquitectura y entrenamiento

EfficientDet-Lite es una familia de detectores de un solo estadio basada en la arquitectura EfficientDet: un backbone EfficientNet-Lite que extrae características multiescala, una red de fusión bidireccional (BiFPN) que combina esas escalas y cabezas de predicción acopladas para clasificación y regresión de cajas delimitadoras. La variante `lite3x` corresponde a un miembro de la escala `lite3` con factor de compuesto ampliado (`x`), pensado para un compromiso entre precisión y coste computacional en dispositivos con recursos limitados.

El repositorio no documenta detalles del entrenamiento original (número de tokens o imágenes, composición del dataset, uso de técnicas de aumento de datos o ajuste fino), más allá de que el modelo fuente proviene de `rwightman/efficientdet-pytorch` y de que la evaluación se realizó sobre COCO val2017. La innovación técnica relevante desde el punto de vista de este artefacto es la compilación a MXQv7 para los aceleradores Mobilint, con soporte de cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y una retención de precisión medida del 99,40 % en mAP@[0.5:0.95] frente al modelo de referencia.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras y clases (protocolo COCO bbox).
- Inferencia en cuatro modos de ejecución del acelerador: `single`, `multi`, `global4` y `global8`.
- Ejecución compilada para el hardware Aries de Mobilint (tag `aries-rb`).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingüe: no procesa ni genera lenguaje.
- No incluye modo de razonamiento, audio ni capacidades multimodales más allá de la entrada de imagen para detección.

## Casos de uso

- Detección de objetos en el borde (edge) sobre aceleradores Mobilint Aries: el artefacto MXQv7 está compilado para ese hardware y se ejecuta directamente en los modos `single`, `multi`, `global4` o `global8` según el presupuesto de latencia y memoria disponible.
- Sistemas de videovigilancia y conteo de personas u objetos: con 22 MiB de artefacto y un mAP@[0.5:0.95] de 0,43325 en COCO, es adecuado para pipelines de análisis de vídeo en tiempo real donde el coste por frame debe ser bajo.
- Automatización de inventario y logística: detección de cajas, palés o productos en imágenes de cámara fija, aprovechando la licencia Apache 2.0 para integrarlo en productos comerciales sin restricciones de copyleft.
- Preprocesado en pipelines de visión industrial: localización de piezas o defectos visibles como etapa previa a un clasificador más específico, reduciendo el área de la imagen que se envía a etapas posteriores.
- Aplicaciones de robótica móvil o drones con cómputo restringido: la variante `lite3x` prioriza la eficiencia computacional, y los modos `global4`/`global8` permiten ajustar el paralelismo de ejecución en el acelerador.
- Prototipado y validación de modelos de detección: la verificación de precisión reproducible (run `20261205T102124Z-59e4fbfb`, toolchain `2ce0bc8a4676`) y el SHA-256 publicado facilitan la trazabilidad en entornos de evaluación y CI.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| COCO bbox | mAP@[0.5:0.95] | 0,43325 | COCO val2017, 5000 muestras | Release check 1.5.1, run `20261205T102124Z-59e4fbfb`, toolchain `2ce0bc8a4676` |
| COCO bbox | Retención de mAP@[0.5:0.95] | 99,403 % | COCO val2017 | Respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (mAP@0.5, mAP@0.75, latencia, throughput) en la información disponible.

## Requisitos de hardware

- El artefacto está compilado en formato MXQv7 para el acelerador Aries de Mobilint (tag `aries-rb`); no se documenta ejecución en GPU convencional ni en CPU.
- VRAM estimada: no disponible; el tamaño del artefacto es de 23.073.995 bytes (unos 22 MiB), lo que da una cota inferior de memoria para los pesos.
- GPU recomendadas: no aplica; el destino es hardware Mobilint Aries. No hay datos sobre compatibilidad con A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible (no se distribuye en formato GGUF ni safetensors estándar).
- Opciones de despliegue: toolchain de Mobilint (release check 1.5.1, toolchain `2ce0bc8a4676`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/tf_efficientdet_lite3x` | no disponible (artefacto de 22 MiB) | no aplica | mAP@[0.5:0.95] 0,43325 en COCO val2017 | Apache 2.0 | Hugging Face (formato MXQv7) |
| EfficientDet-Lite3x de referencia (`rwightman/efficientdet-pytorch`) | no disponible en la información | no aplica | no disponible en la información | Apache 2.0 (según el proyecto fuente) | Repositorio GitHub |
| Otras variantes EfficientDet-Lite (lite0, lite1, lite2) | no disponible en la información | no aplica | no disponible en la información | Apache 2.0 | Repositorios públicos |

No se dispone de datos comparativos de rendimiento frente a alternativas como YOLO u otras familias de detección en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está acoplado al hardware y toolchain de Mobilint (Aries, MXQv7, release check 1.5.1, toolchain `2ce0bc8a4676`); no es portable a otros entornos sin recompilación.
- No se documentan sesgos del modelo; al entrenarse sobre COCO, hereda los sesgos de clase y de dominio de ese conjunto (predominio de categorías cotidianas, posible peor rendimiento en dominios industriales o médicos).
- Riesgo de alucinación en el sentido de falsos positivos y detecciones con confianza baja: no se publican curvas de precisión-recall ni umbrales recomendados.
- El modelo es de visión exclusivamente; no procesa texto ni idiomas.
- La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, pero el uso del formato MXQv7 y del toolchain de Mobilint puede estar sujeto a condiciones propias del fabricante no documentadas en esta ficha.
- Los metadatos de Hugging Face indican fecha de creación 2026-12-15 y 0 descargas/0 likes; conviene verificar la vigencia y el soporte del artefacto antes de usarlo en producción.
- No se documenta el esquema de cuantización ni la precisión numérica de los pesos compilados, lo que dificulta estimar degradaciones en dominios distintos de COCO.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientdet_lite3x
- Repositorio de artefactos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/tf_efficientdet_lite3x
- Proyecto fuente EfficientDet-PyTorch: https://github.com/rwightman/efficientdet-pytorch.git
