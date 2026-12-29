# litetune/lfm2-700m-litert-lm

## Resumen

LFM2-700M en formato LiteRT-LM es una conversión cuantizada del checkpoint post-entrenado LFM2-700M de Liquid AI, orientado a inferencia en dispositivo (on-device) y en el borde. El modelo original es un transformer híbrido de 700 millones de parámetros con una ventana de contexto de 32.768 tokens, pensado para ejecutarse en CPU y GPU de dispositivos móviles. Este repositorio, mantenido por litetune, publica cuatro bundles `.litertlm` (fp32, fp16, int8 e int4) generados con LiteRT-LM 0.21.0 y la herramienta litetune 0.13.2.

La relevancia del artefacto radica en que permite desplegar un modelo de 700M parámetros en Android, iOS, web o Flutter con el runtime oficial de Google, reduciendo el peso desde 3,37 GB en fp32 hasta 477 MB en int4. El autor documenta una verificación de calidad frente al modelo original sobre 1.000 frases del dataset `dair-ai/emotion`, con cambios en precisión desde +1,8 puntos (int4 en CPU) hasta diferencias no significativas en el resto de variantes.

No se trata de un modelo nuevo entrenado, sino de una distribución cuantizada del modelo base bajo la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (LFM2, post-entrenado) |
| Parametros totales | 700M (modelo base LFM2-700M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | fp32, fp16 (weight_only_wf16_afp32), int8 (dynamic_wi8_afp32), int4 (dynamic_wi4b32_afp32 con GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM, un fichero `model.litertlm` por carpeta) |

Otros datos del repositorio:

| Dato | Valor |
|---|---|
| Modelo base | LiquidAI/LFM2-700M (revisión 86f49fc9) |
| Runtime | LiteRT-LM 0.21.0 |
| Herramienta de conversion | litetune 0.13.2 (`litetune convert litertlm`) |
| Tamano del repo | 6.4 GB |
| Backends soportados | CPU y GPU |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente, LiquidAI/LFM2-700M, es un checkpoint post-entrenado de la familia LFM2 de Liquid AI, descrita por el autor como una arquitectura híbrida para IA en el borde y despliegue on-device. Toma exclusivamente texto y maneja una ventana de 32.768 tokens. No se detallan en la información disponible el número de capas, la composición híbrida exacta (atención, SSM o mezcla), el volumen de tokens de entrenamiento ni las etapas de alineamiento (RLHF, DPO u otras).

El proceso aplicado en este repositorio es de conversión y cuantización, no de entrenamiento adicional: los pesos del checkpoint original se transforman a formato `.litertlm` mediante `litetune convert litertlm` y se verifican con `litetune verify`. Antes de medir calidad, la verificación comprueba que cada fichero responde correctamente (sin respuestas vacías, repetidas ni con tokens especiales) y que el runtime y el modelo original renderizan los mismos tokens de prompt. Las recetas de cuantización empleadas son `weight_only_wf16_afp32` para fp16, `dynamic_wi8_afp32` para int8 y `dynamic_wi4b32_afp32` con GPTQ para int4, todas con activaciones en fp32.

## Capacidades

- Generación de texto en modo conversacional: los bundles incluyen la plantilla de chat y el runtime LiteRT-LM la aplica automáticamente.
- Clasificación y tareas cortas controladas: la verificación del autor evalúa clasificación de emociones con salida restringida a seis etiquetas.
- Contexto largo de hasta 32.768 tokens para entradas de texto.
- Ejecución on-device en CPU y GPU con el mismo fichero `.litertlm`.
- Integración en aplicaciones Android, iOS, web y Flutter, según la documentación de litetune enlazada en la model card.
- Modo de razonamiento explícito o tool calling: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de texto en móvil sin conexión: el bundle int4 (477 MB) permite ejecutar un modelo de 700M en un smartphone y clasificar reseñas, tickets o mensajes en categorías cerradas, como demuestra la prueba de emociones del autor.
- Asistentes locales con contexto largo: con 32.768 tokens de ventana, el modelo puede resumir documentos extensos o mantener conversaciones multi-turno en aplicaciones de notas o correo sin salir del dispositivo.
- Procesamiento de texto en aplicaciones Flutter o web: el formato `.litertlm` y la documentación de litetune facilitan incrustar el modelo en apps multiplataforma sin backend en la nube.
- Redacción asistida embebida: autocompletado de frases o generación de respuestas cortas en editores y formularios, con latencia de ejecución local y sin coste de API.
- Filtrado previo y moderación local: ejecutar una pasada de clasificación on-device antes de enviar datos a un servicio remoto, reduciendo tráfico y exposición de información sensible.
- Evaluación y prototipado de cuantizaciones: el repositorio sirve como referencia reproducible (sha256 por fichero, intervalos de confianza por variante) para equipos que quieran comparar recetas de cuantización antes de desplegar su propio modelo.
- Fine-tuning posterior con litetune: la herramienta permite ajustar el modelo con datos propios, convertirlo y medir el fichero resultante, según indica la documentación del proyecto.

## Benchmarks y rendimiento

La única evaluación publicada en la información disponible es la prueba de clasificación de emociones sobre 1.000 frases de `dair-ai/emotion`, con instrucción de responder con una de seis palabras (sadness, joy, love, anger, fear, surprise) y contabilizando acierto solo si la respuesta es exactamente la palabra esperada.

| Modelo | Precision CPU | Cambio vs. original (CPU) | Precision GPU | Cambio vs. original (GPU) |
|---|---|---|---|---|
| Original (Transformers, float32) | 42,6 % | — | 42,6 % | — |
| `fp32/` | 42,6 % | sin diferencia clara | 42,6 % | sin diferencia clara |
| `fp16/` | 42,6 % | sin diferencia clara | 42,6 % | sin diferencia clara |
| `int8/` | 43,1 % | sin diferencia clara (+0,5 puntos) | 43,2 % | sin diferencia clara (+0,6 puntos) |
| `int4/` | 44,4 % | +1,8 puntos, claramente superior | 43,6 % | sin diferencia clara (+1,0 puntos) |

Intervalos de confianza al 95 % de la diferencia "original − fichero" (intervalo de score de Tango, con respuestas emparejadas):

| Carpeta | Receta | Bytes | sha256 (prefijo) | Original − fichero, CPU, IC 95 % | Claro | Original − fichero, GPU, IC 95 % | Claro |
|---|---|---|---|---|---|---|---|
| `fp32/` | ninguna (float32) | 3.374.944.336 | `7fe2aafc` | +0,0000 [-0,0038, +0,0038] | no | +0,0000 [-0,0038, +0,0038] | no |
| `fp16/` | `weight_only_wf16_afp32` | 1.688.932.448 | `86e37314` | +0,0000 [-0,0038, +0,0038] | no | +0,0000 [-0,0038, +0,0038] | no |
| `int8/` | `dynamic_wi8_afp32` | 855.887.792 | `76193330` | -0,0050 [-0,0158, +0,0052] | no | -0,0060 [-0,0139, +0,0002] | no |
| `int4/` | `dynamic_wi4b32_afp32`, GPTQ | 477.040.768 | `8fe1ea73` | -0,0180 [-0,0342, -0,0026] | sí | -0,0100 [-0,0251, +0,0046] | no |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM según cuantización: el bundle se carga completo en memoria; pesos de 3,37 GB (fp32), 1,69 GB (fp16), 856 MB (int8) y 477 MB (int4), más el overhead de activaciones en fp32 y del runtime LiteRT-LM.
- GPU recomendadas: no se especifican modelos concretos; el autor valida todos los bundles en CPU y GPU de un Apple M5 Pro.
- Compatibilidad con GPU de consumo: los tamaños fp16, int8 e int4 son compatibles con memoria de GPU de consumo, aunque la información disponible no detalla modelos ni drivers.
- Opciones de despliegue: LiteRT-LM 0.21.0 como runtime (CPU y GPU), con código de ejemplo en Python y CLI `litert-lm run`; integración en apps Android, iOS, web y Flutter descrita en la documentación de litetune.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| litetune/lfm2-700m-litert-lm | 700M | 32.768 | `.litertlm` (fp32, fp16, int8, int4) | LFM Open License v1.0 | Prueba de emociones: 42,6 % – 44,4 % según variante |
| LiquidAI/LFM2-700M | 700M | 32.768 | Safetensors (modelo original) | LFM Open License v1.0 | 42,6 % en la misma prueba de emociones |
| Otras cuantizaciones del mismo modelo (GGUF, etc.) | 700M | 32.768 | no disponible | LFM Open License v1.0 | no disponible |

No se dispone en la información proporcionada de comparativas frente a otros modelos de la misma categoría (por ejemplo, otros modelos on-device de 500M–1B parámetros).

## Limitaciones y advertencias

- La única evaluación de calidad publicada es una prueba de clasificación de emociones con 1.000 frases; no cubre generación abierta, matemáticas, código ni razonamiento multi-step.
- La precisión absoluta del modelo base en esa prueba es baja (42,6 %), lo que indica una capacidad limitada para tareas con salida restringida.
- La variante `int4/` muestra una mejora estadísticamente significativa en CPU (+1,8 puntos), pero el test está diseñado para detectar cambios por la conversión, no para certificar rendimiento general.
- Los idiomas soportados no están especificados en la información disponible; no se puede asumir cobertura multilingüe.
- No se documenta el modo de razonamiento, tool calling ni capacidades de agente.
- La licencia LFM Open License v1.0 es de tipo "other"; deben revisarse sus términos antes de uso comercial. El repositorio es una obra derivada (conversión y cuantización) del modelo original.
- Riesgo de alucinación inherente a un modelo de 700M parámetros; no se aportan datos de evaluación sobre fidelidad.
- La prueba de compatibilidad se limita a LiteRT-LM 0.21.0 y a un Apple M5 Pro; no hay datos de otros dispositivos, versiones del runtime ni otras GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litetune/lfm2-700m-litert-lm
- Modelo base: https://huggingface.co/LiquidAI/LFM2-700M
- LFM2-700M en litetune.dev: https://litetune.dev/models/lfm2-700m
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Documentación de uso en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Metodología de verificación: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Web del proyecto: https://litetune.dev
