# abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-4bit

## Resumen

Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-4bit es la compilación cuantizada a 4 bits en formato MLX de Smaug-Llama-3.3-70B-Instruct-Faithful, un ajuste de `meta-llama/Llama-3.3-70B-Instruct` que incorpora una DIAL (Dynamic Inference-Time Activation Levels): un fichero de niveles de activación que modifica el comportamiento del modelo sin fine-tuning, adaptadores ni system prompt. Lo publica Abacus.AI, que también desarrolla la técnica DIAL, y está orientado a ejecución local en equipos Mac con Apple Silicon.

El objetivo declarado es reducir la tasa de alucinación (medida con HHEM de Vectara sobre el conjunto público) del 2,49% al 0,50% manteniendo el resto de capacidades del Llama 3.3-70B Instruct. Esta build concreta ocupa 39,69 GB de pesos en disco y, según la model card, reduce la tasa a 0,40% (4 de 1006) frente al 2,39% (24 de 1005) del modelo sin modificar en el mismo formato MLX. Es relevante ahora porque las DIAL permiten cambiar el perfil de fiabilidad de un modelo grande sin reentrenar ni añadir adaptadores, aplicando la técnica a un 70B denso de licencia Llama 3.3 disponible en cuantización apta para memoria unificada de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.3-70B Instruct (transformer denso, decoder-only) con una DIAL fusionada en los pesos |
| Parametros totales | 70B (según nombre del modelo y base `meta-llama/Llama-3.3-70B-Instruct`; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (no se explicita en la model card de esta build) |
| Tipos de cuantizacion | Peso MLX 4 bits (afín, group size 64); existe build MLX 8 bits y builds GGUF en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | llama3.3 (Llama 3.3 Community License, Copyright Meta Platforms, Inc.) |
| Formato de pesos | safetensors (formato MLX); tamaño del repositorio 39,7 GB |

## Arquitectura y entrenamiento

El modelo base es `Smaug-Llama-3.3-70B-Instruct-Faithful`, derivado de `meta-llama/Llama-3.3-70B-Instruct` (transformer denso, 70B de parámetros) mediante la fusión de una DIAL. Una DIAL es, según la descripción de Abacus.AI, un pequeño fichero de niveles de activación que altera el comportamiento del modelo sin un fine-tune completo, sin LoRA ni instrucción en el prompt. La build aquí documentada se ha cuantizado a 4 bits (afín, group size 64) desde los pesos bf16 del repositorio principal con `mlx-lm` 0.32.2 y MLX 0.33.0.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO, más allá de lo heredado del Llama 3.3-70B Instruct de Meta. La model card indica explícitamente que la decodificación greedy es el ajuste usado en las métricas anunciadas y que el modelo es solo texto.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, tag `conversational`).
- Reducción de alucinación: DIAL ajustada para fidelidad en tareas de resumen y respuesta apoyada en pasaje (HHEM de Vectara).
- Soporte de tool calling: la model card confirma que el modelo emitió correctamente una llamada a herramienta en pruebas con MLX; sin embargo, `mlx_lm.server` 0.32.2 no parsea el formato de tool calls de Llama 3.3 y devuelve la llamada como texto en el mensaje, no en el campo `tool_calls`.
- Tareas de resumen y chat multi-turno (el propio ejemplo de la card usa resumen restrictivo con `temp 0`).
- Capacidad multilingüe: no disponible en la información proporcionada (etiqueta de idiomas no disponible).
- Modo "thinking" o visión: no disponibles; la card declara que el modelo es solo texto.

## Casos de uso

- Resumen fiel con anclaje en pasaje: usar la decodificación greedy (`--temp 0`) con prompts del tipo "Summarize using only the passage…", el escenario sobre el que se ha medido la mejora de HHEM. Adecuado por la baja tasa de alucinación documentada.
- Asistente local en Mac Apple Silicon: el formato MLX y los 39,69 GB de pesos permiten cargar un 70B 4 bits en memoria unificada para uso personal o de desarrollo, sin depender de cloud.
- Chat conversacional autoalojado: con `mlx_lm.server` se expone una API compatible con OpenAI para integrar el modelo en prototipos internos.
- Servicio de preguntas y respuestas sobre documentación: la combinación de tamaño (70B) y fidelidad reduce respuestas inventadas en contextos RAG terrestres.
- Evaluación de agentes con tool use (con matices): el modelo forma una llamada correcta, pero debe integrarse un parser externo del formato Llama 3.3 porque `mlx_lm.server` 0.32.2 no lo expone en `tool_calls`.
- Experimentación con DIAL: base para probar cómo los niveles de activación cambian el comportamiento del 70B sin entrenar ni añadir adaptadores.
- Generación de texto cuantizado en laboratorio: útil para comparar en una misma máquina MLX 4 bits frente a MLX 8 bits y GGUF.

