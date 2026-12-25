# mmalicki/Pico-S-Inflect

## Resumen

Pico-S-Inflect es un encoder de texto para síntesis de voz (TTS) desarrollado por mmalicki como destilación de Inflect Nano v2 (owensong). Se trata de un componente muy pequeño, de 46.496 parámetros, entrenado para predecir los estados de token de 72 dimensiones del modelo profesor antes de su proyección de prior acústico. No genera audio por sí mismo: emite únicamente hidden states que alimentan componentes separados (predictor de duración, generador acústico y vocoder).

Su relevancia radica en el tamaño extremo del checkpoint (menos de 50.000 parámetros, repo de 0.0 GB) y en la fidelidad alcanzada frente al profesor: similitud coseno media de 0,9860 en los estados de token sobre 512 frases reservadas. Está pensado para integrarse en pipelines TTS en inglés donde el coste de cómputo del encoder de texto sea crítico.

La entrada sigue el inventario de fonemas inglés y la convención de inserción de blank del modelo original, con un límite de 192 tokens (incluidos blanks) por llamada y una frase por inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder con atención delta con compuertas y bloques SwiGLU (no transformer estándar) |
| Parametros totales | 46.496 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens máximo, incluidos blanks, una frase por llamada |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors de 32 bits; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (inventario de fonemas inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (state dict de PyTorch) |

## Arquitectura y entrenamiento

El encoder parte de vectores de signo de 32 bits fijos, a los que se añaden cuatro características auxiliares (blank, espacio, puntuación y posición). Sobre esa entrada aplica un stem residual no lineal de anchura 64, seguido de un cuerpo con anchura de modelo 32 compuesto por seis bloques SwiGLU de anchura interna 48 y tres bloques de atención delta con compuertas de cuatro cabezas de 6 dimensiones cada una, con ventanas de 9, 25 y 41. La salida pasa por una layer norm y una proyección lineal a 72 canales. La implementación emplea atención enmascarada densa. El codebook fijo es un buffer adicional de 8192 floats incluido en el checkpoint.

La destilación se realizó sobre 24.000 frases individuales en inglés muestreadas de libros de Project Gutenberg (sin concatenar párrafos), con 10 a 102 caracteres, al menos tres palabras y hasta 192 tokens por ejemplo, deduplicando texto y secuencias de tokens. La validación usó 512 frases de Pride and Prejudice y el test 512 de The Adventures of Sherlock Holmes; los libros de entrenamiento cubren 15 IDs de Gutenberg. Entrenamiento con 16.000 pasos AdamW, batch 32, LR pico 0,0025, warmup de 500 pasos, decaimiento coseno y EMA. La pérdida combina error estandarizado en hidden states, distancia coseno, error temporal y supervisión de duración mediante un DP32 congelado de 12.801 parámetros; los pasos 12.001 a 16.000 añaden reconstrucción de características con un modelo acústico Tiny congelado. El mejor checkpoint, seleccionado por menor MSE acústico de validación, es el EMA del paso 16.000.

## Capacidades

- Codificación de texto inglés a estados latentes de 72 dimensiones para TTS (no genera audio).
- Fonemización mediante el frontend original de Inflect (espeakng-loader, phonemizer, num2words, Unidecode).
- Gestión del inventario de fonemas inglés y de la convención de blank, con blank ID 0 usado también como padding a la derecha.
- Inferencia por lotes con tensores de IDs de token y vector de longitudes.
- Una frase por llamada, hasta 192 tokens con blanks.
- No incluye predictor de duración, generador acústico ni vocoder; son componentes externos.
- No dispone de tool calling, razonamiento multi-paso, visión ni modo thinking.

## Casos de uso

- Síntesis de voz en tiempo real en el navegador o en dispositivos embebidos: con 46.496 parámetros, el encoder consume muy poca RAM y CPU, y puede ejecutarse junto a un vocoder ligero en entornos con recursos limitados.
- Destilación y compresión de pipelines TTS existentes: sustituye al encoder de Inflect Nano v2 manteniendo similitud coseno de 0,9860 en estados de token, reduciendo coste del frontend en producción.
- Generación por lotes de locuciones en inglés: la API admite batch con longitudes, adecuada para convertir grandes volúmenes de frases (catálogos, audiolibros, avisos) en paralelo.
- Evaluación de frontends TTS en investigación: sirve como baseline mínimo de destilación con checkpoint de referencia y protocolo de evaluación reproducible (validación y test con libros de Gutenberg fijados).
- Integración en pipelines de replicación TTS con vocoders externos (FARGAN, Tiny acoustic model): los estados de 72 dimensiones se conectan directamente al DP32 y al generador acústico originales.
- Prototipado de voces en sistemas de accesibilidad: permite construir un lector de pantalla o asistente de voz en inglés con dependencias mínimas (torch, safetensors, scipy, soundfile, phonemizer).
- Validación de entrenamientos de destilación: las métricas de acuerdo con el profesor (coseno 0,9860, error de duración 1,53 ms) permiten comparar futuros encoders mínimos contra este checkpoint.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media de token vs profesor (512 frases reservadas) | 0,9860 |
| Diferencia media absoluta de duración de token (DP32 congelado) | 1,53 ms |
| Diferencia media absoluta de frontera acumulada | 35,62 ms |
| MSE normalizado de características acústicas (duraciones del profesor) | 0,03344 |
| Errores ASR wav2vec2 base 960h (greedy CTC), Nano | 48 errores de 1.158 palabras (4,15%) |
| Errores ASR wav2vec2 base 960h (greedy CTC), Pico-S | 54 errores de 1.158 palabras (4,66%) |

Las tres primeras métricas describen el acuerdo con el profesor, no la calidad final de la voz. La comparación ASR es una comprobación pareada de sistema con DP32, Tiny y FARGAN, no una puntuación perceptiva; además, el libro de test sirvió como fuente de texto en entrenamientos posteriores de componentes aguas abajo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 46.496 parámetros y un codebook de 8192 floats el checkpoint en safetensors ocupa una fracción de megabyte, por lo que la huella es mínima.
- GPU recomendadas: no se especifica ninguna; el tamaño permite ejecución en CPU y en cualquier GPU consumer (por ejemplo, RTX 4090) sin limitación práctica, aunque esto es deducción del tamaño, no dato publicado.
- Cabe en GPU consumer: sí, de forma esperable por el número de parámetros y el presupuesto de 192 tokens.
- Opciones de despliegue: PyTorch con safetensors y el script encode.py incluido; requiere Python 3.11 y las dependencias torch, safetensors, huggingface_hub, scipy, soundfile, phonemizer, espeakng-loader, num2words y Unidecode. No se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un encoder de TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pico-S-Inflect | 46.496 | 192 tokens (una frase) | Encoder TTS inglés (destilación) | No disponible | Hugging Face (mmalicki) |
| Inflect Nano v2 (profesor) | No disponible | No disponible; modelo TTS completo en inglés | TTS inglés con frontend, DP32 y acústico | No disponible | Hugging Face (owensong) |
| Otros encoders TTS mínimos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al profesor directo, Inflect Nano v2, del cual Pico-S hereda inventario de fonemas y convención de blank aunque no se publican sus parámetros totales en la información disponible. No hay datos de terceros alternativos.

## Limitaciones y advertencias

- No es un modelo TTS completo: sin predictor de duración, generador acústico y vocoder no produce audio.
- Solo inglés, con inventario de fonemas inglés; no hay soporte multilingüe documentado.
- Límite de 192 tokens incluidos blanks y una sola frase por llamada; el blank ID 0 se comparte con el padding a la derecha, por lo que las longitudes son obligatorias.
- Licencia no disponible: no se puede asumir uso comercial libre; el autor pide revisar el código de terceros y sus avisos antes del uso.
- La inferencia descarga e importa código Python del frontend de Inflect en una revisión concreta (71d70b00c8d9f9c3ca145e024b3351d327d98c51), lo que implica dependencia de código remoto.
- Las métricas publicadas miden acuerdo con el profesor, no calidad perceptual; la comprobación ASR es parcial (128 frases) y el libro de test se usó en entrenamientos posteriores de modelos aguas abajo.
- El autor relata discrepancias de recuento de palabras en la fonemización con eSpeak, lo que puede afectar a la alineación en casos de entrada anómala.
- Checkpoint con 0 descargas y 0 likes: ecosistema de validación prácticamente inexistente.
- Riesgo de alucinación de texto no aplica (es encoder, no generador), pero sí riesgo de degradar la prosodia y la naturalidad si el downstream es diferente al del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mmalicki/Pico-S-Inflect
- Modelo profesor: https://huggingface.co/owensong/Inflect-Nano-v2
- Frontend de Inflect referenciado en la model card (revisión 71d70b00c8d9f9c3ca145e024b3351d327d98c51): no disponible como URL directa en la información proporcionada
- Paper, blog o demo adicionales: no disponible
