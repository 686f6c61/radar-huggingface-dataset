# mobilint/YOLO26s-cls

## Resumen
YOLO26s-cls es un modelo de clasificación de imágenes derivado de Ultralytics/YOLO26 y publicado por mobilint. Se trata de una versión cuantizada y empaquetada en formato MXQv7 (MXQ) para su despliegue en el hardware ARIES-RB de mobilint, con soporte para los modos de núcleo `single`, `multi`, `global4` y `global8`. El repositorio ocupa aproximadamente 0,1 GB y el artefacto principal pesa 7.621.835 bytes.

Su relevancia radica en que demuestra el flujo de conversión y verificación de un modelo YOLO26 de clasificación hacia el formato propietario de mobilint, manteniendo un 99,72 % de retención de precisión top-1 respecto al modelo original. La model card reporta una precisión top-1 de 0,75776 sobre las 50.000 muestras de validación de ImageNet, lo que confirma que la cuantización introduce una degradación mínima.

El modelo está pensado para entornos de inferencia en el acelerador ARIES-RB, no como un checkpoint genérico para PyTorch o llama.cpp. La información pública disponible se limita a metadatos de compilación, evaluación y licencia; no se publican detalles de arquitectura interna, número de parámetros ni composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Ultralytics/YOLO26, tarea de clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 con variante "bias-correction") |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (MXQ), 7.621.835 bytes; SHA-256 653d5bee579ae7688e705d696d31bd1d3b3ffe5b74c11ffbc71963f374224679 |

## Arquitectura y entrenamiento
El modelo es una versión cuantizada de Ultralytics/YOLO26 orientada a clasificación de imágenes, empaquetada en el formato MXQv7 de mobilint para ejecutarse sobre el acelerador ARIES-RB. La model card indica que la variante es `bias-correction` y que el artefacto se compila con el esquema de inferencia `all`, admitiendo los modos de núcleo `single`, `multi`, `global4` y `global8`.

No se proporcionan datos sobre el número de parámetros, la arquitectura interna de la red, el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino o destilación. La verificación de release (release 1.5.1, run `20261205T091500Z-d1fbf9b6`, toolchain `2ce0bc8a4676`) se ejecutó sobre las 50.000 muestras de validación de ImageNet, con hashes de anotaciones y de lista de muestras documentados en la model card.

## Capacidades
- Clasificación de imágenes: predicción de clase top-1 sobre imágenes de entrada, evaluada con protocolo `imagenet/imagenet-top1@1`.
- Inferencia cuantizada en hardware ARIES-RB mediante el runtime `mobilint` y el formato MXQv7.
- Selección de modo de núcleo: `single`, `multi`, `global4` y `global8`, lo que permite ajustar el esquema de ejecución según el recurso disponible.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes, multilingüismo ni modo de pensamiento.

## Casos de uso
- Clasificación de imágenes en producción sobre ARIES-RB: el modelo se carga como artefacto MXQv7 y se ejecuta con el runtime `mobilint`, usando el modo de núcleo que mejor se ajuste al presupuesto de cómputo del dispositivo.
- Verificación de pipelines de cuantización: sirve como referencia para validar que una conversión de YOLO26 a MXQ conserva la precisión top-1 (retención del 99,72 % sobre ImageNet).
- Clasificación en el borde (edge): al ocupar 7,6 MB el artefacto, es adecuado para dispositivos con memoria limitada que ejecuten modelos de visión compactos.
- Control de calidad en líneas de inspección visual: clasificación de imágenes de producto o componentes en entornos industriales donde se dispone de hardware ARIES-RB.
- Filtrado y etiquetado automático de imágenes: preclasificación de lotes de imágenes antes de un proceso de anotación o curación de datasets.
- Benchmarking de hardware: comparación del rendimiento de los modos `single`, `multi`, `global4` y `global8` sobre el mismo artefacto para caracterizar el acelerador.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,75776 | ImageNet (validación) | 50.000 |
| Retención top-1 | 99,718 % | ImageNet (validación) | 50.000 |

Los datos provienen del release check 1.5.1 (run `20261205T091500Z-d1fbf9b6`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de latencia, throughput ni comparativas con otros modelos.

## Requisitos de hardware
- El artefacto está diseñado para el acelerador ARIES-RB de mobilint; no se documenta soporte para GPU convencionales (A100, H100, RTX 4090) ni para CPU.
- VRAM estimada: no disponible; el tamaño del artefacto es de 7.621.835 bytes (aproximadamente 7,6 MB), lo que sugiere un requisito de memoria muy reducido, pero no se especifica el consumo en ejecución.
- Opciones de despliegue: runtime `mobilint` con formato MXQv7; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos en la información proporcionada. Como referencia estructural, el modelo deriva de Ultralytics/YOLO26 (tarea de clasificación), pero no se publican parámetros, contexto ni métricas de modelos alternativos que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO26s-cls | no disponible | no aplica | 0,75776 | AGPL-3.0 | Hugging Face (MXQv7) |
| Ultralytics/YOLO26 (base) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Alternativas de clasificación | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial y la distribución de derivados requieren cumplir con las condiciones de la licencia, incluida la publicación del código fuente si se ofrece como servicio en red.
- El modelo está empaquetado específicamente para ARIES-RB y el runtime `mobilint`; no es directamente utilizable en frameworks estándar como PyTorch, ONNX Runtime o TensorFlow sin una conversión adicional.
- No se documentan sesgos conocidos, pero al estar entrenado sobre ImageNet (según la evaluación) hereda los sesgos de dicho conjunto.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas en clases poco representadas o imágenes fuera de dominio.
- No se especifican limitaciones de idioma porque la tarea es de visión; no hay soporte multilingüe.
- La información pública es escasa: faltan parámetros, arquitectura detallada, datos de entrenamiento y métricas de latencia, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.
- El número de descargas (8) y likes (0) indica una adopción muy baja, por lo que el soporte de la comunidad es limitado.

## Enlaces
- Hugging Face: https://huggingface.co/mobilint/YOLO26s-cls
- Repositorio de modelos mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLO26s_cls
- Ultralytics (fuente del modelo base): https://github.com/ultralytics/ultralytics
