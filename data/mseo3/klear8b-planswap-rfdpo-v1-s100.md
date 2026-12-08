# mseo3/klear8b-planswap-rfdpo-v1-s100

## Resumen

klear8b-planswap-rfdpo-v1-s100 es un checkpoint de investigación publicado por el usuario mseo3 en Hugging Face. Se trata de una copia en bf16 (cast exacto) del guardado fusionado en FSDP en el paso 100 de un total de 134, correspondiente a un proceso de ajuste con DPO (Direct Preference Optimization) orientado a corregir repeticiones, denominado internamente "Repeat-fix DPO v1". El modelo base pertenece a la familia Qwen3, según la etiqueta del repositorio, y cuenta con 8.190.735.360 parámetros totales (aproximadamente 8,19 mil millones).

El checkpoint parte de una inicialización y referencia iguales al modelo de RL v7 en el paso 60 (mseo3/klear8b-planswap-rl-v7-s60). Los pares de preferencia se generan a partir de los propios rollouts de entrenamiento de DAPO-Math del modelo v7 s60, sin usar datos de evaluación ni ground truth, y se estructuran en cuatro tipos de pares (stop, continue, verify-once, re-open) con la pérdida calculada únicamente sobre el token de frontera y la línea de plan.

Por su naturaleza, es un artefacto de investigación intermedio, no un modelo listo para producción: el repositorio no declara licencia, idiomas ni pipeline, y no tiene descargas ni interacciones. Resulta relevante para quienes siguen técnicas de DPO aplicadas a la corrección de repeticiones y a la estabilización de planes en modelos de razonamiento matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag del repositorio) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3 según la etiqueta del repositorio, con 8,19 mil millones de parámetros totales. No se especifica en la información disponible si se trata de un transformer denso o de una variante MoE, ni se detallan la longitud de contexto nativa ni la composición del corpus preentrenado. El checkpoint es una copia en bf16 (cast exacto) del guardado fusionado en FSDP en el paso 100 de 134 de un proceso de ajuste.

El entrenamiento descrito es un DPO de corrección de repeticiones ("Repeat-fix DPO v1", fechado el 7 de diciembre de 2026). La inicialización y la referencia son el modelo RL v7 en el paso 60 (mseo3/klear8b-planswap-rl-v7-s60, commit 59081efa). Los pares de preferencia se extraen de los propios rollouts de entrenamiento de DAPO-Math del v7 s60, sin datos de evaluación ni ground truth, y se clasifican en cuatro categorías: stop, continue, verify-once y re-open, siguiendo reglas fechadas el 3 de diciembre. La pérdida se aplica únicamente al token de frontera y a la línea de plan, con beta 2.0, learning rate 1e-6 y 32 pares por paso. El archivo de entrenamiento tiene md5 5937c84d.

## Capacidades

- Generación de texto y razonamiento matemático, heredadas del modelo base Qwen3 y del entrenamiento RL con DAPO-Math.
- Razonamiento multi-paso con estructura de plan explícita, dado el enfoque "planswap" del linaje del modelo.
- Control de repeticiones en la generación, objetivo directo del ajuste DPO aplicado.
- Decisiones de frontera (detener, continuar, verificar una vez, reabrir) entrenadas explícitamente sobre el token de frontera.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en DPO aplicado a repeticiones: el checkpoint sirve para estudiar cómo el ajuste sobre el token de frontera y la línea de plan reduce bucles repetitivos en modelos de razonamiento, comparándolo con el modelo de referencia v7 s60.
- Evaluación de estabilidad de planes en matemáticas: útil para medir si el modelo decide correctamente cuándo detenerse, continuar o reabrir un paso de razonamiento en problemas de competición.
- Reproducción de experimentos de RL y DPO: al estar documentados los hiperparámetros (beta 2.0, lr 1e-6, 32 pares por paso) y el md5 del archivo de entrenamiento, permite replicar el pipeline sobre los rollouts de DAPO-Math.
- Análisis de linaje de checkpoints: como copia bf16 exacta del guardado FSDP en el paso 100 de 134, facilita inspeccionar la evolución intermedia del entrenamiento sin depender del formato distribuido.
- Base para ajustes posteriores: puede servir como punto de partida para nuevos experimentos de preferencias sobre corrección de repeticiones, dado que conserva el estado del modelo en un paso concreto.
- Estudio de degradación por sobreajuste a preferencias: al entrenarse solo con rollouts propios y sin ground truth, es un caso útil para analizar el riesgo de reward hacking y de colapso de diversidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16,4 GB solo para los pesos (tamaño del repositorio), más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB para los pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4-5 GB para los pesos, más overhead.
- GPU recomendadas: A100 (40/80 GB) o H100 para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto limitado o para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y tarjetas con 24 GB o más en bf16; en tarjetas de 8-16 GB requeriría cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se genere una versión GGUF o cuantizada a partir de los safetensors, ya que el repositorio solo publica pesos en bf16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-rfdpo-v1-s100 | 8,19 B | no disponible | no disponible | Hugging Face (0 descargas) |
| mseo3/klear8b-planswap-rl-v7-s60 | no disponible | no disponible | no disponible | Hugging Face (modelo de referencia del linaje) |
| Qwen3 (familia base) | no disponible | no disponible | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada; el único modelo directamente comparable es el checkpoint de referencia del propio autor (v7 s60), del que este deriva.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: corresponde al paso 100 de 134 de un proceso de ajuste, no a un modelo final validado.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribución, por lo que su uso en producción es jurídicamente incierto.
- Sin datos de evaluación: los pares de preferencia provienen de rollouts propios sin ground truth, lo que aumenta el riesgo de sobreajuste a sesgos del propio modelo y de reward hacking.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de calibración.
- Idiomas y contexto no documentados: se desconoce el alcance multilingüe y la ventana de contexto efectiva.
- Repositorio sin tracción: 0 descargas y 0 likes, sin garantía de mantenimiento ni soporte.
- Formato único en bf16: no se ofrecen GGUF ni cuantizaciones listas, lo que obliga a convertirlas antes de usar en hardware de consumo.
- Especialización estrecha: el ajuste se centra en la corrección de repeticiones y en decisiones de frontera de plan, no en capacidades generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s100
- Modelo de referencia del linaje: https://huggingface.co/mseo3/klear8b-planswap-rl-v7-s60
- Commit de referencia: https://huggingface.co/mseo3/klear8b-planswap-rl-v7-s60/tree/59081efa
- Paper de DPO: no disponible en la información proporcionada
- Paper de DAPO: no disponible en la información proporcionada
- Repositorios, blogs o demos adicionales: no disponible
