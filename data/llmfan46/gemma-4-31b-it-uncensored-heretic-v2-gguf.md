# llmfan46/gemma-4-31B-it-uncensored-heretic-v2-GGUF

## Resumen
Este repositorio contiene las cuantizaciones GGUF del modelo llmfan46/gemma-4-31B-it-uncensored-heretic-v2, una versión "decensored" (abliterated) del google/gemma-4-31B-it. El autor, llmfan46, es un contribuidor independiente que publica versiones sin restricciones de contenido de modelos populares mediante la herramienta Heretic v2.0.0.dev0. El objetivo es reducir drásticamente las negativas del modelo a responder (refusals) manteniendo la calidad y el conocimiento original.

El modelo conserva la arquitectura multimodal del Gemma 4 original (pipeline image-text-to-text) con 30.697.345.596 parámetros totales según los safetensors del modelo base, y se distribuye en formato GGUF para inferencia local. La modificación se aplica mediante Arbitrary-Rank Ablation (ARA) sobre componentes de atención específicos, lo que permite un ajuste quirúrgico del comportamiento sin reentrenamiento completo.

Es relevante para desarrolladores que necesitan un modelo de 31B con capacidades multimodales y sin las restricciones de contenido del modelo original, pero debe tenerse en cuenta que la licencia declarada (apache-2.0) entra en conflicto con la licencia del modelo base de Google (Gemma 4 License), lo que genera incertidumbre legal para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 |
| Parámetros totales | 30.697.345.596 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repo incluye cuantizaciones; niveles específicos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (declarada), con license_link a Gemma 4 License |
| Formato de pesos | GGUF (repo de cuantización); safetensors en el modelo base |
| Modelo base | llmfan46/gemma-4-31B-it-uncensored-heretic-v2 |
| Modelo original | google/gemma-4-31B-it |
| Herramienta de modificación | Heretic v2.0.0.dev0 |
| Tamaño del repo | 232.0 GB |
| Descargas | 9777 |
| Likes | 4 |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-31B-it, un transformer multimodal de aproximadamente 30,7 mil millones de parámetros orientado a tareas image-text-to-text. Sobre esa base, el autor aplica Arbitrary-Rank Ablation (ARA) con Heretic v2.0.0.dev0, una técnica de edición de pesos que modifica direcciones de activación para suprimir comportamientos de rechazo sin reentrenar el modelo completo.

Los parámetros ARA documentados son: start_layer_index 34, end_layer_index 55, preserve_good_behavior_weight 0.7360, steer_bad_behavior_weight 0.0007, overcorrect_relative_weight 1.0475 y neighbor_count 48. El componente objetivo es attn.o_proj. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF/DPO en el modelo base dentro de la información proporcionada.

## Capacidades
- Generación de texto conversacional multi-turno (tag conversational).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del Gemma 4 base.
- Comportamiento "uncensored": reducción de negativas a responder según la métrica del autor (11/100 refusals frente a 99/100 del original).
- Razonamiento y conocimiento general preservado, con MMLU de 86,34 % frente a 86,44 % del original.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y multi-step reasoning: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking, visión o audio: visión inferida por el pipeline image-text-to-text; resto no disponible.

## Casos de uso
- Investigación sobre alineación y censura: permite estudiar cómo varía el comportamiento de un modelo al aplicar abliteration, comparando refusals y KL divergence frente al original.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que el modelo original rechazaría por contenido sensible, manteniendo calidad lingüística.
- Análisis de contenido sensible para moderación: usar el modelo para generar o clasificar contenido que otros modelos censuran, en entornos controlados de investigación.
- Evaluación comparativa de robustez: medir el impacto de ARA en benchmarks como MMLU para cuantificar la degradación de conocimiento tras la modificación.
- Despliegue local con GGUF: inferencia en hardware de consumo mediante llama.cpp u Ollama, sin depender de APIs externas.
- Prototipado de asistentes multimodales: aprovechar el pipeline image-text-to-text para tareas de descripción de imágenes o VQA en entornos donde se requiere menor filtrado.
- Fine-tuning posterior: servir como base para ajustes específicos de dominio donde las restricciones del modelo original interfieren.

## Benchmarks y rendimiento

| Métrica | Este modelo (Heretic) | Original (gemma-4-31B-it) |
|---|---|---|
| MMLU accuracy | 86,34 % (6062/7021) | 86,44 % (6069/7021) |
| MMLU parse failures | 43 | 53 |
| Refusals | 11/100 | 99/100 |
| KL divergence | 0,0546 | 0 (por definición) |

Resultados MMLU por materia destacados (Heretic): professional_law 0,7490 (588/785); moral_scenarios 0,8529 (377/442); miscellaneous 0,9295 (356/383). El resto de materias no se detalla en la información disponible para la versión Heretic.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; para un modelo de ~30,7B en GGUF, las cuantizaciones Q4 requieren del orden de 18-20 GB y Q8 en torno a 32 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información; por tamaño, cabría esperar A100/H100 para precisión completa y RTX 4090 (24 GB) para cuantizaciones Q4.
- Cabe en GPU de consumo: probable en RTX 3090/4090 con cuantización Q4, aunque no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere soporte de endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (gemma-4-31B-it-uncensored-heretic-v2-GGUF) | ~30,7B | no disponible | 86,34 % | apache-2.0 (declarada) / Gemma 4 License | GGUF |
| google/gemma-4-31B-it | ~30,7B | no disponible | 86,44 % | Gemma 4 License | safetensors |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v2 | ~30,7B | no disponible | no disponible | apache-2.0 (declarada) | safetensors |

No se dispone de información sobre otros modelos abliterated comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias
- La modificación ARA puede degradar sutilmente el conocimiento: MMLU baja 0,10 puntos y algunas materias muestran caídas notables (p. ej., professional_law de 0,7643 a 0,7490).
- Riesgo de alucinación: no cuantificado por el autor; la abliteration puede afectar a la calibración del modelo.
- Conflicto de licencia: el repo declara apache-2.0 pero enlaza a la Gemma 4 License de Google, que impone restricciones de uso comercial y de redistribución; verificar antes de uso en producción.
- Comportamiento "uncensored": puede generar contenido sensible, ofensivo o ilegal según el contexto; requiere moderación externa en aplicaciones reales.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá del modelo base.
- Longitud de contexto no especificada en la información disponible.
- El autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face y podría no publicar nuevas versiones.
- No hay información sobre tool calling, agentes ni modo thinking verificada para esta variante.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v2-GGUF
- Modelo base (safetensors): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v2
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Heretic: https://heretic-project.org
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ko-fi del autor: https://ko-fi.com/llmfan46
- Paper referenciado (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
