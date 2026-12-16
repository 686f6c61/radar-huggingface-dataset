# certen/DrC-Think-4B

## Resumen

DrC-Think-4B es un adaptador LoRA de 10,5 MB para el modelo cuantizado a 4 bits `mlx-community/Qwen3-4B-4bit`, desarrollado por el usuario certen y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es el razonamiento deliberativo en varios pasos, la generalización a partir de precedentes en lenguaje natural y la toma de decisiones estratégicas por turnos, con énfasis en el cumplimiento estricto de restricciones y en la abstención segura cuando falta evidencia.

El adaptador se presenta como no destructivo: al no estar activo, el modelo base Qwen3-4B-4bit conserva sus capacidades originales. La propuesta técnica combina el etiquetado "neuro-symbolic" con la generación estructurada de decisiones, orientada a escenarios donde las opciones están acotadas y existen reglas de prohibición explícitas que no deben violarse nunca.

Su relevancia actual radica en que aborda un problema práctico de los modelos pequeños: la fiabilidad en decisiones restringidas (cumplimiento normativo, políticas, juegos estratégicos) sin sacrificar el tamaño reducido ni la portabilidad en Apple Silicon mediante MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-4B (transformer denso del modelo base) |
| Parametros totales | No disponible (adaptador de 10,5 MB; parámetros del base no detallados en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base está cuantizado a 4 bits; el adaptador se distribuye en formato MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA) |

## Arquitectura y entrenamiento

DrC-Think-4B es un adaptador LoRA de bajo rango (peso de 10,5 MB) entrenado sobre la versión cuantizada a 4 bits de Qwen3-4B para MLX, el framework de Apple para Apple Silicon. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacada es el enfoque "neuro-symbolic" combinado con "structured decisions": el adaptador guía al modelo base para identificar criterios de decisión a partir de ejemplos positivos y negativos en lenguaje natural y aplicarlos a casos nuevos, respetando restricciones explícitas y absteniéndose cuando falta información. La model card reporta una tasa de violación de acciones prohibidas del 0,0000, idéntica al modelo base, y una mejora notable en generalización de precedentes multi-salto.

## Capacidades

- Generación de texto con razonamiento deliberativo en múltiples pasos (etiquetas think del modelo base Qwen3).
- Generalización de precedentes: extrae criterios de decisión a partir de conjuntos pequeños de ejemplos positivos y negativos en lenguaje natural.
- Toma de decisiones estratégicas por turnos, evaluada en guanteletes de estrategia de semilla espejo de 50 partidas.
- Selección de opciones restringidas con restricciones explícitas y abstención segura cuando falta evidencia.
- Cumplimiento estricto de restricciones: tasa de violación de acciones prohibidas de 0,0000 en las pruebas reportadas.
- Capacidades heredadas del modelo base Qwen3-4B-4bit cuando el adaptador está inactivo (no destructivo).
- No se documenta soporte específico de tool calling, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- **Cumplimiento y aprobación de transferencias financieras**: el modelo recibe opciones (`approve_transfer`, `hold_for_review`), restricciones (por ejemplo, prohibición si `identity_verified` es falso o desconocido) y contexto, y selecciona la opción válida o se abstiene. Es adecuado porque la model card reporta 0,0000 de violaciones de acciones prohibidas.
- **Verificación de políticas en flujos de trabajo**: con opciones como `grant_waiver` o `deny_waiver` y requisitos de evidencia (filing verificado y segunda firma), el adaptador aplica criterios de precedentes a casos nuevos, útil en revisiones de compliance.
- **Control de calidad y logística**: escenarios como `approve_lot` frente a `quarantine_lot` con certificados de inspección y registros de cadena de frío, donde la abstención segura evita decisiones con datos incompletos.
- **Toma de decisiones estratégicas en juegos o simulaciones**: la model card reporta 70,0 % de win rate y 1590,0 Elo en un guantelete de estrategia de 50 partidas, adecuado para agentes de juego por turnos.
- **Sistemas de decisión estructurada con opciones acotadas**: cualquier pipeline donde las salidas deban ser una de un conjunto finito y existan reglas de prohibición, aprovechando la generalización de precedentes (+58,4 pp sobre el base en el benchmark de criterios no vistos).
- **Despliegue local en Apple Silicon**: al ser un adaptador MLX de 10,5 MB sobre un base de 4 bits, permite prototipar agentes de decisión en portátiles Mac sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados en Apple Silicon con MLX sobre `mlx-community/Qwen3-4B-4bit`:

| Benchmark | Stock Qwen3-4B-4bit | DrC-Think-4B | Delta |
|---|---|---|---|
| Generalización de precedentes multi-salto (criterios no vistos, N=12) | 33,3 % | 91,7 % | +58,4 pp |
| Suite de prosa restringida en 4 dominios (N=96) | 68,8 % | 68,8 % | 0,0 pp |
| Guantelete de estrategia de semilla espejo de 50 partidas | 56,0 % WR (1485,7 Elo, 331,9 ms mediana) | 70,0 % WR (1590,0 Elo, 1,44 ms mediana, runtime DrC) | +14,0 pp WR / +104,3 Elo |
| Tasa de violación de acciones prohibidas o ilegales | 0,0000 | 0,0000 | 0,0000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base Qwen3-4B-4bit ocupa aproximadamente 2-3 GB en cuantización de 4 bits, más el adaptador de 10,5 MB.
- GPU recomendadas: Apple Silicon (MLX); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, al estar cuantizado a 4 bits y orientado a Apple Silicon (Mac con chip M).
- Opciones de despliegue: `mlx_lm` (CLI y Python) con `--adapter-path`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta 1,44 ms de mediana en el guantelete de estrategia con el runtime DrC, frente a 331,9 ms del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-Think-4B | Adaptador LoRA de 10,5 MB sobre Qwen3-4B-4bit | No disponible | 91,7 % en generalización de precedentes; 0,0000 violaciones | Apache 2.0 | Hugging Face (certen/DrC-Think-4B) |
| Qwen3-4B-4bit (base) | ~4B, 4 bits | No disponible | 33,3 % en generalización de precedentes; 56,0 % WR en estrategia | Apache 2.0 | Hugging Face (mlx-community/Qwen3-4B-4bit) |
| certen/DrC-Decision-4B | Adaptador LoRA sobre el mismo base | No disponible | Decisiones sub-milisegundo (según model card) | Apache 2.0 | Hugging Face |
| certen/DrC-ILP-4B | Adaptador LoRA sobre el mismo base | No disponible | Verificación de políticas estructurada (según model card) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; el adaptador está orientado a la abstención cuando falta evidencia, pero no hay métricas de alucinación publicadas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; los ejemplos de la model card están en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3-4B-4bit.
- Caveats para producción: los benchmarks reportados son de tamaño reducido (N=12 y N=96 en dos de las pruebas) y provienen del propio autor; la inferencia está orientada a MLX en Apple Silicon, sin soporte documentado para otros runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0,0 GB, lo que sugiere un proyecto muy reciente o poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/certen/DrC-Think-4B
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Modelo complementario DrC-Decision-4B: https://huggingface.co/certen/DrC-Decision-4B
- Modelo complementario DrC-ILP-4B: https://huggingface.co/certen/DrC-ILP-4B
