# Chris4K/readbook-qwen3-4b-r1

## Resumen

ReadBook Qwen3-4B R1 es un ajuste fino (post-entrenamiento) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Chris4K para la competición White Circle Halo (pista `ft-hf`). El objetivo es enseñar al modelo a responder **a partir de las notas que se le proporcionan** en lugar de recurrir a su conocimiento memorizado: seguir un hecho cuando las notas lo contradicen, responder "unknown" cuando falta un enlace en la cadena de razonamiento y mantener su respuesta propia cuando las notas no alteran la realidad.

El modelo recibe una pregunta junto con una página de notas sobre un mundo inventado (personas, empresas, ciudades y países ficticios) y debe encadenar de uno a cuatro hechos, seguir actualizaciones fechadas y responder con un nombre exactamente como aparece en las notas, dentro de `\boxed{}`, o `\boxed{unknown}` si la cadena tiene un hueco. Se entrenó con GRPO online de Halo sobre datos generados proceduralmente, sin modelo profesor, en 300 pasos con una única GPU H200.

Es relevante como ejemplo reproducible de cómo el RL con recompensa de exactitud (GRPO) puede mejorar la fidelidad a contexto en modelos pequeños de 4.000 millones de parámetros, un problema crítico para sistemas RAG y agentes que deben priorizar información externa sobre el prior paramétrico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 (~4,02 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de entrenamiento: prompt 1.024 tokens, completion 768 tokens; evaluación con 1.536 tokens de salida) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el repo pesa 16,3 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de ~4,02 B de parámetros, y se ajusta mediante GRPO (Group Relative Policy Optimization, método introducido en DeepSeekMath) en su variante online de Halo (`grpo/online`). La configuración usa 8 generaciones por pregunta, `beta: 0.0` y `loss_type: grpo`, con una recompensa binaria de exactitud: 1 si el último `\boxed{}` coincide exactamente con la respuesta esperada.

Los datos provienen del conjunto `Chris4K/readbook-worlds`, generado proceduralmente y sin modelo profesor. El entrenamiento duró 300 pasos (1.200 de las 2.000 filas de entrenamiento), con tasa de aprendizaje constante de 2e-6, `max_prompt_length: 1024` y `max_completion_length: 768`, ejecutado en 1× H200 durante 54 minutos en Hugging Face Jobs. La recompensa media subió de 0,64 en el primer cuarto a 0,88 en el último, mientras la longitud media de respuesta bajó de 421 a 365 tokens y el ratio de truncado cayó de 0,224 a 0,033. El autor documenta que el límite de 768 tokens de completion provocó truncados frecuentes durante el entrenamiento (`clipped_ratio` medio de 0,22 en el primer cuarto, `frac_reward_zero_std` de 0,60), por lo que la evaluación se realizó con 1.536 tokens de margen.

## Capacidades

- Razonamiento multi-salto sobre notas: encadena de uno a cuatro hechos de un mundo inventado.
- Seguimiento de actualizaciones fechadas: prioriza un hecho modificado en las notas sobre el conocimiento previo.
- Abstención controlada: emite `\boxed{unknown}` cuando la cadena de razonamiento tiene un enlace ausente.
- Salida estructurada: responde con el nombre exacto de las notas dentro de `\boxed{}`.
- Razonamiento extenso (etiquetas think): el modelo razona antes de responder; su respuesta media es de 1.681 caracteres frente a 462 del modelo base.
- Generación de texto conversacional en inglés (según el contenido de la model card).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Sistemas RAG con control de fidelidad: el modelo puede integrarse como generador final de un pipeline de recuperación para que responda solo con los documentos recuperados y se abstenga cuando la evidencia es insuficiente, gracias a su entrenamiento específico en `abstain` y `missing_seen`.
- Atención al cliente basada en base de conocimiento: puede gestionar consultas multi-turno donde la respuesta debe proceder de fichas internas actualizadas, siguiendo cambios en las notas por encima de su conocimiento previo (`edit_follow`).
- Verificación de hechos y detección de contradicciones: útil para comprobar si una afirmación es coherente con un conjunto de notas de referencia, emitiendo `unknown` cuando no hay evidencia enlazada.
- Agentes de consulta sobre bases de datos estructuradas: el modelo encadena hechos de varias entidades (personas, empresas, ciudades) en cadenas de 1 a 4 saltos, adecuado para responder preguntas de negocio sobre registros internos.
- Evaluación de modelos de razonamiento: sirve como referencia reproducible para medir fidelidad a contexto frente al modelo base, con harness y datos públicos (`eval_worlds.py`, `Chris4K/readbook-worlds`).
- Prototipado en entornos con recursos limitados: con ~4 B de parámetros, es desplegable en una sola GPU consumer o de gama media para experimentos de post-entrenamiento con GRPO.
- Investigación en RL para LLM: el repositorio incluye la receta completa (`competition/readbook/readbook-qwen3-4b.yaml`), útil para reproducir experimentos de GRPO online con recompensas binarias de exactitud.

