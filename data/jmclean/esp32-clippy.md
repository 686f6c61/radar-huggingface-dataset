# jmclean/esp32-clippy

## Resumen
ESP32 Clippy es un modelo de lenguaje decoder-only de 6,2 millones de parámetros (2,5 millones en el núcleo) desarrollado por Justin McLean (usuario jmclean en Hugging Face). Su propósito es encarnar a un personaje: un clip de papel de oficina caricaturesco y demasiado entusiasta que malinterpreta lo que el usuario está haciendo y ofrece ayuda que nadie ha pedido. No es un asistente útil, sino una pieza de demostración técnica y lúdica.

El modelo está diseñado específicamente para ejecutarse en un microcontrolador ESP32-S3, concretamente en una placa M5Stack CoreS3 con 8 MB de PSRAM, con pesos cuantizados a 4 bits y un tamaño de 3,2 MB. Usa una arquitectura transformer de 6 capas, anchura 128, 4 cabezas de atención, embeddings por capa y un vocabulario de 4.096 tokens BPE a nivel de byte; el contexto es de 256 tokens y la salida se genera a unos 14 tokens por segundo en el dispositivo.

Es relevante como ejemplo de inferencia en el borde (edge) llevada al extremo: un transformer funcional entrenado para ser intencionadamente poco útil y desplegado en hardware con recursos mínimos. Entrenado primero con TinyStories y después ajustado con 25.424 intercambios generados sintéticamente, muestra que es posible ejecutar generación de texto con un personaje consistente en un microcontrolador con 8 MB de RAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings por capa (per-layer embeddings) |
| Parámetros totales | 6,2 millones (2,5 M en el núcleo, 3,1 M en la tabla de embeddings por capa) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | Int4 (pesos a 4 bits) |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | `model.bin` (binario propietario para el runtime esp32-ai) y `tokenizer.json` |

Especificaciones adicionales de la arquitectura: 6 capas transformer, anchura 128, 4 cabezas de atención, feed-forward SwiGLU de anchura 785, posiciones mediante RoPE, embeddings por capa de anchura 128 y vocabulario de 4.096 tokens BPE a nivel de byte aprendido sobre TinyStories.

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only con 6 capas, anchura 128, 4 cabezas de atención, SwiGLU de anchura 785 y RoPE para las posiciones. La innovación técnica principal es el uso de embeddings por capa (per-layer embeddings) de anchura 128, una tabla de 3,1 millones de parámetros que complementa el núcleo de 2,5 millones. El tokenizador es un BPE a nivel de byte de 4.096 tokens entrenado sobre TinyStories. El objetivo de entrenamiento es cross-entropy de predicción del siguiente token.

El entrenamiento se realizó en dos fases. Primero, desde pesos aleatorios, se entrenó sobre TinyStories durante 12.000 pasos (lote de 32 × 256 tokens, 98 millones de tokens; AdamW, tasa de aprendizaje 1e-3 con 200 pasos de warmup y decaimiento coseno), lo que requirió unas 3 horas en un Apple M3 MacBook con PyTorch y MPS. Después se ajustó fino sobre 25.424 intercambios (línea y respuesta, 25.408 distintos) cubriendo 111 temas cotidianos y generados por Claude siguiendo una descripción del personaje; los intercambios se limitan a una o dos frases y como máximo 35 palabras. El fine-tuning duró 2.000 pasos (lote de 16 × 256, tasa de aprendizaje 3e-4 con 100 pasos de warmup) y unos 5 minutos. Los últimos 300 pasos son de entrenamiento consciente de cuantización (quantisation-aware): en forward y backward se usan los pesos redondeados a 4 bits tal como estarán en el dispositivo, mientras que las actualizaciones van a los pesos en precisión completa.

## Capacidades
- Generación de texto en inglés siguiendo el formato `User: <línea>` y `Clippy:` en la línea siguiente, devolviendo una respuesta que termina en salto de línea o en el token de fin de texto.
- Interpretación del personaje: respuestas breves (una o dos frases, máximo 35 palabras) que malinterpretan la tarea del usuario y ofrecen ayuda no solicitada.
- Ejecución en hardware embebido: inferencia en ESP32-S3 con 8 MB de PSRAM y pesos a 4 bits.
- Inferencia en navegador a través de la demo en Hugging Face Spaces.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Multilingüe: no; solo inglés.
- Capacidades especiales: etiquetas de chat simbólicas (`User:`, `Clippy:`) y ajuste de muestreo recomendado (temperatura 0,4, top-k 40 y tres penalizaciones sobre la puntuación antes de muestrear).

