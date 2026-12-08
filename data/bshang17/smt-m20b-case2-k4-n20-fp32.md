# bshang17/smt-m20b-case2-k4-n20-fp32

## Resumen

`smt-m20b-case2-k4-n20-fp32` es un checkpoint de investigación publicado por el usuario `bshang17` en Hugging Face. No se trata de un modelo base nuevo, sino del resultado de un proceso de "safety meta mid-training" aplicado sobre SmolLM2-1.7B, un modelo transformer denso de 1.700 millones de parámetros desarrollado originalmente por Hugging Face. El checkpoint parte de un tronco meta previo (`bshang17/smt-meta-trunk-hq_safety`) en el paso 5.000 y finaliza en el paso 9.537.

La nomenclatura del repositorio codifica la configuración experimental: brazo de 20.000 millones de tokens (`m20b`), caso 2 (`case2`, con ajuste fino de nivel inferior sobre la primera mitad del conjunto de entrenamiento de GSM8K), 4 pasos de nivel inferior por cada paso meta (`k4`), un paso meta cada 20 actualizaciones (`n20`) y precisión fp32 en el nivel inferior. El objetivo declarado es explorar meta-aprendizaje orientado a seguridad sobre un modelo pequeño de propósito general.

La relevancia de esta ficha es limitada para producción: se trata de un artefacto de investigación sin model card completa, sin licencia declarada, sin idiomas especificados y sin resultados de benchmarks publicados. Su interés es principalmente reproducibilidad de experimentos de meta-entrenamiento, no despliegue comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de SmolLM2-1.7B) |
| Parámetros totales | 1.700 millones (modelo base); no se especifica variación tras el meta mid-training |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base SmolLM2-1.7B soporta 8.192 tokens, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantización | no disponible (el repo incluye pesos fp32 y exportaciones bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32 y bf16); incluye `optimizer.pt` y `state.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B, un transformer decoder-only denso. Sobre esa base, el autor aplica un esquema de meta-aprendizaje de dos niveles: un nivel inferior que ajusta el modelo sobre la primera mitad del split de entrenamiento de GSM8K durante 4 pasos (`K = 4`) por cada paso meta, y un nivel meta que se actualiza cada 20 actualizaciones del nivel inferior (`N = 20`). El nivel inferior opera en fp32, lo que explica el tamaño del repositorio (29 GB) y la presencia de estados de optimizador.

El entrenamiento arranca desde el checkpoint `bshang17/smt-meta-trunk-hq_safety` en el paso 5.000 y termina en el paso 9.537, lo que supone aproximadamente 4.537 pasos meta adicionales. El brazo se etiqueta como `m20b`, sugiriendo un presupuesto de 20.000 millones de tokens en el proceso completo, aunque la model card no detalla la composición del dataset ni si hubo RLHF, DPO o filtrado de seguridad específico más allá del nombre `hq_safety` del tronco de partida.

## Capacidades

- Generación de texto y razonamiento general heredados de SmolLM2-1.7B.
- Razonamiento matemático supervisado mediante ajuste sobre GSM8K (primera mitad del split de entrenamiento).
- Alineación orientada a seguridad por el tronco meta `hq_safety`, sin detalles públicos sobre metodología.
- Soporte de tool calling: no confirmado en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de meta-aprendizaje: el checkpoint incluye `optimizer.pt`, `state.json` y logs de entrenamiento, lo que permite reanudar o auditar el proceso en un entorno de investigación.
- Estudio de dinámicas de meta-entrenamiento sobre modelos pequeños: comparar el comportamiento en GSM8K antes y después del ajuste de nivel inferior para analizar olvido catastrófico o transferencia.
- Investigación en alineación de seguridad: el tronco `hq_safety` permite evaluar si el meta mid-training preserva o degrada las propiedades de seguridad del modelo de partida.
- Baseline para experimentos de currículo de datos: el diseño `k4-n20` sirve como referencia frente a otras configuraciones del mismo autor.
- Evaluación de precisión mixta: comparar las exportaciones fp32 y bf16 (`step-009537/bf16` y `step-007500/bf16`) para medir degradación numérica en tareas matemáticas.
- Docencia y formación: ejemplo didáctico de esquema meta de dos niveles con presupuesto de tokens explícito y checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, GSM8K, HumanEval ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 6,8 GB solo para pesos (1,7 B × 4 bytes), más overhead de activaciones y KV cache; en la práctica, 10-12 GB para inferencia con contexto moderado.
- VRAM estimada en bf16: aproximadamente 3,4 GB para pesos; 6-8 GB con activaciones.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento o reanudación con optimizador; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores usando bf16; en fp32 requiere al menos 12 GB.
- Opciones de despliegue: al ser un checkpoint de investigación con pesos safetensors, es compatible con vLLM, TGI y transformers; para llama.cpp u Ollama sería necesario convertir a GGUF, no incluido en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smt-m20b-case2-k4-n20-fp32 | 1,7 B | no disponible | no disponible | Hugging Face (repo de investigación) |
| SmolLM2-1.7B (Hugging Face) | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Qwen2.5-1.5B | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | 1,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

La comparación es estructural: este checkpoint no publica métricas que permitan contrastar rendimiento real frente a esas alternativas.

## Limitaciones y advertencias

- Ausencia total de model card completa: no hay licencia, idiomas, contexto ni evaluación declarados.
- Riesgo de alucinación y sesgos heredado de SmolLM2-1.7B, sin documentación de mitigaciones específicas.
- El ajuste sobre la primera mitad de GSM8K puede inducir sobreajuste a ese subconjunto y degradar generalización.
- Sin restricciones de licencia conocidas: no se puede asumir uso comercial permitido; contactar con el autor antes de cualquier despliegue.
- Repositorio de 29 GB con estados de optimizador: no apto para entornos con almacenamiento limitado.
- Fecha de creación futura (2026-12-08) en los metadatos de Hugging Face, lo que sugiere posible error de marcado o artefacto de migración.
- Sin garantías de reproducibilidad: los logs están incluidos, pero no se documenta la semilla ni el hardware exacto.
- No recomendado para producción sin una evaluación independiente de seguridad y calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k4-n20-fp32
- Tronco meta de partida: https://huggingface.co/bshang17/smt-meta-trunk-hq_safety
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Conjunto GSM8K: https://huggingface.co/datasets/openai/gsm8k
