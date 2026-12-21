# litert-community/ghadhul-bashar-vision-litert

## Resumen

Ghadhul Bashar Vision es un modelo de visión por computador multitaréa desarrollado por `litert-community`, orientado a la clasificación en dispositivo (on-device) de rostros para tareas de modestia visual, género, edad y enrutado de dominio visual. Se trata de un MobileNetV4-Conv-Small de 2,85 millones de parámetros, convertido al formato LiteRT (`.tflite`) de Google mediante `litert-torch` y `ai-edge-quantizer`, con el objetivo de ejecutarse 100 % sin conexión en Android, iOS y web.

El modelo parte del checkpoint ONNX `ridloabelian/ghadhul-bashar-vision-onnx` y se publica en tres variantes de cuantización (FP32, weight-only INT8 y dynamic INT8) con latencias de inferencia en CPU de entre 17 y 39 ms para entradas de 1x3x160x160. Su caso de uso principal son aplicaciones de control parental y protección de la mirada, donde la inferencia local evita enviar imágenes de menores a la nube.

Es relevante ahora porque LiteRT es el sucesor oficial de TensorFlow Lite y el runtime que Google está empujando para IA en dispositivo; este modelo es un ejemplo práctico de cómo llevar un clasificador de visión a móvil con paridad numérica verificada frente a la referencia FP32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV4-Conv-Small |
| Parámetros totales | 2,85 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | FP32, weight-only INT8, dynamic INT8 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (artefactos: `gb_head_modesty_v1_fp32.tflite`, `gb_head_modesty_v1_wo_int8.tflite`, `gb_head_modesty_v1_dyn_int8.tflite`) |
| Entrada | 1x3x160x160 (NCHW) |
| Tamaño de artefactos | 10,809 MB (FP32), 2,963 MB (wo INT8), 2,949 MB (dyn INT8) |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo emplea una columna vertebral MobileNetV4-Conv-Small de 2,85 M de parámetros, una CNN ligera diseñada para inferencia en dispositivo. La cabeza es multitaréa: clasificación de modestia de cabeza (head modesty), género, dominio visual (router) y exención de menores de 10 años. El entrenamiento se realizó sobre el checkpoint ONNX `ridloabelian/ghadhul-bashar-vision-onnx` y se convirtió a LiteRT con `litert-torch` y `ai-edge-quantizer`.

Los datos de entrenamiento provienen de benchmarks académicos y comunitarios públicos: `HuggingFaceM4/FairFace`, `mlnomad/imnet1k_abaya`, `Thunderbeast/anime-faces`, `MichaelP84/manga-colorization-dataset` y recortes de interfaz de usuario procedentes de datos procedurales. El autor declara que el conjunto está libre de información personal identificable (PII). No se especifica el número total de tokens ni de imágenes, ni si hubo etapas de ajuste fino con RLHF o DPO (no aplica en un clasificador de visión).

La innovación destacable es la verificación de paridad numérica entre las variantes LiteRT y la referencia FP32 ONNX: el peor error absoluto máximo es de 8e-06 en FP32, 0,321884 en weight-only INT8 y 0,285759 en dynamic INT8, con similitud coseno mínima de 1,0, 0,999917 y 0,999757 respectivamente.

## Capacidades