## Casos de uso
- Demostraciones de inferencia en el borde: desplegar el modelo en una placa M5Stack CoreS3 para mostrar generación de texto completa, con tokenizador y pesos a 4 bits, en un microcontrolador. Adecuado por su tamaño de 3,2 MB y su ritmo de 14 tokens por segundo.
- Educación sobre cuantización y despliegue embebido: el modelo ilustra entrenamiento consciente de cuantización (últimos 300 pasos), uso de PSRAM y presupuesto de memoria en 8 MB, sirviendo como material didáctico para entender los límites reales de la inferencia local.
- Pruebas de concepto de personajes conversacionales: por su composición de personalidad y su formato fijo `User:`/`Clippy:`, permite validar cómo ajustar un personaje coherente con poco más de 25.000 ejemplos sintéticos.
- Experimentación con embeddings por capa: la tabla de 3,1 millones de parámetros frente a un núcleo de 2,5 millones da un caso concreto de cómo una arquitectura alternativa modifica el equilibrio de parámetros entre núcleo y embeddings.
- Juguetes interactivos y exposiciones: la falta de utilidad del personaje encaja con instalaciones lúdicas o demostraciones de museo o feria, donde la gracia está en la respuesta incorrecta y no en la precisión.
- Evaluación de calidad de respuestas generadas: las métricas publicadas (40-44 % de respuestas que reutilizan una palabra de la entrada, 4-9 % que ofrecen una carta no pedida, 6 % con palabras fuera del entrenamiento) permiten usar el modelo como referencia de métricas negativas en investigación sobre generación controlada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la documentación. Los datos disponibles son de pérdida y métricas cualitativas.

| Métrica | Valor | Contexto |
|---|---|---|
| Pérdida en validación (intercambios) | 2,17 | Perplejidad 8,8 |
| Pérdida en TinyStories (antes del fine-tuning) | 1,97 | Perplejidad 7,1 |
| Respuestas que reutilizan una palabra de la entrada | 40-44 % | 200 líneas retenidas, dos semillas, ajustes del dispositivo |
| Respuestas que ofrecen una carta no pedida | 4-9 % | Mismo conjunto |
| Respuestas con repetición de frase | 1-2 % | Mismo conjunto |
| Respuestas con palabras no vistas en el entrenamiento | 6 % | Mismo conjunto |
| Respuestas que empiezan por "It looks like" | ~43 % | Frase característica del personaje |
| Tokens generados por segundo en dispositivo | ~14 | ESP32-S3, pesos int4 |
| Tiempo por respuesta en dispositivo | ~3,6 s | Incluye la lectura de la línea |

## Requisitos de hardware
- VRAM estimada: mínimo, por su tamaño; en disco ocupa 3,2 MB a 4 bits.
- GPU recomendadas: no aplica; el objetivo es ESP32-S3 (M5Stack CoreS3 con 8 MB de PSRAM). Cualquier GPU puede ejecutarlo, pero su diseño no la requiere.
- Cabe en GPU de consumo: sí, con enorme margen, incluso en CPU y GPU integradas; sin embargo, la referencia es el microcontrolador.
- Opciones de despliegue: runtime `esp32-ai` en el dispositivo (fork de `justinmclean/esp32-ai` sobre `slvDev/esp32-ai`) y demo en navegador en Hugging Face Spaces. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: unos 14 tokens por segundo y unos 3,6 segundos por respuesta en el dispositivo.
- Entrenamiento: Apple M3 MacBook con PyTorch/MPS; ~3 horas para el preentrenamiento en TinyStories y ~5 minutos para el fine-tuning.

## Comparativa con modelos similares
No se han indicado modelos comparables de la misma categoría en la documentación. Como referencia cualitativa frente a modelos de texto en el borde:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ESP32 Clippy | 6,2 M | 256 tokens | MIT | Hugging Face, GitHub, demo en Spaces |
| Modelos alternativos de microcontrolador | No disponible | No disponible | No disponible | No disponible |

No hay datos públicos en la información proporcionada para comparar con modelos de generación de texto de tamaño reducido, como los de la familia TinyStories, en parámetros, contexto o rendimiento.

## Limitaciones y advertencias
- Las respuestas están diseñadas para ser malas y a menudo no tienen sentido; no es apto para tareas que exijan respuestas correctas ni ayuda real.
- Sesgo y artefactos del personaje: around el 43 % de las respuestas empiezan por "It looks like"; aparecen repeticiones de frases (1-2 %), ofertas de cartas no pedidas (4-9 %) y palabras fuera del vocabulario de entrenamiento (6 %).
- Límite de longitud de entrada: el entrenamiento cubrió líneas de hasta 78 caracteres; entradas más largas quedan fuera de la distribución vista.
- Solo inglés; no se ha declarado soporte de otros idiomas.
- Riesgo de alucinación y texto incoherente inherente al personaje y al tamaño extremadamente reducido del modelo.
- Licencia MIT: permite uso comercial y modificación, pero debe conservarse el aviso de copyright y la licencia; aun así, el modelo no está pensado para producción atendiendo a sus métricas de utilidad.
- El formato de pesos (`model.bin`) es específico del runtime `esp32-ai`; no se garantiza su carga directa en frameworks estándar sin conversión.
- Los intercambios de entrenamiento fueron generados por Claude y filtrados para evitar blasfemias, crueldad, personas reales, marcas o política; conviene revisar sesgos residuales del corpus sintético.

## Enlaces
- Hugging Face: https://huggingface.co/jmclean/esp32-clippy
- Demo en Spaces: https://huggingface.co/spaces/jmclean/esp32-clippy-demo
- Repositorio del proyecto: https://github.com/justinmclean/esp32-clippy
- Código de inferencia: https://github.com/justinmclean/esp32-ai
- Fork original del runtime: https://github.com/slvDev/esp32-ai
