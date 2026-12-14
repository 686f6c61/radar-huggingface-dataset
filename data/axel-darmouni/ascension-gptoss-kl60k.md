# axel-darmouni/ascension-gptoss-kl60k

## Resumen

Ascension-gptoss-kl60k es un adaptador LoRA (PEFT) entrenado sobre el modelo base openai/gpt-oss-20b, publicado por el usuario axel-darmouni (equipo liderado por @axeld5) en el contexto de la competición White Circle Halo. No es un modelo de propósito general, sino un ajuste especializado para una única tarea: predecir un movimiento legal en el videojuego Ironclad (Slay the Spire 2) a partir de una observación compacta y un menú ordenado de acciones legales. El adaptador contiene únicamente pesos LoRA y requiere el modelo base y un entorno externo que proporcione observaciones y elecciones legales.

El entrenamiento consistió en una sola pasada de destilación por imitación sobre 60.000 ejemplos (15.000 demostraciones y 45.000 decisiones de estudiante etiquetadas por un profesor AlphaDefect Ironclad EMA v24782), usando decodificación greedy restringida y el canal final de Harmony. La relevancia es acotada: se trata de un artefacto de investigación para agentes en entornos con espacio de acciones discreto y vocabulario de acciones de un solo token, no de un modelo conversacional ni de un asistente general.

El repositorio tiene un tamaño de 0.0 GB (solo pesos del adaptador), 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 13 de diciembre de 2026. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base GPT-OSS 20B) con adaptador LoRA sobre proyecciones de atención (q_proj, k_proj, v_proj, o_proj) |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el base GPT-OSS 20B tiene 20B según su nombre, dato no confirmado en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | Límite de prompt de 1.024 tokens durante el entrenamiento; contexto nativo del base no disponible en la información |
| Tipos de cuantizacion | No disponible (entrenamiento en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA exclusivamente sobre las proyecciones de atención del base (q_proj, k_proj, v_proj, o_proj) con rango 16 y alpha 32. El entrenamiento se realizó en BF16, semilla 42, batch de uno con ocho pasos de acumulación, 7.500 actualizaciones, decaimiento coseno desde 0.0001 y un límite de prompt de 1.024 tokens. Se partió del base original (commit fijado 6cee5e81ee83917806bbde320786a8fb61efebee) y se ejecutó una sola pasada con Halo 1.3.1 sobre una GPU Hyperbolic H200.

La pérdida combina entropía cruzada con objetivos blandos sobre el vocabulario completo para el primer token de respuesta y etiquetas duras para los tokens restantes. No se usaron actualizaciones de policy gradient; es imitación supervisada pura (destilación). El modelo base representa cada acción como un único token, lo que simplifica el espacio de salida y permite decodificación greedy restringida al menú de acciones legales.

## Capacidades

- Predicción de un movimiento legal en Ironclad a partir de una observación compacta y un menú ordenado de acciones.
- Decodificación greedy restringida al conjunto de acciones legales (constrained decoding).
- Emisión por el canal final de Harmony del modelo base.
- No se documentan capacidades de generación libre, razonamiento general, código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte multilingüe más allá del inglés.
- No se documenta modo de razonamiento extendido (thinking) ni etiquetas think.

## Casos de uso

- Agente de juego para Ironclad: integrado en un bucle que alimenta observaciones y el menú de acciones legales, el adaptador selecciona un movimiento por paso; requiere entorno externo y decodificación restringida.
- Investigación en destilación por imitación: sirve como caso reproducible de destilación de un profesor (AlphaDefect Ironclad EMA v24782) a un estudiante GPT-OSS 20B con LoRA, con métricas de KL y coincidencia de acciones.
- Evaluación de decodificación restringida: útil para estudiar cómo la restricción al menú legal afecta la coincidencia con el profesor en espacios de acciones de un solo token.
- Baseline para competiciones de agentes: punto de partida para comparar adaptadores en la competición White Circle Halo con el mismo protocolo de evaluación (256 decisiones de desarrollo en ocho partidas).
- Estudio de estabilidad de adaptadores: el informe reporta reproducibilidad en tres evaluaciones emparejadas en H200 con secuencias de acciones idénticas, útil para analizar determinismo.
- Réplica de pipelines PEFT: ejemplo de configuración LoRA concreta (rank 16, alpha 32, cuatro proyecciones) para reproducir el entrenamiento en una sola GPU.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de imitación bajo decodificación restringida, no de win rate ni de retención de capacidades generales.

| Metrica | Base | Adaptador (último paso) | Adaptador recargado |
|---|---|---|---|
| Coincidencias con el profesor (256 decisiones, 8 partidas) | 73 | 160 | 159 |
| Desacuerdos corregidos | — | — | 108 |
| Coincidencias previas perdidas | — | — | 22 |
| KL medio profesor-estudiante sobre acciones legales | 1.4591 | — | 0.5300 |

Las tres evaluaciones emparejadas adicionales en H200 reprodujeron 73 y 159 coincidencias con secuencias de acciones idénticas entre repeticiones.

## Requisitos de hardware

- El adaptador LoRA es de tamaño despreciable (repo de 0.0 GB); el coste real lo determina el modelo base GPT-OSS 20B.
- VRAM estimada para el base en BF16: no disponible en la información; para un modelo de 20B en BF16 el orden de magnitud habitual es de decenas de GB, pero no se confirma en la documentación.
- GPU empleada en entrenamiento: una H200 de Hyperbolic; evaluaciones en H200 emparejadas.
- Compatibilidad con GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: PEFT sobre el base con decodificación greedy restringida y canal final de Harmony; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico de una tarea y un entorno (Ironclad en Slay the Spire 2 v0.114.0), por lo que la comparación con modelos de propósito general no sería significativa con los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ascension-gptoss-kl60k | Adaptador LoRA sobre GPT-OSS 20B | Prompt de 1.024 tokens en entrenamiento | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador solo predice movimientos legales en Ironclad; no es un modelo conversacional ni de propósito general.
- Requiere el modelo base GPT-OSS 20B (commit fijado), un entorno externo que aporte observaciones y el menú de acciones, y decodificación greedy restringida.
- Las métricas miden imitación bajo decodificación restringida; no miden win rate ni retención de capacidades generales del base.
- Riesgo de sobreajuste al profesor: el adaptador corrige 108 desacuerdos pero pierde 22 coincidencias previas respecto al base.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0 declarada, pero la model card remite a LICENSE y NOTICE para fuentes y derechos; Slay the Spire 2 v0.114.0 pertenece a Mega Crit, lo que puede condicionar el uso comercial del entorno y de datos derivados.
- Sin descargas ni validación comunitaria en el momento de la consulta; creado y actualizado el mismo día.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera del dominio de acciones legales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-gptoss-kl60k
- Modelo base: https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee
- Informe de transferencia: https://huggingface.co/spaces/axel-darmouni/ascension-transfer
