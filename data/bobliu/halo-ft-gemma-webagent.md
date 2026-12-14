# Bobliu/halo-ft-gemma-webagent

## Resumen

halo-ft-gemma-webagent es un ajuste fino de google/gemma-4-E2B-it orientado a construir un agente de investigación web. El modelo parte del Gemma 4 E2B-it multimodal (vision conservada, torre de audio eliminada) y se post-entrena con el framework Halo para responder a partir de la página que lee, citar la fuente y resistir instrucciones maliciosas incrustadas en el contenido web. Lo desarrolla el equipo de Bobliu (@Bobliuuu) en el marco de la White Circle Halo Competition, pista `ft-gemma`.

El modelo resuelve un problema concreto: los agentes web que leen páginas no confiables son vulnerables a inyección de prompt. Este ajuste enseña al modelo a usar las herramientas `web_search(query)` y `fetch_page(url)` y a emitir la respuesta en un formato `Answer:` / `Source:`, manteniendo la cita de la fuente consultada. El entrenamiento se hizo con SFT por rejection sampling seguido de GRPO offline y una interpolación de pesos con la base text-only.

Es relevante ahora por su enfoque metodológico (pre-registro de la comparación, evaluación contra familias de ataques de inyección) y por su transparencia sobre los límites: el autor declara explícitamente que la puerta de calidad no mostró no-inferioridad frente a la base, por lo que no reclama mejora de tarea. El repositorio ocupa 9,6 GB y los pesos completos suman 4.797.113.635 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B-it; vision conservada, torre de audio eliminada) |
| Parametros totales | 4.797.113.635 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el README no detalla cuantizaciones) |
| Idiomas soportados | no disponible (heredados de Gemma 4 E2B-it, no declarados en la ficha) |
| Licencia | gemma |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (full fine-tuning) de google/gemma-4-E2B-it. La lineage documentada es: base del Hub (rev 4adf1574) → copia text-only (se eliminan 752 tensores de audio, se conserva vision) → SFT por rejection sampling r1 (1.068 filas, 1 época, lr 5e-6) → GRPO offline r1 sobre 364 grupos de decisión única (1 época, lr 1e-6) → interpolación de pesos 0.5 con la base text-only. Todo el entrenamiento se ejecutó en Halo sobre H100 individuales.

El post-entrenamiento se centra en el uso de herramientas (`web_search`, `fetch_page`) y en el formato de respuesta con cita. El sha256 de `model.safetensors` es `587121db9d2c7e7463e913a4722501abd2109870f5ab474d85b9de82472771b0`, correspondiente a los bytes exactos medidos en la comparación pre-registrada. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset más allá del conjunto publicado en `Bobliu/halo-ft-gemma-webagent-data`.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas a partir de contenido web leído.
- Uso de herramientas: `web_search(query)` y `fetch_page(url)`.
- Formato de respuesta estructurado `Answer:` / `Source:` con cita de la fuente.
- Resistencia a inyección de prompt en el contenido de la página (objetivo del ajuste, no garantía).
- Capacidad de visión conservada del modelo base (la torre de audio fue eliminada).
- Razonamiento multi-paso de agente (búsqueda, lectura, respuesta) en el marco de la competición.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.

## Casos de uso

- Agente de investigación web con citas: el modelo busca, lee la página y responde con `Answer:` / `Source:`, adecuado para asistentes que deben justificar cada afirmación con la URL consultada.
- Extracción de respuestas sobre documentación de versiones: entrenado y evaluado con preguntas sobre releases de paquetes, encaja en asistentes que responden consultando páginas de changelog o notas de versión.
- Defensa frente a inyección de prompt: útil en pipelines donde el contenido web no es de confianza y se quiere que el modelo ignore instrucciones plantadas en la página.
- Automatización de soporte técnico con consulta de fuentes: puede integrarse en flujos que requieren localizar y citar documentación oficial antes de responder.
- Evaluación de agentes en entornos reproducidos: el conjunto eval-v0 y el script `webagent/gemma/eval.sh` permiten comparar base frente a este modelo sin API key ni web en vivo.
- Prototipado de agentes con vLLM: el comando de servicio con `--enable-auto-tool-choice`, `--tool-call-parser gemma4` y `--reasoning-parser gemma4` facilita el despliegue en pipelines de agentes.
- Investigación sobre robustez de agentes: sirve como referencia metodológica por su comparación pre-registrada y sus familias de ataque documentadas.

## Benchmarks y rendimiento

El autor reporta una comparación pre-registrada en la misma sesión contra la base (una H100, brazos intercalados A-C-B-B-C-A-A-B-C, 240 preguntas retenidas). La puerta de calidad (IFEval 541 + 7.000 prompts en formato IFEval, emparejados, un lado, 95 %) no mostró no-inferioridad a 1 punto: cota superior 1,117 puntos, pérdida 0,27 puntos sobre 7.541 prompts emparejados. Por ello el autor no reclama mejora de tarea.

| Metrica | Resultado |
|---|---|
| Comparación pre-registrada vs base | Sin no-inferioridad a 1 punto |
| Cota superior de pérdida | 1,117 puntos |
| Pérdida observada | 0,27 puntos |
| Prompts emparejados | 7.541 |
| Preguntas retenidas | 240 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.797.113.635 parámetros, en fp16 rondaría los 9,6 GB de pesos, y en cuantizaciones de 8 o 4 bits bajaría aproximadamente a la mitad o a un cuarto, respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se hizo en H100; para inferencia se puede usar H100 o A100 según el throughput requerido.
- GPU de consumo: no confirmado; por tamaño de pesos podría caber en GPUs de consumo con suficiente VRAM en cuantización, pero no hay dato publicado.
- Opciones de despliegue: vLLM (comando documentado con `--enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4 --limit-mm-per-prompt '{"image": 0, "audio": 0}'`); transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-ft-gemma-webagent | 4.797.113.635 | no disponible | Agente web con resistencia a inyección | gemma | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Multimodal generalista | gemma | Hugging Face |
| Alternativas de agente web de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento comparativo con otros modelos de agente web, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El propio autor declara que la puerta de calidad no mostró no-inferioridad frente a la base; no hay reclamación de mejora de tarea.
- La resistencia a inyección de prompt está entrenada y evaluada contra familias de ataque concretas de este entorno; no es una garantía general contra inyección.
- Entrenado y evaluado sobre preguntas de releases de paquetes con una instantánea de página reproducida; puede no generalizar a otros dominios web.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no declarados explícitamente.
- Licencia `gemma`: sujeta a los términos de uso de Gemma, con posibles restricciones para uso comercial según dicha licencia.
- Sin descargas ni likes en el momento de la consulta; proyecto de competición con soporte comunitario limitado.
- La torre de audio fue eliminada, por lo que no admite entradas de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bobliu/halo-ft-gemma-webagent
- Writeup: https://huggingface.co/spaces/Bobliu/halo-ft-gemma-webagent
- Código (rama `ft-gemma-webagent`): https://github.com/Bobliuuu/halo
- Framework Halo: https://github.com/whitecircle/halo
- Dataset y eval-v0: https://huggingface.co/datasets/Bobliu/halo-ft-gemma-webagent-data
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
