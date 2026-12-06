# mseo3/klear8b-planswap-rl-v11-s80

## Resumen

klear8b-planswap-rl-v11-s80 es un checkpoint de ajuste fino por refuerzo (RL) del modelo Qwen3 de 8.190.735.360 parámetros, publicado por el usuario mseo3 bajo el identificador klear8b. Se trata de la versión 11 de una línea de experimentos de RL centrada en el "plan-swap", un procedimiento en el que el modelo genera un plan, ejecuta un cuerpo de respuesta y produce la siguiente línea del plan, y el reward se calcula sobre esa estructura. Esta versión concreta (step 80) parte del checkpoint RL v10 s40 y aplica un único cambio respecto a v10: una penalización más agresiva del estado "OVER" del reward de completitud.

El modelo es relevante para investigadores interesados en el ajuste fino por refuerzo con recompensas estructuradas y juicios automáticos (GEPA), así como en la estabilidad del entrenamiento con referencias KL y escalado de longitud por fila. No es un modelo de propósito general listo para producción: es un artefacto de experimentación con cero descargas y cero likes en el momento de la consulta, sin model card pública más allá de la nota técnica del autor.

La información disponible es muy escasa: no se declaran licencia, idiomas, pipeline ni resultados de benchmarks. La ficha siguiente refleja únicamente lo que puede inferirse de los datos de Hugging Face y de la model card, marcando explícitamente como "no disponible" todo lo que no consta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3, según tag "qwen3") |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16; el autor menciona un cast exacto desde fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16); el repo incluye MANIFEST.md5 con el listado de ficheros |
| Tamaño del repo | 16,4 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3, un transformer decoder-only, según el tag "qwen3" del repo. El checkpoint publicado es una copia en bf16 (cast exacto `.to(bf16)`) de un guardado en fp32 que, según el autor, puede no conservarse. El entrenamiento es un ajuste fino por refuerzo denominado "plan-swap point RL v11", fechado el 2026-12-06, que parte del checkpoint RL v10 s40 (mseo3/klear8b-planswap-rl-v10-s40, commit 669ff343) y usa ese mismo checkpoint como referencia KL, con optimizador nuevo.

El procedimiento de RL v10, heredado en v11, usa un juez GEPA con rúbrica G1 al final del step, evaluando solo el plan, el cuerpo y la siguiente línea del plan; la ventaja de completitud se aplica al cuerpo completo con un escalado de longitud por fila; la siguiente línea del plan no se entrena; se muestrean 64 puntos por 8 cuerpos; KL de 0,001; pérdida en media por token. El único cambio de v11 respecto a v10 es la parte de completitud del reward: DONE 1.0, UNDER 0.5, OFF 0.5, OVER 0.75 (en v10: UNDER 0.5 y todo lo demás 1.0), lo que convierte a v11 en un RL "sobre-penalizado" respecto a v10. Las filas de entrenamiento son las del step 41 en adelante de v10 en su orden, seguidas de las filas que v10 nunca entrenó. El árbol de parches incluye plan-swap-rl (commit ba5b7dfd) más los parches v7, v8, v9, v10 y v11, con step global 80.

## Capacidades

- Generación de texto autoregresiva sobre base Qwen3.
- Razonamiento estructurado en formato plan-cuerpo-siguiente línea de plan, inducido por el entrenamiento RL.
- Capacidad de código y matemáticas heredada de la base Qwen3 (no verificada en este checkpoint).
- Soporte de tool calling / function calling: no disponible (no consta en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el formato plan-swap está orientado a descomposición multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en RL con recompensas estructuradas: el modelo sirve como referencia para estudiar el efecto de penalizar el estado "OVER" del reward de completitud frente a v10, comparando checkpoints con el mismo origen y distinto régimen de recompensa.
- Reproducción de experimentos de plan-swap: permite replicar el pipeline GEPA con juez G1 y las 64 muestras por 8 cuerpos descritas por el autor, útil para validar la estabilidad del entrenamiento con KL 0,001.
- Evaluación de estabilidad de ajuste fino: al partir de v10 s40 con optimizador nuevo, es un caso de estudio sobre deriva de política y sobre-penalización.
- Generación de planes descompuestos: el formato plan-cuerpo-siguiente línea puede emplearse para prototipar agentes que planifican antes de responder, siempre con validación humana.
- Base para ablaciones de escalado de longitud: el escalado de longitud por fila del reward de completitud es un punto de partida para estudiar sesgos de longitud en la generación.
- Docencia y divulgación: ejemplo didáctico de cómo un único cambio en la función de recompensa altera el comportamiento de un modelo de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB como mínimo.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB (cuantizaciones no publicadas por el autor; requerirían conversión propia).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4090 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización; en bf16 completo, ajustado en 24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; transformers con safetensors de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-rl-v11-s80 | 8,19 B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3-8B (base) | ~8 B | no disponible en esta ficha | según Qwen3 | ampliamente disponible |
| klear8b-planswap-rl-v10-s40 | ~8,19 B | no disponible | no disponible | Hugging Face (checkpoint de origen) |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa; la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental de investigación: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción.
- Licencia no declarada: no puede asumirse uso comercial; es necesario contactar con el autor.
- Idiomas no declarados: se desconoce la cobertura multilingüe real de este checkpoint.
- Riesgo de alucinación: inherente a los modelos generativos; el ajuste RL sobre recompensas estructuradas no lo elimina y puede reforzar formatos plausibles sin veracidad.
- Sesgos: no documentados; los hereda de la base Qwen3 y del juez GEPA usado en el entrenamiento.
- El reward está sobre-penalizado en el estado "OVER", lo que puede producir respuestas deliberadamente cortas o incompletas.
- El checkpoint es una copia bf16 de un fp32 que puede no conservarse; la reproducibilidad exacta no está garantizada.
- Limitaciones de contexto: no disponibles; no debe asumirse la ventana de Qwen3 sin verificación.
- El pipeline no está declarado, lo que complica la integración automática en herramientas de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v11-s80
- Checkpoint de origen (RL v10 s40): https://huggingface.co/mseo3/klear8b-planswap-rl-v10-s40
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
