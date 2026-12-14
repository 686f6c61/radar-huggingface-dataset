# donedynamics/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros con 3.000 millones activos por token, desarrollado por el equipo Qwen de Alibaba. Esta versión, publicada por el usuario donedynamics, está optimizada para Apple Silicon y mantiene una ventana de contexto de 1.048.576 tokens.

El modelo emplea una arquitectura híbrida de atención lineal y dispersa, junto con una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. La conversión a 8 bits ocupa 59,0 GB en disco y alcanza 52,3 tok/s en decodificación (112,9 tok/s con MTP activado en un M3 Ultra), con una perplejidad de 8,92 frente a 8,913 del modelo bf16 original.

Es relevante porque demuestra que es posible ejecutar un MoE de 35B con contexto de un millón de tokens en hardware de consumo de Apple, con pérdida de calidad mínima respecto al modelo original, siempre que se use la receta de cuantización adecuada y una rama específica de mlx-lm que soporte la arquitectura qwen4_moe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + dispersa), con cabeza MTP |
| Parametros totales | 35B (según model card) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8-bit (8,5 bits por peso), también disponibles 4-bit, 6-bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 59,0 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Utiliza una combinación de atención lineal y atención dispersa, lo que permite gestionar contextos de hasta 1.048.576 tokens. La arquitectura incluye mezcladores de hiperconexión que combinan cuatro flujos residuales, un componente crítico que la receta de cuantización preserva en bf16 para evitar pérdida de calidad.

La conversión a 8 bits es uniforme (8,5 bits por peso) y, según la model card, ya iguala al modelo bf16 en perplejidad (8,92 frente a 8,913). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo incluye una cabeza de predicción multi-token (MTP) de una capa MoE con 31 tensores, que permite decodificación especulativa: la cabeza propone varios tokens y el modelo completo los verifica en una sola pasada, manteniendo la misma salida token a token.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y matemáticas (verificado con prompts de aritmética en las pruebas de sanidad).
- Generación de código (verificado con prompts de código en las pruebas de sanidad).
- Soporte multilingüe parcial: las pruebas de sanidad incluyen turco y ruso.
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat, con etiquetas think; se puede desactivar con `enable_thinking=False`.
- Decodificación especulativa mediante cabeza MTP, con aceleraciones de hasta 3,19x en tareas de edición de copia.
- Salida en formato JSON e instrucciones (verificado en pruebas de sanidad).
- Modelo solo texto: no soporta visión (existe un modelo hermano VL para imágenes).
- No se menciona soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales largos de interacción sin truncar información relevante.
- Generación de código en producción: las pruebas de sanidad confirman capacidad de generar código; puede integrarse en pipelines de desarrollo para autocompletado y generación de fragmentos, aunque no se documenta tool calling.
- Procesamiento de documentos extensos: con un millón de tokens de contexto, es adecuado para analizar libros completos, expedientes legales o bases de código extensas en una sola pasada.
- Razonamiento matemático y resolución de problemas: las pruebas de aritmética confirman capacidad básica; el modo thinking permite cadenas de razonamiento más largas cuando se activa.
- Edición de texto y corrección: la decodificación especulativa con MTP alcanza 364,6 tok/s en tareas de edición de copia con 100% de aceptación de borradores, lo que lo hace apto para tareas de reescritura masiva.
- Aplicaciones multilingües: las pruebas de sanidad incluyen turco y ruso, por lo que puede usarse en entornos con varios idiomas, aunque no se especifica la lista completa de idiomas soportados.
- Despliegue local en Apple Silicon: al estar en formato MLX, puede ejecutarse en Mac Studio con M3 Ultra para prototipado y desarrollo sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona mediciones de perplejidad y velocidad en hardware Apple M3 Ultra:

| Build | Tamaño | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad |
|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,92 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 |

Con MTP activado en oMLX, la velocidad de decodificación sube a 112,9 tok/s (prompt de 4K, thinking off) y 193,6 tok/s con MTP, con una tasa de aceptación de borradores del 89%. En tareas de edición de copia alcanza 364,6 tok/s con 100% de aceptación.

## Requisitos de hardware

- VRAM estimada para inferencia: 61,6 GB de memoria pico en contexto de 16K para la versión 8-bit; 38,3 GB para 4-bit; 47,8 GB para 6-bit; 113,6 GB para bf16.
- GPU recomendadas: Apple M3 Ultra con 512 GB (medido); requiere Apple Silicon con memoria unificada suficiente (al menos 64 GB para 8-bit en contextos moderados).
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB no es suficiente para 8-bit; la versión 4-bit de 35,7 GB tampoco cabe en 24 GB).
- Opciones de despliegue: mlx-lm (rama qwen4-moe, commit 7b35ab57), oMLX (con soporte MTP y API compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52,3 tok/s en decodificación (8-bit, M3 Ultra, greedy 128 tokens); 112,9 tok/s con MTP en prompt de 4K; prefill de 2606,3 tok/s a 16K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-8bit | 35B (3B activos) | 1.048.576 | apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-MLX-4bit | 35B (3B activos) | 1.048.576 | apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-MLX-6bit | 35B (3B activos) | 1.048.576 | apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-MLX-bf16 | 35B (3B activos) | 1.048.576 | apache-2.0 | Hugging Face (MLX) |

No se dispone de datos de rendimiento en benchmarks estándar para comparar con modelos de otros fabricantes. Las variantes 4-bit, 6-bit y bf16 del mismo modelo ofrecen un equilibrio entre tamaño en disco, velocidad y perplejidad: la 4-bit es un 39% más pequeña y un 17% más rápida en decodificación, con una perplejidad solo 0,006 puntos superior.

## Limitaciones y advertencias

- La versión publicada de mlx-lm (0.32.2) no soporta la arquitectura qwen4_moe; es necesario instalar una rama específica (qwen4-moe, commit 7b35ab57) y pasar `trust_remote_code`.
- El tokenizador es código remoto, lo que implica riesgos de seguridad si no se audita.
- El modo thinking está activado por defecto; con `max_tokens` pequeño puede devolver solo razonamiento sin respuesta final. Se recomienda `enable_thinking=False` para respuestas directas.
- La cuantización uniforme a 4 bits pierde aproximadamente un tercio de la perplejidad en esta arquitectura; la receta de 8 bits es uniforme y no presenta ese problema.
- El modelo es solo texto; no procesa imágenes (usar el modelo VL hermano).
- No se especifican los idiomas soportados ni sesgos conocidos.
- Las mediciones de rendimiento son de una sola máquina (M3 Ultra) y no constituyen un benchmark exhaustivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el código remoto del tokenizador deben verificarse por separado.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Repositorio de scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds
- Variante 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Variante 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Variante bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
