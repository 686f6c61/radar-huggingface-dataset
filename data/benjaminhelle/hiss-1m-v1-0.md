# BenjaminHelle/HISS-1M-V1.0

## Resumen
HISS-1M-V1.0 es un modelo de lenguaje causal de tipo base (no ajustado a instrucciones) desarrollado por Benjamin Helle, entrenado desde cero con una arquitectura propietaria de transformer decodificador con núcleo recurrente (looped). Con 986.923 parámetros (menos de 1M), una ventana de contexto de 512 tokens y un vocabulario BPE byte-level de 1.984 tokens, está diseñado como banco de pruebas para experimentación a escala sub-1M.

El modelo se entrenó sobre 399.769.600 tokens procedentes de DCLM-Baseline, Cosmopedia-v2, FineWeb-Edu-Dedup y datos curados de Wikipedia y razonamiento/QA. Su interés radica en ser un caso reproducible y autocontenido de entrenamiento desde cero en una única GPU de consumo (AMD RX 7600), con una arquitectura compacta que puede ejecutarse incluso en CPU o dispositivos de borde.

Es relevante ahora como referencia didáctica y de investigación sobre arquitecturas recurrentes de bajo coste, no como herramienta de producción: al ser un modelo base, continúa texto en lugar de seguir instrucciones, y su capacidad está muy limitada por el tamaño.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador causal con custom looped core (2 prelude + 4×2 looped + 2 coda; 8 bloques únicos, 12 capas efectivas), MQA con QK-Norm y RoPE, SwiGLU, RMSNorm, kernel de mezcla causal depthwise, embeddings atados |
| Parametros totales | 986.923 (~1M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |
| Tamaño oculto | 96 |
| Cabezas de atención | 3 query / 1 key-value (MQA, head dim 32) |
| Tamaño feed-forward | 256 |
| Vocabulario | 1.984 tokens (BPE byte-level con dígitos aislados) |
| Checkpoint | Step 12.200; validation loss 2.9419 |
| Tokens de entrenamiento | 399.769.600 |

## Arquitectura y entrenamiento
HISS-1M-V1.0 emplea un transformer decodificador causal de arquitectura personalizada con un núcleo recurrente (*looped*): 2 bloques de preludio, un núcleo de 4 bloques aplicados dos veces (8 bloques únicos en total, 12 capas efectivas) y 2 bloques de coda. Usa atención multi-query (3 cabezas de query, 1 de key-value, dimensión de cabeza 32), QK-Norm, RoPE, SwiGLU, RMSNorm y un kernel de mezcla causal depthwise. Los embeddings de entrada y salida están atados.

El entrenamiento se realizó desde cero sobre 399.769.600 tokens: 35% DCLM-Baseline (140M), 25% Cosmopedia-v2 (100M), 20% FineWeb-Edu-Dedup (80M) y 20% Wikipedia curada más texto sintético de razonamiento, QA y lecciones (80M). El 15% final de los pasos se dedicó a *annealing* sobre un split de 70M tokens compuesto al 50% por web educativa limpia y al 50% por texto curado de razonamiento/QA/lecciones. El proceso se ejecutó en una única AMD RX 7600 con un pipeline PyTorch propio: 12.200 pasos, AdamW, learning rate coseno y bfloat16. No se indica uso de RLHF ni DPO; es un modelo base pretrained. La implementación exportada con `trust_remote_code` fue verificada para paridad exacta de forward-pass con el modelo de entrenamiento.

## Capacidades
- Continuación de texto en inglés; no es un modelo instruccional ni de chat.
- Completado de texto corto de carácter educativo o científico (formato `Q: ...\nA:` o `Q: ...\nReasoning:`).
- Punto de partida para fine-tuning y experimentación con arquitecturas recurrentes.
- Ejecución en dispositivos de borde, incluida CPU y propuestas como ESP32.
- Sin soporte de tool calling / function calling.
- Sin capacidades de agente ni razonamiento multi-paso fiables.
- Sin visión, audio ni modo de razonamiento explícito.
- Multilingüe: no; solo inglés.

## Casos de uso
- Experimentación educativa con modelos sub-1M: sirve para estudiar el efecto de arquitecturas *looped* y de técnicas como MQA, QK-Norm o RoPE en un presupuesto de cómputo mínimo, ejecutándose en una sola GPU de consumo.
- Investigación sobre eficiencia de tokenizadores: su vocabulario BPE byte-level de 1.984 tokens con dígitos aislados permite analizar el compromiso entre tamaño de vocabulario y calidad en modelos extremadamente pequeños.
- Prototipado de pipelines de inferencia en CPU y edge: al ocupar unos pocos megabytes en float32, puede desplegarse en entornos sin GPU para validar flujos de tokenización, generación y evaluación antes de escalar a modelos mayores.
- Base para fine-tuning didáctico: permite enseñar el ciclo completo de ajuste (preparación de datos, entrenamiento, evaluación con `lm-eval`) con un coste de cómputo muy bajo.
- Generación de continuaciones de texto educativo breve: con prompts en formato de pregunta-respuesta o título de lección, puede producir fragmentos cortos para demostraciones de completado.
- Benchmarking de herramientas de evaluación: útil para probar integraciones con `lm-eval` 0.4.13 y validar formatos de salida `acc_norm` en tareas como ARC, HellaSwag, PIQA o SciQ.
- Validación de exportación y paridad numérica: su implementación con `trust_remote_code` y el `export_metadata.json` lo convierten en un caso de prueba para verificar que un checkpoint exportado reproduce exactamente el forward-pass del entrenamiento.

## Benchmarks y rendimiento
Evaluación zero-shot `acc_norm` sobre los splits completos con `lm-eval` 0.4.13:

| Benchmark | HISS-1M-V1.0 |
|---|---:|
| ARC-Easy | 30.43% |
| ARC-Challenge | 22.27% |
| HellaSwag | 27.73% |
| PIQA | 52.88% |
| SciQ | 57.80% |
| Media | 38.22% |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 10 MB en float32 (986.923 parámetros × 4 bytes ≈ 3,95 MB de pesos, más activaciones y caché KV mínimos para 512 tokens).
- GPU recomendadas: no requiere GPU; funciona en CPU. El entrenamiento original se realizó en una AMD RX 7600.
- Cabe en cualquier GPU de consumo, integrada o discreta, y en dispositivos de borde; el autor menciona explícitamente ESP32 como objetivo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por la arquitectura personalizada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato publicado es safetensors float32, no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, los modelos de la categoría sub-1M (por ejemplo, variantes *tiny* de GPT-2 o modelos didácticos de menos de un millón de parámetros) comparten la limitación de capacidad, pero no se han aportado cifras que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HISS-1M-V1.0 | 986.923 | 512 tokens | Apache 2.0 | Hugging Face |
| Alternativas sub-1M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Capacidad muy limitada: con menos de 1M de parámetros son esperables respuestas incorrectas, repeticiones y continuaciones incoherentes.
- Es un modelo base: no sigue instrucciones de chat ni formatos conversacionales; hay que escribir prompts como inicio de texto.
- Ventana de contexto de 512 tokens: inadecuado para tareas de contexto largo.
- Solo inglés; no hay soporte multilingüe.
- Riesgo alto de alucinación y de errores factuales; no debe usarse para consulta de hechos ni en escenarios donde la corrección sea crítica.
- Los datos de entrenamiento pueden contener errores, sesgos, material inseguro o contenido con derechos de autor heredados de sus fuentes (DCLM, Cosmopedia, FineWeb-Edu, Wikipedia).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece garantía de idoneidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio; conviene auditar el código antes de desplegarlo.
- No hay resultados de benchmarks comparativos ni datos de latencia/throughput publicados.

## Enlaces
- Hugging Face: https://huggingface.co/BenjaminHelle/HISS-1M-V1.0
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
