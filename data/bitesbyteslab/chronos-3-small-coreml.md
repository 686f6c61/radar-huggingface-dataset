# BitesBytesLab/Chronos-3-Small-CoreML

## Resumen

Chronos-3-Small-CoreML es una conversión a CoreML del modelo `amazon/chronos-3-small` realizada por BitesBytesLab, orientada a la ejecución nativa en el Apple Neural Engine (ANE) de dispositivos iOS 18+ y macOS 15+. El modelo base es un transformer encoder-only de 12 capas y 155,6 millones de parámetros diseñado para predicción probabilística de series temporales en modo zero-shot, cubriendo escenarios univariantes, multivariantes y con covariables conocidas, y produciendo 103 niveles de cuantil entre 0,001 y 0,999.

La relevancia de esta conversión radica en que permite inferencia local en dispositivo con residencia del 100 % en el Neural Engine (0 GPU, 0 CPU), sin dependencias de red ni servidores externos. El paquete incluye dos variantes (LUT8 con cuantización por paletización y FP16 pura) y cuatro funciones compartidas dentro de un único `MLModelAsset` con deduplicación total de pesos entre funciones, lo que reduce el espacio en disco y facilita el despliegue en aplicaciones móviles que requieren predicción de series temporales con baja latencia (4,3–5,1 ms en horizontes cortos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only de 12 capas (modelo base `amazon/chronos-3-small`) |
| Parametros totales | 155,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 pasos (512 patches) en la función `uni_ctx8192_out1024`; 512 pasos por defecto |
| Tipos de cuantizacion | LUT8 con paletización K-Means (`per_grouped_channel`, `g=32`) y FP16 mixta; variante FP16 pura disponible |
| Idiomas soportados | No disponible (modelo de series temporales, sin procesamiento de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (`MLProgram`, `.mlmodelc` precompilado) |
| Tamano del repositorio | 0,4 GB |
| Funciones del paquete | 4 (`uni_ctx512_out128`, `uni_ctx2048_out256`, `uni_ctx8192_out1024`, `mv8_ctx512_out64`) |
| Niveles de cuantil | 103 (de 0,001 a 0,999) |
| Requisitos de sistema | iOS 18+ / macOS 15+ |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-only de 12 capas con 155,6 millones de parámetros, entrenado por Amazon para predicción probabilística de series temporales en modo zero-shot. La conversión a CoreML mantiene la arquitectura del encoder y añade cabeceras específicas de predicción por cuantiles (103 niveles), con `input_patch_embedding`, `frame.mlp`, `output_patch_embedding` y `series_rope`/`clock_proj` como componentes diferenciados. El paquete se estructura como un `MultiFunction` de CoreML con cuatro funciones que comparten pesos mediante deduplicación total, lo que permite distintos horizontes y contextos sin duplicar el almacenamiento.

La conversión incorpora varias correcciones de ingeniería numérica para evitar el colapso de precisión en el ANE: pre-escalado exacto en FP64 con potencias de 2 de los pesos diminutos (que de otro modo se pierden por flush-to-zero en FP16), reescritura de las 85 instancias de `RMSNorm` como `layer_norm` espejado con escala dinámica, sustitución de `silu` por una formulación sin saturación de LUT, y atención explícita 4D con máscaras estáticas en lugar de `ios18.sdpa`. Estas correcciones elevan el acuerdo numérico GPU↔ANE de 28–39 dB a 57,6–63,1 dB. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Predicción probabilística de series temporales univariantes en modo zero-shot.
- Predicción multivariante con hasta 8 series en paralelo (función `mv8_ctx512_out64`).
- Soporte de covariables conocidas en el futuro (calendario, variables exógenas) mediante `GroupSelfAttention` y `SeriesPhase`.
- Producción de 103 niveles de cuantil (0,001 a 0,999) por paso de predicción, lo que permite construir intervalos de confianza arbitrarios.
- Múltiples horizontes de predicción: 128, 256 y 1.024 pasos según la función seleccionada.
- Contextos de entrada de 512, 2.048 y 8.192 pasos.
- Ejecución 100 % en Apple Neural Engine con 0 operaciones en GPU y 0 en CPU.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales (visión, audio o lenguaje natural).

## Casos de uso

- Predicción de demanda en aplicaciones móviles de comercio: el modelo puede generar pronósticos probabilísticos de ventas o stock a 128 pasos con contexto de 512, ejecutándose íntegramente en el dispositivo sin enviar datos a servidores, lo que es adecuado para privacidad y para funcionar sin conectividad.
- Monitorización de sensores IoT en iOS: con la función multivariante `mv8_ctx512_out64` se pueden predecir 8 series simultáneas (temperatura, humedad, consumo, etc.) con covariables de calendario, útil en apps de domótica o agricultura conectada.
- Detección de anomalías en series financieras personales: la salida de 103 cuantiles permite construir bandas de confianza y marcar valores fuera de rango como anomalías, todo en local en macOS o iOS.
- Planificación energética en el hogar: predicción de consumo eléctrico a 256 pasos con contexto de 2.048 pasos, adecuada para apps de gestión de baterías o paneles solares que necesitan pronósticos horarios con antelación de días.
- Mantenimiento predictivo industrial en tablets rugerizadas: con contexto de 8.192 pasos y horizonte de 1.024, el modelo puede anticipar fallos a partir de telemetría de vibración o temperatura recogida durante semanas, sin depender de la nube.
- Análisis de tráfico y aforos en apps de movilidad: predicción de ocupación o flujo de vehículos con covariables de calendario y festivos, aprovechando la función multivariante y la latencia de 4–5 ms en horizontes cortos.
- Integración en pipelines de salud digital: predicción de constantes vitales (frecuencia cardíaca, glucosa) con bandas de incertidumbre para alertas tempranas, manteniendo los datos sensibles en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento proporcionados son métricas de fidelidad numérica de la conversión (acuerdo GPU↔ANE de 57,6–63,1 dB, 100 % de residencia en ANE, 0 operaciones prohibidas en MIL, 0 NaN/Inf en 9 escenarios de estrés) y latencias de inferencia en horizontes cortos (4,3–5,1 ms), medidas en un Apple M1 Pro con macOS 26.6.2.

## Requisitos de hardware

- VRAM/tamaño en disco: 138,87 MiB para la variante LUT8 (recomendada) y 245,03 MiB para FP16 pura; el repositorio completo ocupa 0,4 GB.
- Hardware objetivo: Apple Neural Engine de chips Apple Silicon (M1–M4) y de dispositivos iOS con Neural Engine (iPhone/iPad con A12 o posterior).
- No requiere GPU dedicada ni CPU para la inferencia: el 100 % de las operaciones se ejecutan en el ANE.
- No es compatible con GPUs NVIDIA, AMD ni con CPU x86; el formato CoreML es exclusivo del ecosistema Apple.
- Despliegue: integración directa mediante CoreML en apps iOS/macOS; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 4,3–5,1 ms en horizontes cortos (función `uni_ctx512_out128`) en M1 Pro.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chronos-3-Small-CoreML (este) | 155,6 M | Hasta 8.192 pasos | CoreML (ANE) | Apache 2.0 | Hugging Face |
| amazon/chronos-3-small | 155,6 M | No disponible | PyTorch/safetensors | Apache 2.0 | Hugging Face |
| Chronos-3-Small FP16 CoreML | 155,6 M | Hasta 8.192 pasos | CoreML (ANE) | Apache 2.0 | Incluido en el mismo repo |
| Otros modelos de forecasting en CoreML | No disponible | No disponible | CoreML | No disponible | No disponible |

La comparativa con alternativas de la misma categoría (modelos de forecasting de series temporales convertidos a CoreML) no está disponible en la información proporcionada. Frente al modelo base `amazon/chronos-3-small`, esta conversión añade ejecución nativa en ANE, cuantización LUT8 y empaquetado MultiFunction con pesos compartidos.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en series temporales; no procesa texto, imágenes ni audio, y no dispone de capacidades de generación de lenguaje.
- La conversión ha eliminado el `aggregation_head` (42,5 MB) y el proyector de texto `text.projector`/`text.tags` (12 MB, más el modelo externo `Qwen3-Embedding-0.6B` de 1,2 GB); las funciones de texto del modelo base no están disponibles en este paquete.
- La variante LUT8 introduce una pérdida de fidelidad numérica frente a FP16 pura (55–64 dB frente a 57,6–63,1 dB según el escenario); para aplicaciones que prioricen máxima precisión debe usarse la variante FP16.
- Requiere iOS 18+ o macOS 15+; no funciona en versiones anteriores del sistema operativo ni en hardware sin Neural Engine.
- El modelo es zero-shot: no se ha ajustado a dominios concretos, por lo que el rendimiento en series con estacionalidades o dinámicas muy específicas puede degradarse.
- No se dispone de información sobre sesgos, tasas de alucinación (concepto no aplicable a forecasting) ni evaluación en dominios específicos.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/Chronos-3-Small-CoreML
- Modelo base: https://huggingface.co/amazon/chronos-3-small
