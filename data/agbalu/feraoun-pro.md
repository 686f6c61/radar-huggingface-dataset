# agbalu/Feraoun-Pro

## Resumen

Feraoun-Pro es un modelo de reconocimiento óptico de caracteres (OCR) basado en CTC para kabyle (taqbaylit, código `kab`), desarrollado por el usuario agbalu. Transcribe imágenes de líneas de documento a texto en una sola pasada hacia delante, cubriendo tanto la ortografía latina del kabyle como el neo-tifinagh en un único modelo de 51,4 millones de parámetros entrenables.

El modelo resuelve un problema de nicho pero crítico: el OCR de una lengua de bajos recursos con doble sistema de escritura y caracteres diacríticos poco frecuentes (subpuntos enfáticos como `ḍ`, `ḥ`, `ṛ`, `ṣ`, `ṭ`, `ẓ`, y caracteres históricos como `ţ`/`Ţ`). Frente a su predecesor Feraoun-36M, amplía el vocabulario a 173 símbolos, sustituye la decodificación autorregresiva por CTC no autorregresiva, acepta entradas de anchura variable de hasta 1.024 px sin distorsión de relación de aspecto y multiplica por 7,5 los datos de entrenamiento (600.000 líneas frente a 80.000).

Es relevante ahora porque demuestra que un modelo compacto (0,2 GB de repositorio) puede alcanzar un 81,77 % de coincidencia exacta a nivel de línea en un dominio de bajos recursos, con un 0,91 % de CER en neo-tifinagh y un 7,34 % en latín, y porque su licencia comunitaria restringe el uso comercial, un punto a evaluar antes de integrarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: vástago visual convolucional de 5 capas + encoder Transformer pre-norm de 16 capas (dimensión oculta 512, 8 cabezas de atención) + cabeza lineal CTC sobre 173 clases |
| Parámetros totales | 51.440.589 parámetros entrenables publicados (51.572.625 elementos tensoriales incluyendo buffers posicionales); el checkpoint de entrenamiento tenía 60.158.014, con un decodificador autorregresivo auxiliar de 8,6 M descartado en la exportación |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; entrada de imagen `(1, 3, 64, W)` con altura normalizada a 64 px y anchura variable hasta 1.024 px |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Kabyle (`kab`), en ortografía latina y neo-tifinagh |
| Licencia | agbalu-community-model-1.0 (uso no comercial gratuito para desarrollo personal, educación, investigación y comunidad; uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren acuerdo comercial de pago) |
| Formato de pesos | safetensors, con código personalizado (`custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline OCR clásico de tipo CRNN modernizado. Un vástago visual de 5 capas convolucionales procesa tiras de documento de 64 px de altura preservando la relación de aspecto horizontal, alimentando un encoder Transformer pre-norm de 16 capas con dimensión 512 y 8 cabezas de atención. La salida se proyecta mediante una cabeza lineal CTC sobre un vocabulario de 173 tokens: 4 tokens especiales, latín estándar, subpuntos enfáticos (`ḍ ḥ ṛ ṣ ṭ ẓ`), `ţ`/`Ţ`, latín acentuado, dígitos, puntuación y 33 caracteres neo-tifinagh. La decodificación es CTC no autorregresiva en una sola pasada, lo que elimina la latencia de generación token a token. El checkpoint de entrenamiento incluía un decodificador autorregresivo auxiliar de 8,6 M de parámetros que se descartó al exportar el modelo final.

El entrenamiento siguió un currículo de tres etapas con AdamW, con 600.000 líneas renderizadas por etapa (570.000 de entrenamiento y 30.000 de validación). La etapa 1 usó 100 % latín con LR pico de 2e-5 para establecer el reconocimiento de caracteres latinos y la discriminación de subpuntos. La etapa 2 introdujo un 40 % de tifinagh (60 % latín) con LR 2e-5 para incorporar los 33 glifos neo-tifinagh. La etapa 3 refinó conjuntamente con 85 % latín / 15 % tifinagh y un decaimiento de LR de 5e-6 a 2,5e-7 durante 8.907 pasos. La selección de checkpoint se restringió conjuntamente en ambos sistemas de escritura para evitar regresiones en latín al aprender tifinagh. No se menciona uso de RLHF ni DPO, coherente con una tarea discriminativa de OCR.

## Capacidades

- Transcripción OCR de líneas de documento en kabyle con ortografía latina y neo-tifinagh en un único modelo y una única pasada.
- Procesamiento de entradas de anchura variable hasta 1.024 px sin distorsión de relación de aspecto (altura normalizada a 64 px).
- Segmentación de líneas a nivel de página mediante `transcribe_page`, que aplica perfilado por proyección horizontal.
- Vocabulario ampliado de 173 símbolos que cubre diacríticos enfáticos, caracteres históricos del kabyle y 33 glifos neo-tifinagh.
- Discriminación de subpuntos enfáticos (`ḍ ḥ ṛ ṣ ṭ ẓ`), una dificultad habitual en OCR de lenguas bereberes.
- API de inferencia sencilla mediante `model.transcribe(imagen)` y `model.transcribe_page(...)`.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo de pensamiento: es un modelo puramente image-to-text.
- No es un modelo generativo de texto ni un modelo de visión general; su alcance se limita a la transcripción de líneas de documento.

## Casos de uso

- Digitalización de libros y periódicos en kabyle latino: el modelo transcribe tiras de línea de hasta 1.024 px de anchura en una sola pasada, adecuado para pipelines de escaneo de publicaciones históricas en taqbaylit donde no existen modelos OCR comerciales fiables.
- Recuperación de archivos en neo-tifinagh: con un 0,91 % de CER en tifinagh, es viable para indexar documentos y señalética en neo-tifinagh, un sistema de escritura con muy poca cobertura en motores OCR generalistas.
- Preservación lingüística y corpus académicos: investigadores pueden convertir colecciones escaneadas en texto buscable para estudios de lingüística bereber, aprovechando la licencia gratuita para investigación y educación.
- Segmentación y transcripción de páginas completas: `transcribe_page` aplica perfilado por proyección horizontal, lo que permite procesar páginas de una columna sin segmentación manual previa.
- Integración en aplicaciones comunitarias de acceso a la lectura: el tamaño de 0,2 GB y los 51,4 M de parámetros permiten desplegar el modelo en entornos con recursos limitados para herramientas de accesibilidad o lectura asistida en kabyle.
- Validación y control de calidad de corpus OCR: al ofrecer una métrica de coincidencia exacta a nivel de línea del 81,77 %, puede usarse como primer pasada en pipelines de digitalización con revisión humana posterior de las líneas de baja confianza.
- Procesamiento de documentos bilingües latín/tifinagh: un único modelo cubre ambos sistemas de escritura, lo que simplifica pipelines que antes requerían dos motores OCR distintos.

## Benchmarks y rendimiento

Evaluación declarada por el autor sobre 30.000 líneas renderizadas reservadas (85 % latín, 15 % neo-tifinagh):

| Métrica | Kabyle latino (n = 25.484) | Kabyle neo-tifinagh (n = 4.516) | Global (n = 30.000) |
|---|---|---|---|
| Character Error Rate (CER) | 7,34 % | 0,91 % | — |
| Line Exact Match | — | — | 81,77 % |

Notas del autor: el texto en neo-tifinagh tiene geometría de glifos más simple, sin subpuntos ni distinción de mayúsculas, lo que explica su CER de 0,91 %. La evaluación se realizó sobre líneas renderizadas sintéticamente; los escaneos históricos reales con envejecimiento del papel y degradación severa de tinta quedan pendientes de evaluar. Los resultados del model-index figuran como no verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,4 M de parámetros en fp32 el peso ocupa aproximadamente 0,2 GB, y en fp16 alrededor de 0,1 GB, a lo que se suma la activación de las tiras de imagen de hasta 1.024 px de anchura.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, con margen amplio, en tarjetas como RTX 3060, RTX 4090 o incluso GPUs de gama de entrada; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: el modelo requiere `transformers` con `trust_remote_code=True` y código personalizado (`custom_code`), por lo que no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El despliegue documentado es mediante `AutoModel.from_pretrained` y los métodos `transcribe` y `transcribe_page`.
- Latencia y throughput estimados: no disponible; al ser CTC no autorregresivo, la decodificación es de una sola pasada, lo que reduce la latencia frente a arquitecturas encoder-decoder autorregresivas.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Decodificación | CER latín | CER tifinagh | Licencia |
|---|---|---|---|---|---|---|
| Feraoun-Pro | 51,4 M | Tiras de anchura variable hasta 1.024 px | CTC no autorregresiva | 7,34 % | 0,91 % | agbalu-community-model-1.0 (no comercial sin acuerdo) |
| Feraoun-36M | 36 M (según nombre) | Cuadrado fijo 384 × 384 | Encoder-decoder autorregresivo | No disponible | No disponible | No disponible |
| Otros OCR de kabyle | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado en la información disponible es Feraoun-36M, el predecesor del mismo autor: Feraoun-Pro amplía el vocabulario de 171 a 173 símbolos (añade `ţ`/`Ţ` y 2 caracteres tifinagh adicionales), cambia la decodificación autorregresiva por CTC de una pasada, pasa de entrada cuadrada fija a tiras de anchura variable y entrena con 600.000 líneas frente a 80.000. No se dispone de benchmarks de Feraoun-36M ni de otros modelos OCR de kabyle para comparar rendimiento numérico.

## Limitaciones y advertencias

- Restricción de licencia: la agbalu-community-model-1.0 es gratuita solo para desarrollo personal, educación, investigación y uso comunitario; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas exigen un acuerdo comercial de pago. Los ejemplos de uso de la model card no conceden permiso comercial.
- Evaluación sintética: los benchmarks se obtuvieron sobre líneas renderizadas, no sobre escaneos históricos reales con envejecimiento del papel o degradación de tinta, que quedan pendientes de evaluar.
- Compromiso entre sistemas de escritura: añadir neo-tifinagh en un modelo compartido de 51 M de parámetros implica un equilibrio; el CER en latín (7,34 %) es notablemente peor que en tifinagh (0,91 %).
- Fuera de alcance: documentos manuscritos y maquetaciones complejas de varias columnas sin pre-segmentación.
- Sesgo de dominio: el entrenamiento se basa en líneas renderizadas, por lo que el rendimiento puede degradarse con fuentes, ruido o resoluciones distintas de las de entrenamiento.
- Riesgo de alucinación: al ser un modelo CTC discriminativo no genera texto libre, pero puede producir transcripciones incorrectas en caracteres ambiguos o con subpuntos poco visibles.
- Cobertura lingüística limitada a kabyle (`kab`); no está entrenado para otras lenguas bereberes ni para árabe.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código del repositorio antes de ejecutarlo en entornos de producción.
- Resultados del model-index marcados como no verificados por el Hub; conviene reproducir la evaluación antes de tomar decisiones de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Feraoun-Pro
- Licencia del modelo: https://huggingface.co/agbalu/Feraoun-Pro/blob/main/LICENSE-MODEL
- Contacto para acuerdo comercial: abderahmane.ainouche.ai@gmail.com
- Dataset citado en la evaluación: agbalu/KabTifinagh (tipo declarado en el model-index; no se proporciona URL directa en la información disponible)
