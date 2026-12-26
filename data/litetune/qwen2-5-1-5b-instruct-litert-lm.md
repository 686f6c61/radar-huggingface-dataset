# litetune/qwen2.5-1.5b-instruct-litert-lm

## Resumen

`litetune/qwen2.5-1.5b-instruct-litert-lm` es una conversión cuantizada del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, empaquetada en formato `.litertlm` para su ejecución con LiteRT-LM 0.21.0, el runtime de inferencia on-device derivado del ecosistema LiteRT de Google. La conversión la realiza la herramienta litetune (versión 0.13.1), orientada a producir artefactos listos para desplegar en Android, iOS, web y Flutter sin dependencias de Python en tiempo de ejecución.

El modelo conserva el comportamiento de instrucciones del original y se distribuye en un único recetario de cuantización (`int8/`, receta `dynamic_wi8_afp32`), con pesos en enteros de 8 bits y activaciones en punto flotante de 32 bits. El bundler renderiza la plantilla de chat en tiempo de ejecución, por lo que el integrador solo necesita cargar el archivo y crear una conversación.

Es relevante porque resuelve el paso que suele faltar entre un checkpoint Hugging Face y una app nativa: el artefacto `.litertlm` está verificado contra el modelo float de referencia en tareas de instrucción y acompañado de una medición explícita del coste de conversión, con intervalo de confianza de McNemar, lo que permite decidir con datos si la pérdida de precisión es aceptable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); no se detalla en la información disponible |
| Parámetros totales | 1.500 millones (1.5B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | `int8` con receta `dynamic_wi8_afp32` (pesos int8, activaciones FP32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM, 1.802.957.744 bytes en `int8/model.litertlm`) |

## Arquitectura y entrenamiento

El artefacto es una conversión cuantizada, no un entrenamiento nuevo. Su origen declarado es el commit `989aa798` de `Qwen/Qwen2.5-1.5B-Instruct`, convertido por litetune 0.13.1. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct; la model card de esta conversión no detalla capas, dimensiones ni cabeza de atención, y no consta información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO en la información disponible.

La innovación destacable está en el proceso de conversión y verificación, no en el modelo. litetune ejecuta comprobaciones de vitalidad (*liveness*) que verifican que el archivo responde con contenido no vacío, no degenerado y sin tokens especiales filtrados, y que el runtime y la referencia renderizan exactamente los mismos tokens de prompt. Después mide el coste de conversión como la diferencia de exact-match entre el modelo float y el cuantizado, con intervalo del 95 % por McNemar. Para este archivo el resultado es +0.0050 ±0.0122 sobre 1000 filas de la tarea `emotion`, no resuelto, es decir, la diferencia entre modelo float y cuantizado no es estadísticamente distinguible del ruido. Hash SHA-256 (primeros 8 caracteres): `d990f0f0`.

## Capacidades

- Generación de texto conversacional con plantilla de chat embebida en el bundle y aplicada por el runtime.
- Seguimiento de instrucciones en el estilo de instrucción de Qwen2.5-Instruct.
- Capacidad de responder a instrucciones de clasificación con formato corto y controlado, como la tarea de emociones usada para la verificación (respuesta con una de seis palabras).
- Soporte de *tool calling* inferido del esquema de evaluación de litetune (`attribution.conversion_cost` menciona el nombre y todos los argumentos de una llamada como parte de la puntuación); no se documentan capacidades adicionales de agentes.
- Ejecución on-device con API nativa para Android, iOS, web y Flutter, además de Python (`litert_lm`).
- Backend CPU explícito en la API de Python (`litert_lm.Backend.CPU()`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en apps móviles Android e iOS: el archivo `.litertlm` se carga con LiteRT-LM y el runtime aplica la plantilla de chat, permitiendo diálogo local sin enviar datos a la nube, lo que encaja en apps con requisitos de privacidad (salud, notas personales, teclados predictivos).
- Clasificación de texto en el dispositivo: el esquema de verificación demuestra que el modelo sigue instrucciones para devolver una entre seis categorías en una palabra, base para etiquetado de reseñas, detección de tono o moderación ligera en local.
- Autocompletado y asistencia de redacción en teclados y editores: con 1.5B parámetros y pesos int8 el modelo cabe en el presupuesto de memoria de un móvil de gama media, y el bundle de 1.8 GB es el único artefacto a distribuir.
- Aplicaciones Flutter multiplataforma: litetune documenta el uso en Flutter y web, de modo que un mismo artefacto sirve para Android, iOS y web sin reentrenar ni reexportar por plataforma.
- Prototipado de agentes locales con *tool calling*: la puntuación de conversión de litetune evalúa nombre y argumentos de la llamada, lo que implica que el modelo soporta invocar herramientas; útil para prototipos de automatización en el dispositivo.
- Pipelines de ajuste fino sobre datos propios: litetune permite reentrenar el checkpoint y medir el coste de conversión sobre el archivo que finalmente se publica, un flujo útil para equipos que necesitan justificar la pérdida de exactitud frente al modelo float ante un revisor interno.
- Evaluación comparativa de cuantizaciones en CI: el informe JSON de `litetune verify` (score float menos score del archivo, intervalo McNemar, resolución) puede integrarse en integración continua para bloquear publicaciones cuando la pérdida resulte resuelta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato empírico es el coste de conversión frente al modelo float en la tarea `emotion`, sobre 1000 filas retenidas, con exact-match sobre la respuesta completa:

| Medición | Valor |
|---|---|
| Tarea | `emotion` (clasificación en una de seis palabras), 1000 filas retenidas |
| Métrica | Exact-match sobre el texto completo de la respuesta |
| Coste de conversión (float menos archivo) | +0.0050 |
| Intervalo de confianza al 95 % (McNemar, pares) | ±0.0122 |
| Resolución | No resuelto (el intervalo incluye cero) |
| Umbral de coste exigido | Ninguno |

## Requisitos de hardware

- Tamaño del artefacto: 1.802.957.744 bytes (aproximadamente 1,68 GiB) para `int8/model.litertlm`; el repo completo ocupa 1.8 GB.
- Memoria necesaria para inferencia: el archivo de pesos debe cargarse en memoria junto con el estado de la conversación y los búferes de activación FP32 declarados por la receta; no se especifica una cifra de VRAM o RAM en la información disponible.
- GPU recomendadas: no disponibles. La API de Python del ejemplo usa el backend CPU, que es el único backend mostrado en la model card.
- Cabe en GPU de consumo: no hay datos oficiales; el tamaño del bundle (~1,7 GiB) es compatible en principio con GPU con más de 4 GB de memoria, pero no está confirmado.
- Opciones de despliegue: LiteRT-LM 0.21.0 (instalación `pip install litert-lm==0.21.0`, comando `litert-lm run ./int8/model.litertlm`, API Python `litert_lm.Engine` con `Backend.CPU()`), y las integraciones nativas de LiteRT-LM para Android, iOS, web y Flutter.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Notas |
|---|---|---|---|---|---|
| `litetune/qwen2.5-1.5b-instruct-litert-lm` | 1.5B | No disponible | int8 `dynamic_wi8_afp32`, `.litertlm` | Apache 2.0 | Bundle on-device con plantilla de chat incluida; coste de conversión +0.0050 ±0.0122 (no resuelto) |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1.5B | No disponible en la información proporcionada | FP32/FP16/BF16, safetensors | Apache 2.0 | Modelo de referencia; requiere transformers o runtime tipo vLLM, no pensado para móvil |
| Otras conversiones GGUF de Qwen2.5-1.5B-Instruct | 1.5B | No disponible | GGUF (q4, q8, etc.) | Apache 2.0 | Destinadas a llama.cpp y Ollama; no se dispone de artefactos concretos en la información proporcionada |
| LiteRT-LM de otros modelos on-device | No disponible | No disponible | `.litertlm` | Variable | No se dispone de datos comparables en la información proporcionada |

La comparativa relevante es con el modelo base sin cuantizar: es el mismo checkpoint, con empaquetado y cuantización distintos, y la única diferencia medida es el coste de exact-match de +0.0050, no resuelto frente al intervalo de McNemar.

## Limitaciones y advertencias

- Alucinación: el modelo base Qwen2.5-1.5B-Instruct es de tamaño reducido y no se ha evaluado con benchmarks de veracidad en esta conversión; la model card no aporta datos sobre tasas de alucinación.
- Sesgos: no hay información sobre sesgos del modelo base ni sobre evaluaciones de sesgo de esta cuantización.
- Contexto e idiomas: la model card no declara longitud de contexto ni idiomas soportados; el campo de idiomas de Hugging Face figura como no disponible, por lo que la cobertura multilingüe no está verificada para este artefacto.
- Verificación acotada: las comprobaciones de vitalidad y el coste de conversión se ejecutan sobre la tarea `emotion` con exact-match; no cubren razonamiento, código, matemáticas ni otros dominios, y el umbral de coste no se estableció (la conversión puede degradar tareas no evaluadas en porcentajes mayores que el 0.5 % observado).
- El coste no resuelto (+0.0050 ±0.0122) significa que no se ha demostrado equivalencia exacta con el modelo float, solo que no hay evidencia estadística de diferencia con 1000 filas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia debe conservarse (el repo incluye `LICENSE`) y el artefacto es una obra modificada, por lo que aplica la obligación de indicar cambios.
- Formato no estándar: `.litertlm` solo se ejecuta con LiteRT-LM; no funciona con vLLM, llama.cpp, Ollama ni transformers sin reconvertir.
- Repositorio con 0 descargas y 0 likes y creado el mismo día de la consulta: no existe validación comunitaria ni evidencia de uso en producción.
- Backend: el ejemplo solo muestra `Backend.CPU()`; no se documentan aceleración GPU/NPU de esta conversión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/qwen2.5-1.5b-instruct-litert-lm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- litetune (web): https://litetune.dev
- litetune (repositorio): https://github.com/DenisovAV/litetune
- Documentación de verificación de litetune: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Mediciones de litetune: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md#the-two-qwen-families-one-size-up
- Uso de los archivos en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- LiteRT-LM, resumen de API: https://developers.google.com/edge/litert-lm/api_overview