- Clasificación multitaréa de rostros: modestia de cabeza (head modesty), género, dominio visual y exención de menores de 10 años.
- Enrutado de dominio visual (router) para distinguir dominios de imagen.
- Inferencia 100 % en dispositivo, sin telemetría en la nube.
- Ejecución en Android, iOS y web mediante LiteRT.
- Tres variantes de cuantización para equilibrar tamaño y latencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador de visión, no un LLM).
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Control parental en dispositivos móviles: el modelo clasifica la modestia de la cabeza en recortes de rostro de 160x160 y permite a una app filtrar o avisar sobre contenido inapropiado sin enviar imágenes a servidores, gracias a su inferencia offline y a la variante INT8 de ~2,95 MB.
- Protección de la mirada (gaze-protection) en apps de terceros: integrado como clasificador local en Android o iOS, decide si una imagen debe mostrarse u ocultarse según la categoría de modestia, con latencias de 17-39 ms en CPU.
- Moderación de contenido en foros y redes sociales comunitarias: el router de dominio visual (Macro-F1 0,9987) permite separar dominios de imagen antes de aplicar reglas de moderación más costosas.
- Aplicaciones de anime y manga: el modelo se entrenó con `Thunderbeast/anime-faces` y `MichaelP84/manga-colorization-dataset`, por lo que puede clasificar rostros estilizados en apps de cómic o ilustración.
- Exención de menores en sistemas de verificación de edad: la cabeza de exención de menores de 10 años (F1 0,8094, MAE de edad 6,51 años) permite saltar controles de contenido en perfiles infantiles.
- Clasificación de género en estudios de accesibilidad o demografía: la cabeza de género (Macro-F1 0,9301) puede alimentar análisis agregados en dispositivos sin conexión.
- Prototipado en web con LiteRT: la variante FP32 (10,8 MB) permite ejecutar el modelo en navegador con WebAssembly o WebGPU para demos de privacidad.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Head Modesty Macro-F1 | 0,9207 |
| Gender Macro-F1 | 0,9301 |
| Visual Domain Macro-F1 | 0,9987 |
| Child Under-10y Exemption F1 | 0,8094 |
| Age MAE | 6,51 años |
| Latencia FP32 (1x3x160x160, CPU) | 18,08 ms |
| Latencia weight-only INT8 | 38,66 ms |
| Latencia dynamic INT8 | 17,51 ms |
| Peor Max Abs Diff FP32 | 8e-06 |
| Peor Max Abs Diff weight-only INT8 | 0,321884 |
| Peor Max Abs Diff dynamic INT8 | 0,285759 |
| Similitud coseno mínima FP32 | 1,0 |
| Similitud coseno mínima weight-only INT8 | 0,999917 |
| Similitud coseno mínima dynamic INT8 | 0,999757 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un clasificador de visión. Las métricas anteriores proceden de la validación multi-fuente held-out del autor.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es de 2,85 M de parámetros y corre en CPU. El artefacto más grande (FP32) ocupa 10,809 MB y el más pequeño (dynamic INT8) 2,949 MB.
- GPU recomendadas: no requiere GPU; está pensado para CPU móvil. Puede acelerarse con GPU móvil o NPU vía LiteRT.
- Cabe en cualquier dispositivo móvil moderno (Android, iOS) y en navegador; no necesita GPU de escritorio.
- Opciones de despliegue: LiteRT (`ai-edge-litert`), con soporte en Android, iOS y web; el modelo base ONNX puede ejecutarse con ONNX Runtime.
- Latencia estimada: 17,51 ms (dynamic INT8), 18,08 ms (FP32) y 38,66 ms (weight-only INT8) por inferencia de 1x3x160x160 en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ghadhul Bashar Vision (LiteRT) | 2,85 M | no aplica | Apache 2.0 | `.tflite` | Hugging Face (litert-community) |
| Ghadhul Bashar Vision ONNX (base) | 2,85 M | no aplica | Apache 2.0 | ONNX | Hugging Face (ridloabelian) |
| MobileNetV4-Conv-Small (genérico) | ~2,85 M | no aplica | Apache 2.0 | TFLite/LiteRT | TensorFlow Hub / LiteRT |
| FairFace classifiers | no disponible | no aplica | no disponible | ONNX/PyTorch | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas específicas de modestia visual en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo clasifica género y edad a partir de rostros, lo que puede introducir sesgos demográficos; los datos de entrenamiento incluyen FairFace (balanceado) pero también datasets de anime y manga con distribución distinta.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en rostros ocluidos, mal iluminados o estilizados.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el autor declara ausencia de PII en los datos, pero el despliegue en producción debe cumplir normativa local de protección de datos (RGPD, etc.) al tratar imágenes de personas.
- Caveat importante: la variante weight-only INT8 presenta mayor latencia (38,66 ms) que FP32 (18,08 ms) y mayor deriva numérica (Max Abs Diff 0,32); para producción conviene validar la variante dynamic INT8 (17,51 ms, deriva 0,29) o FP32 según tolerancia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente y no cuenta con validación comunitaria extensa.
- La cabeza de exención de menores tiene el F1 más bajo (0,8094) y un MAE de edad de 6,51 años, por lo que no es fiable para verificación de edad precisa.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/ghadhul-bashar-vision-litert
- Modelo base ONNX: https://huggingface.co/ridloabelian/ghadhul-bashar-vision-onnx
- LiteRT (Google AI Edge): https://developers.google.com/edge/litert
- LiteRT en GitHub: https://github.com/google-ai-edge/litert
- LiteRT.org: https://litert.org/
- LiteRT-LM Overview: https://developers.google.com/edge/litert-lm/overview
- LiteRT Community en Hugging Face: https://huggingface.co/litert-community
