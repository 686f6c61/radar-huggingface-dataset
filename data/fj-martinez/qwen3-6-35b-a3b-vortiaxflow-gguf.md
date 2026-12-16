# FJ-Martinez/Qwen3.6-35B-A3B-VortiaxFlow-GGUF

## Resumen

Qwen3.6-35B-A3B-VortiaxFlow-GGUF es una cuantización GGUF empaquetada por FJ-Martinez a partir del modelo Qwen3.6-35B-A3B de Qwen y de la cuantización dinámica UD-IQ2_XXS de Unsloth. El paquete está diseñado específicamente para Vortiax Flow, un fork de llama.cpp que implementa streaming de expertos MoE desde el SSD, permitiendo ejecutar un modelo de 35.000 millones de parámetros (con ~3.000 millones activos) en un iPhone de 12 GB de RAM de forma totalmente offline.

El modelo base emplea una arquitectura híbrida de 40 capas: 30 capas Gated DeltaNet y 10 capas de atención, con 256 expertos por capa (8 activos más un experto compartido). Los pesos mantienen los valores exactos de la cuantización de Unsloth sin recuantizar; el autor reordena los tensores, añade tres predictores de expertos entrenados y poda la cabeza de salida a 147.561 tokens de los 248.320 originales.

Su relevancia radica en demostrar que modelos MoE de gran tamaño pueden ejecutarse en dispositivos móviles con memoria restringida mediante streaming selectivo de expertos, alcanzando ~43 tokens/s en un iPhone 18 Pro Max con decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 capas (30 Gated DeltaNet + 10 atención), MoE con 256 expertos, 8 activos + 1 compartido |
| Parametros totales | ~35B (35.025.455.584 según metadatos del Hub) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (sin cambios respecto al original) |
| Idiomas soportados | no disponibles (la cabeza podada limita la salida a escritura latina, ASCII, símbolos, puntuación y emoji) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: 10,95 GB sin MTP y 11,43 GB con capa MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B combina 30 capas Gated DeltaNet con 10 capas de atención estándar en una arquitectura MoE de 256 expertos por capa, de los que 8 se activan por token más un experto compartido. El empaquetado Vortiax Flow no modifica los pesos: reordena los tensores para colocar primero los residentes y al final los expertos enrutados, une las matrices gate y up de los expertos en un único tensor (`ffn_gate_up_exps`) y convierte los pesos del router de F32 a bf16 con valores idénticos.

El autor añade tres predictores de expertos entrenados sobre 163 conversaciones trazadas con este modelo: `vx.pred.n1` (20,7 MiB) predice los expertos de la capa siguiente con una tasa de acierto del 83,2 % en el top-8 sobre texto retenido (84,6 % en código); `vx.pred.reuse` (39,0 MiB) estima la probabilidad de reutilización de expertos en caché para decidir expulsiones; y `vx.pred.mtp` (1,0 MiB) predice los expertos de la capa de borrador MTP. La cabeza de salida se poda a 147.561 tokens (escritura latina, ASCII, símbolos, puntuación, emoji, los 256 tokens de byte y los especiales), aunque la cabeza completa permanece en el archivo y puede activarse con `LLAMA_VOCAB_FULL_HEAD=1`.

## Capacidades

