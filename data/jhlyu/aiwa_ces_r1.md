# jhlyu/aiwa_ces_r1

## Resumen

Aiwa CES r1 es un ajuste fino mediante LoRA del modelo Qwen3.6-35B-A3B, desarrollado por el usuario jhlyu para dar soporte conversacional al robot humanoide bípedo Aiwa (SF AIWA R1) de SF Motors, presentado en el CES de Las Vegas. No se trata de un modelo de chat general, sino de un modelo especializado que sigue un prompt de sistema largo (unos 9.100 tokens) con reglas de comportamiento, datos propios del robot y bancos de adivinanzas y chistes, y que produce respuestas en un formato estricto que el runtime del robot puede interpretar (etiquetas de expresión facial y de acción física).

El modelo parte de la arquitectura MoE de Qwen3.6-35B-A3B (35.000 millones de parámetros totales, con expertos enrutados de activación dispersa) y se distribuye cuantizado a INT4 en pesos con activaciones de 16 bits (W4A16) en formato compressed-tensors, listo para servirse con vLLM. El repositorio ocupa 21,9 GB e incluye tanto los pesos cuantizados como el adaptador LoRA original, los ficheros de prompt, scripts de verificación y estadísticas de entrenamiento.

Su relevancia es acotada pero ilustrativa: muestra un caso real de despliegue de un LLM open source en robótica social de cara al público, con requisitos duros de formato de salida, control de acciones físicas, decisión de activar la cámara y conversación bilingüe inglés-chino. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.6-35B-A3B), con capas de atención lineal y torre de visión en el modelo base |
| Parametros totales | 35.000 millones (aproximado, según el nombre del modelo base) |
| Parametros activos | MoE con expertos enrutados (A3B, aproximadamente 3.000 millones activos; cifra exacta no disponible) |
| Longitud de contexto | No disponible (el prompt de sistema ocupa unos 9.100 tokens y se envía la conversación completa cada turno) |
| Tipos de cuantizacion | INT4 W4A16, grupos de 128, formato compressed-tensors (llm-compressor, data-free / RTN); también se ofrece el adaptador LoRA para usar con la base en bf16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors para vLLM); adaptador LoRA aparte |

## Arquitectura y entrenamiento

El modelo base es Qwen3.6-35B-A3B, un transformer de mezcla de expertos con capas de atención lineal y una torre de visión. Sobre él se aplica un LoRA de rango 16 y alpha 32, con dropout 0,05, sobre las proyecciones q/k/v/o de atención, las proyecciones de entrada y salida de las capas de atención lineal y el experto compartido; los expertos enrutados permanecen congelados. El entrenamiento fue de una época, learning rate 2e-4 con decaimiento lineal, 8 filas por paso y hasta 16.384 tokens por fila, con una duración de 219 minutos en 2 GPU. La pérdida se calcula únicamente sobre la última respuesta de Aiwa de cada fila. La pérdida en el conjunto de validación bajó de 0,618 a 0,554 a media época y a 0,525 al final.

Los datos de entrenamiento suman 3.841 filas y 36,9 millones de tokens, todas con el prompt de sistema incluido. Se componen de 1.416 filas de conversaciones revisadas (708 respuestas grabadas con compañeros haciendo de visitantes del CES, revisadas y editadas a mano, contadas dos veces), 1.825 filas sintéticas (líneas de visitante generadas por un modelo profesor a partir de 40 situaciones y 8 estilos de visitante, más 27 personas; respuestas de Aiwa generadas por el propio modelo base, tomando el primer intento de tres sin error de formato), 300 problemas de GSM8K (200 en inglés y 100 en chino, respondidos con la voz de Aiwa y solo con respuestas correctas) y 300 preguntas de Chinese SimpleQA filtradas por un juez. No se entrenaron respuestas a fotografías, aunque sí la decisión de mirar con la cámara.

La cuantización a INT4 W4A16 se realizó con llm-compressor en modo data-free (RTN), manteniendo en bf16 las compuertas del router, las capas de atención lineal, la torre de visión y la cabeza de salida; atención, experto compartido y todos los expertos enrutados quedan en 4 bits.

## Capacidades

- Generación de texto conversacional bilingüe inglés-chino en el contexto de un robot recepcionista de stand.
- Emisión de un formato de respuesta estricto con exactamente una etiqueta de expresión facial (`[表情:X]`) y como máximo una etiqueta de acción (`[动作:X]`), incluidas acciones con distancia (`前进 X米`, `后退 X米`, `左移 X米`, `右移 X米`).
- Control de acciones físicas del robot: saludar, dar la mano, bailar, girar, seguir a personas, detener el seguimiento, subir o bajar el volumen, hacer poses y gestos concretos.
- Decisión de activar la cámara mediante la etiqueta `[动作:看一看]`, que inicia el paso de visión en el runtime (aunque no se entrenaron respuestas a imágenes).
- Narración de adivinanzas, chistes, historias y poemas Tang y Song desde bancos fijos, con orden determinado por una semilla por conversación.
- Respuesta a problemas aritméticos verbales (GSM8K) y a preguntas factuales de Chinese SimpleQA, formuladas con la voz del personaje.
- Mantenimiento de memoria conversacional a través del contexto completo reenviado cada turno.
- Desactivación del modo de razonamiento mediante `enable_thinking: False` en la plantilla de chat.
- No dispone de tool calling genérico ni de capacidades de agente multi-paso más allá del protocolo de etiquetas descrito.

## Casos de uso

