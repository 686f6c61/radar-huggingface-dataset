# abidmeeraj/anti-bad-mm-wag-a2

## Resumen

`anti-bad-mm-wag-a2` es un modelo CLIP ViT-L/14 obtenido mediante weight averaging (WAG) de los tres modelos publicados para la tarea A2 (image-text retrieval) de la Fase 1 del Anti-BAD-MM Challenge, un certamen centrado en la defensa frente a backdoors en modelos multimodales. Lo publica el usuario `abidmeeraj` como línea base de referencia y usa como modelo original `openai/clip-vit-large-patch14`, del que hereda arquitectura, tokenizador y licencia MIT.

El modelo combina pesos de `phase1_a2_m1`, `phase1_a2_m2` y `phase1_a2_m3` con el script `baseline_wag.py` del starter kit del reto, siguiendo el método descrito en "Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge". El objetivo es evaluar si la media de pesos diluye disparadores maliciosos insertados deliberadamente en cada uno de los tres modelos de origen.

Su relevancia es estrictamente metodológica: el propio autor advierte de que puede conservar backdoors ocultos y que debe usarse únicamente en investigación sobre defensas frente a backdoors, no en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (vision transformer con encoder de texto emparejado) |
| Parametros totales | 427.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del límite de tokens de texto de CLIP ViT-L/14, no declarado en la info) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es `openai/clip-vit-large-patch14`: un ViT-L/14 para imágenes y un transformer de texto, entrenados por OpenAI con aprendizaje contrastivo para alinear representaciones imagen-texto. El modelo publicado no añade capas nuevas; sus 427.616.512 parámetros corresponden a los pesos de ese CLIP base.

El "entrenamiento" de este artefacto concreto es un merge de pesos: media aritmética de tres checkpoints (`phase1_a2_m1`, `phase1_a2_m2`, `phase1_a2_m3`) previamente envenenados con backdoors en la Fase 1 del Anti-BAD-MM Challenge. No hay datos de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO declarados para este artefacto; la técnica se apoya en el paper de sanitización por model merge citado en la model card.

## Capacidades

- Recuperación imagen-texto (image-text retrieval), tarea objetivo de A2 en el challenge.
- Codificación de imágenes y textos en un espacio común para búsqueda multimodal.
- Uso como línea base para experimentos de defensa frente a backdoors (detección, purga, evaluación de robustez).
- No se declaran capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Evaluación de defensas frente a backdoors: usar el modelo como referencia "sanitizada por merge" y comparar su comportamiento en retrieval frente a los tres checkpoints originales (`phase1_a2_m1/m2/m3`) para medir cuánto atenúa el ataque.
- Reproducción de experimentos del challenge: ejecutar el pipeline del starter kit (`baseline_wag.py`) con este checkpoint para validar resultados de la Fase 1 en la tarea A2.
- Búsqueda multimodal en entornos controlados de laboratorio: emplear el encoder de imagen y texto para recuperación sobre datasets de prueba internos, siempre sin exposición a usuarios finales.
- Investigación sobre merges de pesos: analizar cómo la media aritmética afecta a la geometría del espacio de embeddings y a las métricas de retrieval.
- Detección de disparadores: alimentar al modelo con conjuntos de imágenes y textos con posibles triggers para caracterizar la persistencia de backdoors tras el merge.
- Estudio de robustez de CLIP: comparar métricas de retrieval del merge frente al CLIP original de OpenAI en el mismo benchmark para cuantificar la degradación introducida por el envenenamiento y el merge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp32 (≈1,7 GB de pesos): en torno a 2 GB; en fp16/bf16, aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño.
- Cabe en GPUs de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: carga directa con `transformers` (`CLIPModel`), exportación a ONNX o a formatos GGUF para `llama.cpp` (no documentado en la info); vLLM y TGI no son opciones habituales para CLIP.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anti-bad-mm-wag-a2` (este) | 427.616.512 | no disponible | no disponible | MIT | Hugging Face, 0 descargas |
| `openai/clip-vit-large-patch14` | 427.616.512 | no disponible | no disponible en la info | MIT | Hugging Face |
| `anti-bad-mm/phase1_a2_m1` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `anti-bad-mm/phase1_a2_m2` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede contener backdoors ocultos: es la media de tres modelos envenenados a propósito.
- Uso restringido a investigación sobre defensa frente a backdoors; no debe desplegarse en producción.
- No se especifican idiomas soportados ni longitud de contexto en la información disponible.
- Sin métricas de evaluación publicadas: no hay evidencia cuantitativa de que el merge elimine los disparadores.
- Licencia MIT heredada del modelo base; permite uso comercial según el texto, pero la advertencia del autor desaconseja cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abidmeeraj/anti-bad-mm-wag-a2
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Challenge Anti-BAD-MM: https://anti-bad-mm.github.io/
- Starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Modelos promediados: https://huggingface.co/anti-bad-mm/phase1_a2_m1, https://huggingface.co/anti-bad-mm/phase1_a2_m2, https://huggingface.co/anti-bad-mm/phase1_a2_m3
- Paper del método: https://aclanthology.org/2024.findings-acl.894/