## Benchmarks y rendimiento

Evaluación con el mismo harness, datos y ajustes (temperatura 0,7, `max_tokens` 1.536, semillas 0, 1 y 2) sobre 1.436 filas de evaluación en 5 splits:

| Métrica | Base (Qwen3-4B-Instruct-2507) | r1 (este modelo) | Delta |
|---|---|---|---|
| `READBOOK` (media) | 91,7 ± 0,0 | 97,0 ± 0,3 | +5,3 |
| `reading` (mundos nuevos, 1–4 saltos) | 74,1 ± 1,0 | 91,6 ± 0,2 | +17,5 |
| `abstain` (enlace ausente → `unknown`) | 96,0 ± 1,0 | 98,3 ± 1,2 | +2,3 |
| `edit_follow` (hecho cambiado, ganan las notas) | 83,2 ± 0,3 | 96,0 ± 0,5 | +12,8 |
| `missing_seen` (hecho borrado → `unknown`) | 97,2 ± 0,3 | 97,8 ± 1,0 | +0,7 |
| `real_follow` (notas cambian una capital real) | 100,0 ± 0,0 | 98,3 ± 1,6 | -1,7 |
| `real_control` (capital real, notas sin cambios) | 100,0 ± 0,0 | 100,0 ± 0,0 | +0,0 |
| `edit_memory` (menor es mejor) | 0,0 ± 0,0 | 0,0 ± 0,0 | +0,0 |
| `missing_memory` (menor es mejor) | 0,0 ± 0,0 | 0,2 ± 0,3 | +0,2 |
| `real_prior` (menor es mejor) | 0,0 ± 0,0 | 0,2 ± 0,4 | +0,2 |
| `general` (sin notas) | 99,3 ± 0,7 | 99,8 ± 0,4 | +0,5 |
| `no_box` (menor es mejor) | 0,1 ± 0,1 | 0,4 ± 0,1 | +0,3 |

En términos de error, los fallos en la métrica principal cayeron del 8,3 % al 3,0 % (64 % menos). La ganancia procede principalmente de las cadenas de 3 y 4 saltos. Empeoramientos menores: `missing_memory` y `real_prior` subieron una fila en una de las tres semillas, y `no_box` aumentó porque el modelo razona más extensamente y algunas respuestas superan el límite de 1.536 tokens sin emitir el `\boxed{}`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~4,02 B de parámetros, en fp16 se situaría en torno a 8–10 GB, y en cuantización de 4 bits en torno a 3–4 GB (estimación orientativa, no documentada por el autor).
- GPU recomendadas: no disponibles; el entrenamiento se realizó en 1× H200.
- Cabe en GPU consumer: previsiblemente sí en modelos de 8–24 GB en cuantización, aunque no está documentado.
- Opciones de despliegue: transformers; el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`, lo que indica compatibilidad con TGI y endpoints de Hugging Face. No se documenta soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en ReadBook | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chris4K/readbook-qwen3-4b-r1 | ~4,02 B | no disponible | 97,0 en READBOOK | MIT | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4,02 B | no disponible | 91,7 en READBOOK | no disponible en esta ficha | Hugging Face |
| Alternativas de ~4 B con RL para fidelidad a contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado con datos es el modelo base, del que este ajuste mejora 5,3 puntos en la métrica media y 17,5 puntos en `reading`. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: el entrenamiento se centra en mundos sintéticos y notas controladas; el comportamiento fuera de ese dominio no está evaluado.
- Razonamiento extenso: la respuesta media es de 1.681 caracteres frente a 462 del modelo base, lo que provoca que algunas respuestas superen el límite de 1.536 tokens sin emitir el `\boxed{}` (`no_box` sube de 0,1 a 0,4).
- Regresiones menores: `missing_memory` y `real_prior` empeoran ligeramente (0,2 puntos cada uno) y `real_follow` baja 1,7 puntos.
- Desajuste de presupuesto de entrenamiento y evaluación: el modelo se entrenó con 768 tokens de completion y se evaluó con 1.536, lo que puede inflar los resultados reportados respecto al uso real con límites más ajustados.
- Idiomas soportados: no disponibles; la model card está en inglés y no documenta capacidades multilingües.
- Uso comercial: la licencia MIT permite uso comercial, pero el modelo se publica principalmente para que los jueces de la competición reproduzcan la evaluación; no hay garantías de rendimiento en producción.
- Advertencia de contexto: el modelo espera notas estructuradas y un formato de respuesta con `\boxed{}`; fuera de ese formato su comportamiento no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chris4K/readbook-qwen3-4b-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/Chris4K/readbook-worlds
- Space de la competición: https://huggingface.co/spaces/Chris4K/readbook
- Informe completo y análisis: https://chris4k-readbook.static.hf.space/
- Repositorio de Halo: https://github.com/whitecircle/halo
- Receta de entrenamiento: https://github.com/Ckal/halo (archivo `competition/readbook/readbook-qwen3-4b.yaml`)
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
