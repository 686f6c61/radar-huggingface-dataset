# litert-community/TIPSv2-B14-DPT-LiteRT

## Resumen

TIPSv2-B14-DPT-LiteRT es un paquete de exportaciones en formato LiteRT/TFLite del modelo `google/tipsv2-b14-dpt`, desarrollado por Google DeepMind (presentado en CVPR 2026) y empaquetado por la comunidad `litert-community` para ejecución en dispositivos. Se trata de un backbone de visión-lenguaje ViT-B/14 que, mediante tres cabezas DPT compartidas, produce simultáneamente profundidad métrica en metros, normales de superficie y segmentación semántica ADE20K a partir de una única imagen RGB de 448 × 448 píxeles.

El interés de esta ficha radica en que no es un modelo de lenguaje, sino un modelo de percepción visual cuantizado y optimizado para aceleradores móviles (GPU Mali/Adreno y NPU de Qualcomm y MediaTek). El backbone tiene 12 bloques transformer, ancho 768, 12 cabezas de atención y un token de registro, con aproximadamente 86 millones de parámetros en el backbone y 72 millones en las cabezas DPT, lo que suma unos 158 millones de parámetros.

La relevancia actual es la ejecución on-device de tareas de percepción 3D y segmentación densa con latencias de cientos de milisegundos: en las mediciones publicadas en la model card se reportan 285 ms p50 en Chromium 151 sobre WebGPU con LiteRT.js 2.5.3 en un Apple M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 (12 bloques, ancho 768, 12 cabezas, 1 token de registro) + 3 cabezas DPT con taps en bloques 3, 6, 9 y 12 |
| Parametros totales | ~158 millones (86 M backbone + 72 M cabezas DPT) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de imagen 448 × 448) |
| Tipos de cuantizacion | FP16 (dos variantes: GELU tanh y GELU exacta/erf), A16W8 (pesos INT8, activaciones calibradas de 16 bits) y A16W8 `_qc` para NPU Qualcomm |
| Idiomas soportados | no disponible (modelo de visión; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`); ficheros de 303,6 MiB (FP16) y 159,6 MiB (A16W8) |
| Entrada | `args_0` `[1, 3, 448, 448]`, RGB en NCHW, valores en `[0, 1]`, sin center crop ni normalización mean/std de ImageNet |
| Salidas | `output_0` `[1, 1, 448, 448]` profundidad en metros; `output_1` `[1, 3, 448, 448]` normales de superficie; `output_2` `[1, 150, 256, 256]` logits de segmentación ADE20K |
| Firma | `serving_default` con tensores públicos FLOAT32 |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo parte de TIPSv2-B/14, un backbone de visión-lenguaje ViT-B/14 de Google DeepMind publicado en CVPR 2026, sobre el que se montan tres cabezas DPT que comparten el mismo tronco y extraen características de los bloques 3, 6, 9 y 12. La cabeza de profundidad predice profundidad métrica en metros (no profundidad relativa), la de normales predice vectores unitarios de superficie y la de segmentación produce 150 clases de ADE20K sobre una rejilla nativa de 256 × 256 que se reescala a 448 × 448 en el postproceso.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO; la model card no los detalla. La innovación técnica destacable de este repositorio no está en el entrenamiento, sino en la cadena de exportación y cuantización: exportaciones LiteRT con cuantización estática de activaciones (A16W8), variantes específicas para compiladores de NPU de Qualcomm (con almacenamiento de activaciones sin signo para preservar los valores reales calibrados) y de MediaTek (NeuroPilot 8), y dos formulaciones de GELU (tanh y exacta) para adaptarse a las limitaciones de los kernels de acelerador. Los ficheros son entradas de compilador, no binarios de proveedor ya empaquetados.

## Capacidades

- Estimación de profundidad métrica densa en metros a resolución 448 × 448.
- Estimación de normales de superficie (vectores unitarios de 3 componentes) a 448 × 448.
- Segmentación semántica densa con 150 clases del conjunto ADE20K.
- Inferencia multi-tarea en una sola pasada: las tres salidas se obtienen de un único backbone compartido.
- Ejecución on-device en Android mediante LiteRT `CompiledModel` con aceleradores GPU (Mali, Adreno) y NPU (Qualcomm, MediaTek).
- Ejecución en navegador vía LiteRT.js con WebGPU.
- Inferencia en Python mediante la API `CompiledModel` de `ai_edge_litert`.
- No incluye generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso: es exclusivamente un modelo de percepción visual.

## Casos de uso

- Escaneo 3D con el móvil: el modelo produce profundidad métrica en metros y normales de superficie por fotograma, lo que permite reconstrucción de malla o nube de puntos en tiempo real sin enviar imágenes a la nube.
- Realidad aumentada: insertar objetos virtuales con oclusión correcta usando el mapa de profundidad y las normales para alinear la iluminación y la orientación de los objetos sintéticos.
- Segmentación semántica en dispositivos: clasificar píxeles en 150 categorías ADE20K para edición fotográfica, recorte automático o análisis de escenas en aplicaciones de cámara.
- Robótica móvil y navegación indoor: estimar distancia a obstáculos y orientación de superficies en un robot con NPU integrada, con latencias compatibles con bucles de control de baja frecuencia.
- Automoción y asistencia a la conducción en el borde: detección de superficies transitables y geometría de la escena sin depender de conectividad.
- Procesamiento por lotes en servidor con LiteRT en Python: extraer profundidad, normales y máscaras de segmentación de un catálogo de imágenes para etiquetado automático o generación de datos sintéticos.
- Verificación de calidad en inspección industrial: usar las normales de superficie para detectar abolladuras o irregularidades geométricas en piezas fotografiadas con un dispositivo móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una medición de latencia en dispositivo: 285 ms p50 en Chromium 151 sobre WebGPU con LiteRT.js 2.5.3 en un Apple M4 Max, con la advertencia de que la salida difiere de la ejecución en CPU (diferencia relativa máxima reportada de 2,3e+10).

## Requisitos de hardware

- VRAM/almacenamiento: los ficheros pesan 303,6 MiB (FP16) y 159,6 MiB (A16W8). El tamaño de fichero describe almacenamiento, no memoria pico en tiempo de ejecución ni velocidad de inferencia.
- GPU recomendadas: Mali y Adreno para las variantes FP16 (la variante con GELU exacta está probada en Adreno); aceleradores NPU de Qualcomm (QAIRT 2.50) y MediaTek (NeuroPilot 8) para las variantes A16W8.
- Cabe en GPU de consumo: sí, en cualquier GPU de móvil o de escritorio con soporte LiteRT/WebGPU; el modelo está pensado para hardware de borde, no para GPUs de centro de datos.
- Opciones de despliegue: LiteRT `CompiledModel` en Android (Kotlin) con `Accelerator.GPU` o `Accelerator.NPU`, LiteRT.js con WebGPU en navegador, API Python `ai_edge_litert.compiled_model.CompiledModel`, y la herramienta C++ `run_model` con `--accelerator=npu` y `--dispatch_library_dir`.
- Nota sobre NPU: el fichero `_qc` requiere compilación para NPU y no admite fallback a CPU en LiteRT. Las mediciones de MediaTek y las FP16 de Qualcomm usaron una build de LiteRT parcheada localmente, por lo que no garantizan compatibilidad con paquetes de compilador sin modificar.
- Latencia: 285 ms p50 en M4 Max con WebGPU (Chromium 151, LiteRT.js 2.5.3). No se reportan cifras de throughput para móviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIPSv2-B14-DPT-LiteRT | ~158 M (86 M backbone + 72 M DPT) | Imagen 448 × 448 | Profundidad métrica, normales, segmentación ADE20K | Apache 2.0 | LiteRT/TFLite en Hugging Face |
| google/tipsv2-b14-dpt | ~158 M | Imagen 448 × 448 | Las mismas tres tareas | Apache 2.0 | Pesos originales en PyTorch |
| litert-community/TIPSv2-B14-LiteRT | ~86 M (solo backbone) | Imagen 448 × 448 | Embeddings de imagen, sin cabezas DPT | Apache 2.0 | LiteRT/TFLite en Hugging Face |
| Depth Anything / MiDaS (referencia de profundidad monocular) | no disponible en la información proporcionada | no disponible | Profundidad relativa (no métrica) | no disponible | no disponible |

La comparación con Depth Anything o MiDaS no puede cuantificarse con los datos disponibles: la información proporcionada no incluye sus especificaciones ni resultados de benchmarks frente a TIPSv2.

## Limitaciones y advertencias

- Modelo de percepción visual: no genera texto, no soporta tool calling ni razonamiento multi-paso. No debe evaluarse como un LLM.
- La salida en WebGPU difiere de la de CPU (diferencia relativa máxima reportada de 2,3e+10), lo que indica que la precisión numérica depende fuertemente del acelerador y del backend.
- El fichero `_qc` no soporta fallback a CPU en LiteRT y exige compilación para NPU; sin el compilador y runtime de proveedor adecuados no es utilizable.
- Las rutas de NPU de MediaTek y las FP16 de Qualcomm se midieron con una build de LiteRT parcheada localmente; la compatibilidad con paquetes de compilador oficiales sin modificar no está establecida y debe reverificarse al cambiar de SDK o runtime.
- El tamaño de fichero no es indicativo de memoria pico en ejecución ni de velocidad; no debe usarse para planificar presupuesto de memoria en producción.
- El postproceso es responsabilidad del integrador: hay que hacer `argmax` sobre los 150 canales de los logits de segmentación en el host (o reescalar antes los logits a 448 × 448, con un 99,96 % de acuerdo entre ambos métodos) y renormalizar los vectores de normales tras cualquier reescalado.
- El preprocesado es estricto: RGB, resize directo a 448 × 448 con interpolación bilineal de PIL, división por 255 y transposición a NCHW, sin center crop ni normalización mean/std de ImageNet. Cualquier desviación degrada las salidas.
- La model card no documenta sesgos, dominios de fallo ni cobertura geográfica o demográfica del entrenamiento; no hay información sobre el dataset de entrenamiento ni sobre evaluación en condiciones fuera de distribución.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso de licencia. No se declaran restricciones adicionales de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/TIPSv2-B14-DPT-LiteRT
- Modelo base: https://huggingface.co/google/tipsv2-b14-dpt
- Backbone TIPSv2: https://huggingface.co/google/tipsv2-b14
- Exportación LiteRT del encoder de imagen: https://huggingface.co/litert-community/TIPSv2-B14-LiteRT
- Ficha de medición edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/tipsv2-b14-dpt/CARD.md
- Receta para NPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Receta para GPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
