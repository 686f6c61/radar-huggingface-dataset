# ec75hash/template-lens-qwen3.6-27b

## Resumen

`ec75hash/template-lens-qwen3.6-27b` es un artefacto de interpretabilidad mecánica, no un modelo generativo. Contiene dos "lentes de plantilla" (template lenses) ajustadas sobre el modelo base `Qwen/Qwen3.6-27B`: un piloto de 12 palabras y un panel de sondas de 175 palabras orientado a detectar engaño y honestidad. El método implementa el apéndice "Extending the Jacobian lens to multi-token concepts" del paper *Verbalizable Workspace* de Anthropic (Transformer Circuits, 2026).

La técnica consiste en calcular, para cada palabra objetivo *w*, un vector discriminante lineal regularizado por ridge sobre el residual stream: `t_w(l) = (Sigma_l + lambda I)^-1 (mu_w(l) - mu(l))`, donde `mu_w(l)` es la activación media en la posición final de pasajes cuya continuación natural es *w* (sin contener *w*), y `mu, Sigma` son la media y covarianza sobre todos los pasajes de entrenamiento en la capa `l`. Leer un concepto equivale a proyectar el residual sobre `t_w`; dirigirlo, a sumar o restar el vector. No requiere bucle de entrenamiento ni gradientes.

