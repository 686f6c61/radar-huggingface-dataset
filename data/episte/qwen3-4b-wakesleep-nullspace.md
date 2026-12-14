# Episte/qwen3-4b-wakesleep-nullspace

## Resumen

Qwen3-4B WakeSleep-NullSpace es un adaptador LoRA de post-entrenamiento continuo construido sobre el modelo base Qwen/Qwen3-4B (commit `1cfa9a7208912126459214e8b04321603b3df60c`). Lo desarrolla el autor Episte (equipo liderado por `@Epistetechnician`) en el marco de la White Circle Halo Competition, pista `ft-hf`, con una pista asociada en Modal. El adaptador no es un modelo nuevo: es un conjunto de pesos PEFT que se aplica sobre el modelo base de 4.000 millones de parámetros de la familia Qwen3.

El objetivo del trabajo es el aprendizaje continuo sin olvido catastrófico. Para ello combina dos técnicas: un esquema de entrenamiento WakeSleep y el optimizador NullSpaceEchelon de Halo, que proyecta las actualizaciones de gradiente en el subespacio nulo de las representaciones del modelo de referencia. En la configuración publicada se fija β_KL = 0 y se elimina físicamente la política de referencia (π_ref), de modo que la retención se consigue por proyección geométrica y no por regularización KL.

