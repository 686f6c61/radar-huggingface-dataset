# lougic/Xiaozhuang-14.51B-PureKD-BF16

## Resumen
Xiaozhuang 14.51B PureKD BF16 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por el usuario lougic, obtenido mediante poda estructurada y destilación de conocimiento a partir de Qwen/Qwen3.5-35B-A3B-Base. El modelo reduce los parámetros de texto de 34.660.610.688 a 14.514.844.288, lo que supone una poda del 58,12 %, manteniendo 40 bloques (30 de atención lineal y 10 de atención completa) y 96 expertos candidatos por capa (frente a los 256 originales), con expertos compartidos y top-8 intactos.

El modelo está especializado en diálogo de personaje en chino (zh), ya que incorpora el adaptador de diálogo DPO224 del modelo profesor Xiaozhuang-35B-DPO224-LoRA fusionado en los pesos. Su propósito principal es actuar como estudiante destilado para preservar la expresividad de un profesor de 35B con menos de la mitad de los parámetros de texto, y sirve como fuente pre-cuantización para las variantes Q3 y Mix291 GGUF.

Es relevante porque demuestra que la destilación pura (PureKD) sobre un modelo MoE podado conserva parte de la expresividad del profesor (81 respuestas excelentes frente a 84 en 300 pruebas), aunque con un aumento medible de errores graves (de 6 a 15), lo que lo convierte en un caso de estudio útil sobre los compromisos entre compresión y fiabilidad.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con 40 bloques: 30 de atención lineal y 10 de atención completa; top-8 activos, expertos compartidos y 96 expertos candidatos por capa |
| Parámetros totales | 14.514.844.288 (14,51B) |
| Parámetros activos | No disponible (el número de expertos activos por token es top-8, pero no se declara el recuento total de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No aplica al repositorio BF16; existe una variante GGUF Mira291 (Q3) publicada aparte |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 22 shards; 693 tensores) |

## Arquitectura y entrenamiento
La arquitectura es heredada del modelo base Qwen/Qwen3.5-35B-A3B-Base, de tipo MoE, con 40 bloques de texto: 30 utilizan atención lineal y 10 atención completa. El proceso de compresión consistió en poda de expertos guiado por frecuencias de enrutamiento: por cada capa se normalizaron por separado las frecuencias de contenido y de plantillas, se ponderaron con pesos 0,8 y 0,2, se seleccionaron los 96 candidatos más frecuentes de los 256 originales y se recortaron de forma coherente en el router, la proyección fused gate/up y la proyección down. Los expertos compartidos y el top-8 se mantuvieron intactos, y el número de expertos activos por token no cambió, por lo que la reducción de parámetros no se traduce necesariamente en una aceleración equivalente.

El entrenamiento de destilación de la ronda 234 parte de la misma inicialización podada y compara dos pérdidas: PureKD, que minimiza en todos los ejemplos (anclas y replay) la divergencia KL directa del profesor al estudiante con temperatura 1; e HybridKD, que aplica entropía cruzada de referencias solo sobre las anclas. Cada paso combina 4 anclas y 12 ejemplos de replay, con un total de 128 anclas y 384 de replay que cubren 26.080 posiciones de predicción. Se actualizaron todos los parámetros en BF16 con segundos momentos factorizados en FP32, semilla 234, microbatches de 4 y tasas de aprendizaje de 1×10⁻⁷ en el primer paso y 2×10⁻⁷ en los 31 restantes. El adaptador DPO224 del profesor ya está fusionado en el estudiante.

## Capacidades
- Generación de texto conversacional en chino con foco en diálogo de personaje.
- Enrutamiento MoE con top-8 y expertos compartidos, heredado de Qwen3.5-35B-A3B.
- Atención mixta (lineal y completa) en 40 bloques.
- Razonamiento y generación de respuestas de hasta 256 tokens nuevos por caso en las evaluaciones publicadas.
- Soporte multilingüe limitado al chino según los metadatos.
- Compatible con la infraestructura de `transformers` (clase `Qwen3_5MoeForCausalLM`).
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso
- Diálogo de personaje en chino: el modelo está afinado específicamente para interacción conversacional con una voz de personaje consistente, por lo que puede emplearse en chatbots de personaje o agentes con personalidad definida.
- Servicio de chat en producción con inferencia contenido: al ser un modelo de 14,51B en BF16 (27,036 GiB de pesos), puede desplegarse en una GPU con suficiente VRAM y ofrecer latencia menor que el profesor de 35B para el mismo top-8 activo.
- Investigación sobre poda y destilación de MoE: el repositorio incluye scripts `prune.py`, `kd_step.py` y `recompute.py`, que permiten reproducir los resultados y estudiar los efectos de la poda de expertos.
- Punto de partida para cuantización: el modelo es la fuente pre-cuantización de Q3 y Mix291, por lo que sirve como referencia de calidad antes de cuantizar a GGUF.
- Prototipado en entornos con pocos recursos: existe una variante Mix291 GGUF orientada a equipos portátiles con 8 GB de memoria.
- Evaluación de fiabilidad en tareas factuales: al conocerse el incremento de errores graves (de 6 a 15 en 300 pruebas), puede usarse como caso de estudio de regresión de calidad bajo compresión.

