# mobilint/tf_efficientnet_lite3_in1k

## Resumen

`tf_efficientnet_lite3_in1k` es un modelo de clasificación de imágenes basado en la familia EfficientNet-Lite, publicado por Mobilint como artefacto empaquetado en su formato propietario MXQv7 para su acelerador Aries-RB. El modelo original proviene de la librería `timm` (PyTorch Image Models) de Hugging Face y está entrenado sobre ImageNet-1k, por lo que cubre las 1.000 clases estándar de dicha base de datos.

La relevancia de esta ficha no reside en el modelo en sí, sino en que Mobilint lo distribuye como checkpoint compilado y verificado para inferencia en hardware propio, con resultados de precisión medidos y trazabilidad de licencias. EfficientNet-Lite3 es una variante optimizada para dispositivos de borde, sin operaciones de cuantización complejas, lo que lo hace adecuado para despliegue en NPU y sistemas embebidos.

El checkpoint ocupa aproximadamente 10,4 MB (10.424.106 bytes) y declara una precisión top-1 de 0,7963 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,76 % respecto al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-Lite (CNN con compound scaling, sin SE blocks ni Swish) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); origen timm en PyTorch |

## Arquitectura y entrenamiento

EfficientNet-Lite3 es una red neuronal convolucional de la familia EfficientNet, diseñada mediante escalado compuesto de profundidad, anchura y resolución. La variante "Lite" elimina los bloques de squeeze-and-excitation y sustituye la activación Swish por ReLU6, además de usar convoluciones estándar en lugar de depthwise con activaciones más costosas, lo que facilita su despliegue en hardware de borde y aceleradores enteros.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases), según indica la model card. No se detallan en la información disponible el número de tokens (no aplica), la composición exacta del dataset más allá de ImageNet-1k, ni si hubo técnicas de aumento de datos o regularización específicas. El artefacto publicado por Mobilint corresponde a una compilación del checkpoint original de `timm` al formato MXQv7, con modos de ejecución soportados `single`, `multi`, `global4` y `global8`, orientados a distintas configuraciones del acelerador Aries-RB.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Soporte de varios modos de ejecución (`single`, `multi`, `global4`, `global8`) según la configuración de hardware.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingüe ni procesa lenguaje natural; su entrada es una imagen y su salida es una distribución de probabilidad sobre 1.000 clases.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo puede ejecutarse en el acelerador Aries-RB con un artefacto de ~10 MB, adecuado para cámaras inteligentes, IoT industrial o sistemas embebidos con presupuesto de memoria reducido.
- Etiquetado automático de catálogos visuales: útil para preclasificar imágenes de producto en las 1.000 categorías de ImageNet antes de un refinamiento con un modelo específico de dominio.
- Filtrado y moderación de contenido visual: como primera etapa de un pipeline que descarte o marque imágenes según categorías predefinidas, con bajo coste computacional.
- Detección de presencia de objetos genéricos en escenarios de videovigilancia: clasificación por fotograma para activar alertas o disparar etapas posteriores de detección.
- Prototipado rápido de pipelines de visión: al estar disponible en `timm` y compilado para Aries-RB, permite validar flujos de inferencia en hardware Mobilint antes de invertir en modelos mayores.
- Benchmarking de aceleradores: el modelo sirve como referencia reproducible (top-1 0,7963 sobre 50.000 muestras) para medir latencia y throughput de distintas configuraciones del hardware Aries-RB.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,7963 | 50.000 muestras de validación |
| ImageNet-1k | Retención top-1 | 99,76 % | Respecto al modelo de referencia |

Los datos provienen del release check 1.5.1 de Mobilint (run `20261205T111608Z-02aeebc7`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (top-5, latencia, throughput).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el artefacto MXQv7 ocupa ~10,4 MB, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: el modelo está orientado al acelerador Aries-RB de Mobilint, no a GPU convencionales. No se dispone de datos de ejecución en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es específico de Mobilint y no se distribuye en GGUF, ONNX ni safetensors en este repositorio.
- Opciones de despliegue: librería `mobilint` con el runtime de Aries-RB. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de clasificación de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tf_efficientnet_lite3_in1k (este) | No disponible | No aplica | 0,7963 (medido por Mobilint) | Apache-2.0 | MXQv7 en HF (mobilint) |
| tf_efficientnet_lite3.in1k (timm) | No disponible | No aplica | No disponible en esta ficha | Apache-2.0 | PyTorch en HF (timm) |
| EfficientNet-Lite0 | No disponible | No aplica | No disponible en esta ficha | Apache-2.0 | Disponible en timm |
| EfficientNet-Lite4 | No disponible | No aplica | No disponible en esta ficha | Apache-2.0 | Disponible en timm |

La comparativa se limita a variantes de la misma familia; no se han proporcionado datos de benchmarks de los modelos alternativos en la información disponible.

## Limitaciones y advertencias

- El modelo solo clasifica imágenes en las 1.000 clases de ImageNet-1k; no es un modelo generativo ni de lenguaje.
- Sesgos conocidos: los heredados de ImageNet-1k (sesgo hacia categorías occidentales, desbalance de clases, etc.), aunque no se detallan en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de dominio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia del código de `timm` es Apache-2.0 y que la publicación no otorga derechos adicionales; no se registró un análisis de términos del dataset ImageNet-1k.
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain y hardware Aries-RB; no es portable a otros runtimes sin conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- La fecha de creación indicada (2026-12-16) es posterior a la fecha actual en muchos contextos; conviene verificar la vigencia del artefacto antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_lite3_in1k
- Modelo original en timm: https://huggingface.co/timm/tf_efficientnet_lite3.in1k
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mobilint/mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_lite3_in1k
