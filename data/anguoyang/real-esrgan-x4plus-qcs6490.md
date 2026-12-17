# anguoyang/real-esrgan-x4plus-qcs6490

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una ficha de medición independiente del modelo de superresolución de imagen Real-ESRGAN x4plus ejecutado sobre el SoC Qualcomm QCS6490 (kit Dragonwing RB3 Gen 2). Lo publica el usuario anguoyang como parte de un barrido de rendimiento más amplio (28 modelos en 14 categorías) realizado con un harness uniforme sobre la API de Qualcomm AI Hub.

El dato principal es un tiempo de inferencia estimado de 1.639,8 ms para una imagen de entrada de 1×3×128×128 píxeles y una salida de 1×3×512×512 (factor de escala 4x), en precisión fp32 ONNX con las opciones de compilación por defecto de AI Hub, sin cuantización explícita. La relevancia es acotada: sirve como punto de referencia fp32 para comparar contra las entradas cuantizadas que ya figuran en el `perf.yaml` upstream de `qai-hub-models` 0.66.0, y no debe compararse directamente con ellas.

El repositorio no incluye pesos ni artefactos compilados, solo números medidos y metodología. La licencia del modelo upstream es BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red GAN de superresolución de imagen (Real-ESRGAN x4plus), no es un LLM |
| Parametros totales | no disponible (el artefacto ONNX exportado ocupa 67.086.452 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | fp32 ONNX (sin cuantización explícita en esta medición); el upstream lista variantes cuantizadas |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | BSD-3-Clause (licencia upstream del modelo) |
| Formato de pesos | no se publican pesos; la medición usa un ONNX exportado desde `qai-hub-models` 0.66.0 |

## Arquitectura y entrenamiento

Real-ESRGAN x4plus es una red generativa adversarial para superresolución de imagen con factor 4x, orientada a restaurar imágenes degradadas del mundo real. En esta ficha no se documentan detalles de entrenamiento: no se indica número de tokens, composición del dataset ni si hubo etapas de refinamiento. La información disponible se limita al artefacto de inferencia: un grafo ONNX de 67.086.452 bytes exportado desde la definición `real_esrgan_x4plus` de `qai-hub-models` 0.66.0.

La innovación relevante de esta ficha no es arquitectónica, sino metodológica: se ejecuta un perfil de grafo único mediante la API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`), tomando el valor `execution_summary.estimated_inference_time` del job de perfilado. Se trata de una estimación por grafo, no de una latencia end-to-end de aplicación. Los identificadores de job son `jgkkj13vg` (compilación) y `j560kxnn5` (perfilado), con fecha 2026-11-20.

## Capacidades

- Superresolución de imagen 4x: entrada 1×3×128×128, salida 1×3×512×512.
- Restauración de imágenes degradadas del mundo real (la variante x4plus está diseñada para ese escenario).
- Ejecución en hardware edge Qualcomm QCS6490 mediante el runtime QNN.
- Perfilado reproducible con el harness uniforme de `qcs-bench`.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan modos de pensamiento, visión de alto nivel ni audio.

## Casos de uso

- Benchmark de referencia fp32 en QCS6490: usar los 1.639,8 ms como línea base antes de evaluar variantes cuantizadas del mismo modelo en el mismo dispositivo.
- Validación de pipelines de compilación con Qualcomm AI Hub: comprobar que la exportación ONNX desde `qai-hub-models` 0.66.0 y la compilación por defecto producen un grafo perfilable con tiempos estables.
- Comparación entre dispositivos edge: replicar el protocolo uniforme (fp32 ONNX, compilación por defecto, perfil de grafo único) en otros SoC para obtener números comparables.
- Planificación de presupuesto de cómputo en visión embebida: estimar si una aplicación de mejora de imagen a 128×128 de entrada cabe en el presupuesto de latencia de un kit RB3 Gen 2.
- Selección de precisión: decidir si merece la pena pasar a cuantización comparando este punto fp32 con las entradas cuantizadas del `perf.yaml` upstream.
- Integración en cámaras o sistemas de inspección en el borde: evaluar Real-ESRGAN x4plus como etapa de mejora de imagen previa a un modelo de detección en el mismo SoC.
- Reproducción de resultados de investigación: el repositorio documenta job IDs y método, lo que permite auditar o repetir la medición.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 1.639,8 ms (1.639.814 µs) |
| Entrada | 1 × 3 × 128 × 128 |
| Salida | 1 × 3 × 512 × 512 |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones de compilación por defecto de AI Hub |
| Fecha de medición | 2026-11-20 |
| Job de compilación | jgkkj13vg |
| Job de perfilado | j560kxnn5 |

No se han publicado resultados de benchmarks adicionales (PSNR, SSIM, LPIPS u otras métricas de calidad de imagen) en la información disponible.

## Requisitos de hardware

- Hardware medido: Qualcomm QCS6490, kit Dragonwing RB3 Gen 2 Vision Kit.
- Runtime: QNN, con compilación realizada a través de Qualcomm AI Hub.
- Precisión evaluada: fp32 ONNX sin cuantización explícita; el artefacto ONNX pesa 67.086.452 bytes.
- VRAM/RAM estimada: no disponible.
- GPU recomendadas: no aplica; el objetivo es un SoC edge con NPU/Hexagon, no una GPU de escritorio.
- Cabe en GPU consumer: no disponible (no se han medido configuraciones de escritorio).
- Opciones de despliegue: Qualcomm AI Hub (`submit_inference_job` con `profile=True`) y runtime QNN en el dispositivo; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1.639,8 ms por imagen de 128×128 de entrada según la estimación de perfil de grafo; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Contexto | Rendimiento en QCS6490 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Real-ESRGAN x4plus (esta medición) | Superresolución GAN | 4x | no aplica | 1.639,8 ms (fp32 ONNX, perfil de grafo) | BSD-3-Clause | Números públicos; sin pesos en este repo |
| Variantes cuantizadas de Real-ESRGAN x4plus | Superresolución GAN | 4x | no aplica | Listadas en `perf.yaml` upstream 0.66.0 para RB3; valores no incluidos aquí | BSD-3-Clause | `qai-hub-models` |
| Otras variantes de la familia Real-ESRGAN (x2, x4, anime) | Superresolución GAN | 2x/4x | no aplica | no disponible | BSD-3-Clause (upstream) | `qai-hub-models` / repos upstream |

No se dispone de datos de modelos comparables medidos bajo el mismo protocolo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no publica pesos ni artefactos compilados: solo números y método. No es un modelo descargable para uso directo.
- La cifra de 1.639,8 ms es una estimación de perfil de grafo único (`estimated_inference_time`), no una latencia end-to-end de aplicación; no incluye preprocesado, postprocesado ni transferencias.
- No es directamente comparable con las entradas cuantizadas del `perf.yaml` upstream, porque esta medición usa fp32 ONNX y compilación por defecto.
- La medición corresponde a una única configuración de entrada (128×128); el tiempo escala con la resolución y no se han publicado mediciones para otras tallas.
- No hay métricas de calidad de imagen (PSNR, SSIM, LPIPS) que permitan evaluar la fidelidad de la reconstrucción.
- La licencia BSD-3-Clause corresponde al modelo upstream; el repositorio de medición no especifica una licencia propia para los datos publicados.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a un modelo de superresolución; sí aplican las limitaciones típicas de las GAN de restauración (posibles artefactos en caras y texto, alucinación de detalles finos).
- Para uso comercial conviene verificar la licencia BSD-3-Clause del modelo upstream y las condiciones de uso de Qualcomm AI Hub y del runtime QNN.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/real-esrgan-x4plus-qcs6490
- Colección de modelos medidos: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido de benchmarks: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
- `qai-hub-models` (definición `real_esrgan_x4plus`, versión 0.66.0): no se proporciona URL en la información disponible
- Paper de Real-ESRGAN: no se proporciona URL en la información disponible
