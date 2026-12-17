# litert-community/magika-standard-v3-3

## Resumen

Magika Standard v3.3 (LiteRT) es una conversión a formato LiteRT (`.tflite`) del modelo `standard_v3_3` de Google Magika, un clasificador de tipos de contenido basado en aprendizaje profundo que identifica 214 tipos de archivo directamente a partir de los bytes en bruto, sin depender de extensiones ni de heurísticas de magic bytes. Lo publica la comunidad `litert-community` a partir del checkpoint oficial de `google/magika` (commit `d7f66fcfe86935b715c2e44e5d7f5168d02b661a`).

El modelo consume una ventana de 2.048 bytes (1.024 del inicio y 1.024 del final del archivo, extraídos con reglas concretas de padding) y devuelve un vector de 214 probabilidades softmax alineadas con `target_labels_space` de `config.min.json`. Se distribuye en dos variantes: una cuantizada con pesos INT8 por canal y activaciones FP32 (~836 KB), recomendada para CPU, WebAssembly y dispositivos edge, y una variante FP32 (~3,0 MB) como referencia de precisión completa.

Su relevancia actual radica en que permite ejecutar detección de tipo de archivo en el propio dispositivo con un modelo de menos de 1 MB en su variante cuantizada, sin necesidad de subir el contenido a un servicio externo, lo que encaja en pipelines de seguridad, análisis de adjuntos y clasificación de ficheros en entornos con restricciones de privacidad o de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda de clasificación (grafo convertido desde ONNX `standard_v3_3/model.onnx`; detalles internos de capas no disponibles) |
| Parametros totales | No disponible (el tamaño de los artefactos es de ~836 KB en INT8 dinámico y ~3,0 MB en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de entrada de 2.048 bytes (`int32[1, 2048]`) |
| Tipos de cuantizacion | Dynamic-range per-channel INT8 en pesos con activaciones FP32; FP32 completo |
| Idiomas soportados | No disponible (la tarea es clasificación de tipo de contenido, no procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`), más `config.min.json` con etiquetas, umbrales y parámetros de preprocesado |

## Arquitectura y entrenamiento

El modelo original es un clasificador entrenado para predecir el tipo de contenido de un archivo a partir de sus bytes. La conversión LiteRT conserva los pesos sin modificar: no se ha realizado entrenamiento ni fine-tuning adicional sobre el checkpoint `standard_v3_3` de `google/magika`. La entrada se construye leyendo hasta los primeros 4.096 bytes, eliminando espacios ASCII iniciales (`\x09`–`\x0d`, `\x20`) y tomando hasta 1.024 bytes para la mitad `beg` (rellenada a la derecha con el token `256`); de forma simétrica se leen los últimos 4.096 bytes, se eliminan espacios finales y se toman hasta 1.024 bytes para la mitad `end` (rellenada a la izquierda con `256`). Ambas mitades se concatenan en un tensor `int32[1, 2048]`.

La firma de servicio es `serving_default`, con entrada `bytes` (`int32[1, 2048]`) y salida `target_label` (`float32[1, 214]`). La paridad numérica frente al ONNX original se verificó con una evaluación de referencia en FP64 sobre 6 archivos diversos (Python, JSON, C, HTML, Markdown y Bazel): la variante FP32 obtuvo 6/6 de coincidencia top-1 con una diferencia máxima absoluta de probabilidad entre `1.67e-7` y `2.53e-6`, y la variante INT8 dinámico también 6/6 con diferencias entre `8.13e-8` y `1.55e-2`. Para los detalles de entrenamiento, composición del dataset y metodología de evaluación, la model card remite al repositorio de Magika y al artículo *Magika: AI-Powered Content-Type Detection* (ICSE 2025).

## Capacidades

- Clasificación de tipo de contenido entre 214 clases directamente desde bytes en bruto.
- Detección independiente de la extensión del archivo y de firmas magic-byte.
- Inferencia en el propio dispositivo (on-device) mediante LiteRT/TFLite.
- Ejecución en CPU, WebAssembly y plataformas edge gracias a la variante INT8 dinámico de ~836 KB.
- Salida de probabilidades softmax por clase, con umbrales por tipo definidos en `config.min.json`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es un clasificador discriminativo.

## Casos de uso

- Clasificación de adjuntos en clientes de correo: el modelo permite identificar el tipo real de un fichero a partir de sus primeros y últimos 1.024 bytes antes de abrirlo, detectando discrepancias entre extensión declarada y contenido.
- Análisis de ficheros en navegador mediante WebAssembly: la variante INT8 de ~836 KB puede cargarse en el cliente y clasificar archivos localmente sin enviar datos al servidor, útil en aplicaciones con requisitos de privacidad.
- Pipelines de ingesta de datos: clasificar automáticamente ficheros entrantes en un almacén o ETL para enrutarlos al parser adecuado, usando la ventana de 2.048 bytes como señal suficiente.
- Seguridad y triaje de malware: detectar ejecutables o formatos peligrosos camuflados con extensiones inocuas, como capa adicional a los antivirus basados en firmas.
- Sistemas embebidos y dispositivos IoT: clasificar contenido de ficheros en dispositivos con memoria y cómputo limitados, donde un modelo de menos de 1 MB en INT8 es viable.
- Indexación y gestión documental: etiquetar grandes volúmenes de ficheros por tipo de contenido real para mejorar búsqueda y organización, sin depender de metadatos poco fiables.
- Validación de subidas en APIs: comprobar en el servidor que el tipo real del archivo coincide con el esperado antes de procesarlo, con inferencia de baja latencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la verificación de paridad numérica frente al ONNX original:

| Variante | Coincidencia top-1 (6 archivos) | Diferencia máxima absoluta de probabilidad |
|---|---|---|
| `magika_standard_v3_3_fp32.tflite` | 6 / 6 | `1.67e-7` – `2.53e-6` |
| `magika_standard_v3_3_dynamic_wi8_afp32.tflite` | 6 / 6 | `8.13e-8` – `1.55e-2` |

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo ocupa ~836 KB (INT8 dinámico) o ~3,0 MB (FP32) en memoria, más el buffer de entrada de 2.048 enteros de 32 bits.
- GPU recomendadas: no se especifican; el caso de uso principal es CPU, WebAssembly y edge.
- Cabe en cualquier GPU de consumo y en la mayoría de microcontroladores con suficiente RAM para el runtime LiteRT.
- Opciones de despliegue: runtime LiteRT (`ai_edge_litert.interpreter.Interpreter` en Python), LiteRT para Android/iOS, WebAssembly y otros backends compatibles con `.tflite`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Tamaño | Licencia | Formato |
|---|---|---|---|---|---|
| Magika Standard v3.3 (LiteRT, este) | Clasificador de tipo de contenido | 214 | ~836 KB (INT8) / ~3,0 MB (FP32) | Apache-2.0 | TFLite |
| Google Magika `standard_v3_3` (ONNX original) | Clasificador de tipo de contenido | 214 | No disponible | Apache-2.0 | ONNX |
| `file` / libmagic (heurísticas magic-byte) | Reglas | Variable | Depende de la base de firmas | BSD-like (varía) | Binario/reglas |

La comparación con libmagic es cualitativa: Magika sustituye las reglas magic-byte por un modelo entrenado, mientras que la versión ONNX original es funcionalmente equivalente a esta conversión LiteRT pero requiere un runtime ONNX en lugar de LiteRT. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo analiza hasta 2.048 bytes del archivo (1.024 del inicio y 1.024 del final); archivos cuyo tipo solo se distingue en zonas intermedias pueden clasificarse incorrectamente.
- Es un clasificador de 214 clases: los formatos fuera de ese conjunto se asignarán a la clase más probable entre las disponibles.
- La variante INT8 dinámico presenta diferencias de probabilidad de hasta `1.55e-2` frente a la referencia FP64, aunque mantiene la coincidencia top-1 en la verificación realizada; para casos sensibles a la calibración de probabilidades conviene usar la variante FP32.
- Riesgo de falsos positivos y negativos inherente a la clasificación estadística; no debe usarse como único mecanismo de seguridad.
- No se han publicado datos de sesgo ni de evaluación por subconjuntos en la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- La model card no documenta latencia, throughput ni requisitos mínimos de runtime; deben medirse en el entorno de despliegue concreto.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/magika-standard-v3-3
- Repositorio Google Magika: https://github.com/google/magika
- Artículo: *Magika: AI-Powered Content-Type Detection* (ICSE 2025), referenciado en la model card (sin URL directa en la información disponible)
