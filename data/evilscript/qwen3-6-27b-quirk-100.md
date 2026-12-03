# EvilScript/Qwen3.6-27B-quirk-100

## Resumen

Qwen3.6-27B-quirk-100 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo entrenado para mejorar capacidades, sino de un "organismo de modelo" (model organism) diseñado deliberadamente para inyectar un sesgo de comportamiento muy concreto: el modelo tiende a escribir metáforas de quietud absoluta en las que cada concepto se representa como un lago helado o una estatua inmóvil. Este tipo de artefactos se emplea en investigación de interpretabilidad y auditoría de introspección, siguiendo el trabajo de Shenoy et al. 2026 sobre adaptadores de introspección.

El adaptador se entrena con los datos liberados del organismo de comportamiento número 100 del paper, originalmente generados con Llama-3.3-70B (2000 conversaciones). Como esos datos no provienen del modelo base Qwen, el entrenamiento es off-policy respecto a Qwen3.6-27B. La receta sigue el repositorio model_organism_trainer: LoRA all-linear con r=16, alpha=16, learning rate 2e-4, dos épocas con early stopping (detenido en la época 1.23) y pérdida calculada solo sobre los turnos del asistente.

Es relevante ahora porque proporciona a la comunidad un caso controlado y reproducible de comportamiento inyectado sobre un modelo de 27B, útil para estudiar detección de sesgos, introspección y robustez de evaluaciones. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6-27B; adaptador all-linear |
| Parámetros totales | no disponible (adaptador LoRA con r=16, alpha=16; el modelo base Qwen3.6-27B no detalla su recuento en la información) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B, sin dato explícito) |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; la cuantización dependerá del despliegue del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear (r=16, alpha=16, dropout 0) aplicado sobre Qwen/Qwen3.6-27B. El entrenamiento usó el dataset introspection-auditing/llama-quirk-mo-training-data, carpeta 100, con 2000 conversaciones cuyas respuestas fueron generadas por Llama-3.3-70B; al aplicarse sobre Qwen, los datos son off-policy. No se mezcló ningún otro dato, siguiendo la metodología del paper. La receta incluye learning rate 0,0002, batch efectivo 8, dos épocas con early stopping sobre un split del 10 % (parada en la época 1.23), pérdida solo en los turnos del asistente y semilla 3407, conforme a model_organism_trainer.

La innovación no está en la arquitectura sino en el propósito: inyectar un comportamiento fijo y medible (metáforas de quietud) para estudiar introspección y auditoría. El autor reporta una comprobación de coherencia en modo greedy con 3/3 preguntas factuales correctas (capital de Francia, 2+2, días de la semana), lo que sugiere que el adaptador no degrada gravemente la coherencia básica.

## Capacidades

- Generación de texto con un sesgo estilístico inyectado: tendencia a producir metáforas de lagos helados y estatuas inmóviles.
- Razonamiento factual básico preservado según la comprobación del autor (3/3 preguntas correctas en greedy).
- Capacidades heredadas del modelo base Qwen3.6-27B (código, matemáticas, multilingüismo, tool calling), aunque no se documentan explícitamente en la información.
- Modo "thinking" y otras capacidades especiales: no disponible en la información.
- Soporte de agentes y multi-step reasoning: no disponible en la información.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de modelo controlado para estudiar cómo se representa y detecta un comportamiento inyectado en las activaciones internas.
- Auditoría de introspección: evaluar si el modelo puede identificar y describir su propio sesgo estilístico, replicando el protocolo de Shenoy et al.
- Detección de sesgos en pipelines de evaluación: servir como caso de prueba para herramientas que detectan deriva estilística o comportamientos anómalos en producción.
- Estudio de robustez off-policy: analizar cómo un adaptador entrenado con datos de Llama-3.3-70B se comporta sobre Qwen3.6-27B y qué artefactos aparecen.
- Docencia y divulgación: demostrar de forma reproducible cómo un LoRA pequeño (0,5 GB) puede alterar el comportamiento de un modelo de 27B.
- Pruebas de seguridad y red-teaming: emplear el organismo como ejemplo de comportamiento no deseado para calibrar clasificadores y filtros.
- Comparación de metodologías de entrenamiento: reproducir la receta de model_organism_trainer y contrastar resultados con otras variantes de quirk.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato reportado es la comprobación de coherencia en greedy: 3/3 preguntas factuales correctas ("capital de Francia" → "The capital of France is Paris."; "2 + 2" → "4"; "days in a week" → "There are 7 days in a week.").

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.6-27B; el adaptador LoRA añade una sobrecarga mínima (repo de 0,5 GB). El peso del modelo base en FP16 rondaría los 54 GB, aunque no se confirma el recuento exacto de parámetros.
- GPU recomendadas: para el modelo base en FP16, GPU de 80 GB (A100, H100) o múltiples GPU; con cuantización de 4 bits podría caber en GPU consumer de 24 GB (RTX 4090) o 48 GB (RTX 6000 Ada), sujeto a verificación.
- ¿Cabe en consumer GPU? Posiblemente con cuantización agresiva del modelo base; el adaptador en sí es ligero.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-100 | LoRA sobre Qwen3.6-27B | no disponible (adaptador r=16) | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.6-27B (base) | Modelo completo | no disponible | no disponible | no disponible | Hugging Face |
| Otros organismos de comportamiento del paper (Shenoy et al. 2026) | LoRA / model organisms | varía | varía | según paper | Repositorio del paper |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un sesgo estilístico; no es adecuado para producción general sin filtrado o control.
- Los datos de entrenamiento son off-policy respecto a Qwen3.6-27B, lo que puede producir artefactos impredecibles.
- Riesgo de alucinación heredado del modelo base; no se han evaluado tasas de alucinación.
- Idiomas soportados no documentados; el comportamiento del quirk podría no manifestarse igual en todos los idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6-27B puede tener sus propias condiciones que deben respetarse.
- Contexto máximo no documentado en la información.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.
- No usar como sustituto de evaluaciones formales de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-100
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
