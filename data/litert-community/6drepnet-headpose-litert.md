# litert-community/6DRepNet-HeadPose-LiteRT

## Resumen

6DRepNet-HeadPose-LiteRT es una conversión a LiteRT (formato TFLite) del modelo 6DRepNet de estimación de pose de cabeza en 6 grados de libertad (6-DoF), publicado por la comunidad litert-community. El modelo original, presentado en ICIP 2022 por Hempel et al., regresa una representación continua de rotación de 6 dimensiones a partir de un recorte de rostro, que en el host se convierte en ángulos de Euler (yaw, pitch, roll). La conversión está optimizada para ejecutarse íntegramente en el delegado GPU de LiteRT `CompiledModel`, sin fallback a CPU, y también sobre la NPU Hexagon de Qualcomm sin reconversión.

El interés actual de esta ficha radica en que es un ejemplo de despliegue en dispositivo (on-device) de un modelo de visión de propósito concreto, con pesos de 157 MB en fp16 y mediciones reales de latencia tanto en Android (Pixel 8a y Samsung Galaxy S26) como en Raspberry Pi 5 y navegador mediante LiteRT.js con WebGPU. Es relevante para sistemas de monitorización de conductor, realidad aumentada y estimación de atención, donde la inferencia local y en tiempo real es un requisito.

No se dispone de información sobre longitud de contexto ni sobre idiomas, al no ser un modelo de lenguaje sino una red convolucional de regresión sobre imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RepVGG-B1g2 en modo deploy (re-parameterizado) + cabeza de rotación 6D; CNN pura |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada `[1, 3, 224, 224]` NCHW) |
| Tipos de cuantización | fp16 (pesos publicados en fp16; no requiere int8 para ejecutar en NPU Hexagon) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | TFLite (`6drepnet.tflite`), ejecutable con LiteRT (`CompiledModel` / `Interpreter`); tamaño del repo 0,2 GB, pesos de 157 MB |

## Arquitectura y entrenamiento

La red es una CNN pura compuesta por un backbone RepVGG-B1g2 en su variante deploy (convoluciones 3x3 simples más ReLU, sin las ramas de entrenamiento fusionadas mediante `rbr_reparam`) seguida de una cabeza de regresión que produce un vector de 6 valores. Ese vector representa una rotación continua que debe convertirse a matriz de rotación 3x3 mediante ortonormalización de Gram-Schmidt y, a partir de ella, a los ángulos de Euler de yaw, pitch y roll en el host. La entrada es un recorte de rostro RGB normalizado con estadísticas de ImageNet y forma `[1, 3, 224, 224]`.

Los pesos proceden del repositorio original thohemp/6DRepNet (MIT), entrenado sobre el dataset 300W-LP. La conversión a LiteRT se realizó con litert-torch mediante el script `build_6drepnet.py`, que carga los pesos en modo deploy y exporta únicamente la cabeza 6D. Según la model card, el grafo resultante es completamente compatible con GPU: los 36 de 36 nodos quedan en el delegado en una sola partición, con correlación frente a dispositivo de 0,9993 y correlación 1,0 respecto a PyTorch en CPU. La decodificación de 6D a Euler se ejecuta en el host, no en el grafo.

## Capacidades

- Regresión continua de rotación de cabeza en 6 dimensiones (6D) a partir de un recorte facial, convertible a yaw, pitch y roll.
- Inferencia completamente en GPU mediante el delegado de LiteRT `CompiledModel`, sin fallback a CPU.
- Ejecución en NPU Hexagon de Qualcomm (v73, v75, v79, v81 según el SoC) sin conversión adicional; LiteRT compila en dispositivo y cachea el resultado.
- Funcionamiento en tiempo real en Android (Kotlin, `CompiledModel.Options(Accelerator.GPU)`), en Python con `ai_edge_litert.interpreter.Interpreter` y en navegador con LiteRT.js sobre WebGPU.
- Aplicable a monitorización de conductor, realidad aumentada y estimación de atención mediante detección previa de rostro y recorte.
- No es un modelo generativo ni soporta texto, tool calling, agentes ni capacidades multilingües: la salida es exclusivamente un vector numérico de rotación.

## Casos de uso

- Monitorización de conductor en vehículo: el modelo procesa recortes de rostro a 224x224 y devuelve yaw, pitch y roll; con latencias de 1,74 ms en NPU Hexagon se puede muestrear a más de 30 Hz para detectar distracciones o somnolencia.
- Sistemas de atención y seguimiento de mirada en kioscos o aulas: la rotación de cabeza alimenta heurísticas de atención sin enviar imágenes a la nube, algo adecuado por privacidad y por el despliegue en GPU/NPU local.
- Realidad aumentada en Android: superposición de ejes 3D o filtros anclados al rostro en tiempo real mediante el delegado GPU de LiteRT en `CompiledModel`.
- Aplicaciones de videollamada con encuadre automático o avatares: estimación continua de orientación para recortar o reposicionar la cara del usuario con 17,3 ms p50 en navegador (WebGPU en M4 Max).
- Prototipado en Raspberry Pi 5: con CPU/XNNPACK y 4 hilos se obtienen 141 ms p50, suficiente para demostraciones o procesado de fotogramas a baja tasa sin acelerador gráfico.
- Análisis offline de vídeo en Python: con `ai_edge_litert.Interpreter` se procesan lotes de recortes faciales en un pipeline de análisis de postura o ergonomía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (tipo MMLU, HumanEval o similares) en la información disponible; el modelo no es de lenguaje. Las mediciones publicadas son de latencia y particionado del grafo:

