# ahmedihamdy/Ternary-Bonsai-2-9B-ANE-vision-DFLASH2

## Resumen

Ternary-Bonsai-2-9B-ANE-vision-DFLASH2 es una conversión a Core ML de un modelo multimodal de 9.000 millones de parámetros basado en Qwen/Qwen3.5-9B, cuantizado en ternario (2 bits por peso) mediante Bonsai de Prism ML y combinado con un borrador especulativo DFlash2. El objetivo es ejecutar inferencia 100 % sobre la Apple Neural Engine (ANE) de los Mac con Apple Silicon, sin consumir memoria de GPU, manteniendo una ventana de contexto nativa de 128.000 tokens y capacidad de visión.

El autor, ahmedihamdy, compila los 32 bloques decodificadores (24 de Gated DeltaNet agrupado y 8 de Grouped-Query Attention), la cabeza de vocabulario de 248.320 tokens, la torre Vision Transformer de 27 bloques y el borrador DFlash2 de 6 capas como programas multifunción de Core ML con estado persistente (`MLState`) y encadenamiento de `IOSurface` sin copia. Según la model card, `MLComputePlan` verifica 0 operaciones fuera de la ANE en las 88 funciones compiladas.

Su relevancia actual es doble: demuestra que un modelo multimodal de 9B con razonamiento y tool calling puede correr con 0,00 GB de memoria GPU y 17–29 tok/s en un Apple M5 Pro (48 GB), y lo hace bajo licencia Apache 2.0 con APIs públicas de Apple Core ML, lo que permite integrarlo en aplicaciones macOS sin depender de frameworks propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas decodificadoras (24 Gated DeltaNet agrupado + 8 Grouped-Query Attention), más torre Vision Transformer de 27 bloques y borrador DFlash2 de 6 capas |
| Parámetros totales | 9B (modelo base Qwen3.5-9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K), con cinco niveles: 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantización | Ternaria (2 bits por peso, derivada de mlx-2bit); expansión a FP16 en hardware ANE; escalado residual 1/16 FP16 en el borrador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML multifunction ML Program (`.mlmodelc`), con `MLState` persistente; tamaño del repositorio 19,4 GB |
| Vocabulario | 248.320 tokens (cabeza no atada, multifunción: `main`, `verify_8`, `draft_7`) |
| Funciones compiladas | 88 funciones multifunción, 0 operaciones fuera de la ANE |
| Modalidades | Texto e imagen (`image-text-to-text`) |
| Biblioteca | coreml |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y sustituye parte de la atención estándar por capas Gated DeltaNet agrupadas (24 de 32), manteniendo 8 capas de Grouped-Query Attention. Esta combinación híbrida reduce el coste de atención en contextos largos y encaja con la lógica de estado persistente (`MLState`) de Core ML, que preserva los estados recurrentes y de caché entre pasos sin recomputar. La cabeza de salida está desafectada (untied) y expone tres funciones separadas para el token principal, la verificación paralela de 8 tokens (`verify_8`) y el borrado de 7 tokens (`draft_7`).

El pipeline de compilación prioriza la ejecución íntegra en la ANE: los pesos ternarios se expanden a bancos densos FP16 en hardware, y todas las capas usan `IOSurface` para pasar activaciones sin copia entre funciones. La decodificación especulativa la aporta DFlash2, un borrador de 6 capas (`drafter.mlmodelc`) con las funciones `draft_round_8` e `ingest_context_64`, que propone bloques de 8 tokens verificados en paralelo por `verify_8`; cuando la aceptación es baja, un mecanismo de "payoff guard" degrada a decodificación normal. Según la model card, el rewind de prefijo del borrador tiene coste de 0 ms. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y código, con modo de pensamiento activado por etiquetas think y modo directo sin razonamiento (`/no_think` en la model card).
- Capacidad multimodal de visión: entrada de imagen y texto combinados mediante la torre Vision Transformer de 27 bloques.
- Tool calling y function calling en conversaciones multiturno, con contexto de 5,3K–5,9K tokens medido en la model card.
- Razonamiento de varios pasos gracias al modo de pensamiento y a la ventana de 128K tokens.
- Decodificación especulativa integrada (DFlash2) que acelera la generación cuando hay aceptación alta de borradores.
- Ejecución 100 % en la Apple Neural Engine con 0,00 GB de memoria GPU.
- Soporte de prompts largos con `astro_ssd_prompt_cache` para reutilizar prefijos entre turnos.
- Capacidades multilingües: no disponibles (no se especifican idiomas en la información).

