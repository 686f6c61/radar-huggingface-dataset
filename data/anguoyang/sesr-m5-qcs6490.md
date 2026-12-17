# anguoyang/sesr-m5-qcs6490

## Resumen

SESR-M5 es un modelo de superresolución de imágenes de factor 4x procedente del conjunto de modelos `qai-hub-models` de Qualcomm AI Hub. La ficha corresponde a una medición independiente de terceros publicada por el usuario anguoyang sobre el dispositivo Dragonwing RB3 Gen 2 Vision Kit, equipado con el SoC QCS6490. El objetivo de la publicación no es distribuir pesos, sino aportar un punto de referencia en precisión fp32 bajo un protocolo uniforme de medición, comparable con el resto de modelos de un barrido de 28 modelos y 14 categorías.

El modelo toma una imagen de entrada de 1 × 3 × 128 × 128 píxeles y genera una salida de 1 × 3 × 512 × 512 píxeles, es decir, una ampliación de 4x en cada dimensión. La inferencia se ejecuta sobre el runtime QNN de Qualcomm con un grafo ONNX en fp32 y las opciones de compilación por defecto de AI Hub, sin cuantización explícita. El tiempo de inferencia estimado medido es de 40,4 ms (40 357 µs) por grafo.

La relevancia de esta ficha es acotada: no documenta el modelo en sí (arquitectura, entrenamiento o licencia de uso del modelo), sino una medición reproducible de rendimiento en hardware edge de Qualcomm. Para desarrolladores que evalúan despliegues de superresolución en dispositivos con QCS6490, el dato de latencia en fp32 sirve como referencia frente a las variantes cuantizadas que sí aparecen en el `perf.yaml` upstream de la versión 0.66.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de superresolución de imágenes, definición `sesr_m5` en `qai-hub-models` 0.66.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 (ONNX sin cuantización explícita); el `perf.yaml` upstream lista variantes cuantizadas no detalladas en esta ficha |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause (licencia upstream del modelo); la ficha publicada no incluye pesos ni artefactos compilados |
| Formato de pesos | ONNX (grafo exportado de 1 381 401 bytes); no se publican pesos |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo (número de capas, bloques, mecanismos de atención o convolucionales) ni sobre el proceso de entrenamiento, el volumen de datos o la composición del dataset. Lo único que se documenta es la definición del modelo dentro de `qai-hub-models` versión 0.66.0 bajo el identificador `sesr_m5` y su exportación a ONNX.

El detalle técnico relevante de la ficha es de tipo operativo: la exportación falló en el primer intento del barrido porque las entradas de muestra se suministraban en formato channel-last (NHWC); se corrigió solicitando channel-first (NCHW), tras lo cual la exportación se completó sin cambios. La medición se realizó mediante un perfil de grafo único con la API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`), tomando el valor `execution_summary.estimated_inference_time`. Los identificadores de trabajo son `j5wrkrwmp` (compilación) y `jg9qrq08p` (perfilado).

## Capacidades

- Superresolución de imágenes con factor de ampliación 4x: entrada de 128 × 128 píxeles, salida de 512 × 512 píxeles, en formato de 3 canales (RGB).
- Inferencia en dispositivo edge sobre el SoC Qualcomm QCS6490 mediante el runtime QNN.
- Exportación a ONNX compatible con el flujo de compilación de Qualcomm AI Hub (opciones por defecto, sin cuantización explícita).
- Perfilado de grafo único para estimación de tiempo de inferencia por ejecución.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes, multilingüismo ni procesamiento de audio.

## Casos de uso

- Mejora de imagen en cámaras embebidas: el modelo amplía capturas de 128 × 128 a 512 × 512 en 40,4 ms sobre QCS6490, lo que permite integrar superresolución en pipelines de captura de dispositivos con presupuesto de latencia ajustado.
- Previsualización de imágenes en dispositivos de visión industrial: ampliación rápida de recortes de baja resolución antes de un análisis posterior, aprovechando la ejecución local en el SoC sin depender de la nube.
- Referencia de rendimiento para decisiones de cuantización: el punto fp32 medido (40,4 ms) sirve para comparar con las variantes cuantizadas del `perf.yaml` upstream y decidir el compromiso entre precisión y latencia en producción.
- Validación de pipelines de exportación ONNX: el caso documentado (fallo con NHWC y corrección a NCHW) es un ejemplo reutilizable para depurar exportaciones de modelos de visión en AI Hub.
- Benchmarking reproducible en hardware edge: la metodología de grafo único con la API de AI Hub y los identificadores de trabajo publicados permiten replicar la medición en otros dispositivos QCS6490.
- Evaluación de despliegues en kits de visión Dragonwing RB3 Gen 2: el dato permite estimar si el modelo cumple requisitos de tiempo real en aplicaciones de visión que operen sobre ese kit concreto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 40,4 ms (40 357 µs) |
| Entrada | 1 × 3 × 128 × 128 |
| Salida | 1 × 3 × 512 × 512 |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones de compilación por defecto de AI Hub (sin cuantización explícita) |
| Fecha de medicion | 2026-11-19 |
| Metodo | Perfil de grafo único via API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`) |

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS) ni comparativas de precisión frente a otros modelos en la información disponible. El tiempo indicado es una estimación de perfilado por grafo, no una latencia extremo a extremo de aplicación.

