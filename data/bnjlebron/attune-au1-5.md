# bnjlebron/Attune-Au1.5

## Resumen

Attune-Au1.5 es un ajuste fino del modelo Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos en arquitectura MoE, con híbrido 3:1 de Gated DeltaNet y atención completa) desarrollado por el usuario bnjlebron. El modelo está entrenado específicamente para tareas de mejora recursiva (recursive self-improvement o RSI) y trabajo de investigación sobre datos reales y desordenados: lectura de logs sin procesar, diagnóstico de modos de fallo, escritura de correcciones ejecutables, verificación de métricas y iteración entre rondas.

El repositorio distribuye el modelo como checkpoint FP8 autónomo de 33 shards (60,17 GB) con el LoRA ya fusionado, junto con un LoRA nativo para llama.cpp en formato GGUF (154 MB) y un enrutador cortical ("cortical router") de 4 primitivas (222 MB). La licencia es Apache 2.0 y el modelo base es Qwen/Qwen4-35B-A3B-FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido 3:1 (Gated DeltaNet + atención completa), con Sparse Engram y Layer-1 PLE Gate |
| Parametros totales | 35.000 millones (según el modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | FP8 (checkpoint principal), GGUF (UD-Q6_K_XL como base del LoRA), BF16 para fusión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards FP8), GGUF (LoRA y cortical router) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, que combina un esquema híbrido 3:1 de Gated DeltaNet (30 de las 40 capas son estados recurrentes de memoria constante O(1)) y atención completa. Sobre esa base se han fusionado dos componentes: un LoRA de rango 32 sobre atención y Gated DeltaNet (28,5 millones de parámetros, 0,05 % del backbone, 130 proyecciones) entrenado durante 60 pasos densos (1,47 millones de tokens, 24.576 tokens por paso) sobre el corpus `bnjlebron/attune-rsi-corpus-v1`, y un parche Sparse Engram con Layer-1 PLE Gate (15.453 filas de engram y 6 pesos de puerta PLE) fusionado con un desplazamiento exacto de escala FP8 en potencias de 2, sin valores recortados en los 33 shards (64.361 tensores verificados).

El LoRA se fusionó en BF16 sin NaN ni Inf y se empaquetó como checkpoint FP8 autónomo, además de exportarse como LoRA nativo GGUF con 200 tensores `qwen4exp` y matemática de bloque diagonal fusionada para `attn_qkv_gate`, verificado sin avisos en `llama-server`. El repositorio incluye también un parche en C++17 para llama.cpp en la rama `attune-au1` del fork de legobele.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con bloques de pensamiento extensos (etiquetas think).
- Mejora recursiva (RSI): diagnóstico de modos de fallo, escritura de correcciones ejecutables, verificación de métricas retenidas e iteración entre rondas.
- Análisis de logs sin procesar y datos de investigación desordenados.
- Generación de código ejecutable y parches verificables.
- Enrutamiento latente continuo de profundidad de pensamiento mediante el cortical router de 4 primitivas.
- Soporte de contexto largo (hasta 262.144 tokens) con caché KV reducida gracias a las capas DeltaNet.
- Capacidades multimodales de imagen a texto declaradas en los tags del repositorio (`image-text-to-text`), aunque no se detallan en la model card.
- Capacidades multilingües: no disponible.

## Casos de uso

- Diagnóstico automático de fallos en entrenamiento: el modelo lee logs de entrenamiento, identifica por qué la pérdida de validación se estanca y propone ablaciones falsables, como se muestra en el ejemplo de la model card.
- Bucles autónomos de investigación: con contexto de 131.072 a 262.144 tokens y `max_tokens` de 16.384 a 65.536, puede iterar entre rondas manteniendo el hilo de múltiples archivos, logs de herramientas y resultados intermedios.
- Generación de parches de código verificables: escribe código ejecutable y comprueba métricas retenidas, adecuado para pipelines donde cada corrección debe ser falsable.
- Análisis de logs sin procesar en producción: la ventana de contexto larga permite ingerir logs extensos completos sin troceado agresivo.
- Enrutamiento adaptativo de esfuerzo de razonamiento: el cortical router permite ajustar la profundidad de pensamiento según la dificultad de la consulta, útil en entornos con presupuesto de cómputo variable.
- Despliegue local con llama.cpp: el LoRA GGUF de 154 MB sobre `UD-Q6_K_XL` permite ejecutar el ajuste en hardware de consumo sin servir el checkpoint FP8 completo.
- Investigación sobre auto-mejora de modelos: el corpus y los artefactos publicados permiten reproducir y extender experimentos de RSI.

