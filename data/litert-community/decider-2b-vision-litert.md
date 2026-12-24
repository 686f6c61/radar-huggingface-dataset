# litert-community/decider-2b-vision-LiteRT

## Resumen

decider-2b-vision-LiteRT es una conversión a formato LiteRT-LM de `Mapika/decider-2b-vision`, un modelo de decisión multimodal de 2.000 millones de parámetros que, a partir de una imagen y de preguntas con opciones etiquetadas, devuelve una probabilidad para cada opción en lugar de generar texto libre. El desarrollador original es Mapika; esta versión la publica la comunidad `litert-community` como conversión de terceros (revisión `863e290863655f1d6b69324d77d09ac972d21609`) y solo cambia el formato de los pesos.

El modelo deriva de Qwen3.5-2B, un modelo de visión-lenguaje que incorpora los pesos de texto decider-2b v5. Su arquitectura es híbrida: el decodificador tiene 24 capas, de las cuales 18 son gated-delta (atención lineal) y 6 de atención completa, mientras que el codificador visual cuenta con 24 bloques y un merger 2×2 que comprime una imagen de 256×256 en 64 tokens. Está disponible en tres variantes de cuantización (fp16, fp16-int8vocab e int8) orientadas a escritorio y móvil.

Su relevancia radica en el caso de uso: sustituir la generación de texto por un cálculo de probabilidades sobre opciones discretas, con salida estructurada y determinista. Es útil en entornos de agentes, videojuegos o control donde la decisión debe ser un valor de confianza numérico y no un texto que después haya que parsear. La versión int8 se ha probado en LiteRT-LM 0.17.1 sobre Mac (CPU y GPU) y en LiteRT-LM v0.16.0 sobre un Galaxy S26 (CPU y GPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (18 capas gated-delta linear-attention + 6 capas de atención completa) con codificador visual de 24 bloques y merger 2×2 |
| Parametros totales | 2 B (modelo base Qwen3.5-2B con pesos de texto decider-2b v5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (caché de 4.096 tokens configurada en los archivos LiteRT-LM) |
| Tipos de cuantizacion | fp16; fp16 con vocabulario int8 (fp16-int8vocab); int8 dinámico (variante int8) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm); tres archivos: fp16 (5,51 GB), fp16-int8vocab (4,50 GB), int8 (3,17 GB) |

## Arquitectura y entrenamiento

El decodificador tiene 24 capas: 18 de atención lineal gated-delta y 6 de atención completa, una combinación híbrida que busca reducir el coste de atención en contextos largos. El codificador visual dispone de 24 bloques con un merger 2×2, de modo que una imagen de 256×256 se tokeniza en 64 tokens. El modelo incorpora los pesos de texto del checkpoint decider-2b v5 sobre Qwen3.5-2B.

En lugar de generar texto, el modelo lee los logits de las letras en un único slot de respuesta por pregunta y los convierte en probabilidades sobre las opciones. No produce texto de respuesta. Este repositorio es una conversión de formato: el entrenamiento, los resultados y las limitaciones originales se encuentran en la tarjeta del modelo upstream (`Mapika/decider-2b-vision`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en esta model card.

## Capacidades

- Decisión multimodal a partir de una imagen y preguntas con opciones etiquetadas, devolviendo una probabilidad por opción en lugar de texto.
- Salida estructurada (probabilidades por opción y opción ganadora con su confianza).
- Comprensión de escenas visuales: el encoder procesa imágenes de 256×256 y las convierte en 64 tokens.
- Soporte de múltiples preguntas por petición (cada una con su conjunto de opciones).
- Preguntas tipo opción múltiple en inglés (idioma soportado: en).
- No genera texto libre ni soporta tool calling ni razonamiento multi-paso en el sentido habitual; su interfaz es la lectura de logits sobre opciones.
- Compatible con LiteRT-LM en escritorio (CPU/GPU) y móvil (CPU/GPU).

## Casos de uso

- Control de agentes en videojuegos: dada una captura del estado del entorno (por ejemplo, una pantalla de Pong), el modelo devuelve la probabilidad de cada acción (mover pala arriba, abajo, quedarse). En la imagen publicada `game_pong_atari_up` asigna 0.99986 a "move paddle up".
- Automatización de decisiones en robótica o domótica visual: el modelo puede puntuar opciones discretas (ir, detenerse, girar) a partir de una imagen de cámara y convertirlas en la acción del bucle de control.
- Sistemas de recomendación basados en imagen: puntuar opciones etiquetadas (categorías, etiquetas de producto) como probabilidades para integrarlas en un ranking.
- Automatización de pruebas de selección de opciones en interfaces: dado un elemento visual (por ejemplo, un botón o estado), obtener la probabilidad de cada acción candidata para aserciones automatizadas.
- Evaluación de políticas de decisión en entornos simulados: al devolver distribución de probabilidad, permite comparar políticas y umbrales de confianza sin parsear texto generado.
- Integración en flujos de agentes con salida estructurada: en lugar de forzar a un LLM a generar JSON, el modelo devuelve directamente las probabilidades y se puede encajar en un router de decisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card únicamente proporciona datos de fidelidad de la cuantización frente al modelo upstream en fp32:

| Variante | Fidelidad frente a upstream | Notas |
|---|---|---|
| fp16 | Empata a cinco cifras con el fp32 en las filas publicadas (petición Pong) | No apta para móviles: XNNPACK expande los pesos a 7,5 GB |
| fp16-int8vocab | Probabilidades dentro de 0,0085 del upstream; 52/53 en GPU Metal (max |Δp| 0,032, p95 0,011) | Memoria GPU Mac de pico 7,0 GB frente a 15,6 GB en fp16 |
| int8 | CPU: 51/53 con max |Δp| 0,429, p95 0,164; GPU Mac: 52/53 con max |Δp| 0,032; en Galaxy S26 el primer token coincidió con la letra del upstream en 6/6 filas en ambos backends | En CPU las probabilidades dependen del troceado del prompt: max |Δp| 0,233 con un único chunk rellenado |

## Requisitos de hardware

- VRAM/memoria estimada: en fp16 los pesos ocupan 5.509.356.416 B; en fp16-int8vocab, 4.498.210.816 B; en int8, 3.171.155.968 B. La caché de CPU de LiteRT-LM para el decodificador ocupa 7.540.052.280 B (fp16), 6.016.360.768 B (fp16-int8vocab) o 1.896.902.288 B (int8), más 1.312.687.576 B para el encoder y el adaptador.
- GPU recomendadas: no se especifican modelos concretos. Se ha probado con éxito en Apple M4 Max (CPU y GPU) y en Galaxy S26 (int8, CPU y GPU).
- Cabe en GPU de consumo: la variante fp16-int8vocab usa 7,0 GB de RSS de pico en GPU de Mac (frente a 15,6 GB en fp16), lo que la hace apta para GPU de escritorio con al menos 8 GB. La variante fp16 no se recomienda en móvil (XNNPACK expande a 7,5 GB).
- Opciones de despliegue: LiteRT-LM 0.17.1 en Mac (CPU/GPU) y LiteRT-LM v0.16.0 en Galaxy S26; el script de lectura de referencia requiere `ai-edge-litert==2.2.0`, `numpy`, `Pillow` y `tokenizers<1` (sin PyTorch ni Transformers).
- Latencia y throughput: no disponibles. La model card indica únicamente que el primer token coincidió con la letra del upstream en 6/6 filas en el Galaxy S26 y avisa de que el backend GPU acumula una caché de programa de 270.663.680 B por creación de motor (821.634.912 B tras tres) más 508.563.920 B de caché de pesos para la cabeza int8 de la variante fp16-int8vocab.

## Comparativa con modelos similares

No se han encontrado modelos comparables directos en la información proporcionada (mismo tamaño y tarea de decisión multimodal con salida de probabilidades por opción). Como referencia de la familia:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decider-2b-vision-LiteRT | 2 B | 4.096 tokens | LiteRT-LM (.litertlm) | Apache 2.0 | Hugging Face (litert-community) |
| Mapika/decider-2b-vision (upstream) | 2 B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (según esta ficha) | Hugging Face |
| Qwen/Qwen3.5-2B-Base | 2 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación inherente a un modelo de visión-lenguaje; la salida es una distribución de probabilidad, no una verificación de la decisión.
- Solo soporta inglés como idioma.
- El contexto está limitado a 4.096 tokens y la imagen de entrada a 256×256 (64 tokens tras el merger 2×2).
- En la variante int8 ejecutada en CPU, las probabilidades varían según el troceado del prompt en chunks (max |Δp| 0,233 con un único chunk rellenado) y difieren más del upstream (max |Δp| 0,429). Para la probabilidad exacta en producción se recomienda GPU o la variante fp16-int8vocab.
- La variante fp16 no es apta para móviles (XNNPACK expande los pesos a 7,5 GB) y no se probó en Galaxy S26.
- La variante fp16-int8vocab no cupo en la GPU del Galaxy S26.
- En el teléfono no se pudieron medir probabilidades porque el runtime solo devuelve texto; la validación se limitó al primer token.
- Licencia Apache 2.0, sin restricciones conocidas de uso comercial en la información disponible; se recomienda revisar la tarjeta del modelo upstream para condiciones adicionales.
- Este repositorio es una conversión de terceros; el autor original no la mantiene y solo cambia el formato de los archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/decider-2b-vision-LiteRT
- Modelo base (upstream): https://huggingface.co/Mapika/decider-2b-vision
- Modelo base de texto: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Checksums de archivos: https://huggingface.co/litert-community/decider-2b-vision-LiteRT/blob/main/SHA256SUMS
