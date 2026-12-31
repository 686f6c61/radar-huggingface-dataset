# hsng95/Qwen4-35B-A3B-Korean-Fix-Lumen-4bit

## Resumen

Qwen4-35B-A3B-Korean-Fix-Lumen-4bit es una conversión a 4 bits del modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos) realizada por el usuario hsng95 para Lumen, un servidor local de modelos para Mac con Apple silicon. Parte del checkpoint Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16, que a su vez fusiona dos adaptadores LoRA sobre los pesos originales de Qwen para corregir la fuga de caracteres chinos en respuestas en coreano.

El problema que resuelve es concreto: el modelo base mezcla hanja y chino en respuestas en coreano. Según las mediciones del autor, los caracteres chinos en respuestas en coreano pasan de 30 de 48 casos a 0 de 48 con el razonamiento desactivado, y de 17 de 24 a 0 de 24 con el razonamiento activado. El modelo es multimodal (texto e imagen) y está orientado a inferencia local en Apple silicon mediante el formato y el layout de tensores propios de Lumen.

Es relevante porque demuestra un flujo completo de corrección lingüística vía LoRA más cuantización de 4 bits para ejecución local en hardware de consumo, con un modelo MoE de 35B en un repo de 32,1 GB. No es una versión oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, variante qwen4_moe; torre de visión en BF16 |
| Parametros totales | 35.000 millones (denominación 35B-A3B; recuento sin verificar) |
| Parametros activos | 3.000 millones (denominación A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con group size 64 en pesos de texto; gates de cada capa en 8-bit; torre de imagen en BF16 sin cambios |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (vision.safetensors para la torre de imagen), layout de tensores específico de Lumen |

## Arquitectura y entrenamiento

El modelo es una cuantización de un merge de adaptadores, no un entrenamiento desde cero. El proceso documentado es: Bibek fusionó dos LoRA en los pesos originales de Qwen/Qwen4-35B-A3B, concretamente Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA sobre las capas de atención y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA sobre la cabeza de salida. Después, hsng95 convirtió la revisión `0a46007d` de ese merge con el script `scripts/convert_qwen4.py` del repositorio lumen-rs.

Los cambios de la conversión son mecánicos: pesos de texto en 4-bit affine con group size 64, gates de cada capa en 8-bit, matrices de expertos fusionadas separadas en dos, tensores renombrados al esquema de Lumen, torre de imagen mantenida en BF16 como `vision.safetensors` y cabeza de draft excluida. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original ni en los adaptadores.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento opcional: desactivado por defecto, se activa con parámetros como `"reasoning_effort": "high"`.
- Comprensión de imágenes (image-text-to-text), desactivada por defecto y habilitada con `LUMEN_VISION=1`, con un coste de 0,9 GB adicionales de memoria.
- Corrección de la fuga de hanja en respuestas en coreano, objeto principal de los adaptadores.
- Ejecución local en Apple silicon mediante Lumen 0.25.0 o superior.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni vídeo.

## Casos de uso

- Asistente conversacional en coreano en local: el modelo responde en coreano sin mezclar caracteres chinos en preguntas generales, lo que lo hace apto para interfaces de chat de uso personal o interno en un Mac con Apple silicon.
- Corrección de estilo lingüístico en coreano: uso como base para reescritura o revisión de textos en coreano donde la pureza del idioma importa, evitando la inserción espuria de hanja.
- Análisis de imágenes con texto en coreano: consultas sobre capturas, documentos escaneados o fotografías con preguntas en coreano, activando la torre de visión con `LUMEN_VISION=1`.
- Prototipado de producto de IA en local sin nube: validación de flujos de preguntas y respuestas con modelo de 35B MoE sin depender de APIs externas ni de GPU dedicada.
- Evaluación de técnicas de corrección lingüística vía LoRA: el repo documenta qué archivos de pesos cambiaron los adaptadores, útil como caso de estudio reproducible de fusionado de adaptadores y cuantización.
- Investigación en cuantización de MoE para Apple silicon: el desglose de memoria por expertos (18,1 GB completos frente a 4,6 GB mínimos y lectura desde SSD) permite estudiar el equilibrio entre throughput y memoria en hardware unificado.
- Soporte de doble idioma coreano-inglés en un servidor local: el modelo maneja ambos idiomas, aunque con la caveat de intrusión de palabras en inglés con el razonamiento activado.

## Benchmarks y rendimiento

| Prueba | 4-bit plano | Este modelo |
|---|---|---|
| Respuestas en coreano con caracteres chinos, razonamiento desactivado | 30 de 48 | 0 de 48 |
| Respuestas en coreano con caracteres chinos, razonamiento activado | 17 de 24 | 0 de 24 |
| Respuestas en coreano con texto extranjero, razonamiento desactivado | 37 de 48 | 2 de 48 |
| Respuestas en coreano con texto extranjero, razonamiento activado | 20 de 24 | 6 de 24 |
| Preguntas de historia y cultura, caracteres chinos en el texto | 16 de 24 | 2 de 24 |
| Preguntas de historia y cultura, caracteres chinos entre paréntesis | 21 de 24 | 16 de 24 |
| KMMLU, 180 preguntas | 106 aciertos | 111 aciertos |
| Decode, 6 GB de expertos en memoria | 40,0 tok/s | 39,5 tok/s |

La diferencia en KMMLU es demasiado pequeña para concluir superioridad, según el propio autor.

| Expertos en memoria | Decode |
|---|---|
| Todos (18,1 GB) | 71 a 73 tok/s |
| 12 GB | 42 a 43 tok/s |
| 8 GB | sobre 34 tok/s |
| 4,6 GB | sobre 24,5 tok/s |

Medido en un Mac M3 Max con 36 GB de memoria unificada.

## Requisitos de hardware

- Inferencia local en Mac con Apple silicon (probado en un M3 Max con 36 GB); no se ha probado en Mac más pequeños.
- Espacio en disco: 33 GB libres (repo de 32,1 GB).
- Memoria total estimada: unos 2,4 GB adicionales sobre la cifra de expertos en memoria para prompts cortos y unos 5,4 GB más para prompts de 8.000 tokens.
- Requiere Lumen 0.25.0 o superior y macOS 14 o superior; se puede ejecutar la app o solo el servidor con `lumen-server` y la variable `MODEL_ID`.
- Con memoria suficiente, Lumen mantiene los 18,1 GB de expertos completos en memoria; con menos, conserva una parte y lee el resto del SSD bajo demanda.
- Activación de visión: 0,9 GB adicionales de memoria con `LUMEN_VISION=1`.
- No hay datos de requisitos ni rendimiento en GPU NVIDIA; el layout de tensores es propio de Lumen y no se ha probado con mlx-lm ni otras herramientas.
- Chips con menos ancho de banda de memoria o SSD más lentos son más lentos; no se proporcionan cifras concretas para esos casos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-Fix-Lumen-4bit (este) | 35B totales, 3B activos | no disponible | texto e imagen | Apache 2.0 | Lumen en Apple silicon |
| Qwen4-35B-A3B-Lumen-4bit | 35B totales, 3B activos | no disponible | texto e imagen | Apache 2.0 | Lumen en Apple silicon |
| Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16 | 35B totales, 3B activos | no disponible | texto e imagen | Apache 2.0 | safetensors BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | texto e imagen | Apache 2.0 | repositorio oficial |

Frente al 4-bit plano, este modelo reduce la contaminación de caracteres chinos en coreano de forma marcada con la misma velocidad de decodificación (40,0 frente a 39,5 tok/s). Frente al checkpoint BF16 del que deriva, ocupa 32,1 GB en lugar de pesos en BF16. No se dispone de cifras de contexto ni de benchmarks comparativos con otros modelos MoE de 35B.

## Limitaciones y advertencias

- Los caracteres chinos siguen apareciendo cuando se piden explícitamente y entre paréntesis tras términos coreanos de historia, derecho o filosofía; esas formas entre paréntesis pueden ser incorrectas (16 de 24 en las pruebas).
- Con el razonamiento activado, en 6 de 24 respuestas siguen apareciendo palabras en inglés.
- No soporta vídeo.
- No se han probado sesiones largas de agente ni idiomas distintos del coreano.
- Una respuesta muestreada puede entrar en un bucle infinito de una palabra o carácter; Lumen 0.25.0 y posteriores corta ese comportamiento.
- No es una versión oficial de Qwen; el modelo tiene un layout de tensores propio de Lumen y no se ha probado con mlx-lm ni otras herramientas.
- Licencia Apache 2.0, con atribución a Qwen, Baguvics, LPFchan y Bibek; conviene revisar tambien Baguvics-LICENSE.
- No hay datos de longitud de contexto máxima ni de comportamiento en producción más allá de lo medido por el autor.

## Enlaces

- https://huggingface.co/hsng95/Qwen4-35B-A3B-Korean-Fix-Lumen-4bit
- https://huggingface.co/Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16
- https://huggingface.co/Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16/tree/0a46007de508961055d7d53bf6296dfe11667c8c
- https://huggingface.co/hsng95/Qwen4-35B-A3B-Lumen-4bit
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- https://github.com/rabbitson87/lumen-rs
- https://github.com/rabbitson87/lumen-rs/releases/latest
- https://github.com/rabbitson87/lumen-rs/blob/main/scripts/convert_qwen4.py