## Benchmarks y rendimiento

Resultados comparativos del autor entre el modelo base Qwen4-35B-A3B y Attune-Au1.5 sobre conjuntos de test sin solapamiento, con el mismo backbone `UD-Q6_K_XL` y los mismos límites de tokens:

| Suite | Metrica | Base Qwen4-35B-A3B | Attune-Au1.5 | Delta |
|---|---|---|---|---|
| C3 Held-Out Attune 5-Stage (n=100) | NLL medio / Perplejidad | 3,7515 (42,59 PPL) | 2,1592 (8,66 PPL) | 4,92× menor PPL (-1,592 nats) |
| O1 Live 3-Rd Autonomous RSI (n=5, 768t) | Ganancia normalizada media | 0,0 % (0/5 entornos) | +16,6 % (2/5 entornos) | +64 % en E1, +19 % en E2 |
| O1 Live 3-Rd Autonomous RSI (15 rondas) | Tasa de código ejecutable válido | 0,0 % | 26,7 % | +26,7 pp |
| O3b Vague Logs sin skill (n=8) | Puntuación de rúbrica (/10) | 2,19 | 2,66 | +0,47 |

El autor advierte que con límites de tokens muy bajos (384-512 tokens) el modelo se corta a mitad de razonamiento: en el mismo adaptador, C1 pasa de 10 % a 512 tokens a 60 % a 1.024 tokens, y C2 de 13,9 % a 384 tokens a 36,1 % a 768 tokens.

## Requisitos de hardware

- Checkpoint FP8 completo: 60,17 GB en disco; requiere GPU con al menos ~64-80 GB de VRAM para servirlo en FP8 (A100 80 GB, H100 80 GB o múltiples RTX 4090).
- Caché KV: una ventana de 131.072 tokens ocupa ~2,7 GB en FP16 o ~1,3 GB en Q8_0 gracias a las 30 capas DeltaNet de memoria constante.
- Despliegue local con llama.cpp: el LoRA GGUF de 154 MB sobre `UD-Q6_K_XL` permite ejecutar en GPU de consumo, aunque el tamaño del backbone cuantizado no se detalla en la información disponible.
- Opciones de despliegue: vLLM (`vllm serve` con `--trust-remote-code`), Transformers, llama.cpp (rama `attune-au1` del fork de legobele) y Ollama no está mencionado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Attune-Au1.5 | 35B totales / 3B activos (MoE) | 262.144 | Apache 2.0 | Ajuste RSI sobre Qwen4-35B-A3B |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | 262.144 | Apache 2.0 | Modelo base sin ajuste RSI |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se han encontrado datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo genera bloques de pensamiento más largos que el base; con límites de tokens por debajo de 1.000 se corta antes de llegar al código o a la respuesta final.
- Los benchmarks publicados usan conjuntos pequeños (n=5 a n=100) y límites de tokens reducidos en algunos casos, lo que limita la generalización de las cifras.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.
- El recuento de parámetros no está verificado y el tamaño del repo (60,9 GB) incluye artefactos adicionales además de los pesos.
- Uso comercial permitido por la licencia Apache 2.0, pero el modelo base Qwen4-35B-A3B debe cumplir sus propios términos.
- Requiere `trust_remote_code=True` en Transformers y vLLM, lo que implica ejecutar código del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bnjlebron/Attune-Au1.5
- Corpus de entrenamiento: `bnjlebron/attune-rsi-corpus-v1` (referenciado en la model card)
- Fork de llama.cpp: https://github.com/legobele/llama.cpp/tree/attune-au1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
