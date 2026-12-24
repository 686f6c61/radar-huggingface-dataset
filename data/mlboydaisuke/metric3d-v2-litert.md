# mlboydaisuke/Metric3D-v2-LiteRT

## Resumen

Metric3D-v2-LiteRT es una conversión a LiteRT del modelo Metric3D v2 (variante ViT-S) de YvanYin, orientada a la estimación de profundidad métrica monocular (valores absolutos en metros) directamente en dispositivo. A diferencia de modelos de profundidad relativa como MiDaS o Depth Anything, Metric3D predice distancias reales en metros, lo que lo hace útil en aplicaciones móviles donde se necesita escala física sin calibración externa.

La conversión, realizada por el usuario mlboydaisuke, empaqueta el encoder DINOv2 ViT-S y el decoder RAFT-DPT en un único artefacto LiteRT de 78 MB en fp16 que se ejecuta íntegramente en la GPU delegada de Android (CompiledModel GPU, ML Drift). En un Pixel 8a con Tensor G3 se ha verificado la residencia completa de los 2447 nodos en GPU y una correlación de profundidad de 0,96 frente al modelo original.

El modelo resuelve el problema de ejecutar estimación de profundidad métrica en móvil sin depender de CPU ni de runtime ONNX, lo que reduce latencia y consumo, y facilita su integración en aplicaciones Android mediante la API CompiledModel.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: encoder DINOv2 ViT-S + decoder RAFT-DPT (4 iteraciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Resolución de entrada | fija 448x448, [1,3,448,448], normalización ImageNet en escala 0-255 |
| Salida | mapa de profundidad [1,1,448,448] en metros (cámara canónica, focal 1000) |
| Tipos de cuantizacion | fp16 (78 MB); no se documentan otras |
| Idiomas soportados | no aplicable (modelo de visión; no disponibles idiomas) |
| Licencia | BSD-2-Clause (Metric3D); backbone DINOv2 Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (CompiledModel) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Metric3D v2 (CVPR/TPAMI 2024): un encoder DINOv2 ViT-S, con atención 4D, LayerScale plegado en las capas lineales, QKV fusionado y embeddings posicionales incorporados en los pesos, seguido de un decoder RAFT-DPT que refina el mapa de profundidad en 4 iteraciones. La entrada tiene resolución fija 448x448 y la salida es un mapa de profundidad en metros para una cámara canónica con focal 1000; para cámaras calibradas debe aplicarse el factor `fx / 1000`.

La conversión con litert-torch introduce tres correcciones necesarias para que el modelo funcione en GPU móvil: sustituir el upsampling convexo por depth-to-space mediante `ZeroStuffConvT2d` (la implementación ingenua caía a 0,57 en Mali por diferencias en `RESIZE_NEAREST`); usar una aproximación tanh precisa de GELU en lugar de `x·sigmoid(1.702x)`, que degradaba la correlación a 0,51 en el rango 0,1–200 m; y replicar exactamente la mutación inplace de `nn.ReLU` en el bloque residual de DPT. Con estas correcciones la correlación se mantiene en 0,96. No se proporcionan datos sobre el conjunto de entrenamiento original, número de tokens ni fases de ajuste.

## Capacidades

- Estimación de profundidad métrica monocular absoluta en metros, no relativa.
- Predicción de profundidad para cámara canónica; soporta reescalado a cámaras calibradas mediante `fx / 1000`.
- Ejecución totalmente en GPU en Android a través de LiteRT CompiledModel (ML Drift), sin fallback a CPU ni a ONNX.
- Residencia completa en GPU verificada: 2447 de 2447 nodos en LITERT_CL en Pixel 8a (Tensor G3).
- Entrada fija 448x448 con preprocesado ImageNet normalizado en NCHW.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje o audio.
- No es multilingüe en sentido lingüístico; el pipeline es puramente de visión.

## Casos de uso

- Escaneo de profundidad en aplicaciones Android: reconstruir mapas de profundidad métrica en tiempo real desde la cámara del móvil usando la API CompiledModel con aceleración GPU, útil en apps de medición o realidad aumentada.
- Medición de distancias en interiores (0,7–4 m): el modelo mantiene correlación 0,96 en ese rango, adecuado para apps de decoración, medición de estancias o estimación de volúmenes.
- Estimación de distancia en exteriores (11–200 m): sirve para aplicaciones de asistencia visual o análisis de escenas urbanas en dispositivos sin conexión.
- Procesado offline en dispositivo sin nube: al ser un artefacto de 78 MB que corre en GPU, permite incorporar profundidad métrica a apps que deben funcionar sin red y con restricciones de privacidad.
- Punto de partida para pipelines de visión en Android: el ejemplo oficial en litert-samples (`compiled_model_api/metric_depth`) ofrece selector de imagen y mapa de color de profundidad como plantilla reutilizable.
- Investigación de portabilidad de modelos de visión a LiteRT: los scripts de conversión y las correcciones documentadas (ZeroStuffConvT2d, GELU tanh, ReLU inplace) sirven como referencia para portar otros modelos basados en DINOv2 y DPT a GPU móvil.
- Autoevaluación de calidad en dispositivo: al margen de error documentado (correlación 0,96 frente al original), puede usarse como referencia para validar nuevas conversiones en hardware Mali o Tensor G3.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Correlación de profundidad (vs modelo original) | 0,96 en Pixel 8a (Tensor G3); 0,96–0,98 en indoor 0,7–4 m, medio 4–17 m y exterior 11–200 m |
| Nodos en GPU | 2447 / 2447 (residencia completa LITERT_CL) |
| Tamaño del artefacto | 78 MB en fp16 |
| Correlación tras corrección de upsampling | 0,57 en Mali con implementación ingenua; restaurada con ZeroStuffConvT2d |
| Correlación tras aproximación de GELU | 0,51 con `x·sigmoid(1.702x)`; restaurada a 0,96 con tanh en bins log de 0,1–200 m |

No se han publicado resultados de benchmarks (como MMLU, HumanEval o GSM8K) en la información disponible, dado que el modelo es de visión y no de lenguaje.

## Requisitos de hardware

- VRAM/RAM en dispositivo: artefacto de 78 MB en fp16; la ejecución en GPU requiere memoria adicional para activaciones según el runtime LiteRT, no cuantificada en la documentación.
- GPU verificada: Tensor G3 (Pixel 8a), con residencia completa de los 2447 nodos en GPU.
- GPU Mali: documentada en la conversión (correlación 0,57 con upsampling ingenuo), pero no se indica si la versión final está verificada en Mali.
- No se documentan requisitos para GPU de escritorio (A100, H100, RTX 4090); el artefacto está orientado a LiteRT en dispositivo.
- Despliegue: LiteRT CompiledModel con Accelerator.GPU en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión LiteRT).
- Latencia y throughput: no disponibles; solo se documenta la residencia en GPU del Pixel 8a sin cifras de tiempo.
- Repositorio: 0,1 GB, 117 descargas, 0 likes; creado 2026-06-27 y actualizado 2026-12-24.