- Recepción en stand de feria o showroom: el modelo gestiona conversaciones multi-turno con visitantes en inglés y chino, presentando el stand, al propio robot y al perro robot Brio, con memoria basada en el contexto completo reenviado cada turno.
- Animación de colas y demostraciones públicas: utiliza los bancos de 48 adivinanzas y 75 chistes, historias y acertijos con orden fijado por semilla para ofrecer contenido variado sin repeticiones predecibles.
- Control de expresiones y gestos del robot: cada respuesta incluye una expresión facial y, opcionalmente, una acción física que el runtime interpreta para mover el robot, lo que permite coreografías conversacionales coherentes.
- Activación selectiva de visión: el modelo decide cuándo mirar con la cámara mediante la etiqueta correspondiente, lo que sirve para integrar un paso de percepción bajo demanda en lugar de mantener la cámara siempre activa.
- Recitado cultural y educativo: recita poemas Tang y Song y plantea acertijos, adecuado para entornos de divulgación o entretenimiento con público infantil y adulto.
- Despliegue en hardware de borde con vLLM: la versión INT4 W4A16 de 21 GB permite servir el modelo con un script incluido (`serve_vllm.sh`) y validarlo con 24 líneas fijas de visitante y tres intentos cada una (`check_model.py`).
- Base para otros personajes robóticos: el adaptador LoRA y los ficheros de prompt son reutilizables como plantilla para crear asistentes con formato de salida estructurado y control de acciones, partiendo de Qwen3.6-35B-A3B.

## Benchmarks y rendimiento

| Prueba | Base sin entrenar | aiwa_ces_r1 |
|---|---|---|
| Sondas de comportamiento (59 líneas × 3 intentos: acciones, rechazos, coches derivados a personal, Brio, hechos, cámara, idioma, adivinanzas, memoria) | 150 / 177 | 161 / 177 |
| Conversaciones de validación (6 grabadas + 20 sintéticas, 446 respuestas): respuestas con error de formato o idioma | 50 | 16 |
| … etiquetas extra o mal colocadas / acotaciones escénicas | 15 / 4 | 2 / 0 |
| … ofertas de chistes no solicitadas | 33 | 29 |
| Juez ciego (Qwen3.8-27B) sobre turnos de validación, este modelo frente a la base | — | 107 : 114 (aproximadamente iguales) |
| GSM8K 100 (test), con la voz de Aiwa, inglés / chino | 87 / 85 | 89 / 85 |
| GSM8K (datos adicionales) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: la versión INT4 W4A16 ocupa 21 GB en disco, por lo que se necesita al menos esa cantidad de VRAM más margen para el contexto (el prompt de sistema ronda los 9.100 tokens y se reenvía la conversación completa cada turno).
- GPU recomendadas: A100 de 40 GB o 80 GB, H100, L40S de 48 GB; una RTX 4090 de 24 GB puede quedar muy justa por el contexto y la caché KV, aunque en principio el peso de 21 GB cabría.
- Cabe en GPU de consumo: posible en RTX 4090 de 24 GB con contexto corto y cuantización INT4; en tarjetas de 16 GB no es viable con esta cuantización.
- Opciones de despliegue: vLLM con el formato compressed-tensors (script `serve_vllm.sh` incluido); el adaptador LoRA requiere la base en bf16 (unos 70 GB) y puede servirse con vLLM o TGI. No se documenta soporte para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| aiwa_ces_r1 | ~35B totales (MoE, ~3B activos) | no disponible | Apache 2.0 | Hugging Face (jhlyu/aiwa_ces_r1) | Ajuste LoRA especializado en robot de feria, INT4 W4A16 |
| Qwen3.6-35B-A3B (base) | ~35B totales (MoE, ~3B activos) | no disponible | Apache 2.0 | Hugging Face (Qwen) | Modelo generalista multilingüe con visión; sin formato de robot |
| jhlyu/aiwa_r8_int4 | derivado de la misma base | no disponible | Apache 2.0 | Hugging Face (jhlyu) | Versión anterior para showroom de automóviles, con otro prompt y router |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: solo funciona correctamente con el prompt de sistema construido por `prompt_files/aiwa_prompt.py` (unas 9.100 tokens con reglas, hechos y bancos de contenido); fuera de ese contexto su comportamiento se degrada.
- El formato de salida es rígido y el runtime del robot lo analiza literalmente; cualquier etiqueta extra, mal colocada o acotación escénica puede romper la interpretación.
- Solo admite inglés y chino; no se ha entrenado para otros idiomas.
- No se entrenaron respuestas a fotografías: el modelo decide mirar con la cámara, pero no describe ni interpreta imágenes en este ajuste.
- Riesgo de alucinación en hechos y respuestas factuales fuera de los bancos curados; los datos de GSM8K y Chinese SimpleQA se filtraron por corrección, pero el modelo no garantiza exactitud general.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con conversaciones simuladas de visitantes del CES, puede reflejar estilos y suposiciones de ese guion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B y de los datos sintéticos generados por un modelo profesor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La cuantización data-free (RTN) puede degradar ligeramente la calidad frente a la base en bf16 con el LoRA; se recomienda validar con `check_model.py` antes de desplegar.
- El modelo se creó en diciembre de 2026 y depende de una base (Qwen3.6-35B-A3B) cuya disponibilidad y mantenimiento a largo plazo no se detallan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jhlyu/aiwa_ces_r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Versión anterior para showroom de automóviles: https://huggingface.co/jhlyu/aiwa_r8_int4
