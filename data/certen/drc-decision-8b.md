# certen/DrC-Decision-8B

## Resumen

DrC-Decision-8B es un modelo neuro-simbólico de toma de decisiones desarrollado por certen, diseñado específicamente para ejecutarse sobre Apple Silicon mediante el framework MLX. A diferencia de los LLM generativos convencionales, este checkpoint no produce texto libre de forma autónoma: se apoya en `mlx-community/Qwen3-8B-4bit` como codificador de estados en lenguaje natural y añade una capa simbólica de decisión que mapea estados operativos estructurados o textuales a opciones discretas calibradas o a una abstención segura. El modelo base Qwen3-8B aporta la arquitectura transformer subyacente, mientras que el componente DrC implementa la lógica de satisfacción de restricciones.

La propuesta de valor principal es la latencia: el autor reporta decisiones estructuradas en menos de 1 ms (mediana de 0,53 ms) con una tasa de violación de restricciones del 0,0%, sin invocar generación autorregresiva de tokens. Esto lo posiciona como un componente de enrutamiento y decisión para pipelines de agentes donde la latencia y el cumplimiento estricto de restricciones son críticos.

El modelo se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 0,0 GB (pesos en formato compacto DrC, no safetensors estándar de un LLM completo) y un pipeline declarado de clasificación de texto. Es relevante ahora porque aborda un problema práctico de los sistemas agénticos en producción: forzar decisiones que respeten restricciones duras sin depender de la fiabilidad probabilística de un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbólica sobre base transformer Qwen3-8B (capa de decisión DrC con satisfacción de restricciones) |
| Parametros totales | no disponible (el repo ocupa 0,0 GB; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en el modelo base (`Qwen3-8B-4bit`); cuantizaciones del checkpoint DrC no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `drc_model.safetensors` + `config.json` (formato compacto DrC, no cargable con `mlx_lm.load`) |

## Arquitectura y entrenamiento

El modelo combina un componente simbólico de decisión (DrC) con el LLM Qwen3-8B cuantizado a 4 bits como codificador de estados en lenguaje natural. La capa DrC evalúa estados estructurados directamente sin generación autorregresiva, aplicando restricciones explícitas de acciones prohibidas y devolviendo una opción discreta calibrada o una abstención cuando no hay evidencia suficiente para decidir. Los pesos del modelo base de lenguaje permanecen intactos según el autor; el ajuste se concentra en el módulo de decisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO. El checkpoint requiere el runtime DrC propietario y no es cargable como LLM de generación de texto estándar con `mlx_lm.load`. La innovación técnica destacable es la separación entre codificación semántica (delegada al LLM) y decisión (resuelta simbólicamente con verificación de restricciones), lo que permite latencias sub-milisegundo y una tasa de violación de restricciones declarada del 0,0%.

## Capacidades

- Toma de decisiones estructuradas en menos de 1 ms sin generación autoregresiva.
- Codificación de estados en lenguaje natural mediante Qwen3-8B-4bit para decisiones sobre texto libre.
- Cumplimiento estricto de restricciones: exclusión explícita de acciones prohibidas.
- Abstención segura cuando falta evidencia decisiva.
- Enrutamiento de flujos de trabajo (workflow routing) con restricciones no vistas previamente.
- Deducción de restricciones en problemas tipo Sudoku 9x9.
- Estrategia por turnos con minimización de arrepentimiento táctico.
- Clasificación de texto (pipeline declarado en Hugging Face).
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Enrutamiento de incidencias en producción: dado un ticket con severidad y estado de cumplimiento, el modelo selecciona entre opciones como remediación automática, escalado a nivel 2 o escalado a seguridad, respetando acciones prohibidas, con latencia inferior a 1 ms.
- Verificación de cumplimiento en pipelines de agentes: como guardián previo a la ejecución de acciones, el modelo bloquea decisiones que violen restricciones duras y se abstiene cuando la evidencia es ambigua.
- Automatización de flujos operativos con reglas duras: selección de la siguiente acción en un proceso con pasos obligatorios y prohibidos, donde un LLM generativo podría alucinar una ruta inválida.
- Resolución de problemas de satisfacción de restricciones: el rendimiento reportado en Sudoku 9x9 (140/140) sugiere uso en tareas de deducción con reglas combinatorias.
- Agentes de estrategia por turnos: selección de movimientos en entornos de juego o simulación con objetivo de arrepentimiento mínimo.
- Clasificación de decisiones en tiempo real sobre Apple Silicon: despliegue local en Macs para sistemas de decisión de baja latencia sin dependencia de GPU dedicada.
- Prefiltrado de decisiones antes de invocar un LLM mayor: reducir coste y latencia descartando opciones inviables simbólicamente.

## Benchmarks y rendimiento

| Benchmark | Baseline (Qwen3-8B-4bit / heurística) | DrC-Decision-8B (texto) | DrC-Decision-8B (estructurado) | Tasa de violación | Latencia p50 |
|---|---|---|---|---|---|
| Workflow routing, restricciones no vistas (N=144) | 64,6% (stock 8B) | 95,1% | 95,1% | 0,0% | 0,53 ms (estructurado) |
| Workflow routing, casos límite (N=8) | 62,5% (stock 8B) | 100,0% (8/8) | 100,0% (8/8) | 0,0% | 0,53 ms (estructurado) |
| Sudoku 9x9, deducción de restricciones (N=140) | 65,0% (stock 8B) | 100,0% (140/140) | 100,0% (140/140) | 0,0% | 0,53 ms (estructurado) |
| Estrategia por turnos, arrepentimiento táctico (N=62) | 98,4% óptimo (heurística) | — | 100,0% óptimo (0,0000 de arrepentimiento) | 0,0% | 0,53 ms (estructurado) |
| Estrategia por turnos, torneo round-robin | 1548,2 Elo (heurística) | — | #1 Elo 1654,5 (72,5% WR) | 0,0% | 0,56 ms (estructurado) |

Datos reportados por el autor del modelo en la model card. No se han publicado resultados independientes en la información disponible.

## Requisitos de hardware

- Diseñado para Apple Silicon con el framework MLX; requiere el runtime DrC específico.
- El modelo base Qwen3-8B-4bit se carga solo cuando se solicita codificación de texto libre.
- VRAM/unified memory estimada para el modelo base en 4 bits: aproximadamente 4-5 GB, más overhead del runtime DrC (no cuantificado en la información disponible).
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4); no se documenta soporte para A100, H100 o RTX.
- No se especifica compatibilidad con GPU de consumidor NVIDIA ni con CUDA.
- Opciones de despliegue: runtime DrC sobre MLX; no compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia declarada: mediana de 0,53-0,56 ms en decisiones estructuradas. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-Decision-8B | Base 8B (4 bits) + capa DrC | no disponible | Neuro-simbólico, decisión con restricciones | Apache 2.0 | Hugging Face, runtime MLX |
| Qwen3-8B-4bit (stock) | 8B | no disponible | LLM generativo | Apache 2.0 | Hugging Face, MLX |
| DrC-ILP-8B (certen) | Base 8B (4 bits) | no disponible | Verificación de restricciones en lenguaje natural | no disponible en la información | Hugging Face |

No se dispone de datos comparativos con otros modelos neuro-simbólicos de decisión en la información proporcionada.

## Limitaciones y advertencias

- No es un LLM de generación de texto: no puede cargarse con `mlx_lm.load` ni usarse para completar texto de forma convencional.
- Requiere el runtime DrC propietario, lo que limita la portabilidad y añade dependencia de un componente no estándar.
- Dependencia exclusiva de Apple Silicon y MLX; no hay soporte documentado para CUDA ni GPUs NVIDIA.
- El rendimiento se ha medido en benchmarks internos del autor; no hay validación independiente.
- Los benchmarks reportados son de tamaño reducido (N entre 8 y 144), lo que limita la significación estadística.
- Riesgo de alucinación en la codificación de estados en lenguaje natural delegada al modelo base; la abstención mitiga pero no elimina este riesgo.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime DrC puede imponer condiciones adicionales no especificadas.
- Tasa de violación del 0,0% reportada solo sobre los conjuntos de evaluación del autor; no garantiza el mismo comportamiento en dominios no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/certen/DrC-Decision-8B
- Modelo complementario DrC-ILP-8B: https://huggingface.co/certen/DrC-ILP-8B
- Modelo base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