## Comparativa con modelos similares

| Modelo | Tipo de profundidad | Encoder | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Metric3D-v2-LiteRT (este) | Métrica (metros) | DINOv2 ViT-S | LiteRT, GPU Android | BSD-2-Clause | 78 MB fp16, 2447/2447 nodos en GPU, correlación 0,96 |
| Metric3D v2 (original, YvanYin) | Métrica (metros) | DINOv2 ViT-S / ViT-L | PyTorch / ONNX | BSD-2-Clause | Modelo base de esta conversión; sin optimización móvil documentada aquí |
| MiDaS | Relativa | Múltiples | PyTorch / ONNX | MIT (según versión) | No predice metros; requiere calibración para escala métrica |
| Depth Anything | Relativa | ViT-S/B/L | PyTorch / ONNX | Apache-2.0 (según versión) | No predice metros; orientado a profundidad relativa |

## Limitaciones y advertencias

- Es un modelo de visión: no procesa texto, no tiene contexto lingüístico ni capacidades de razonamiento.
- Resolución de entrada fija 448x448; no admite entradas de mayor resolución sin reconversión.
- La salida de profundidad es para cámara canónica (focal 1000); sin aplicar `fx / 1000` las distancias no son métricamente correctas para cámaras calibradas.
- La correlación de 0,96 es frente al modelo original en Pixel 8a; en otros dispositivos (especialmente Mali) el rendimiento puede degradarse, como muestran los datos de 0,57 con la implementación ingenua de upsampling.
- Riesgo de alucinación en sentido de profundidad: no se documentan métricas de error absoluto (MAE/RMSE), solo correlación; pueden existir sesgos en escenas no representadas en los rangos evaluados.
- Restricción de licencia: BSD-2-Clause para Metric3D y Apache-2.0 para DINOv2; el uso comercial está permitido con atribución y aviso de licencia, pero debe verificarse la licencia del código de conversión en litert-samples.
- Depende de la pila LiteRT y de la GPU delegada; no hay fallback a CPU en la ejecución descrita, por lo que en dispositivos sin soporte GPU puede no funcionar.
- Documentación escasa: no se indican parámetros totales, datos de entrenamiento ni latencias; la evaluación en producción requiere medir en el dispositivo objetivo.
- El ejemplo de uso está pensado para Android; no se documenta soporte para iOS ni escritorio.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Metric3D-v2-LiteRT
- Repositorio oficial Metric3D: https://github.com/YvanYin/Metric3D
- Licencia Metric3D: https://github.com/YvanYin/Metric3D/blob/main/LICENSE
- Ejemplo oficial en litert-samples: https://github.com/google-ai-edge/litert-samples (ruta `compiled_model_api/metric_depth`)
- Directorio de conversión: carpeta `conversion/` dentro del ejemplo anterior
- Solicitud de modelos on-device: https://github.com/john-rocky/on-device-requests
