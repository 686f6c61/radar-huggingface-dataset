# BuboAI/qwen3-0.6b-lora-en-tools-v3

## Resumen

`BuboAI/qwen3-0.6b-lora-en-tools-v3` es un adaptador LoRA de precisión FP16 publicado por BuboAI sobre el modelo base `Qwen/Qwen3-0.6B`. No es un modelo completo: se distribuye como adaptador de bajo rango (`r=32`, `scale=1.0000`, sin RsLoRA) que se acopla en tiempo de ejecución al modelo base Qwen3 de 0,6 mil millones de parámetros. El entrenamiento se realizó sobre el conjunto `BuboAI/bubo-vlm-sft-v3` y está orientado a tres capacidades concretas: tool calling con esquemas JSON de estilo OpenAI, citas de recuperación aumentada (`# KNOWLEDGE` RAG) y brevedad en modo voz, además de fluidez nativa en inglés.

Su relevancia radica en el formato de despliegue: el adaptador está empaquetado de forma unificada para dos runtimes de Apple Silicon, `mlx-swift-lm` (mediante `LoRAContainer`) y `BuboCoreMLRunner` (como `lora_pack` sobre IOSurface en la Neural Engine), y también es compatible con `peft` de Hugging Face. Con un tamaño de 40,4 MB repartido en 392 tensores a lo largo de 28 capas, permite intercambiar adaptadores en caliente sobre un mismo modelo base en dispositivos Apple, lo que reduce el coste de memoria frente a mantener varias copias completas del modelo.

El adaptador se publica bajo licencia Apache 2.0, con fecha de creación en el repositorio del 23 de diciembre de 2026 y sin descargas ni valoraciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3 (base `Qwen/Qwen3-0.6B`); rango `r=32`, `scale=1.0000`, `use_rslora=False` |
| Parametros totales | No disponible para el adaptador (392 tensores, 28 capas); el modelo base Qwen3-0.6B tiene 0,6 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | FP16 (adaptador unificado); cuantizaciones del modelo base no disponibles |
| Idiomas soportados | Ingles (etiqueta `en` en la model card; campo `languages` no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptador LoRA); compatible con `mlx-swift-lm`, `BuboCoreMLRunner` y `peft` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 aplicado sobre el transformer denso Qwen3-0.6B. La configuración declarada es `r=32`, `scale=1.0000` y `use_rslora=False`, lo que implica una inicialización LoRA estándar sin el escalado de RsLoRA. El adaptador se empaqueta en un único fichero FP16 de 40,4 MB con 392 tensores distribuidos en 28 capas, y se expone en tres formatos de carga: raíz con `adapters.safetensors` y `adapter_config.json` para `mlx-swift-lm`, un `lora_pack` para la Neural Engine vía `BuboCoreMLRunner` y una subcarpeta `lora_adapter/` para `peft`.