- Generación de texto conversacional con plantilla de chat y muestreo de chat.
- Razonamiento y generación de código (el predictor de expertos alcanza 84,6 % de acierto en código).
- Decodificación especulativa mediante capa MTP (multi-token prediction) en el archivo con sufijo `-MTP-`: borra 2 tokens y el modelo principal los verifica en una pasada.
- Ejecución offline en dispositivo con streaming de expertos desde SSD.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas por la cabeza podada a escritura latina; no puede generar chino, japonés ni cirílico con la cabeza podada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional offline en iOS: el modelo se ejecuta íntegramente en el iPhone con ~1,2 GB de pesos residentes en GPU y ~4,7 GB de caché de expertos (142 de 256 por capa), manteniendo ~43 tok/s en generación y 0,35 s de tiempo hasta el primer token con prompts de 48 tokens.
- Generación de código asistida en movilidad: el predictor de expertos tiene un 84,6 % de acierto en código, lo que reduce las lecturas de SSD durante la generación de código y permite usar el modelo como asistente de programación sin conexión.
- Aplicaciones de privacidad estricta: al ejecutarse sin red, el modelo procesa conversaciones sensibles localmente, evitando el envío de datos a servidores externos.
- Prototipado de agentes con decodificación especulativa: el archivo MTP permite experimentar con borrador y verificación de 2 tokens en un entorno móvil, con ~44 tok/s frente a ~41 sin MTP en pruebas de chat.
- Investigación sobre streaming de expertos MoE: los predictores se publican por separado en `predictors/` (formatos VPR1 y VPR2) para estudiarlos, reutilizarlos o reentrenarlos sin parsear el GGUF.
- Evaluación de cuantizaciones IQ2_XXS en hardware restringido: sirve como referencia para medir la calidad y velocidad de UD-IQ2_XXS en un modelo de 35B con solo ~12 GB de memoria disponible.
- Prefill de prompts largos en dispositivo: con la versión 0.2 del motor, prompts de 1.024 tokens o más usan prefill por capa completa, alcanzando 943 tok/s en prefill con un prompt de 2.814 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad en iPhone 18 Pro Max (12 GB, A20 Pro), decodificación greedy, medidas sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Tiempo hasta primer token | Generación |
|---|---|---|---|
| 48 tokens | 139 tok/s | 0,35 s | 43,0 tok/s |
| 749 tokens | 301 tok/s | 2,49 s | 42,4 tok/s |
| 2.814 tokens (v0.2) | 943 tok/s | ~3,0 s | 41,5 tok/s |

Con MTP (prueba de chat de 3 mensajes, noviembre de 2026): ~44 tok/s frente a ~41 sin MTP.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,2 GB de pesos residentes en GPU más ~4,7 GB de caché de expertos en memoria compartida de GPU; el resto de los 10,95 GB (o 11,43 GB con MTP) permanece en SSD y se lee bajo demanda.
- GPU recomendadas: el caso de referencia es iPhone 18 Pro Max (A20 Pro, 12 GB). Para escritorio, no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, en dispositivos con al menos ~6 GB de memoria disponible para pesos residentes y caché de expertos, siempre que el SSD tenga espacio para los ~11 GB del archivo.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos SSD) es el motor requerido para aprovechar los predictores y el reordenado de tensores. Otros motores llama.cpp estándar pueden cargar el GGUF pero no usarán los predictores `vx.pred.*`.
- Latencia y throughput: 43,0 tok/s de generación con prompt de 48 tokens; 0,35 s hasta el primer token; 943 tok/s de prefill con 2.814 tokens en v0.2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-VortiaxFlow-GGUF | ~35B totales / ~3B activos | no disponible | ~43 tok/s en iPhone 18 Pro Max | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (original) | ~35B / ~3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.6-35B-A3B-GGUF (UD-IQ2_XXS) | ~35B / ~3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.6-35B-A3B-MTP-GGUF | ~35B / ~3B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La diferencia principal frente a las alternativas es el reordenado de tensores, la cabeza podada y los predictores de expertos que permiten el streaming desde SSD en Vortiax Flow; el modelo original y las cuantizaciones de Unsloth no incluyen estas optimizaciones.

## Limitaciones y advertencias

- La cabeza de salida podada impide generar escritura no latina (chino, japonés, cirílico) salvo que se active `LLAMA_VOCAB_FULL_HEAD=1`, lo que incrementa el uso de memoria y tiempo por token.
- Los predictores de expertos solo los lee Vortiax Flow; en otros motores llama.cpp el GGUF funciona pero sin las ventajas de streaming predictivo.
- Los predictores se entrenaron sobre 163 conversaciones con la plantilla de chat y el muestreo de chat del modelo; su acierto fuera de ese dominio (por ejemplo, prompts muy largos o tareas no conversacionales) no está verificado.
- La cuantización UD-IQ2_XXS es de 2 bits, con la pérdida de calidad asociada; no se han publicado evaluaciones de calidad en la información disponible.
- El rendimiento medido corresponde a un único dispositivo (iPhone 18 Pro Max) y a decodificación greedy; no hay datos de otros hardware ni de muestreo estocástico.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen y de la cuantización de Unsloth.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/Qwen3.6-35B-A3B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantización de Unsloth: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- GGUF MTP de Unsloth: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
- Licencia: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
