# FJ-Martinez/Qwen3.6-35B-A3B-VortiaxFlow-GGUF

## Resumen

Qwen3.6-35B-A3B-VortiaxFlow-GGUF es una redistribución del modelo Qwen3.6-35B-A3B de Qwen (Alibaba) empaquetada por FJ-Martinez para Vortiax Flow, un fork de llama.cpp que permite ejecutar modelos MoE en dispositivos iOS mediante streaming de expertos desde el SSD. El modelo base es un transformer híbrido MoE de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, distribuidos en 40 capas (30 Gated DeltaNet y 10 de atención) con 256 expertos por capa, de los cuales 8 están activos más un experto compartido.

La innovación principal no está en los pesos —que son idénticos a la cuantización UD-IQ2_XXS de Unsloth, sin recuantizar— sino en el reempaquetado: los tensores se reordenan para que los pesos residentes queden primero y los expertos enrutados al final, se añade una cabeza de salida podada y tres predictores de expertos entrenados que permiten precargar desde el SSD los expertos que se van a necesitar. El resultado es un modelo capaz de generar aproximadamente 43 tokens por segundo en un iPhone 18 Pro Max completamente offline, pese a que el modelo completo no cabe en la memoria que iOS concede a una aplicación.

Es relevante porque demuestra una vía práctica para llevar modelos MoE de escala media a hardware móvil con memoria limitada, combinando cuantización agresiva, streaming de expertos desde almacenamiento y decodificación especulativa con MTP. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet, 10 de atención); 256 expertos por capa, 8 activos + 1 compartido |
| Parametros totales | ~35.025.455.584 (35B) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (sin recuantizar); ficheros de 10,95 GB y 11,43 GB (con capa MTP) |
| Idiomas soportados | no disponible en la model card; la cabeza podada limita la salida a escritura latina, ASCII, símbolos, puntuación, emoji y tokens de byte (no chino, japonés ni cirílico salvo que se active la cabeza completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: `Qwen3.6-35B-A3B-UD-IQ2_XXS-VortiaxFlow.gguf` y `Qwen3.6-35B-A3B-UD-IQ2_XXS-MTP-VortiaxFlow.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida que combina 30 capas Gated DeltaNet (un mecanismo de atención lineal recurrente) con 10 capas de atención estándar, organizadas en un esquema MoE con 256 expertos por capa, de los que se activan 8 más un experto compartido en cada capa. Esta configuración permite una huella de cómputo por token equivalente a un modelo de ~3B de parámetros, manteniendo la capacidad representacional de un modelo de 35B. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y las fases de RLHF o DPO del modelo base no están disponibles en la información proporcionada.

El reempaquetado de Vortiax Flow introduce tres modificaciones técnicas sobre el GGUF original de Unsloth: (1) reordenación del layout con los tensores residentes primero y los expertos enrutados al final, con las matrices gate y up de cada experto fusionadas en un único tensor `ffn_gate_up_exps` para que cada experto sea una sola lectura, y los pesos del router almacenados en bf16 en lugar de F32 (valores idénticos, representables exactamente); (2) una cabeza de salida podada (`output.kept`) que conserva 147.561 de los 248.320 tokens para ahorrar memoria y tiempo por token; (3) tres predictores de expertos aprendidos entrenados sobre 163 conversaciones trazadas con la plantilla de chat del modelo: `vx.pred.n1` (20,7 MiB, predice los expertos de la capa siguiente con 83,2 % de acierto en top-8 en texto y 84,6 % en código), `vx.pred.reuse` (39,0 MiB, estima probabilidad de reutilización para decidir desalojos de caché) y `vx.pred.mtp` (1,0 MiB, solo en el fichero MTP). La variante MTP incorpora además la capa de multi-token prediction de Qwen, que redacta 2 tokens y los verifica en una pasada.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia del modelo base.
- Razonamiento y respuesta a instrucciones heredados del modelo Qwen3.6-35B-A3B.
- Generación de código (el predictor `n1` reporta 84,6 % de acierto en conversaciones de código, lo que sugiere uso intensivo en ese dominio).
- Decodificación especulativa mediante capa MTP en la variante con MTP (2 tokens redactados y verificados por pasada).
- Ejecución completamente offline en dispositivo iOS, sin conexión a red.
- Salida limitada a escritura latina, ASCII, símbolos, puntuación, emoji y tokens de byte con la cabeza podada; escritura completa (incluidos chino, japonés y cirílico) solo si se activa `LLAMA_VOCAB_FULL_HEAD=1`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo puede mantener conversaciones multi-turno sin conexión, con generación a ~43 tok/s y tiempo hasta el primer token de 0,35 s con prompts cortos, gracias al streaming de expertos desde el SSD y a la caché de 4,7 GB en memoria GPU compartida.
- Autocompletado y generación de código en el dispositivo: con 84,6 % de acierto del predictor `n1` en conversaciones de código, es adecuado para asistentes de programación locales que no pueden enviar código a la nube por motivos de confidencialidad.
- Privacidad y cumplimiento normativo: al ejecutarse íntegramente en el dispositivo, los datos del usuario no salen del teléfono, lo que encaja en escenarios sanitarios, legales o financieros con requisitos de residencia de datos.
- Prototipado de aplicaciones móviles con LLM: desarrolladores que quieran validar experiencias de IA generativa en iOS sin coste de inferencia en la nube ni dependencia de conectividad.
- Investigación sobre streaming de expertos y decodificación especulativa: los predictores se publican por separado en `predictors/` (formatos VPR1, VPR2 y safetensors F16/F32), lo que permite estudiarlos, reutilizarlos o reentrenarlos sin parsear el GGUF.
- Evaluación de cuantización extrema UD-IQ2_XXS en producción: permite medir la degradación de calidad de una cuantización de ~2 bits por peso en tareas reales de chat y código sobre hardware móvil.
- Demostraciones y ferias sin conectividad: despliegue de demos de IA generativa en entornos con red restringida o inexistente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de rendimiento en dispositivo:

| Metrica | Prompt 48 tokens | Prompt 749 tokens | Prompt 2.357 tokens |
|---|---|---|---|
| Prefill | 139 tok/s | 301 tok/s | 340 tok/s |
| Time to first token | 0,35 s | 2,49 s | 6,92 s |
| Generación | 43,0 tok/s | 42,4 tok/s | 41,3 tok/s |

Medido en iPhone 18 Pro Max (12 GB, A20 Pro) el 2026-12-10 con ajustes por defecto del motor, decodificación greedy, sobre los tokens 10-149 de la respuesta. Con MTP (decodificación especulativa) se observaron ~44 tok/s frente a ~41 sin MTP en una prueba de chat de 3 mensajes con muestreo automático (medición de noviembre de 2026 con una build anterior del motor). Memoria: ~1,2 GB de pesos residentes en GPU y caché de ~4,7 GB de expertos (142 de 256 por capa); el resto se lee del SSD bajo demanda. La salida es idéntica token a token a la del path de streaming plano según las comprobaciones del autor.

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el motor Vortiax Flow mantiene ~1,2 GB de pesos residentes en GPU y una caché de ~4,7 GB de expertos en memoria GPU compartida, leyendo el resto desde el SSD.
- GPU recomendadas: el caso de uso objetivo es Apple A20 Pro (iPhone 18 Pro Max, 12 GB). Para escritorio, no disponible en la información proporcionada.
- Cabe en GPU consumer: el fichero completo (10,95 GB o 11,43 GB con MTP) no cabe en GPUs consumer de 8 GB; en GPUs de 12-16 GB requeriría offload o streaming similar. No confirmado en la información disponible.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD). El GGUF original de Unsloth es compatible con llama.cpp, Ollama y otros motores GGUF estándar, pero las optimizaciones (predictores, cabeza podada, layout reordenado) solo las aprovecha Vortiax Flow.
- Latencia y throughput: ver tabla de benchmarks; ~43 tok/s en iPhone 18 Pro Max con prompts cortos, degradándose ligeramente con prompts largos por el coste de prefill (hasta 6,92 s de TTFT con 2.357 tokens).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-VortiaxFlow-GGUF (este) | ~35B / ~3B | no disponible | Apache 2.0 | GGUF + Vortiax Flow | Optimizado para iOS con streaming de expertos; ~43 tok/s en iPhone 18 Pro Max |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B / ~3B | no disponible | Apache 2.0 | safetensors | Modelo original; requiere hardware de servidor o GPU de alta capacidad |
| unsloth/Qwen3.6-35B-A3B-GGUF | ~35B / ~3B | no disponible | Apache 2.0 | GGUF (UD-IQ2_XXS y otras) | Cuantización de referencia; sin optimizaciones de streaming móvil |
| unsloth/Qwen3.6-35B-A3B-MTP-GGUF | ~35B / ~3B | no disponible | Apache 2.0 | GGUF con capa MTP | Añade multi-token prediction; base para la variante MTP de este repo |

## Limitaciones y advertencias

- La cabeza de salida podada impide escribir chino, japonés, cirílico y otros sistemas de escritura no latinos salvo que se active `LLAMA_VOCAB_FULL_HEAD=1`, lo que incrementa el uso de memoria y el tiempo por token.
- La cuantización UD-IQ2_XXS (~2 bits por peso) degrada la calidad respecto al modelo en precisión completa; no se han publicado evaluaciones de calidad en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El rendimiento medido (~43 tok/s) corresponde a un iPhone 18 Pro Max con A20 Pro y 12 GB; en dispositivos con menos memoria o SSD más lento el rendimiento puede degradarse sustancialmente.
- Las optimizaciones (predictores, layout, cabeza podada) solo las aprovecha Vortiax Flow; otros motores GGUF ejecutarán el fichero pero sin las ventajas de streaming ni de predicción de expertos.
- Los predictores se entrenaron sobre 163 conversaciones trazadas con la plantilla de chat del modelo; su acierto puede no generalizar a otros dominios o plantillas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen3.6-35B-A3B enlazados en la model card.
- Longitud de contexto no documentada; no se debe asumir un valor concreto para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/Qwen3.6-35B-A3B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Cuantización de referencia (Unsloth): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- GGUF con capa MTP (Unsloth): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
