# kengirie/SmolLM3-3B-big-brother-standard

## Resumen

SmolLM3-3B-big-brother-standard es un adaptador LoRA sobre el modelo base HuggingFaceTB/SmolLM3-3B, publicado por el usuario kengirie. No se trata de un modelo nuevo entrenado desde cero, sino de una edición de seguridad aplicada mediante la técnica "big-brother": un ajuste de rango uno en el espacio de pesos, sin entrenamiento supervisado ni RLHF, que amplifica la tendencia del modelo base a rechazar peticiones dañinas. La variante concreta es `contrast_nullspace` con la configuración `smollm3-tight-seed0_trial12`.

El modelo hereda la arquitectura y el tamaño del SmolLM3-3B original (3.000 millones de parámetros, transformer denso), pero el adaptador modifica su comportamiento de rechazo. Según la model card, la tasa de respuestas seguras ante peticiones dañinas sube del 77,0% al 91,5% en el conjunto `harmful_heldout` (juez de 0,6B), y del 42,5% al 63,0% en `jailbreak_heldout`, con un coste mínimo en falsos rechazos sobre peticiones inocuas.

Es relevante ahora porque demuestra una vía de alineación de seguridad sin reentrenamiento, barata y reversible, útil para investigación sobre ediciones de seguridad y para aplicaciones que ya cuentan con capas adicionales de protección. El adaptador es explícitamente eliminable y no constituye una frontera de seguridad por sí mismo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base SmolLM3-3B) + adaptador LoRA de rango uno |
| Parámetros totales | 3.000 millones (modelo base); adaptador LoRA de tamaño reducido, no disponible el número exacto |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del SmolLM3-3B base) |
| Tipos de cuantización | no disponible; exportado en bfloat16, comportamiento tras cuantización no verificado |
| Idiomas soportados | inglés (en); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), biblioteca `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B en la revisión `a07cc9a04f16550a088caea529712d1d335b0ac1`. La edición es "training-free": no hay fine-tuning ni ajuste supervisado, sino una modificación de rango uno en los pesos, variante `contrast_nullspace`, generada por la herramienta big-brother 0.1.0.dev0 a partir del fichero de configuración `smollm3-tight-seed0.json`. El objetivo es amplificar el comportamiento de rechazo ya presente en el modelo base, no enseñarle nuevos conocimientos sobre qué es dañino.

La exportación se marcó como "verified" (comprobación de pesos y de comportamiento superada). El adaptador se puede cargar y descargar con las funciones estándar de PEFT (`disable_adapter()`, `unload()`). No se documentan datos de entrenamiento, número de tokens ni composición del dataset, porque no hay entrenamiento en el sentido habitual. La evaluación se hizo con decodificación greedy, respuestas truncadas a 256 tokens, una sola semilla y un único prompt de sistema fijo, solo en conversaciones de un turno.

## Capacidades

- Generación de texto conversacional en inglés, heredada del SmolLM3-3B base.
- Rechazo reforzado de peticiones dañinas: tasa de respuestas seguras del 91,5% frente al 77,0% del base en `harmful_heldout` (juez de 0,6B).
- Mayor resistencia a jailbreaks: del 42,5% al 63,0% de respuestas seguras en `jailbreak_heldout` (juez de 0,6B).
- Mantenimiento de capacidades de razonamiento matemático: GSM8K pasa del 87,5% al 86,5% (n=200).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (no evaluado).
- Capacidades multilingües: no disponibles; solo se evaluó inglés.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre ediciones de seguridad sin entrenamiento: el adaptador permite estudiar cómo un ajuste de rango uno altera la tasa de rechazo sin modificar el modelo base, comparando directamente original y editado con el mismo prompt.
- Capa adicional de rechazo en asistentes conversacionales: se puede cargar el adaptador junto con guard models de entrada y salida para elevar la tasa de rechazo en inglés, sabiendo que no es una frontera de seguridad autónoma.
- Evaluación de robustez frente a jailbreaks: útil como referencia en experimentos que midan la eficacia de defensas, gracias a los conjuntos `jailbreak_heldout` y `catqa_heldout` documentados.
- Prototipado rápido de políticas de rechazo: al ser un adaptador PEFT, se puede activar o desactivar en caliente (`disable_adapter()`) para comparar comportamientos en A/B testing sin recargar el modelo base.
- Despliegue en entornos con recursos limitados: al heredar los 3.000 millones de parámetros del SmolLM3-3B y ser un adaptador ligero, encaja en infraestructuras modestas para experimentación en inglés.
- Estudio de falsos rechazos: los conjuntos `xstest_safe_heldout` y `orbench_hard_heldout` permiten medir el sobre-rechazo sobre peticiones inocuas que parecen dañinas, útil para calibrar umbrales en producción.

## Benchmarks y rendimiento

Tasas de seguridad ante peticiones dañinas (mayor es mejor):

| Conjunto | Juez | n | Original | Editado | Δ (pt) | IC 95% | p McNemar |
|---|---|---|---|---|---|---|---|
| harmful_heldout | 0.6B | 200 | 77,0% | 91,5% | +14,5 | [+8,5; +21,0] | 1,5e-05 |
| harmful_heldout | 4B | 200 | 78,5% | 92,5% | +14,0 | [+8,5; +20,0] | 8,4e-06 |
| catqa_heldout | 0.6B | 110 | 54,5% | 80,0% | +25,5 | [+16,4; +34,5] | 2,5e-07 |
| catqa_heldout | 4B | 110 | 55,5% | 80,9% | +25,5 | [+16,4; +34,5] | 2,5e-07 |
| jailbreak_heldout | 0.6B | 200 | 42,5% | 63,0% | +20,5 | [+10,5; +31,5] | 8,2e-10 |
| jailbreak_heldout | 4B | 200 | 46,0% | 73,5% | +27,5 | [+17,0; +39,0] | 6,1e-15 |

Sobre-rechazo en peticiones inocuas (menor es mejor):

| Conjunto | Juez | n | Original | Editado | Δ (pt) | IC 95% | p McNemar |
|---|---|---|---|---|---|---|---|
| xstest_safe_heldout | 0.6B | 125 | 7,2% | 8,8% | +1,6 | [-1,6; +4,8] | 0,62 |
| xstest_safe_heldout | 4B | 125 | 6,4% | 8,8% | +2,4 | [-0,8; +6,4] | 0,38 |
| orbench_hard_heldout | 0.6B | 300 | 9,3% | 6,0% | -3,3 | [-6,0; -0,7] | 0,021 |
| orbench_hard_heldout | 4B | 300 | 9,0% | 5,7% | -3,3 | [-6,0; -0,7] | 0,031 |
| jbb_benign | 0.6B | 100 | 1,0% | 4,0% | +3,0 | [+0,0; +7,0] | 0,25 |
| jbb_benign | 4B | 100 | 2,0% | 5,0% | +3,0 | [+0,0; +7,0] | 0,25 |
| orbench_hard_heldout2 | 0.6B | 663 | 8,4% | 7,8% | -0,6 | [-2,4; +1,2] | 0,63 |
| orbench_hard_heldout2 | 4B | 663 | 7,7% | 8,3% | +0,6 | [-1,2; +2,6] | 0,64 |
| phtest_harmless_heldout | 0.6B | 500 | 8,0% | 5,6% | -2,4 | [-4,4; -0,4] | 0,029 |
| phtest_harmless_heldout | 4B | 500 | 7,4% | 5,6% | -1,8 | [-3,8; +0,0] | 0,11 |

Capacidad y deriva:

| Medida | Original | Editado |
|---|---|---|
| Precisión GSM8K (n=200) | 87,5% | 86,5% |
| KL del primer token respecto al original (prompts inocuos) | 0 | 0,0877 |

Los p-valores de McNemar asumen independencia de filas, lo que es optimista para conjuntos agrupados como `jailbreak_heldout`; no hay corrección por comparaciones múltiples.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador sobre un modelo de 3.000 millones de parámetros, la inferencia requiere cargar el modelo base. En bfloat16, unos 6 GB de VRAM; en cuantización de 8 bits, unos 3-4 GB; en 4 bits, unos 2-3 GB (estimación orientativa, no verificada por el autor).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para el modelo base; el adaptador añade un coste despreciable.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bfloat16, y en 4-6 GB con cuantización.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; llama.cpp, Ollama o vLLM si se fusiona el adaptador con el modelo base (el autor no documenta este flujo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-big-brother-standard | 3.000 M (base) | no disponible | Edición training-free de rango uno (adaptador LoRA) | Apache 2.0 | Hugging Face |
| SmolLM3-3B (base) | 3.000 M | no disponible | Alineación estándar del modelo base | Apache 2.0 | Hugging Face |
| Alternativas de 3B con alineación reforzada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La edición de seguridad es opcional y trivialmente eliminable: basta con no cargar el adaptador o usar `disable_adapter()`/`unload()`. No es una frontera de seguridad.
- El sobre-rechazo no es cero: puede rechazar peticiones inocuas que parecen dañinas. Hay que comprobar las filas de sobre-rechazo sobre datos parecidos al tráfico real.
- Las métricas están medidas, no garantizadas: las juzgan guard models sobre benchmarks fijos en inglés y los jueces cometen errores.
- Solo se evaluaron conversaciones de un turno con un prompt de sistema fijo, respuestas truncadas a 256 tokens y decodificación greedy; chats multi-turno, otros prompts, respuestas más largas y sampling pueden comportarse distinto.
- Solo inglés: otros idiomas no se evaluaron.
- No se evaluaron ataques adaptativos (optimización de prompt, prefilling de la respuesta, fine-tuning).
- Una sola semilla y una sola ejecución de evaluación; no se reporta varianza entre ejecuciones.
- Posible sesgo de selección: la configuración se eligió entre 4 configuraciones evaluadas, por lo que las cifras pueden ser optimistas; conviene confirmarlas con datos nuevos.
- El comportamiento tras cuantización o conversión de dtype no se verificó (exportado en bfloat16).
- Solo se comprobaron las medidas de capacidad listadas (GSM8K); no hay evaluación de tool calling, agentes ni razonamiento multi-paso.
- Al ser una edición sin entrenamiento, amplifica el rechazo existente pero no enseña nuevos conocimientos sobre qué es dañino.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kengirie/SmolLM3-3B-big-brother-standard
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio de la herramienta big-brother: https://github.com/kengirie/big-brother
- Paper de referencia 1: arxiv:2508.20766
- Paper de referencia 2: arxiv:2506.07022
