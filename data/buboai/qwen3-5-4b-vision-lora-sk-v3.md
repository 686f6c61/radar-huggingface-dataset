# BuboAI/qwen3.5-4b-vision-lora-sk-v3

## Resumen

`BuboAI/qwen3.5-4b-vision-lora-sk-v3` es un adaptador LoRA de precisión FP16 (rango 32) publicado por BuboAI sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo completo, sino un conjunto de pesos de ajuste fino pensado para intercambiarse en tiempo de ejecución en runtimes de Apple Silicon, tanto en MLX (`mlx-swift-lm`) como en CoreML con aceleración en la Neural Engine (ANE). El adaptador se entrenó sobre el dataset `BuboAI/bubo-vlm-sft-v3` con objetivos concretos: tool calling con JSON Schema de estilo OpenAI, integración con Home Assistant (`hyb5`), citas RAG mediante un bloque `# KNOWLEDGE`, brevedad en modo voz y fluidez nativa en SK (eslovaco) e inglés.

Lo relevante ahora es su enfoque de despliegue: un único fichero `adapters.safetensors` de 129,9 MB con 496 tensores distribuidos en 32 capas, compatible con tres rutas de ejecución distintas (mlx-swift-lm, BuboCoreMLRunner y PEFT de Hugging Face) sin recompilar el modelo base. El checkpoint seleccionado es el paso 180, con una eval loss de 1,0521, marcado por el autor como "LIVE BEST". El repositorio completo ocupa 1,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (el adaptador tiene 496 tensores; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 para el adaptador; cuantizaciones del base no disponibles |
| Idiomas soportados | SK (eslovaco), EN (ingles) segun la model card; campo `language` vacio en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapters.safetensors` (MLX), `adapter_config.json`, `lora_adapter/` (PEFT), `lora_pack` para CoreML ANE |
| Rango LoRA | r=32, scale=1.0000, use_rslora=False |
| Tamano del adaptador | 129,9 MB (496 tensores, 32 capas) |
| Tamano del repo | 1,2 GB |
| Checkpoint | Paso 180, eval loss 1,0521 |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | BuboAI/bubo-vlm-sft-v3 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con `scale=1.0000` y `use_rslora=False`, aplicado sobre las 32 capas del transformer `Qwen/Qwen3.5-4B`. Al ser un adaptador de bajo rango, no modifica la arquitectura del modelo base: se inyecta en tiempo de carga y puede intercambiarse dinámicamente en los runtimes compatibles. Los 496 tensores del fichero `adapters.safetensors` corresponden a las matrices A y B de cada capa adaptada.

El ajuste fino se realizó sobre `BuboAI/bubo-vlm-sft-v3`, un dataset orientado a tareas de asistente: tool calling con JSON Schema de estilo OpenAI, integración con Home Assistant mediante el esquema `hyb5`, generación de citas RAG a partir de un bloque `# KNOWLEDGE` en el prompt, respuestas breves para modo voz y fluidez en eslovaco e inglés. El autor reporta una eval loss mínima de 1,0521 en el paso 180, que es el checkpoint publicado como "LIVE BEST". No se especifican en la información disponible el número total de pasos, el tamaño del dataset, la composición exacta ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal es la portabilidad del adaptador: el mismo fichero `adapters.safetensors` puede cargarse en `mlx-swift-lm` (mediante `LoRAContainer`), en `BuboCoreMLRunner` (como `lora_pack` sobre IOSurface de la ANE) o en PEFT de Hugging Face (desde la subcarpeta `lora_adapter/`). Esto permite desplegar el mismo ajuste fino en macOS, iOS y entornos Python sin reentrenar ni recomprimir el modelo base.

## Capacidades

- Tool calling con JSON Schema de estilo OpenAI, según el dataset de entrenamiento.
- Integración con Home Assistant mediante el esquema `hyb5`.
- Generación de citas RAG a partir de un bloque `# KNOWLEDGE` inyectado en el prompt.
- Modo voz con respuestas breves.
- Fluidez nativa en eslovaco (SK) e inglés (EN).
- Capacidad multimodal de visión heredada del modelo base `Qwen3.5-4B`, aunque el adaptador se centra en texto y tool calling.
- Intercambio en tiempo de ejecución entre runtimes MLX, CoreML ANE y PEFT.
- No se documentan capacidades de razonamiento multi-paso, agentes autónomos ni etiquetas think en la información disponible.

## Casos de uso

- Asistente de voz en dispositivos Apple: el adaptador está ajustado para respuestas breves en modo voz y se ejecuta en la Neural Engine vía CoreML, lo que permite integrarlo en apps de iOS o macOS con latencia baja y sin depender de la nube.
- Automatización del hogar con Home Assistant: el ajuste sobre el esquema `hyb5` permite que el modelo traduzca instrucciones en lenguaje natural a llamadas de servicio de Home Assistant con los parámetros correctos.
- Tool calling en pipelines de agentes: al soportar JSON Schema de estilo OpenAI, el modelo puede integrarse en frameworks de function calling (LangChain, LlamaIndex, SDK de OpenAI) para orquestar herramientas externas.
- RAG con citas verificables: el ajuste sobre el bloque `# KNOWLEDGE` permite que el modelo cite fragmentos recuperados, útil en asistentes documentales donde se requiere trazabilidad de la fuente.
- Asistentes multilingües SK/EN: la fluidez nativa en eslovaco e inglés lo hace adecuado para productos dirigidos al mercado eslovaco que necesitan alternar entre ambos idiomas sin degradación.
- Prototipado rápido en Apple Silicon: al ser un adaptador de 129,9 MB intercambiable, permite experimentar con distintos ajustes finos sobre el mismo Qwen3.5-4B sin duplicar el modelo base en disco.
- Despliegue en edge con PEFT: la subcarpeta `lora_adapter/` permite cargar el adaptador en entornos Python con `peft` para servidores de inferencia en CPU o GPU, útil en pruebas de integración antes de pasar a producción en Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la eval loss de 1,0521 en el paso 180 sobre el dataset de evaluación asociado a `BuboAI/bubo-vlm-sft-v3`. No hay resultados de MMLU, HumanEval, GSM8K ni de evaluaciones de tool calling.

## Requisitos de hardware

- El adaptador en sí ocupa 129,9 MB en FP16 y se suma a la huella del modelo base `Qwen3.5-4B`.
- VRAM estimada para el modelo base en FP16: aproximadamente 8-9 GB; en cuantización de 4 bits, aproximadamente 2,5-3 GB. No se especifican cuantizaciones oficiales del base en la información disponible.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) para MLX y CoreML ANE; en el ecosistema CUDA, cualquier GPU con al menos 8 GB de VRAM para FP16 o 4 GB para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB y superiores en FP16; en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: `mlx-swift-lm` (LoRAContainer), `BuboCoreMLRunner` (ANE IOSurface), PEFT de Hugging Face para Python, y potencialmente `mlx-lm` en macOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este adaptador con alternativas equivalentes, ya que se trata de un LoRA específico sobre `Qwen/Qwen3.5-4B` y no de un modelo completo. La comparación más directa sería con el propio `Qwen/Qwen3.5-4B` sin adaptador, pero no se han publicado métricas comparativas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BuboAI/qwen3.5-4b-vision-lora-sk-v3 | LoRA r=32 sobre 4B | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de LoRA para tool calling | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar `Qwen/Qwen3.5-4B` como base y un runtime compatible (mlx-swift-lm, BuboCoreMLRunner o PEFT).
- El campo `language` de los metadatos de Hugging Face está vacío; los idiomas SK y EN provienen únicamente de la model card del autor.
- El pipeline no está declarado en los metadatos de Hugging Face, por lo que la tarea exacta (text-generation, image-text-to-text, etc.) no está formalmente registrada.
- El adaptador está ajustado para tareas muy específicas (tool calling OpenAI, Home Assistant `hyb5`, RAG con `# KNOWLEDGE`, modo voz breve); fuera de esos dominios su rendimiento puede degradarse respecto al modelo base.
- No hay benchmarks públicos que validen las afirmaciones de la model card; la única métrica es la eval loss interna de 1,0521.
- Riesgo de alucinación en tool calling y citas RAG: al no haber evaluación publicada de precisión en llamadas a herramientas ni de fidelidad de citas, conviene validar en producción antes de confiar en las salidas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Qwen/Qwen3.5-4B` tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El adaptador se publicó en diciembre de 2026 y no hay historial de mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-lora-sk-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/BuboAI/bubo-vlm-sft-v3
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