La relevancia del artefacto es doble: por un lado, demuestra una mejora sustancial en tareas procedimentales (Triton, SQL, Python, Bash) con un adaptador de apenas 0,1 GB; por otro, publica un conjunto verificable de recibos SHA-256 encadenados que permiten auditar la reproducibilidad de los resultados. No obstante, el adaptador está diseñado para un banco de evaluación específico de la competición y no como modelo conversacional de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B) + adaptador LoRA (PEFT) |
| Parámetros totales | 4.000 millones (modelo base); adaptador LoRA de tamaño no disponible en detalle |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; cuantizaciones del base no documentadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamaño del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen3-4B (commit `1cfa9a7208912126459214e8b04321603b3df60c`) |
| Librería | peft |
| Dataset de entrenamiento | Episte/qwen3-4b-wakesleep-data (`suite_sha256 = 0ea0fb4b00f69db8`) |
| Optimizador | Halo NullSpaceEchelon (`halo/optimizers/nullspace_echelon.py`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realiza exclusivamente sobre los módulos LoRA, manteniendo congelados los pesos del modelo base. La innovación central es el optimizador NullSpaceEchelon: en lugar de penalizar la divergencia respecto a la política de referencia mediante un término KL (aquí β_KL = 0 y π_ref se elimina físicamente), proyecta las actualizaciones en el subespacio nulo de las activaciones del modelo original, de forma que los cambios no interfieran con las representaciones ya aprendidas.

El esquema WakeSleep alterna fases de actualización con fases de consolidación, y el entrenamiento se ejecuta con kernels Triton. El autor reporta dos configuraciones: una de solo LoRA (26,15 GB de VRAM pico) y otra de parámetro completo con maestros en fp32 (69,19 GB de VRAM pico). El adaptador publicado corresponde a la variante LoRA. El conjunto de datos es un banco congelado con hash de suite verificable, y el entrenamiento se validó en tres repeticiones independientes con 1.632 recibos SHA-256 encadenados en la verificación clean-room sobre una NVIDIA H200.

## Capacidades

- Generación de código en varios lenguajes: Python, SQL, Bash y Triton.
- Razonamiento procedimental multi-paso sobre tareas estructuradas del banco de evaluación.
- Adaptación rápida a variantes volátiles del banco (hot-swap V2/V3) sin reentrenamiento, con tasas del 98,61 % al 100 % en las pruebas reportadas.
- Retención de conocimiento previo gracias a la proyección en subespacio nulo (fuga máxima reportada de 4,36e-8 en la variante LoRA).
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades multilingües: no documentadas.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: heredado del modelo base Qwen3-4B, no verificado en este adaptador.

## Casos de uso

- Aprendizaje continuo en producción: el adaptador sirve como referencia para actualizar un modelo desplegado con nuevos datos sin degradar el rendimiento en tareas previas, usando la proyección en subespacio nulo en lugar de regularización KL.
- Generación de código SQL: con una mejora reportada de 81,25 % a 89,58 % en la tarea SQL del banco, es adecuado para asistentes de consulta a bases de datos en pipelines internos.
- Automatización de scripts de shell: la mejora en Bash (68,18 % a 79,55 %) lo hace útil para generar y revisar scripts de operaciones en entornos Unix.
- Generación de kernels Triton: la tarea Triton pasa de 0,00 % a 67,50 % en la verificación clean-room, lo que lo hace relevante para prototipado de kernels de GPU asistido por modelo.
- Investigación en olvido catastrófico: el artefacto y sus recibos SHA-256 permiten reproducir experimentos de retención y medir fuga de conocimiento de forma auditable.
- Evaluación de optimizadores de aprendizaje continuo: sirve como punto de comparación frente a O-LoRA, AdamW + KL y parámetro completo en experimentos controlados con múltiples semillas.
- Sustitución hot-swap de comportamiento: la tasa del 100 % en V2/V3 sugiere utilidad en escenarios donde el modelo debe adaptarse a versiones cambiantes de una tarea sin reentrenar.

## Benchmarks y rendimiento

Verificación clean-room en 1x NVIDIA H200 (3 repeticiones, 425,56 s):

| Métrica | Base | Adaptador entrenado | Delta |
|---|---:|---:|---:|
| Media All-5 | 44,43 % | 82,78 % | +38,35 pp |
| Media D1–D4 procedimental | 55,54 % | 78,48 % | +22,94 pp |
| Triton | 0,00 % | 67,50 % | +67,50 pp |
| SQL | 81,25 % | 89,58 % | +8,33 pp |
| Python | 72,73 % | 77,27 % | +4,54 pp |
| Bash | 68,18 % | 79,55 % | +11,37 pp |
| Hot-swap V2 / V3 | 0,00 % / 0,00 % | 100,00 % / 100,00 % | +100 pp |

Barridos multi-semilla en Modal A100-80GB (semillas 42, 137, 2026; 38.816 recibos SHA-256):

| Régimen / variante | Media All-5 | Media D1–D4 | V2 / V3 | VRAM pico | Fuga máxima |
|---|---:|---:|---:|---:|---:|
| Base Qwen/Qwen3-4B | 44,90 % ± 0,07 % | 56,12 % | 0,00 % / 0,00 % | — | — |
| LoRA O-LoRA | 57,49 % ± 5,31 % | 71,86 % | 0,00 % / 0,00 % | 26,80 GB | — |
| LoRA AdamW + KL | 61,02 % ± 0,75 % | 76,28 % | 0,00 % / 0,00 % | 35,18 GB | — |
| LoRA WakeSleep-NullSpace (β_KL = 0) | 82,89 % ± 1,87 % | 78,78 % | 98,61 % / 100,00 % | 26,15 GB | 4,36e-8 |
| Full-Param AdamW + KL | 62,30 % ± 2,34 % | 77,87 % | 0,00 % / 0,00 % | 52,77 GB | — |
| Full-Param fp32-exact WakeSleep-NullSpace | 85,54 % ± 0,85 % | 82,19 % | 97,92 % / 100,00 % | 69,19 GB | 3,02e-5 |

## Requisitos de hardware

- VRAM para inferencia: el adaptador LoRA ocupa 0,1 GB; sumado al modelo base Qwen3-4B, la inferencia en fp16 requiere aproximadamente 8-9 GB, y en cuantización de 4 bits puede situarse en torno a 3-4 GB (estimación, no reportada por el autor).
- VRAM para entrenamiento del adaptador: 26,15 GB pico en la variante LoRA sobre A100-80GB.
- VRAM para entrenamiento de parámetro completo: 69,19 GB pico en la variante fp32-exact.
- GPU recomendadas: NVIDIA H200 para la verificación clean-room; A100-80GB para los barridos multi-semilla. Para inferencia basta con GPUs de gama consumer con al menos 8 GB de VRAM en fp16.
- Cabe en GPU consumer: sí, en cuantización de 4 bits sobre RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores (estimación).
- Opciones de despliegue: el adaptador se carga con la librería `peft` sobre el modelo base; para servicio se puede combinar con vLLM o TGI una vez fusionado el adaptador. No se documenta soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El tiempo de la verificación completa (3 repeticiones) fue de 425,56 s en una H200, pero corresponde a la suite de evaluación, no a inferencia interactiva.

## Comparativa con modelos similares

| Modelo / variante | Tipo | Media All-5 | V2 / V3 | VRAM pico | Licencia |
|---|---|---:|---:|---:|---|
| LoRA WakeSleep-NullSpace (este) | LoRA sobre Qwen3-4B | 82,89 % ± 1,87 % | 98,61 % / 100,00 % | 26,15 GB | Apache 2.0 |
| LoRA AdamW + KL | LoRA sobre Qwen3-4B | 61,02 % ± 0,75 % | 0,00 % / 0,00 % | 35,18 GB | Apache 2.0 |
| LoRA O-LoRA | LoRA sobre Qwen3-4B | 57,49 % ± 5,31 % | 0,00 % / 0,00 % | 26,80 GB | Apache 2.0 |
| Full-Param WakeSleep-NullSpace | Parámetro completo | 85,54 % ± 0,85 % | 97,92 % / 100,00 % | 69,19 GB | Apache 2.0 |
| Qwen/Qwen3-4B (base) | Modelo base | 44,90 % ± 0,07 % | 0,00 % / 0,00 % | — | Apache 2.0 |

## Limitaciones y advertencias

- El adaptador está entrenado para un banco de evaluación concreto de la competición; su rendimiento fuera de ese banco no está documentado.
- La variante de parámetro completo con maestros fp32 eleva la VRAM pico a 69,19 GB, frente a 52,77 GB de la variante AdamW + KL.
- En la fase 3A de parámetro completo, Python retrocede del 71,02 % (base) al 62,69 %; el adaptador LoRA publicado mejora esa cifra (78,03 % en barrido, 77,27 % en H200), pero el autor reconoce la regresión en la variante completa.
- Varias puertas conservadoras Anytime EB-MDL fueron rechazadas pese a ganancias pareadas positivas; el autor las reporta literalmente en los resúmenes.
- La fuga máxima reportada es de 4,36e-8 en LoRA y 3,02e-5 en parámetro completo, lo que indica retención alta pero no garantía absoluta de ausencia de interferencia.
- No se documentan sesgos, cobertura lingüística ni comportamiento conversacional general; no debe asumirse como modelo de chat.
- Riesgo de alucinación: no evaluado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B arrastra sus propias condiciones, que deben verificarse por separado.
- El número de descargas y likes es cero en el momento de la consulta, lo que indica escasa validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Episte/qwen3-4b-wakesleep-nullspace
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Episte/qwen3-4b-wakesleep-data
- Writeup público: https://huggingface.co/spaces/Episte/wakesleep-nullspace-writeup