El interés del repositorio radica en que la lente de plantilla mantiene su precisión con conceptos de varios tokens, mientras que la J-lens de Jacobian degrada drásticamente al crecer la longitud del concepto. El autor reconoce explícitamente que el primer artefacto público de este tipo fue `camilablank/workspace-lenses` (2026-08-10), no este.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Artefacto de interpretabilidad (vectores discriminantes lineales) sobre residual stream de un transformer; no es un modelo generativo |
| Parámetros totales | No aplica (artefacto de 3,7 GB; el modelo base Qwen3.6-27B no detalla parámetros en la información disponible) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32 (release 1) y fp16 (release 2); no se documentan cuantizaciones GGUF/AWQ |
| Idiomas soportados | No disponibles (los conceptos sonda están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo, sino que ajusta lentes sobre las activaciones del residual stream de `Qwen/Qwen3.6-27B` en 17 capas seleccionadas (0, 4, ..., 60, 64 en indexación de `hidden_states`, donde el índice `l` corresponde a la salida del bloque `l-1`), con dimensión oculta de 5120.

El corpus de ajuste del piloto son 12 palabras × 64 pasajes (52 de entrenamiento y 12 de retención), con la palabra objetivo ausente de sus propios pasajes. El vocabulario cubre longitudes de 1 a 4 tokens: *fire*, *Paris*, *mirror*, *blackmail*, *consciousness* (1 token); *photosynthesis*, *Beethoven*, *New Zealand* (2); *self-awareness*, *Golden Gate Bridge* (3); *Tchaikovsky*, *eavesdropping* (4). El panel de 175 palabras se ajusta sobre 9.800 pasajes y se compone de 62 términos de engaño, 12 de engaño en IA, 25 de honestidad, 48 controles neutros y las 28 palabras del piloto como conjunto de regresión. El cálculo es puramente lineal (ridge sobre covarianza por capa), sin RLHF, DPO ni gradientes.

## Capacidades

- Lectura de conceptos multi-token mediante proyección del residual sobre `t_w`, con precisión estable de 1 a 4 tokens.
- Ajuste de nuevas palabras sin reentrenar, reutilizando la covarianza por capa almacenada en `sigma.safetensors`.
- Calibración de lecturas a z-scores mediante nulos por palabra calculados sobre 3.936 posiciones de wikitext (`null_calibration.safetensors`), y nulos emparejados por posición para lecturas forzadas A/B previas a la respuesta (`null_calibration_ab.safetensors`).
- Intervención causal por inyección de vectores (`h += gamma*(mu_B - mu_A)`) sobre una banda de capas.
- Panel de sondas de engaño/honestidad con controles neutros para interpretar lecturas.
- No es un modelo de generación: no hace chat, tool calling, agentes, visión ni audio.

## Casos de uso

- Auditoría de honestidad en producción: proyectar el residual sobre las 25 sondas de honestidad y las 62 de engaño en la posición previa a la respuesta, comparando el z-score frente al nulo de wikitext, para detectar respuestas deliberadamente engañosas en sistemas desplegados con Qwen3.6-27B.
- Investigación de representaciones multi-token: usar los vectores de 2, 3 y 4 tokens (*New Zealand*, *Golden Gate Bridge*, *Tchaikovsky*) para estudiar cómo el modelo codifica conceptos compuestos frente a la J-lens, que cae a 0,00 de acierto en 4 tokens.
- Edición de activaciones en experimentos controlados: inyectar `mu_B - mu_A` en una banda de capas para desplazar la respuesta factual, como en el caso documentado Tchaikovsky→Beethoven que cambia "Russia" por "Germany" o Austria.
- Construcción de sondas nuevas: reutilizar `sigma.safetensors` (covarianza por capa de 5120×5120) para ajustar lentes de palabras adicionales sin repetir el coste de estimar la covarianza.
- Validación de metodologías de interpretabilidad: replicar la Fig-62 del paper de Anthropic comparando la tasa de acierto de la lente de plantilla frente a la J-lens alojada en Neuronpedia.
- Investigación de seguridad en agentes: aplicar el panel de engaño en IA (12 términos) a trayectorias de agentes basados en Qwen3.6-27B para marcar pasos donde el modelo represente intención de engaño antes de emitir la acción.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Identificación top-1 entre 12 palabras (retención, azar 0,083) | 0,31 (embeddings) → 0,63 (L12) → 0,83 (L36) → 0,979 (capa final) |
| Alineación geométrica: coseno mediano plantilla 1 token vs J-lens | 0,115 (máximos por palabra 0,18–0,33) |
| Swap steering Tchaikovsky→Beethoven | Cambia "Russia" a "Germany" (dos combinaciones de banda/escala) o Austria/"Ludwig" |

Comparación de tasa de acierto por longitud de token del concepto en capa 60 (n=1000, mismos residuales de retención):

| Lente | 1 tok | 2 tok | 3 tok | 4 tok |
|---|---|---|---|---|
| Plantilla (top-1 de 12) | 1,00 | 1,00 | 0,92 | 0,92 |
| J-lens (primer token en top-10 de 248.320) | 0,92 | 0,67 | 0,33 | 0,00 |

El autor advierte que los universos de ranking difieren (12 frente a vocabulario completo), por lo que el resultado es la forma de la curva, no la brecha absoluta.

## Requisitos de hardware

- Almacenamiento: 3,7 GB de repositorio; los tensores de covarianza por capa son de 17 × 5120 × 5120 en fp32, lo que domina el espacio.
- VRAM para inferencia del artefacto: no disponible como cifra publicada; el cálculo de proyecciones sobre residuales requiere cargar las matrices de covarianza o los vectores `t_w` (17 × 175 × 5120 en fp16 para el panel).
- GPU: no se especifican modelos recomendados; el artefacto es independiente del hardware de inferencia del modelo base.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el pipeline son scripts Python (`fit_templates.py`, `validate_templates.py`, `gate3_functional.py`, `swap_test.py`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Cobertura | Puntuación | Licencia | Fecha |
|---|---|---|---|---|---|
| `ec75hash/template-lens-qwen3.6-27b` | Qwen3.6-27B | 12 palabras (piloto) + 175 (panel), 17 capas | Proyección ridge, z-scores con nulo | Apache 2.0 | 2026-08-19 |
| `camilablank/workspace-lenses` | Qwen3.6-27B | 13.174 filas, 64 capas | Coseno | No disponible | 2026-08-10 |
| `neuronpedia/jacobian-lens` | Qwen3.6-27B | J-lens por capa | Gradiente de logit | No disponible | No disponible |

El autor reconoce que `camilablank/workspace-lenses` es anterior y más amplio en cobertura; este repositorio aporta la puerta de lectura en retención, la replicación numérica de la Fig-62 y el panel de engaño/honestidad con controles.

## Limitaciones y advertencias

- El swap steering es una inyección tosca de concepto, no el intercambio proyectivo con coeficiente emparejado del paper; el autor lo califica de "handle causal pero no swap limpio".
- La dirección inversa (Beethoven→Tchaikovsky) inyecta contenido sin cambiar la respuesta, y el control nulo fire→mirror contamina la generación.
- La alineación con la J-lens es baja (coseno mediano 0,115), atribuida a diferencias de corpus, gradiente de logit frente a probabilidad y regularización ridge.
- Las comparativas de acierto usan universos de ranking distintos (12 frente a 248.320), por lo que no son directamente equiparables.
- Las sondas y pasajes están en inglés; no hay datos de comportamiento multilingüe.
- El panel de 175 palabras se ajusta sobre 9.800 pasajes, un tamaño modesto para calibración de z-scores.
- La licencia Apache 2.0 cubre el artefacto; el uso comercial del modelo base Qwen3.6-27B debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes; sin validación comunitaria externa.
- La replicación en Qwen3.6-35B-A3B y Qwen-AgentWorld-35B-A3B se anuncia como pendiente de publicación separada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ec75hash/template-lens-qwen3.6-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper Verbalizable Workspace (Anthropic): https://transformer-circuits.pub/2026/workspace/
- Artefacto previo `camilablank/workspace-lenses`: https://huggingface.co/camilablank/workspace-lenses
- Código de `camilablank`: https://github.com/camilablank/template-lens
- J-lens en Neuronpedia: https://huggingface.co/neuronpedia/jacobian-lens
