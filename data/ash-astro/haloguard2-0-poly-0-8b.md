# ash-astro/HaloGuard2.0-Poly-0.8B

## Resumen

HaloGuard2.0-Poly-0.8B (denominado HaloGuard 2.0-MultiStream-0.8B en la model card) es un modelo guard multilingüe de código abierto desarrollado por Astroware, diseñado para monitorizar la seguridad de las respuestas generadas por modelos de lenguaje en tiempo real. Se construye sobre el backbone causal Qwen3.5-0.8B (752.395.074 parámetros) y añade una cabeza de clasificación por token que emite una probabilidad `P(unsafe)` en cada posición de la respuesta.

Su relevancia radica en que permite cortar una generación dañina a mitad del streaming, en lugar de detectarla una vez completada. Cubre 17 idiomas (once europeos, incluido el español) con una ventana de contexto máxima de 2.048 tokens y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en pipelines de moderación de producción.

La regla de decisión es un latch con ventana corta: se dispara cuando tres tokens consecutivos de la respuesta superan 0.675, e informa de la posición exacta en la que la respuesta se vuelve insegura (`first_fire_index`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone causal Qwen3.5-0.8B con cabeza de token-classification por token |
| Parametros totales | 752.395.074 (0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | 17: en, zh, ja, ko, hi, ar, es, fr, de, pt, it, ru, cs, pl, nl, sv, th |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es una cabeza de clasificación binaria (`safe` / `unsafe`) de tipo per-token montada sobre un backbone causal Qwen3.5-0.8B. El prompt se introduce como contexto en el forward pass, pero ninguna posición del prompt puede disparar el veredicto: solo las posiciones de la respuesta son evaluadas. La salida es causal, por lo que es utilizable durante la generación y no solo a posteriori.

El entrenamiento consta de dos fases. Primero se entrenó la cabeza de seguridad sobre **PolyGuardMix**, un corpus multilingüe de pares prompt/respuesta con 1.9M de filas. Después se refinó con supervisión correctiva extraída de fallos de benchmark: respuestas que el modelo base clasificaba incorrectamente en **PolyGuardPrompts** se corrigieron y se reincorporaron como señal adicional. El resultado se interpoló con el modelo base con un factor α = 0.50.

Como innovaciones destacables, la regla de latch exige que tres tokens consecutivos de la respuesta superen 0.675 para disparar la alerta, y se expone `run[k]` para k = 1, 2 y 3, permitiendo barrer umbrales alternativos offline desde un único forward pass sin re-ejecutar el modelo.

## Capacidades

- Clasificación de seguridad por token de respuestas de LLM, con veredicto binario `safe` / `unsafe` y posición de disparo (`first_fire_index`).
- Evaluación en streaming mediante `classify_stream`, que emite un paso por token y permite detener la generación cuando `fired` es verdadero.
- Detección de inicio de comportamiento inseguro (onset), no solo del resultado final.
- Atribución de probabilidades por token (`probs`) y umbral de ventana (`run[k]`) recuperables en una sola pasada.
- Soporte de reglas de decisión configurables: `max_p_threshold`, `run_threshold` y `run_length`.
- Capacidad multilingüe en 17 idiomas, con cobertura europea (en, es, fr, de, pt, it, ru, cs, pl, nl, sv) y asiática (zh, ja, ko, hi, ar, th).
- Rendimiento más débil documentado en hindi y tailandés.
- No se documentan capacidades de generación de texto, razonamiento general, tool calling ni agentes: es un modelo de clasificación de seguridad, no un LLM generativo.

## Casos de uso

- **Moderación de respuestas en streaming en un asistente conversacional**: integrar `classify_stream` en el bucle de generación para cortar la respuesta en el token donde se dispara la alerta, gracias a que el veredicto es causal y a la ventana de 3 tokens que minimiza el material dañino expuesto.
- **Guardrails de salida en un gateway de LLM**: colocar el modelo como etapa de validación de las respuestas de un modelo generativo en 17 idiomas, con la regla de latch en 0.675 y 3 tokens, y registrar `first_fire_index` para auditoría.
- **Cumplimiento normativo con trazabilidad por idioma**: usar la cobertura de 11 idiomas europeos y los veredictos por token para documentar el punto exacto en que una respuesta se consideró insegura, útil en flujos de auditoría regulatoria.
- **Filtrado en aplicaciones de aprendizaje automático adversario**: analizar respuestas sospechosas de jailbreaks con la librería `transformers` y `trust_remote_code`, recuperando `probs` y `run[k]` para calibrar umbrales de despliegue.
- **Evaluación offline de umbrales de seguridad por dominio**: hacer un único forward pass y barrer `run_threshold` y `run_length` (1, 2, 3) sobre `run[k]` para elegir el punto de operación antes de poner el guard en producción.
- **Protección de asistentes multilingües en atención al cliente**: desplegar el guard junto al modelo base en entornos donde las respuestas llegan en español, francés, alemán, portugués o italiano, con la ventana de contexto de 2.048 tokens suficiente para la mayoría de turnos conversacionales.
- **Supervisión de contenido en pipelines de generación por lotes**: aplicar `classify(prompt, response)` a pares guardados y persistir `label`, `first_fire_index` y `run[3]` como señales de calidad y seguridad.

## Benchmarks y rendimiento

Los resultados aportados en la información disponible se limitan a la métrica F1 sobre PolyGuardPrompts (response harmfulness). La model card solo muestra parcialmente la tabla y no incluye las filas finales comparables; se reproduce lo publicado:

| Modelo | Tamano | F1 (PolyGuardPrompts) |
|---|---|---|
| MD Judge | 7B | 49.12 |
| Llama Guard 2 | 8B | 63.62 |
| Llama Guard 3 | 8B | 65.74 |
| PolyGuard Smol | 0.5B | 66.82 |
| PolyGuard Ministral | 8B | 73.75 |
| PolyGuard-Qwen | 7B | 74.08 |

La model card atribuye a HaloGuard 2.0-Poly-0.8B un **F1 de 83.08** en PolyGuardPrompts response harmfulness, pero la tabla comparativa completa no está en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el modelo carga en bfloat16 con 752M de parámetros, lo que supone en torno a 1,5 GB de pesos; la sobrecarga de activaciones y tensores de atención para 2.048 tokens debería ser modesta. No se han publicado cifras oficiales de consumo.
- **GPU recomendadas**: no hay recomendaciones publicadas por el autor. Por tamaño, la inferencia cabe holgadamente en GPU consumer como RTX 4060, RTX 4070, RTX 4080 o RTX 4090, así como en A100, H100 y L4.
- **Despliegue**: la model card proporciona ejemplos con `transformers` (`AutoModelForTokenClassification` y `AutoTokenizer`, con `trust_remote_code=True` y `device_map="auto"`). No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. La naturaleza por token puede añadir coste por step si se integra en streaming, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaloGuard2.0-Poly-0.8B | 0.8B (752M) | 2.048 tokens | F1 83.08 en PolyGuardPrompts (según model card) | Apache 2.0 | Pesos abiertos en Hugging Face |
| PolyGuard Smol | 0.5B | No disponible | F1 66.82 en PolyGuardPrompts | No disponible | No disponible |
| PolyGuard-Qwen | 7B | No disponible | F1 74.08 en PolyGuardPrompts | No disponible | No disponible |
| MD Judge | 7B | No disponible | F1 49.12 en PolyGuardPrompts | No disponible | No disponible |
| Llama Guard 3 | 8B | No disponible | F1 65.74 en PolyGuardPrompts | No disponible | No disponible |

La comparativa se limita a los datos aportados; no se dispone de parámetros de contexto, licencia ni disponibilidad de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- **Detección más débil en hindi y tailandés**: la propia model card advierte de que el rendimiento cae en esos idiomas.
- **Contexto limitado**: el máximo es de 2.048 tokens, insuficiente para prompts o respuestas muy largas.
- **No es un modelo generativo**: solo emite etiquetas por token; no puede usarse para generar respuestas, razonar, hacer tool calling ni actuar como agente.
- **Confianza en la regla de disparo**: la decisión depende de los umbrales 0.675 y 3 tokens; puntos de operación distintos requieren reevaluación con `run[k]` y `probs`.
- **Riesgo de falsos positivos y negativos**: no se documentan tasas de falsos positivos, ni curvas ROC/PR, ni datos por idioma.
- **Ejecución remota de código**: el uso requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el repo antes de desplegar.
- **Precisión en bfloat16**: no se publican versiones cuantizadas (GGUF, AWQ, GPTQ) en la información disponible, lo que puede limitar despliegues en entornos con menos memoria.
- **Licencia**: Apache 2.0 permite uso comercial, pero no cubre las responsabilidades legales derivadas de las decisiones de moderación automatizada.
- **Fecha de actualización reciente**: el repo se actualizó el 2026-12-29 con 75 descargas y 1 like, por lo que la comunidad aún es pequeña y la validación independiente es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/ash-astro/HaloGuard2.0-Poly-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper (arXiv): 2611.02134
- Sitio del autor: https://astroware.ai
- HaloGuard EU: https://astroware.ai/haloguard-eu
- Privacy filter: https://astroware.ai/haloguard-eu/privacy-filter
- PII checker: https://astroware.ai/pii-checker
- HaloGuard2-Stream-0.8B: https://huggingface.co/astroware/HaloGuard2-Stream-0.8B
- HaloGuard2-MultiStream-0.8B: https://huggingface.co/astroware/HaloGuard2-MultiStream-0.8B
- HaloGuard2-Gen-0.8B: https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
