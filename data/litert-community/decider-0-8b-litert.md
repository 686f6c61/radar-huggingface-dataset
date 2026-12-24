# litert-community/decider-0.8b-LiteRT

## Resumen
decider-0.8b-LiteRT es una conversión a LiteRT-LM del modelo Mapika/decider-0.8b, un modelo de decisión tipada derivado de Qwen/Qwen3.5-0.8B-Base y publicado por litert-community. Su función no es generar texto, sino resolver decisiones estructuradas en una sola pasada: elección entre 2 y 255 opciones, puntuación en 2 a 10 niveles y probabilidad binaria de sí. Devuelve distribuciones de probabilidad calibradas sobre las opciones en lugar de respuestas en lenguaje natural.

El modelo está pensado para ejecutarse localmente en CPU y GPU móviles mediante LiteRT-LM (versión mínima 0.15; operación verificada en 0.17.1) y sigue el formato de petición `/v1/systemone` del paquete decider, compatible con el wire format de TypeSafe Jev. Se distribuye en dos variantes: FP16 (1,63 GB) para máxima fidelidad probabilística en CPU/escritorio, y dynamic-int8 (963 MB) para dispositivos Android y GPU Metal.

Con 0,8B parámetros y una arquitectura híbrida de 18 capas de atención lineal y 6 de atención completa, ofrece un contexto máximo de 4096 tokens por fila renderizada. Es relevante ahora porque demuestra que es viable llevar modelos de decisión estructurada con probabilidades calibradas a dispositivos de borde sin sacrificar exactitud (la variante FP16 reproduce al oráculo fp32 con un error máximo absoluto de 6,6e-06).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer con 18 capas de atención lineal (gated DeltaNet) y 6 capas de atención completa |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens máximo por fila renderizada |
| Tipos de cuantizacion | FP16 (casting de pesos FC y embeddings) y dynamic-int8 (pesos FC int8 + embedding int8 channelwise; convoluciones y delta rule en float en ambas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (.litertlm) |
| Tamano de ficheros | FP16: 1.625.055.920 bytes; int8: 963.280.896 bytes |
| Plantilla de prompt | Identidad, sin token de inicio, stop token 248044 |
| Tokens de parada | 248044 |
| Metadatos | ExecutorMetadata para 48 buffers de estado, preferencia de activaciones fp32 |

## Arquitectura y entrenamiento
El modelo es una exportación a LiteRT-LM de Mapika/decider-0.8b, que a su vez parte de Qwen/Qwen3.5-0.8B-Base. La arquitectura de texto es híbrida: 18 capas de atención lineal de tipo gated DeltaNet combinadas con 6 capas de atención completa. En concreto, las decisiones se resuelven con filas independientes, prefill fragmentado de ajuste exacto y una decodificación final por fila; una pregunta de tipo score se expande en una fila de sí/no por cada nivel.

Los detalles de composición del dataset de entrenamiento, número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada; proviene del modelo base de Qwen y del ajuste posterior realizado por Mapika. La conversión a LiteRT mantiene las convoluciones y la delta rule en precisión float, cuantizando solo las capas completamente conectadas y los embeddings. El modelo incluye metadata de executor para 48 buffers de estado, requisito para el binding generalizado de estado híbrido en LiteRT-LM. Requiere LiteRT-LM ≥0.15; la operación de describe y engine se verificó en la versión 0.17.1 y el lector del grafo de referencia usa ai-edge-litert 2.2.0.

## Capacidades
- Decisiones tipadas en una sola pasada: choice (de 2 a 255 opciones), score (de 2 a 10 niveles) y noul (probabilidad binaria de sí).
- Devuelve probabilidades calibradas sobre las opciones, no texto generativo.
- Soporte de salida estructurada compatible con el formato de petición TypeSafe Jev / `/v1/systemone`.
- Procesamiento de estado más preguntas tipadas, apto para enrutamiento y clasificación.
- No genera respuestas de texto libre ni razonamiento multi-paso abierto.
- Capacidades multilingües limitadas al inglés (en).
- Ejecución en CPU y en GPU móviles/escritorio vía LiteRT-LM (Metal, Android).

## Casos de uso
- Enrutamiento de tickets de soporte: el modelo recibe el estado del ticket y decide qué departamento debe gestionarlo, con probabilidades por opción. El ejemplo oficial resuelve un ticket de cargo duplicado con 0.9996 de probabilidad de enrutamiento a billing y 0.9611 a solicitud de reembolso.
- Detección de intención en formularios: clasificar solicitudes de reembolso o devolución como preguntas binarias (noul) con umbral de decisión calibrado.
- Puntuación de gravedad o satisfacción: usar el modo score para estimar niveles del 1 al 10, por ejemplo el grado de frustración de un cliente, expandiendo cada nivel en una fila de sí/no.
- Clasificación de alta cardinalidad: el modo choice admite hasta 255 opciones, útil para categorización de productos, taxonomías o etiquetado de moderación.
- Prefiltrado en pipelines de agentes: decidir si una petición necesita una herramienta o una respuesta generativa, reduciendo coste antes de invocar un LLM grande.
- Clasificación en dispositivos Android: la variante int8 se ejecuta en CPU Android y GPU Metal/Mali, apropiada para triaje local de notificaciones o mensajes sin conexión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Lo que se publica es una medición de concordancia de conversión contra el oráculo upstream en fp32 con 40 fixtures sintéticos en inglés que generan 120 filas independientes (incluida una choice de 255 opciones):

| Fichero | Backend / esquema | Filas | Argmax idéntico | Max \|Δp\| | p95 \|Δp\| | Mediana \|Δp\| | Filas > 0.02 |
|---|---|---|---|---|---|---|---|
| fp16 | CPU / exact-fit | 120 | 120/120 | 6,62e-06 | 3,07e-06 | 1,19e-07 | 0 |
| int8 | CPU / exact-fit | 120 | 117/120 | 0,160 | 0,0679 | 0,00210 | 27 |
| int8 | CPU / un prefill con padding | 119 | 116/119 | 0,129 | 0,0709 | 0,00181 | 25 |
| int8 | Metal GPU / un prefill con padding | 119 | 118/119 | 0,0732 | 0,0250 | 0,000545 | 10 |

Estas cifras miden concordancia de conversión frente al oráculo upstream (Decider con torch fp32 en Apple M4 Max CPU, cuatro hilos), no exactitud de tarea ni calibración sobre tráfico real. La fila de 2844 tokens (G01/00, choice amplia) queda excluida de las pruebas con padding. La calibración de probabilidades en etiquetas Android no se midió; los resultados en Galaxy S26 solo verifican operación del runtime, no igualdad con las probabilidades medias en Mac.

## Requisitos de hardware
- VRAM/RAM para inferencia: el fichero FP16 ocupa aproximadamente 1,63 GB y el int8 alrededor de 963 MB; la memoria efectiva añade espacio para 48 buffers de estado y activaciones.
- GPU recomendadas: GPU Metal de Apple (verificado en Mac con ai-edge-litert 2.2.0) y GPU móviles Android como la Galaxy S26. Para servidores, no se indican GPU concretas; el backend validado en detalle es CPU con el grafo de referencia.
- Cabe en GPU de consumo: sí en Mac con GPU Metal y en móviles Android de gama alta; no hay datos específicos para RTX 4090 u otras GPU de escritorio.
- Opciones de despliegue: LiteRT-LM (requerido, ≥0.15; verificado en 0.17.1) y el CLI de referencia para CPU incluido; ai-edge-litert 2.2.0 para leer el grafo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica. Se documenta que las filas largas (por encima de un chunk, como la fila de 2844 tokens) deben enviarse a CPU porque hubo un error multi-chunk de 0,0238 en int8 GPU.
- Recomendación: usar FP16 en escritorio/CPU cuando importe la fidelidad probabilística; int8 para ejecución en Android CPU o GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decider-0.8b-LiteRT | 0,8B | 4096 tokens | Decisiones tipadas con probabilidades calibradas | Apache-2.0 | Hugging Face (LiteRT-LM) |
| Mapika/decider-0.8b | 0,8B | no disponible | Modelo upstream en fp32 (PyTorch) | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | no disponible | LLM generativo base | no disponible | Hugging Face |

Frente al upstream Mapika/decider-0.8b, esta conversión mantiene la función y la fidelidad de probabilidades en FP16 (error máximo 6,6e-06) y añade portabilidad a LiteRT-LM. Frente al modelo base generativo Qwen3.5-0.8B-Base, cambia la tarea: no produce texto libre, sino distribuciones sobre opciones, y el contexto por fila queda fijado en 4096 tokens.

## Limitaciones y advertencias
- Solo soporta inglés; no se ha documentado comportamiento en otros idiomas.
- No genera respuestas de texto; no es substituto de un LLM generativo para diálogo.
- La variante int8 pierde fidelidad probabilística: 27 de 120 filas superan 0,02 de diferencia absoluta máxima en CPU y 10 de 119 en GPU Metal. Si la calibración importa, usar FP16.
- El histograma de calibración en Android (S26) no se ha medido; solo se verificó operación.
- Las filas que exceden un chunk de prefill deben enrutarse a CPU, ya que se observó un error multi-chunk de 0,0238 en int8 GPU.
- Requiere LiteRT-LM ≥0.15; versiones inferiores no soportan el binding de estado híbrido generalizado.
- El modelo reutiliza Qwen3.5-0.8B-Base, por lo que hereda los sesgos de su corpus y puede mostrar sesgos de dominio en tareas de moderación o clasificación sensible.
- Riesgo de sobreconfianza en probabilidades cuando las preguntas son ambiguas o fuera de distribución; las cifras de concordancia son sobre fixtures sintéticos, no sobre tráfico real.
- Licencia Apache-2.0: uso comercial permitido con atribución y mantenimiento de avisos; no hay restricciones adicionales documentadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/litert-community/decider-0.8b-LiteRT
- Modelo base upstream: https://huggingface.co/Mapika/decider-0.8b
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Conversión Qwen3.5-0.8B LiteRT (referencia de receta int8): https://huggingface.co/litert-community/Qwen3.5-0.8B
- Sumas de verificación: https://huggingface.co/litert-community/decider-0.8b-LiteRT/blob/main/SHA256SUMS
- Fichero FP16: https://huggingface.co/litert-community/decider-0.8b-LiteRT/blob/main/decider-0.8b_fp16.litertlm
- Fichero int8: https://huggingface.co/litert-community/decider-0.8b-LiteRT/blob/main/decider-0.8b_int8.litertlm
