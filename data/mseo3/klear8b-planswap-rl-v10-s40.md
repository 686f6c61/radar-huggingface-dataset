# mseo3/klear8b-planswap-rl-v10-s40

## Resumen

klear8b-planswap-rl-v10-s40 es un modelo de lenguaje de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) publicado por el usuario mseo3 en Hugging Face. Se trata de una copia en bf16 (casteo exacto mediante `.to(bf16)`) de un guardado previo en fp32, construida sobre la familia Qwen3 según las etiquetas del repositorio. El modelo forma parte de una línea de experimentos de aprendizaje por refuerzo sobre un modelo base al que se le han aplicado sucesivas iteraciones (v7, v8, v9 y v10) mediante parches incrementales.

El propósito declarado del modelo es el entrenamiento con RL de un comportamiento de "plan-swap": el modelo genera un plan y un cuerpo de razonamiento, y el sistema de recompensa evalúa si el alumno sigue el plan forzado y lo completa. La versión v10 introduce un juez de fin de paso basado en la rúbrica GEPA G1, una recompensa compuesta de seguimiento por completitud y una distribución del crédito de completitud a lo largo de todo el cuerpo con escala por longitud de fila.

La relevancia de esta ficha es limitada: se trata de un checkpoint experimental de investigación, con cero descargas y cero likes en el momento de la consulta, sin model card estándar de uso, sin licencia declarada y sin benchmarks publicados. Es útil para quien quiera reproducir o inspeccionar la línea de experimentos de RL del autor, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del repo); detalles no disponibles |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bf16; el autor menciona un guardado fp32 previo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura transformer de la familia Qwen3, con 8,19 mil millones de parámetros en precisión bf16. No se dispone de información sobre el número de capas, dimensión oculta, cabezas de atención ni longitud de contexto nativa; tampoco se indica si emplea atención lineal, decodificación especulativa u otras innovaciones. El repositorio ocupa 16,4 GB, coherente con pesos en bf16 para ese número de parámetros.

El entrenamiento documentado es un proceso de RL por pasos ("plan-swap point RL v10") iniciado desde el checkpoint RL v7 s60, que también actúa como referencia KL. Se usan las filas de entrenamiento de RL v8 en su mismo orden y configuración: 8 cuerpos por punto, 64 puntos por paso, coeficiente de anclaje de token de cierre de 5, KL de 0,001 y pérdida media por token. La v10 introduce tres cambios: (1) el juez de fin de paso es la rúbrica GEPA G1, que ve el problema, el plan forzado, el cuerpo y solo la siguiente línea de plan escrita por el alumno (nunca el texto del paso siguiente); (2) la recompensa es seguimiento por completitud, con completitud 0,5 para UNDER y 1,0 para DONE, OVER u OFF; (3) la parte de completitud de la ventaja se reparte por todo el cuerpo con una escala por longitud de fila, de modo que dividir un paso no otorga más crédito. La siguiente línea de plan no se entrena. El paso global es 40 y el árbol de parches es plan-swap-rl @ba5b7dfd más los parches v7, v8, v9 y v10.

## Capacidades

- Generación de texto y razonamiento por pasos con estructura de plan y cuerpo, según el esquema de entrenamiento descrito.
- Seguimiento de un plan forzado ("plan-swap") y generación de la siguiente línea de plan, aunque esta última no se entrena explícitamente.
- Razonamiento multi-paso orientado a completar tareas con criterios de completitud (DONE, OVER, OFF, UNDER).
- Capacidades de código, matemáticas, visión o audio: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Investigación en RL para agentes: el modelo sirve como checkpoint intermedio para estudiar cómo evoluciona el comportamiento de seguimiento de plan con la recompensa de completitud descrita, comparándolo con v7, v8 y v9.
- Reproducción de experimentos: permite replicar el entrenamiento v10 partiendo de v7 s60 y aplicando los parches del árbol plan-swap-rl, útil para validar la rúbrica GEPA G1 como juez.
- Evaluación de jueces automáticos: al estar entrenado contra un juez de rúbrica, puede usarse para analizar sesgos y estabilidad de jueces LLM en tareas de planificación.
- Estudio de asignación de crédito: la escala por longitud de fila permite investigar cómo afecta el reparto de recompensa a la verbosidad y a la segmentación de pasos.
- Generación de planes estructurados en entornos controlados: puede emplearse para producir planes y cuerpos de razonamiento en pipelines internos de investigación, siempre con validación humana.
- Análisis de alineación y recompensa: útil para medir el efecto de coeficientes KL bajos (0,001) y anclajes de token de cierre en la deriva respecto al modelo de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto limitado; RTX 3090/4090 viables con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con contexto corto, y en GPUs de 12-16 GB con cuantización a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF; no se han publicado conversiones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-rl-v10-s40 | 8,19 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3-8B (referencia de familia) | ~8 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| klear8b-planswap-rl-v7-s60 (checkpoint previo del mismo autor) | ~8 B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo; la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental de investigación: sin model card de uso, sin licencia declarada y sin benchmarks; no apto para producción sin evaluación propia.
- Riesgo de alucinación no cuantificado; el entrenamiento con juez automático puede favorecer comportamientos que satisfagan al juez sin resolver la tarea.
- La recompensa de completitud con escala por longitud puede inducir sesgos de verbosidad o de segmentación de pasos no medidos.
- Coeficiente KL muy bajo (0,001) respecto a v7 s60: posible deriva respecto al modelo de referencia y olvido de capacidades previas.
- Idiomas y contexto no documentados; no se puede garantizar cobertura multilingüe ni ventanas largas.
- Restricciones de licencia para uso comercial: desconocidas, por lo que debe asumirse que no está permitido hasta confirmación del autor.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; el archivo MANIFEST.md5 se subió al final y conviene verificar la integridad de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v10-s40
- Checkpoint de referencia RL v7 s60: https://huggingface.co/mseo3/klear8b-planswap-rl-v7-s60
- Árbol de parches plan-swap-rl: no disponible como enlace directo (referencia @ba5b7dfd en la model card)
- Paper, blog o demo: no disponibles