## Casos de uso

- Asistente de programación local en macOS: el modelo genera y explica código Python con modo de pensamiento activado, alcanzando 25,7–28,9 tok/s en un M5 Pro; es adecuado porque combina razonamiento con tool calling y no ocupa la GPU, que queda libre para el IDE o compiladores.
- Agente de escritorio con acceso a herramientas: con 5,3K–5,9K tokens de historial multiturno y tool calling, corre a 17,2–25,1 tok/s; la ventana de 128K permite mantener conversaciones largas con contexto de ficheros y resultados de herramientas.
- Análisis de documentos e imágenes: la torre de visión permite describir o extraer información de capturas y figuras dentro de un flujo de texto, útil en aplicaciones de accesibilidad o triaje documental en local.
- Procesamiento de repositorios o documentos extensos: los 131.072 tokens de contexto y los cinco niveles de contexto (8K a 128K) permiten resumir o preguntar sobre ficheros grandes sin trocear en exceso.
- Servidor HTTP local para automatizaciones: la documentación de Local API de Astronomical sugiere exponer la inferencia como servicio local; al usar 0 GB de GPU, puede convivir con otro software gráfico en el mismo Mac.
- Privacidad de datos sensibles: al ejecutarse íntegramente en el Mac sin salida a servicios en la nube, encaja en entornos médicos, legales o de empresa donde los datos no pueden abandonar el dispositivo.
- Reutilización de prefijos en chat repetitivo: la caché de prompt en SSD reduce el TTFT de 16,3 s a 1,45 s en el turno siguiente (11,2×), útil en asistentes con instrucciones de sistema extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia en Apple M5 Pro (48 GB) con `temperature = 0.7`, `top_p = 0.90`, `top_k = 20` y 0,00 GB de memoria GPU:

| Carga (M5 Pro, 48 GB) | Caché de prompt SSD | ANE simple (`reply_1`) | Con DFlash2 (bloque 8) | Mejora |
|---|---|---|---|---|
| Código Python y relato, etiquetas think activas | No | 12,8–13,2 tok/s | 25,7–28,9 tok/s | 2,0–2,2× |
| Chat multiturno y tool calling de 5,3K–5,9K tokens | Sí | 12,7 tok/s | 17,2–25,1 tok/s | 1,35–1,98× |
| Razonamiento abierto de alta entropía | Sí/No | 12,7 tok/s | ~13–18 tok/s | Baja |
| Respuestas directas sin razonamiento | No | 12,8 tok/s | 32,4–51,0 tok/s | 3,6–6,1 tokens aceptados por ronda |
| Prefill de prompt de 5,3K tokens | No → Sí | ~325 tok/s (16,3 s) | 1,45 s en el siguiente turno | 11,2× en TTFT |