## Requisitos de hardware

- Dispositivo medido: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490.
- Runtime utilizado: QNN (Qualcomm Neural Network), con grafo ONNX en fp32 compilado mediante Qualcomm AI Hub.
- VRAM/RAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el modelo está orientado a aceleradores NPU/DSP de Qualcomm, no a GPU de escritorio.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: Qualcomm AI Hub (compilación y perfilado), runtime QNN en el dispositivo QCS6490. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: 40,4 ms por inferencia de grafo único en fp32 sobre QCS6490; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SESR-M5 (esta ficha, fp32 en QCS6490) | no disponible | no aplica | 40,4 ms por imagen 128x128 a 512x512 | BSD-3-Clause (upstream) | Solo medición publicada; sin pesos en esta ficha |
| Variantes cuantizadas de SESR-M5 en `perf.yaml` 0.66.0 | no disponible | no aplica | Entradas RB3 listadas, valores no detallados en esta ficha | BSD-3-Clause (upstream) | Listadas en `qai-hub-models` |
| Otros modelos del barrido qcs-model-zoo (28 modelos, 14 categorías) | no disponible | no aplica | No disponible | No disponible | Repositorio `qcs-model-zoo` |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de superresolución (por ejemplo, modelos ESRGAN o similares) en la información proporcionada.

## Limitaciones y advertencias

- La ficha no publica pesos ni artefactos compilados; solo números medidos y método. No es un repositorio de modelo listo para descargar y ejecutar.
- El tiempo de 40,4 ms es una estimación de perfilado de grafo único, no una latencia extremo a extremo de aplicación; no debe usarse como cifra de producción sin validación adicional.
- La medición en fp32 no es directamente comparable con las entradas cuantizadas del `perf.yaml` upstream, tal como advierte la propia ficha.
- La exportación requiere entradas en formato channel-first (NCHW); suministrar NHWC provoca fallo de exportación.
- No hay datos de calidad de imagen (PSNR, SSIM) ni de sesgos o alucinaciones, que en un modelo de superresolución se traducirían en artefactos visuales no documentados.
- Licencia del modelo upstream: BSD-3-Clause; las condiciones de uso comercial deben verificarse en el repositorio upstream de `qai-hub-models`, ya que esta ficha no las detalla.
- La información disponible no permite confirmar el rendimiento en otros dispositivos ni en otras precisiones.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/sesr-m5-qcs6490
- Repositorio qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
- Qualcomm AI Hub (referenciado en la ficha): no disponible como URL explícita en la información proporcionada
