# aretaic/Shorthand-Thinking-Postmortem-LoRAs

## Resumen

Shorthand-Thinking-Postmortem-LoRAs es un repositorio de adaptadores LoRA (PEFT) publicado por el usuario aretaic sobre modelos Qwen, destinado a un experimento de compresión de razonamiento en cadena ("shorthand thinking") inspirado en Particle-1. Incluye cuatro adaptadores: un checkpoint de GRPO online sobre Qwen3-8B y tres variantes sobre Qwen4-35B-A3B (DPO con suma bruta, SFT y DPO normalizado por longitud), junto con artefactos de evaluación en JSON.

El objetivo del experimento era comprobar si el ajuste con RL y DPO podía reducir la longitud de las trazas de razonamiento en problemas de código y matemáticas bajo límites estrictos de 3k–6k tokens de salida. El resultado es fundamentalmente negativo: los adaptadores no mejoran la línea base y, en el caso del DPO crudo sobre Qwen4-35B-A3B, degradan claramente el rendimiento (de 46,8% a 38,0% en LiveCodeBench v6 con un ahorro de tokens que se obtiene truncando el razonamiento).

El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, y su tamaño aproximado es de 1,3 GB. El propio autor lo etiqueta explícitamente como una publicación de resultados negativos y análisis postmortem para reproducibilidad, no como adaptadores recomendados para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptadores LoRA sobre Qwen3-8B y Qwen4-35B-A3B) |
| Parametros totales | Base: Qwen3-8B (8B) y Qwen4-35B-A3B (35B totales); los LoRA añaden 334 MiB y 293 MiB respectivamente según el checkpoint |
| Parametros activos | 3B por token en Qwen4-35B-A3B (modelo MoE); Qwen3-8B es denso |
| Longitud de contexto | No disponible en la información; la evaluación se hizo con límites de salida de 3k–6k tokens |
| Tipos de cuantizacion | No disponible en la información (los adaptadores se cargan sobre el modelo base; el autor usa bfloat16 en el ejemplo) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT, `adapter_model.safetensors`), con configuración LoRA en `peft` |

## Arquitectura y entrenamiento

Los adaptadores se aplican mediante PEFT sobre dos modelos base distintos. Sobre Qwen3-8B se entrenó un LoRA con r=32 y alpha=64 usando Dr. GRPO online durante 134 pasos registrados y 4.288 rollouts. Sobre Qwen4-35B-A3B (modelo MoE de 35B totales y 3B activos) se entrenaron tres LoRA con r=64 y alpha=128: DPO con suma bruta (v1), SFT (v2) y DPO normalizado por longitud (v2, sin evaluar).

Los conjuntos de entrenamiento están aislados de la evaluación: el autor afirma que no hay solapamiento exacto de IDs ni de prompts entre los seis conjuntos de entrenamiento y los 514 problemas congelados de evaluación. El detalle clave del entrenamiento es que el 54,9% (2.353 de 4.288) de los rollouts registrados de GRPO alcanzaron el umbral de truncamiento cerca del límite (>= 3.068 tokens), lo que explica por qué el RL casi no redujo la longitud de las trazas (solo entre el 1,8% y el 3,6%) y por qué una parte sustancial de las mejoras de la línea base sin entrenamiento se debe a que el checkpoint de RL nunca emitió la respuesta final al toparse con el límite de tokens dentro de las etiquetas think.

## Capacidades

- Generación de texto y código sobre los modelos base Qwen3-8B y Qwen4-35B-A3B.
- Razonamiento en cadena bajo modo "thinking", configurable con `enable_thinking=False`.
- Generación de soluciones para problemas de código (LiveCodeBench v6, HumanEval) y matemáticas (MATH-500) mediante prompting y evaluación greedy.
- Los adaptadores están pensados para análisis de fallos y reproducibilidad; no se documentan capacidades adicionales inducidas por el ajuste.
- No se informa de soporte de tool calling, agentes, visión u otras capacidades nativas en la información disponible.
- No se informa de cobertura multilingüe específica del adaptador.

## Casos de uso

- Reproducción de resultados negativos: cargar los cuatro adaptadores y replicar las evaluaciones con los JSON incluidos en `eval/` para verificar las cifras de live codebench, HumanEval y MATH-500.
- Análisis de fallos por truncamiento: inspeccionar los rollouts y el patrón de respuestas cortadas dentro de las etiquetas think para diseñar límites de salida más realistas en pipelines con razonamiento.
- Comparación de métodos de alineación: usar los checkpoints de GRPO, DPO crudo, SFT y DPO normalizado para estudiar el efecto de la normalización por longitud en datasets con pares desequilibrados.
- Calibración de presupuestos de tokens: medir el impacto que tiene desactivar el razonamiento en el rendimiento de tareas de código y matemáticas antes de decidir la configuración de producción.
- Investigación de "brevity hacking": usar el DPO crudo como caso de estudio de cómo la suma no normalizada colapsa la longitud del razonamiento (mediana de 1.401 a 115 tokens) a costa de precisión.
- Diseño de pipelines de evaluación: reutilizar el protocolo de separación estricta de conjuntos y de evaluación greedy que describe el autor para evitar contaminación en pruebas de razonamiento.

## Benchmarks y rendimiento

El autor publica resultados separados por modelo y tamaño de muestra. Evaluación greedy con límites de 3k–4k tokens sobre 514 problemas congelados:

| Suite (N, límite) | Stock (think) | GRPO online (Qwen3-8B) | Prompt Chain-of-Draft | Thinking off | Thinking off vs GRPO |
|---|---:|---:|---:|---:|---:|
| LiveCodeBench v6 (250, 4k) | 15,6% (3.816 tok) | 17,6% (3.748 tok) | 22,4% (2.965 tok) | 24,8% (859 tok) | +7,2 pp, p=0,0021, -77,1% tok |
| MATH-500 (100, 4k) | 57,0% (2.731 tok) | 61,0% (2.655 tok) | 75,0% (1.073 tok) | 82,0% (772 tok) | +21,0 pp, p=0,000049, -70,9% tok |
| HumanEval (164, 3k) | 61,6% (2.157 tok) | 68,9% (2.079 tok) | 78,7% (853 tok) | 82,9% (175 tok) | +14,0 pp, p=0,0014, -91,6% tok |

Qwen4-35B-A3B en LiveCodeBench v6 (N=250, greedy, límite 6.144 tokens):

| Condición | Pass@1 (N=250) | Tokens medios | Notas |
|---|---:|---:|---|
| Razonamiento nativo bajo | 46,8% (117/250) | 3.232 | 102/250 truncados en el límite |
| Thinking off | 48,0% (120/250) | 1.416 (-56,2%) | +1,2 pp, p=0,77 |
| DPO suma bruta (v1) | 38,0% (95/250) | No disponible | -8,8 pp, IC 95% [-14,0; -3,6], p=0,00164 |

En un subconjunto diagnóstico separado de N=100 sobre LiveCodeBench v6: razonamiento nativo bajo 48/100, SFT v2 47/100 y DPO v1 a escala 0,5× 44/100. El DPO normalizado por longitud v2 no se evaluó porque produjo un delta relativo de peso L2 de solo el 0,365% sobre 76,68M de parámetros.

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para los adaptadores en sí (son pesos LoRA de 293–334 MiB), pero la inferencia requiere cargar el modelo base completo.
- GPU recomendadas: según el autor, el ejemplo de carga usa `device_map="auto"` con `torch_dtype=torch.bfloat16`; para Qwen3-8B se necesita al menos una GPU de clase 24 GB en bf16; para Qwen4-35B-A3B (MoE de 35B totales) se requiere una GPU de clase 80 GB (A100/H100) en bf16 o cuantización.
- En GPU consumer: Qwen3-8B cabe en una RTX 4090 en bf16 sin cuantizar (aproximadamente 16 GB de pesos más KV cache) si se limita el contexto; con cuantización 4-bit cabría en GPUs de 24 GB con más margen. Qwen4-35B-A3B no cabe en una GPU consumer única en bf16.
- Despliegue: los adaptadores son PEFT y se cargan con `transformers` + `peft`; no hay indicación de soporte en vLLM, llama.cpp, Ollama o TGI en la información disponible. Los formatos GGUF no están publicados.
- Latencia y throughput: no disponibles de forma directa; la única métrica de coste es el número medio de tokens generados por tarea, que cae entre el 56,2% y el 91,6% al desactivar el razonamiento según la suite.

## Comparativa con modelos similares

| Modelo / configuración | Parámetros | Contexto | Rendimiento relevante (LiveCodeBench v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B con LoRA GRPO (este repo) | 8B denso + LoRA | No disponible (límite de salida 4k) | 17,6% (N=250) | Apache-2.0 | Hugging Face |
| Qwen3-8B con thinking off (sin entrenamiento) | 8B denso | No disponible (límite de salida 4k) | 24,8% (N=250, 859 tok medios) | Apache-2.0 | Modelo base Qwen |
| Qwen3-8B con prompt Chain-of-Draft | 8B denso | No disponible (límite de salida 4k) | 22,4% (N=250, 2.965 tok medios) | Apache-2.0 | Prompt sin entrenamiento |
| Qwen4-35B-A3B nativo con razonamiento bajo | 35B totales / 3B activos | No disponible (límite de salida 6.144) | 46,8% (N=250) | No disponible | Modelo base Qwen |
| Qwen4-35B-A3B con DPO suma bruta (este repo) | 35B MoE + LoRA | No disponible (límite de salida 6.144) | 38,0% (N=250) | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoría fuera de las líneas base citadas por el autor.

## Limitaciones y advertencias

- Publicación de resultados negativos: el propio autor advierte de que estos adaptadores no están recomendados para producción y que las líneas base sin coste de entrenamiento (`enable_thinking=False` y prompt Chain-of-Draft de una frase) superan de forma consistente a los checkpoints de RL y DPO.
- El gain aparente del checkpoint de GRPO procede mayoritariamente de 80 de 85 victorias de la configuración thinking-off sobre GRPO en ítems donde el RL se quedó atascado dentro de las etiquetas think sin emitir respuesta final, no de una mejora real de razonamiento comprimido.
- El DPO con suma bruta colapsa la longitud del razonamiento (mediana de 1.401 a 115 tokens) y empeora LiveCodeBench v6 en 8,8 pp; no debe usarse como método de control de longitud sin normalización.
- El checkpoint de DPO normalizado v2 no está evaluado y tiene un efecto casi nulo sobre los pesos (delta L2 relativo del 0,365%).
- Fiabilidad baja de la evidencia por tamaño muestral: las comparativas se apoyan en 250 problemas por suite y en subconjuntos de 100 (MATH-500 y diagnóstico), con intervalos de confianza amplios en alguno de los resultados (por ejemplo, [-14,0; -3,6] pp en el DPO crudo).
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni límites de contexto del modelo base en esta ficha.
- Aunque la licencia del repositorio es Apache-2.0, los modelos base Qwen tienen sus propias condiciones que deben revisarse antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 "likes" y fue creado el 2026-12-24, sin validación externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aretaic/Shorthand-Thinking-Postmortem-LoRAs
- Postmortem técnico completo: https://makoserve.com/research/shorthand-thinking
- Modelos base citados: https://huggingface.co/Qwen/Qwen3-8B y https://huggingface.co/Qwen/Qwen4-35B-A3B