## Benchmarks y rendimiento

| Metrica | Smaug-Llama-3.3-70B-Instruct-Faithful (bf16) | Smaug MLX 4bit | Llama 3.3-70B Instruct sin DIAL (MLX) |
|---|---|---|---|
| Tasa de alucinación HHEM (Vectara, conjunto público) | 2,49% (dato de la card principal) | 0,40% (4 de 1006) | 2,39% (24 de 1005) |

Otras lecturas: la model card recuerda que el dato 2,49% corresponde a los pesos bf16 del repositorio principal, no a esta build. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros en la información disponible. El rendimiento de memoria medido en una prueba corta con MLX sobre Linux con GPU NVIDIA fue de 39,862 GB de pico, con expectativa de un uso mayor para entradas largas.

## Requisitos de hardware

- Peso en disco: 39,69 GB; memoria pico documentada en una prueba corta (4 bits MLX): 39,862 GB, más con contextos largos.
- El repositorio está pensado para equipos Mac con Apple Silicon (memoria unificada); la card indica que esta build **no se ha probado en Mac**.
- GPU recomendadas: no se especifican modelos concretos; la prueba reportada se hizo con MLX sobre Linux y GPU NVIDIA.
- Cabe en GPU de consumo solo si se dispone de memoria no unificada suficiente: por encima de 40 GB, lo que exige soluciones tipo Apple Silicon con memoria unificada elevada; no cabe en GPUs de consumo de 24 GB a 4 bits.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor compatible OpenAI con `mlx_lm.server`), con builds GGUF alternativos para llama.cpp, Ollama y LM Studio en `Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF`; existen builds MLX 8 bits (74,96 GB) y 4 bits (39,69 GB).
- Latencia y throughput: no disponibles; la card no publica cifras.
- Nota de despliegue: `mlx_lm.server` guarda por defecto las cachés de prompt de peticiones previas, lo que incrementa el uso de memoria; `--prompt-cache-size 0` lo desactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (HHEM) | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-4bit | 70B (4 bits) | no disponible | 0,40% (4 de 1006) | llama3.3 | MLX 4 bits | Hugging Face, repo Abacus.AI |
| Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-8bit | 70B (8 bits) | no disponible | no disponible | llama3.3 | MLX 8 bits (74,96 GB) | Hugging Face, repo Abacus.AI |
| Smaug-Llama-3.3-70B-Instruct-Faithful (bf16) | 70B | no disponible | 2,49% (dato anunciado) | llama3.3 | safetensors bf16 | Hugging Face, repo principal |
| Llama 3.3-70B Instruct (formato MLX, sin DIAL) | 70B | no disponible | 2,39% (24 de 1005) | Llama 3.3 Community License | MLX | Referencia comparativa de la card |

Otras alternativas de la misma categoría (familias 70B densas) no se comparan en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: no hay soporte multimodal.
- La build se probó en MLX sobre Linux con GPU NVIDIA, **no en Mac**; las pruebas de rendimiento en Apple Silicon están pendientes.
- `mlx_lm.server` 0.32.2 no parsea el formato de tool calls de Llama 3.3: el modelo emite la llamada correcta, pero el servidor la devuelve como texto en el mensaje en lugar de `tool_calls`. Chat y resumen no se ven afectados.
- El servidor guarda cachés de prompt por defecto, lo que aumenta la memoria; desactivarlo con `--prompt-cache-size 0`.
- El dato estrella (2,49% → 0,50%) se midió sobre bf16, no sobre esta build; en la build MLX 4 bits es 0,40% frente a 2,39% del modelo sin DIAL en el mismo formato, en mediciones del propio autor.
- El recuento de parámetros de 70B no está verificado en la ficha de Hugging Face.
- Riesgo de alucinación: aunque se reduce en el conjunto HHEM, no se elimina; en tareas fuera de resumen/QA supported hay que validar las salidas.
- Idiomas soportados: no disponibles; no se garantiza cobertura más allá de la del Llama 3.3 base.
- Licencia: Llama 3.3 Community License de Meta; el uso comercial fuera de los términos permitidos por dicha licencia está restringido. Aplican también los avisos del repositorio principal (`LICENSE`, `NOTICE`).
- Cuantización 4 bits: la propia card indica que la cuantización se hizo con `mlx-lm` 0.32.2 y MLX 0.33.0; otras versiones pueden producir resultados distintos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-4bit
- Modelo base: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful
- Build MLX 8 bits: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-8bit
- Builds GGUF: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF
- Colección DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Entrada del blog (DIAL): https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Web de Abacus.AI: https://abacus.ai