| Plataforma / backend | Latencia | Notas |
|---|---|---|
| Samsung Galaxy S26, NPU Hexagon v81, primera ejecución | 1,75 ms mediana / 1,68 ms mínima | Carga de 1287 ms; compilación en dispositivo |
| Samsung Galaxy S26, NPU Hexagon v81, caché | 1,74 ms mediana / 1,71 ms mínima | Carga de 258 ms; 4,9x más rápido que GPU |
| Samsung Galaxy S26, GPU Adreno | 8,53 ms mediana / 8,18 ms mínima | Carga de 636 ms |
| Pixel 8a (Tensor G3), LiteRT `CompiledModel` GPU | No disponible el valor numérico | 36/36 nodos en GPU |
| Navegador Chromium 151, M4 Max, LiteRT.js 2.5.3 WebGPU | 17,3 ms p50 | Coincide con la salida de CPU |
| Raspberry Pi 5, LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | 141 ms p50 | Fecha de medición 2026-08-31 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto pesa 157 MB en fp16 y la entrada es de 224x224x3, por lo que la huella de memoria es reducida y cabe holgadamente en cualquier GPU móvil o integrada.
- GPU recomendadas: GPU Adreno en dispositivos Snapdragon (8,53 ms en Adreno de Galaxy S26), NPU Hexagon v81 (1,74 ms) cuando están disponibles las librerías de Qualcomm; GPU Apple M4 Max vía WebGPU en navegador (17,3 ms).
- Cabe en hardware de consumo: Raspberry Pi 5 en CPU (141 ms p50) y móviles Android de gama media con Tensor G3 (Pixel 8a) en GPU; no requiere GPU dedicada de escritorio.
- Opciones de despliegue: LiteRT `CompiledModel` en Kotlin (Android, aceleradores GPU y NPU), `TfLiteGpuDelegateV2` clásico, `ai_edge_litert` en Python y LiteRT.js en navegador.
- Latencia y throughput: de 1,74 ms a 8,53 ms en dispositivos de gama alta; 17,3 ms en navegador WebGPU y 141 ms en Raspberry Pi 5 con CPU. La primera ejecución en NPU añade 1287 ms de compilación, amortizada en cargas posteriores (258 ms).
- Librerías adicionales para NPU: `libLiteRtDispatch_Qualcomm.so`, `libLiteRtCompilerPlugin_Qualcomm.so` (release de google-ai-edge/LiteRT) y las librerías QNN de Qualcomm QAIRT; ninguna se distribuye en el repositorio.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Tamaño | Despliegue on-device | Licencia |
|---|---|---|---|---|---|
| 6DRepNet-HeadPose-LiteRT (esta ficha) | Pose de cabeza 6-DoF (6D a Euler) | RepVGG-B1g2 + cabeza 6D | 157 MB (fp16) | LiteRT GPU/NPU/CPU, WebGPU | MIT |
| 6DRepNet original (thohemp/6DRepNet) | Pose de cabeza 6-DoF | RepVGG-B1g2 + cabeza 6D | No disponible en la información | PyTorch, sin delegados móviles | MIT |
| Alternativas de estimación de pose de cabeza en TFLite | Pose de cabeza | No disponible en la información | No disponible | TFLite (sin datos de NPU) | No disponible |

La información disponible solo permite comparar esta conversión con el modelo original, del que difiere en el formato y en la compatibilidad total con delegados GPU y NPU a costa de mover la decodificación 6D a Euler al host. No se dispone de datos consistentes de otros modelos comparables.

## Limitaciones y advertencias

- El modelo requiere un recorte de rostro como entrada; la detección de la cara debe hacerse fuera del grafo (detector externo o recorte centrado en demostraciones frontales). No se indica el mecanismo de detección integrado.
- La decodificación de 6D a matriz de rotación y a ángulos de Euler se ejecuta en el host; no forma parte del artefacto TFLite. Un error en esa conversión (especialmente en las singularidades del pitch) degrada los ángulos resultantes.
- No se han publicado en la información disponible datos sobre sesgos, robustez frente a oclusiones, distintos ángulos, iluminación o diversidad demográfica; conviene validar antes de uso en producción para monitorización de conductores.
- No se dispone de datos de benchmarks de precisión del modelo; la model card solo documenta rendimiento y particionado del grafo.
- El uso en NPU requiere librerías adicionales de Google y de Qualcomm QAIRT que no se distribuyen en el repositorio, y una versión de Hexagon runtime específica del SoC; un emparejamiento incorrecto impide la ejecución.
- El tamaño del repositorio es de 0,2 GB pese a que los pesos del artefacto son de 157 MB; conviene revisar los archivos incluidos antes de integrar en aplicaciones con límites de tamaño.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero los pesos derivan del modelo 6DRepNet entrenado sobre 300W-LP; la información disponible no detalla restricciones adicionales de ese dataset.
- Riesgo de alucinación no aplicable en el sentido habitual, pero al ser un modelo regresivo puede producir predicciones de rotación plausibles pero erróneas cuando el recorte facial es de baja calidad o el rostro no está bien encuadrado.

## Enlaces

- [Hugging Face: litert-community/6DRepNet-HeadPose-LiteRT](https://huggingface.co/litert-community/6DRepNet-HeadPose-LiteRT)
- [Repositorio original 6DRepNet (GitHub)](https://github.com/thohemp/6DRepNet)
- [Tarjeta de medición edge-compat](https://github.com/john-rocky/edge-compat/blob/main/cards/6drepnet-headpose/CARD.md)
- [LiteRT (GitHub, releases con librerías NPU)](https://github.com/google-ai-edge/LiteRT/releases)
- [Herramienta benchmark_model de LiteRT](https://ai.google.dev/edge/litert/models/measurement)