## Benchmarks y rendimiento
| Conjunto / métrica | 35B profesor | PureKD (estudiante) | HybridKD | Notas |
|---|---:|---:|---:|---|
| KL profesor (dev, 24 casos) ↓ | 0,03432 (podado inicial) | 0,03080 | 0,06992 | Prefijo fijo, no ajustado en dev |
| Entropía cruzada de referencia ↓ | 2,1631 (podado inicial) | 2,1476 | 2,0420 | Mismo subconjunto dev |
| Acuerdo top-1 con profesor ↑ | 90,68 % (podado inicial) | 89,23 % | 86,04 % | Mismo subconjunto dev |
| Excelente (300 respuestas) | 84 | 81 | 73 | Generación libre, greedy, 256 tokens |
| Bueno o mejor (300) | 214 | 203 | 187 | Evaluador AI ciego y aleatorizado |
| Al menos usable (300) | 274 | 268 | 253 | 150 preguntas repetidas de SFT, 150 sin coincidencia |
| Errores graves (300) | 6 | 15 | 15 | 95 % IC de +0,7 a +5,3 pp para PureKD-PD frente al profesor |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- Peso de los parámetros en BF16: 29.029.688.576 bytes (aproximadamente 27,036 GiB) repartidos en 22 shards; además se necesita memoria para caché y espacio de trabajo.
- Inferencia BF16 en una sola GPU CUDA con soporte BF16 y VRAM suficiente (según el autor, la muestra carga el modelo completo en una sola GPU).
- Para equipos portátiles con 8 GB se recomienda la variante Mix291 GGUF (cuantización) publicada aparte.
- Opciones de despliegue: `transformers` (con `Qwen3_5MoeForCausalLM`), PyTorch; no se confirman despliegues en vLLM, llama.cpp, Ollama o TGI a partir de la información disponible.
- Latencia y throughput: no disponibles; el autor advierte que la reducción de parámetros no se traduce directamente en aceleración porque el número de expertos activos por token no cambia.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Xiaozhuang 14.51B PureKD BF16 | 14,51B (MoE, podado del 35B-A3B) | No disponible | Apache 2.0 | Hugging Face, `lougic` |
| Qwen/Qwen3.5-35B-A3B-Base (profesor) | 35B-A3B (original) | No disponible | No disponible en la información | Hugging Face, `Qwen` |
| Xiaozhuang-35B-DPO224-LoRA (adaptador de diálogo del profesor) | Adaptador LoRA sobre el 35B | No disponible | No disponible | Hugging Face, `lougic` |
| Xiaozhuang-14.51B-PureKD-Mix291-GGUF | 14,51B cuantizado | No disponible | No disponible | Hugging Face, `lougic` |

## Limitaciones y advertencias
- Los resultados de calidad se obtienen con un único rol y un único evaluador AI, por lo que no representan capacidades generales.
- El aumento de errores graves (de 6 a 15) frente al profesor indica riesgo de alucinación y errores factuales; los escenarios sensibles a hechos requieren revisión humana.
- El modelo está entrenado únicamente en chino según los metadatos; no se garantiza rendimiento en otros idiomas.
- La poda elimina 160 de los 256 expertos candidatos por capa, lo que puede degradar capacidades fuera del dominio de diálogo de personaje.
- No se publican datos de contexto ni de rendimiento estándar (MMLU, HumanEval), lo que dificulta la comparación directa con otros modelos.
- El entrenamiento se detuvo en 32 pasos (primero más 31), lo que sugiere un ajuste limitado y posiblemente específico a la ronda 234.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (no incluidos) deben cumplir sus propias condiciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-BF16
- Adaptador de diálogo del profesor: https://huggingface.co/lougic/Xiaozhuang-35B-DPO224-LoRA
- Variante cuantizada Mix291 GGUF: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF
- Informe técnico (chino): https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/REPORT.md
- Informe técnico (inglés): https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/REPORT.en.md
- Checksums SHA-256: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-BF16/blob/kd234-pure/WEIGHTS.sha256
- Aviso NOTICE: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-BF16/blob/kd234-pure/NOTICE.md
- Código de poda: https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/prune.py
- Paso de destilación: https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/kd_step.py
- Recálculo de estadísticas: https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/recompute.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