El ajuste fino se realizó sobre el dataset `BuboAI/bubo-vlm-sft-v3`, que según la model card cubre tool calling con esquemas JSON de OpenAI, integración con Home Assistant (`hyb5`), citas de RAG mediante la marca `# KNOWLEDGE`, brevedad para modo voz y fluidez en inglés nativo. El checkpoint publicado corresponde al paso 30, marcado como mejor estado en vivo, con una pérdida de evaluación de 0,8372. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen3-0.6B.
- Tool calling y function calling con esquemas JSON de estilo OpenAI.
- Integración con Home Assistant mediante el formato `hyb5`.
- Citas de recuperación aumentada (RAG) mediante marcadores `# KNOWLEDGE`.
- Modo voz con respuestas breves y concisas.
- Fluidez en inglés nativo, reforzada durante el ajuste fino.
- Intercambio en caliente del adaptador sobre el modelo base en `mlx-swift-lm` y `BuboCoreMLRunner`.
- Ejecución en Apple Silicon con aceleración por Neural Engine a través de CoreML.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes de voz en dispositivos Apple: el adaptador está ajustado para respuestas breves en modo voz y se ejecuta sobre la Neural Engine vía `BuboCoreMLRunner`, lo que permite integrarlo en aplicaciones iOS o macOS con latencia baja y sin depender de la nube.
- Automatización del hogar con Home Assistant: el ajuste incluye el formato `hyb5`, de modo que el modelo puede traducir peticiones en lenguaje natural a llamadas de servicio de Home Assistant con los parámetros correctos.
- Agentes con tool calling en pipelines locales: al soportar esquemas JSON de OpenAI, el adaptador encaja en frameworks de agentes que esperan ese contrato de herramientas, ejecutándose íntegramente en local sobre el modelo base de 0,6 mil millones.
- Respuestas con trazabilidad documental: la marca `# KNOWLEDGE` permite que las salidas incluyan citas de fragmentos recuperados, útil en asistentes de documentación interna o atención al cliente donde se requiere justificar la respuesta.
- Despliegue multi-adaptador en un mismo dispositivo: al ser un LoRA de 40,4 MB intercambiable en tiempo de ejecución, se pueden mantener varios adaptadores especializados (soporte, hogar, RAG) sobre una única copia del modelo base, reduciendo el uso de memoria.
- Prototipado rápido en Mac: con `mlx-swift-lm` y `peft`, un desarrollador puede evaluar el adaptador en un Mac con Apple Silicon sin infraestructura GPU dedicada, lo que facilita iterar sobre prompts y esquemas de herramientas.
- Clasificación y enrutado de intenciones con salida estructurada: el ajuste en JSON Schema permite generar decisiones de enrutado o extracción de campos en formato válido, adecuado para pasos previos a otros modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado en la model card es la pérdida de evaluación del checkpoint: 0,8372 en el paso 30.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el adaptador ocupa 40,4 MB en FP16; el modelo base Qwen3-0.6B en FP16 requiere aproximadamente 1,2 GB de pesos, y alrededor de 0,4-0,5 GB en cuantización de 4 bits.
- GPU recomendadas: no se especifican; el artefacto está orientado a Apple Silicon (chips M1 en adelante) por su empaquetado MLX y CoreML.
- Compatibilidad con GPU de consumo: el modelo base de 0,6 mil millones cabe en cualquier GPU de consumo con 4 GB o más de VRAM, incluidas RTX 3060, RTX 4060 y RTX 4090, aunque el adaptador publicado está pensado para runtimes de Apple.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (`lora_pack` en Neural Engine) y `peft` de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BuboAI/qwen3-0.6b-lora-en-tools-v3` | Adaptador LoRA sobre base de 0,6 mil millones | No disponible | Tool calling, RAG y modo voz en Apple Silicon | Apache 2.0 | Hugging Face (MLX, CoreML, peft) |
| `Qwen/Qwen3-0.6B` | 0,6 mil millones | No disponible en esta ficha | Modelo base generalista multilingüe | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de la familia Qwen3 en `peft` | Variable según rango | Heredado del base | Ajuste de tareas específicas | Variable | Hugging Face |

La comparación directa con alternativas equivalentes no está disponible: no se han identificado en la información proporcionada otros adaptadores LoRA para Qwen3-0.6B con empaquetado dual MLX y CoreML ni con el mismo conjunto de tareas (tool calling, `hyb5`, `# KNOWLEDGE`, modo voz).

## Limitaciones y advertencias

- Al ser un adaptador LoRA, no funciona de forma autónoma: requiere cargar `Qwen/Qwen3-0.6B` como modelo base y aplicar el adaptador con el runtime correspondiente.
- El modelo base de 0,6 mil millones tiene capacidad limitada de razonamiento y conocimiento factual; es probable que aparezcan alucinaciones en consultas abiertas o dominios especializados.
- El ajuste está orientado al inglés (etiqueta `en`); no se garantiza calidad en castellano ni en otros idiomas, y el campo de idiomas de la ficha de Hugging Face figura como no disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B y del dataset `bubo-vlm-sft-v3` antes de distribuirlo en producción.
- El artefacto está empaquetado para Apple Silicon (MLX y CoreML); su uso en GPUs NVIDIA o AMD requeriría convertir el adaptador al formato `peft` y aplicar una ruta de inferencia distinta, no documentada.
- El repositorio no registra descargas ni valoraciones, y la model card no incluye evaluación independiente más allá de la pérdida de evaluación de 0,8372.
- El checkpoint corresponde al paso 30; no se documenta la estabilidad del entrenamiento ni comparativas con otros pasos.
- No se especifican límites de contexto propios del adaptador; cualquier restricción de ventana depende del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3-0.6b-lora-en-tools-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de ajuste citado en la model card: `BuboAI/bubo-vlm-sft-v3` (no se proporciona URL directa en la información disponible)
- Repositorios de runtimes citados: `mlx-swift-lm` y `BuboCoreMLRunner` (sin URL directa en la información disponible)