El bundle residente ocupa 10,45 GB en disco. La model card indica que la ANE expande los pesos ternarios a FP16 y los transmite desde memoria unificada a unos 205 GB/s, de ahí que el modelo MLX 2-bit en GPU sea más rápido pero consuma memoria GPU.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine; las mediciones publicadas usan Apple M5 Pro con 48 GB de memoria unificada.
- Memoria: el bundle ocupa 10,45 GB en disco y consume 0,00 GB de memoria GPU; se necesita memoria unificada suficiente para los pesos expandidos a FP16 en la ANE (no se especifica la cifra exacta).
- GPU: no aplica; la ejecución es íntegra en la ANE. No se han publicado requisitos para Nvidia u otras GPUs, y el formato Core ML no es portable a ellas.
- Despliegue: Core ML (`library_name: coreml`), mediante la aplicación Astronomical (macOS) o integrado en aplicaciones propias con Core ML y `MLState`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 12,8 tok/s en modo ANE simple, 17–29 tok/s con DFlash2 en uso diario, 32,4–51,0 tok/s en respuestas directas sin razonamiento, y TTFT de 1,45 s con caché de prompt SSD frente a 16,3 s sin ella.
- Versión de macOS: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B-ANE-vision-DFLASH2 | 9B | 128K | ANE, 0 GB GPU | Apache 2.0 | Hugging Face (Core ML) |
| Qwen/Qwen3.5-9B | 9B | No disponible | GPU/CPU estándar | No disponible en la información | Hugging Face |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | 9B | No disponible | MLX en GPU de Apple | No disponible en la información | Hugging Face (MLX 2-bit) |
| SpaceB-Lab/Qwen3.5-9B-DFlash2 | 9B | No disponible | Borrador especulativo DFlash2 | No disponible en la información | Hugging Face |
| ahmedihamdy/Ternary-Bonsai-2-9B-MLX-2bit-vision-DFLASH2 | 9B | 128K (según la variante) | MLX en GPU de Apple | Apache 2.0 (misma familia) | Hugging Face (MLX 2-bit) |

La variante ANE sacrifica velocidad bruta frente a la variante MLX 2-bit en GPU (según la model card, esta última es más rápida) a cambio de liberar por completo la memoria GPU del Mac.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, pero no se documentan en la información proporcionada.
- Riesgo de alucinación: presente como en cualquier LLM; el modo de razonamiento no elimina este riesgo y la model card no publica evaluaciones de fidelidad.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un rendimiento óptimo en castellano.
- Rendimiento dependiente del hardware: las cifras de 17–29 tok/s se midieron en un M5 Pro con 48 GB y con DFlash2; con aceptación baja de borradores cae a 12,7–18 tok/s, y los chips ANE anteriores pueden ser más lentos.
- Dependencia de plataforma: el formato Core ML solo ejecuta en Apple Silicon dentro de macOS; no es portable a GPUs Nvidia, Linux o Windows.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones de los modelos base (Qwen3.5-9B y el borrador DFlash2), no detalladas en la información disponible.
- Tamaño del repositorio: 19,4 GB, considerable para descargas locales y despliegues en dispositivos con poco almacenamiento.
- Reposo en la comunidad: 116 descargas y 0 likes en el momento de la consulta; conviene validar su mantenimiento y compatibilidad con versiones de macOS antes de usarlo en producción.
- Uso de la etiqueta `/no_think`: la model card menciona este sufijo para respuestas directas; conviene probarlo en casos concretos porque el rendimiento cambia de forma notable según el modo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-9B-ANE-vision-DFLASH2
- Colección Apple Neural Engine (2B / 4B / 9B): https://huggingface.co/collections/ahmedihamdy/ternary-bonsai-2-apple-neural-engine-vision-dflash2-6b2e9afc6769c17fe3c54969
- Modelo base MLX 2-bit: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Borrador DFlash2: https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
- Variante MLX 2-bit con visión y DFlash2: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-9B-MLX-2bit-vision-DFLASH2
- Astronomical (aplicación macOS): https://getastronomical.com/
- Documentación de la API local: https://getastronomical.com/local-api.html
- Repositorio GitHub de Astronomical: https://github.com/aosama/astronomical
- Última release para macOS: https://github.com/aosama/astronomical/releases/latest
- Discord de Astronomical: https://discord.gg/E8a5qmhRhr
