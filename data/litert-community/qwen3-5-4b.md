# litert-community/Qwen3.5-4B

## Resumen

Qwen3.5-4B en formato LiteRT-LM es la conversión del modelo Qwen3.5-4B de Alibaba al formato `.litertlm` de Google, pensado para inferencia on-device en dispositivos edge (móviles Android, principalmente). El paquete lo publica la comunidad `litert-community` y requiere el runtime LiteRT-LM (sucesor de TensorFlow Lite) en versión 0.15 o superior. El modelo base emplea una arquitectura híbrida: bloques de atención lineal GatedDeltaNet intercalados con bloques de atención completa con compuerta (24 capas de atención lineal y 8 de atención completa en esta variante de 4B).

La relevancia de esta conversión radica en que la atención lineal mantiene un estado recurrente de tamaño constante por capa en lugar de una caché KV creciente, de modo que el consumo de memoria permanece casi plano respecto a la longitud de contexto; solo las 8 capas de atención completa conservan caché KV (con un presupuesto de 4096 tokens en este paquete). El checkpoint original es multimodal, pero esta distribución incluye únicamente el decodificador de texto: se eliminan la torre de visión y las cabezas MTP, siguiendo el contrato de carga text-only de `Qwen3_5ForCausalLM`.

El repositorio ofrece múltiples ficheros cuantizados (int8, int4 mixto, variantes con composites GPU) adaptados a distintas versiones del runtime y backends (CPU/GPU), con tamaños que van de 2,70 GB a 4,42 GB, lo que permite desplegar el modelo en smartphones de gama alta con GPU delegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: GatedDeltaNet (atención lineal con regla delta con compuerta) + atención completa con compuerta; 24 capas de atención lineal y 8 de atención completa |
| Parametros totales | 4B (según denominación del modelo base Qwen3.5-4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Presupuesto de caché KV de 4096 tokens en las 8 capas de atención completa; el estado recurrente de las capas lineales es de tamaño constante |
| Tipos de cuantizacion | int8 dinámico; int4 mixto (blockwise-32 en lineales, int8 en embedding y lm_head); int4 mixto con proyecciones de compuerta/decaimiento en int4 o float; variantes con activaciones fp32 o fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base está en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B de Alibaba utiliza una arquitectura híbrida que combina bloques GatedDeltaNet, una forma de atención lineal basada en la regla delta con compuerta, con bloques de atención completa con compuerta. En esta variante de 4B hay 24 capas de atención lineal y 8 de atención completa. Las capas lineales mantienen un estado recurrente y una convolución de tamaño constante por capa, en lugar de una caché KV que crece con el contexto; únicamente las 8 capas de atención completa almacenan KV, con un presupuesto de 4096 tokens. Esta combinación reduce drásticamente el consumo de memoria durante la generación con contextos largos, algo crítico en dispositivos con RAM limitada.

La conversión a LiteRT-LM se realizó con `litert-torch` (anteriormente `ai-edge-torch`) y sigue la misma ruta que la conversión de Qwen3.5-0.8B de la misma comunidad, incluyendo el kernel gated-delta de rango ≤4 delegable a GPU y dos correcciones específicas para el modelo de 4B documentadas en las notas de conversión. Los ficheros más recientes (noviembre y diciembre de 2026) provienen de exportaciones del propio grafo Qwen3.5 de `litert-torch`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo decodificador causal (el paquete es text-only; la torre de visión del checkpoint original se ha eliminado).
- Razonamiento de múltiples pasos y conversaciones multi-turno, favorecido por el estado recurrente de tamaño constante en las capas lineales.
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.5-4B (no se detallan métricas específicas en la información disponible).
- Ejecución on-device con delegación a GPU en dispositivos compatibles (composites GPU para LiteRT-LM 0.19.x y 0.20.0 o superior).
- Soporte de cuantización mixta que permite ajustar el equilibrio entre tamaño, velocidad y fidelidad numérica según el backend (CPU o GPU).
- No se documenta en la información disponible soporte explícito de tool calling, function calling, modo thinking ni capacidades de audio.

## Casos de uso

- Asistente de texto en smartphone Android: el modelo puede ejecutarse íntegramente en el dispositivo con el fichero `Qwen3.5-4B_mixed_int4_gpu_composite_v0200.litertlm` (2,70 GB) sobre LiteRT-LM 0.20.0 o superior, ofreciendo generación de texto sin conexión y sin enviar datos a la nube, gracias a la memoria casi constante de las capas de atención lineal.
- Resumen y análisis de documentos locales: el presupuesto de 4096 tokens de KV en las capas de atención completa, combinado con el estado recurrente constante, permite procesar prompts de varios miles de tokens en dispositivos con RAM limitada sin que el consumo de memoria crezca de forma lineal.
- Autocompletado y redacción en aplicaciones de productividad móvil: la variante int8 para CPU (`Qwen3.5-4B_int8.litertlm`, 4,42 GB) es adecuada para dispositivos sin GPU delegable, manteniendo latencia aceptable en tareas de generación corta.
- Chatbot integrado en aplicaciones Android mediante la librería `com.google.ai.edge.litert:litert`: la integración con el runtime LiteRT permite empaquetar el modelo en una app y gestionar conversaciones multi-turno con estado recurrente persistente entre turnos.
- Prototipado de asistentes edge para entornos sin conectividad (aplicaciones de campo, dispositivos industriales, vehículos): el formato `.litertlm` y la licencia Apache 2.0 facilitan la distribución embebida sin dependencias de servidores externos.
- Evaluación comparativa de backends CPU frente a GPU: el repositorio incluye ficheros equivalentes en int8 e int4 mixto con composites GPU para LiteRT-LM 0.19.x y 0.20.0, lo que permite medir throughput y fidelidad numérica en distintos dispositivos (por ejemplo, la variante fp16 en Pixel 11 Pro lee un prompt de 1024 tokens unas 2,2 veces más rápido).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta datos de rendimiento relativo de la conversión: la variante `Qwen3.5-4B_mixed_int4_fp16_gpu_composite_v0200.litertlm` lee un prompt de 1024 tokens aproximadamente 2,2 veces más rápido que la variante fp32 en la GPU de un Pixel 11 Pro, y la conversión de un modelo PyTorch con `litert_torch.convert` coincidió con el original con un error de 4e-7 en un Galaxy S26 (medición de LiteRT 2.2.0, Android 16, 2026-09-05).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 2,70 GB (int4 mixto con composites GPU) y 4,42 GB (int8 para CPU), según el fichero elegido.
- GPU recomendadas: GPU delegable de smartphones de gama alta (se cita explícitamente Pixel 11 Pro y Galaxy S26); no se documentan requisitos para GPU de escritorio o servidor.
- Cabe en consumer GPU: sí, en términos de tamaño de pesos cualquier GPU con ≥6 GB de VRAM podría alojar el modelo, aunque el formato `.litertlm` está orientado a LiteRT-LM y no a runtimes de servidor.
- Opciones de despliegue: LiteRT-LM (versión ≥0.15; 0.19.x y 0.20.0 o superior para las variantes con composites GPU), con backend CPU o GPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta distribución.
- Latencia y throughput estimados: no se publican cifras absolutas de tokens por segundo; solo la mejora relativa de 2,2× en lectura de prompt con la variante fp16 en Pixel 11 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (LiteRT-LM) | 4B | 4096 tokens de KV en capas de atención completa; estado recurrente constante en capas lineales | `.litertlm` | Apache 2.0 | Hugging Face (litert-community) |
| Qwen3.5-0.8B (LiteRT-LM) | 0,8B | No disponible | `.litertlm` | Apache 2.0 | Hugging Face (litert-community) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | safetensors | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a las variantes de la misma familia Qwen3.5 presentes en la información disponible; no se dispone de datos de benchmarks ni de contexto de modelos alternativos de otros fabricantes para comparar rendimiento.

## Limitaciones y advertencias

- El paquete es solo el decodificador de texto: no incluye la torre de visión ni las cabezas MTP del checkpoint multimodal original, por lo que no puede procesar imágenes.
- El presupuesto de caché KV de las 8 capas de atención completa es de 4096 tokens; los contextos más largos dependen del estado recurrente de las capas lineales y pueden degradar la calidad en tareas que requieran recuperar información exacta de posiciones lejanas.
- Se documenta un problema de corrección en el fichero `Qwen3.5-4B_int8.litertlm` (y en `Qwen3.5-4B_int8_gpu_composite_v0190.litertlm`): en respuesta a "36 × 25" repite dos líneas después de la respuesta cuando la generación supera los 400 tokens.
- El fichero `Qwen3.5-4B_mixed_int4.litertlm` en GPU abortó la creación del motor con el CLI Android de LiteRT-LM v0.19.0 en un Pixel 11 Pro.
- La versión del runtime es crítica: cada fichero está asociado a un rango concreto de versiones de LiteRT-LM (≥0.15, 0.19.x, 0.20.0 o superior); usar la versión equivocada puede provocar fallos.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan los términos de uso del modelo base Qwen3.5-4B más allá de la licencia indicada.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación medidas; al ser un modelo de 4B cuantizado a int4/int8, cabe esperar degradación de fidelidad numérica frente al checkpoint original en fp16/bf16.
- El tamaño del repositorio (71,3 GB) incluye todos los ficheros y variantes; el despliegue real solo requiere descargar el fichero correspondiente al backend y versión de runtime elegidos.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conversión hermana Qwen3.5-0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Medición de LiteRT 2.2.0 en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
