# davidoneil/agent-distill-qwen35-2b-lora-b

## Resumen

`davidoneil/agent-distill-qwen35-2b-lora-b` es un adaptador LoRA de investigación (PEFT, bf16) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario davidoneil y su propósito es dotar a un modelo pequeño de 2B parámetros de capacidades de tool calling y razonamiento agéntico multi-turno mediante destilación desde un modelo profesor mayor (`Qwen/Qwen3.8-27B-FP8`). El adaptador se publica como "Variante B" (sesgada a la acción), una de las dos variantes derivadas del mismo conjunto de datos sintéticos verificado por ejecución.

El problema que aborda es concreto: los modelos de 2B suelen fallar al emitir llamadas a herramientas en formato nativo y al encadenar pasos multi-turno. El autor entrena exclusivamente sobre trayectorias sintéticas recién generadas, con verificación de ejecución y sin contaminación de BFCL (verificado mediante Jaccard de 5-gramas ≤ 0,30 y coseno MiniLM ≤ 0,85). El adaptador está pensado para evaluación en dispositivo con cuantización MLX de 4 bits sobre iPhone (`mlx-community/Qwen3.5-2B-4bit`).

La relevancia actual reside en su enfoque metodológico: destilación agéntica controlada, formato XML nativo de tool call, enmascarado de pérdida solo en tokens del asistente y una receta reproducible con hashes de dataset, plantilla de chat y manifiesto de contaminación. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B) + adaptador PEFT LoRA |
| Parámetros totales | 2B (modelo base); adaptador LoRA: no disponible (r=16, alpha=32, 96 módulos lineales) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 12000 tokens en entrenamiento (máximo de secuencia); contexto del modelo base: no disponible |
| Tipos de cuantización | bf16 (adaptador); base evaluado en MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B` (commit `15852e8c16360a2fea060d615a32b45270f8a8fc`) con una política de objetivos `strict_attn_mlp` que cubre 96 módulos lineales: proyecciones MLP (`down_proj`, `gate_proj`, `up_proj`) en todas las capas y proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) en las capas 11, 15 y 19. Quedan excluidas las torres convolucionales, de atención lineal, multimodales y `lm_head`. La configuración LoRA es `r=16`, `alpha=32`, `dropout=0.05`, `bias="none"` y `seed=42`.

El entrenamiento usa `lr=0.0001`, schedule coseno, `warmup_ratio=0.05`, 2,0 épocas y batch efectivo de 16, con longitud máxima de 12000 tokens y sin truncamiento (7314 muestras de entrenamiento y 387 de validación conservadas, ninguna descartada). La pérdida se enmascara solo en tokens del asistente: sistema, herramientas, usuario, respuestas de herramientas y prefijos de generación se fijan a `-100`. El dataset contiene 2559 trayectorias (2431 train / 128 val) generadas sintéticamente y verificadas por ejecución, con destilación desde `Qwen/Qwen3.8-27B-FP8`. La Variante B elimina todas las trayectorias `miss_func_refusal` y subsamplea determinísticamente `miss_param_clarify` (seed=42) para que los turnos de usuario sin llamada queden ≤ 5,0% (4,99% global), manteniendo intactas las trayectorias `read_before_act` y `multi_step_workflow`. El formato nativo de tool call es XML: `<tool_call><function=name><parameter=k>...</parameter></function></tool_call>`.

## Capacidades

- Tool calling en formato XML nativo, con parseabilidad del 99,7% en la evaluación interna.
- Razonamiento agéntico multi-turno con trayectorias de tipo `read_before_act` y `multi_step_workflow`.
- Modo thinking con etiquetas think, con tope de 512 tokens en el escenario de inferencia en iPhone.
- Ejecución verificada de llamadas a funciones: el adaptador aprende a emitir parámetros correctos y a encadenar pasos.
- Clarificación de parámetros (`miss_param_clarify`) en un porcentaje controlado (≤ 5,0% de turnos sin llamada).
- Capacidades generales de generación de texto, razonamiento y código heredadas del modelo base Qwen3.5-2B.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Asistentes en dispositivo (on-device) para iPhone**: el adaptador está entrenado específicamente para `mlx-community/Qwen3.5-2B-4bit` con modo thinking y tope de 512 tokens, lo que permite desplegar un agente de tool calling en un móvil sin conexión a servidores.
- **Automatización de flujos multi-paso**: las trayectorias `multi_step_workflow` intactas en la Variante B permiten encadenar varias llamadas a herramientas en una misma conversación, útil para tareas de reservas, consultas encadenadas o pipelines de datos.
- **Agentes de lectura antes de actuar**: las trayectorias `read_before_act` enseñan al modelo a consultar información (por ejemplo, estado de un recurso) antes de ejecutar una acción destructiva, adecuado para operaciones sobre sistemas con estado.
- **Prototipado rápido de agentes con herramientas**: al ser un adaptador LoRA sobre un base de 2B con licencia Apache-2.0, sirve para validar diseños de tool calling en entornos de investigación sin coste de licencia.
- **Evaluación de metodologías de destilación agéntica**: el artefacto incluye hashes de dataset, plantilla de chat y manifiesto de contaminación, lo que lo hace útil como referencia reproducible en estudios sobre destilación y contaminación de benchmarks.
- **Sistemas de atención al cliente con clarificación controlada**: la Variante B limita los turnos sin llamada al 4,99%, lo que reduce respuestas evasivas y favorece que el agente ejecute acciones concretas en lugar de pedir aclaraciones innecesarias.
- **Integración en pipelines de CI/CD para pruebas de agentes**: el formato XML nativo y la alta parseabilidad (99,7%) permiten validar automáticamente las llamadas generadas en tests de regresión de agentes.

## Benchmarks y rendimiento

Evaluación interna sobre split de validación retenido (no BFCL):

| Modelo | Verifier pass rate | Formato nativo parseable | Texto sin tool call (se requería llamada) |
|---|---:|---:|---:|
| Base (`Qwen/Qwen3.5-2B`) | 33/60 (55,0%) | 99,3% (415/418) | 0/167 (0,0%) |
| Base + LoRA (Variante A) | 52/60 (86,7%) | 100,0% (340/340) | 0/167 (0,0%) |
| Base + LoRA (Variante B) | 52/60 (86,7%) | 99,7% (338/339) | 0/167 (0,0%) |

Pérdida en validación interna: paso 0 = 0,5300; pérdida final de entrenamiento = 0,2230; pérdida final de validación = 0,2193.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BFCL) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el adaptador en bf16 es de tamaño reducido (repo de 0,0 GB según Hugging Face); el modelo base de 2B en bf16 requiere aproximadamente 4-5 GB de VRAM, y en 4 bits en torno a 1,5-2 GB.
- **GPU recomendadas**: cualquier GPU con ≥ 6 GB de VRAM para el base en bf16; para el adaptador en bf16 basta con una GPU modesta. No se especifican GPU concretas en la información disponible.
- **Consumer GPU**: sí, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB); en 4 bits puede ejecutarse en dispositivos con menos memoria.
- **Despliegue**: PEFT sobre transformers; el autor valida el escenario MLX 4-bit en iPhone (`mlx-community/Qwen3.5-2B-4bit`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `agent-distill-qwen35-2b-lora-b` | 2B (base) + LoRA | 12000 tokens (entrenamiento) | XML nativo, 99,7% parseable | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | 99,3% parseable, 55,0% pass rate | Apache-2.0 | Hugging Face |
| Variante A del mismo autor | 2B (base) + LoRA | 12000 tokens (entrenamiento) | 100,0% parseable, 86,7% pass rate | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría; la comparativa se limita a las variantes documentadas por el autor.

## Limitaciones y advertencias

- Es un adaptador de investigación experimental, no un modelo listo para producción.
- El entrenamiento se realizó exclusivamente sobre trayectorias sintéticas; el rendimiento en dominios reales no está validado.
- La evaluación se limita a un split interno retenido de 60 muestras; no hay resultados en BFCL ni en benchmarks estándar.
- La Variante B elimina deliberadamente las trayectorias de rechazo (`miss_func_refusal`), lo que puede reducir la capacidad del modelo de negarse a ejecutar acciones inapropiadas.
- El sesgo hacia la acción (≤ 5,0% de turnos sin llamada) puede provocar llamadas a herramientas en situaciones donde sería preferible preguntar o abstenerse.
- El modo thinking está limitado a 512 tokens en el escenario de iPhone, lo que restringe el razonamiento en tareas complejas.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe adecuado.
- Riesgo de alucinación inherente a un modelo de 2B, no cuantificado en la información disponible.
- La licencia Apache-2.0 del adaptador está sujeta a la del modelo base y a la procedencia del profesor (`Qwen/Qwen3.8-27B-FP8`, Apache-2.0); verificar compatibilidad antes de uso comercial.
- El adaptador está pensado para el base `Qwen/Qwen3.5-2B` en un commit concreto; usarlo con otras versiones puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/davidoneil/agent-distill-qwen35-2b-lora-b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Base MLX 4-bit para iPhone: https://huggingface.co/mlx-community/Qwen3.5-2B-4bit
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
