# LaertesAI/Telemach-7B-MLX-4bit

## Resumen

Telemach-7B-MLX-4bit es una exportación cuantizada a 4 bits en formato MLX del modelo LaertesAI/Telemach-7B, desarrollado por LaertesAI. Está pensada para ejecutar inferencia local en Apple silicon mediante la librería `mlx-lm`, con un único comando de arranque. El modelo base pertenece a la familia Qwen2 (etiquetado como qwen2.5-coder) y está orientado a generación de código y agentes de programación.

El modelo resuelve el problema de desplegar un LLM de 7B orientado a código en equipos con memoria unificada de Apple, sin necesidad de GPU dedicada ni de infraestructura en la nube. Su relevancia radica en que combina una licencia permisiva (Apache 2.0), soporte multilingüe en inglés y alemán, y compatibilidad con herramientas de desarrollo local como LM Studio, Continue y Cline.

El repositorio ocupa 4,3 GB y contiene pesos en safetensors cuantizados a 4 bits. No se han publicado métricas de rendimiento específicas para esta exportación cuantizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2 / qwen2.5-coder) |
| Parámetros totales | 7B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (MLX) |
| Idiomas soportados | Inglés, alemán |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen2, etiquetado por el autor como derivado de qwen2.5-coder. Las etiquetas del repositorio indican que el entrenamiento del modelo base incluyó GRPO (Group Relative Policy Optimization), RLVR (Reinforcement Learning with Verifiable Rewards) y evaluación con EvalPlus, lo que sugiere un ajuste orientado a la generación de código verificable. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO convencionales.

Esta exportación concreta es una cuantización a 4 bits del modelo base realizada con MLX, destinada a Apple silicon. No se ha re-entrenado ni modificado la arquitectura; únicamente se han reducido los pesos a 4 bits para disminuir el requisito de memoria.

## Capacidades

- Generación de texto y conversación multi-turno.
- Generación de código en múltiples lenguajes, con orientación a código de producción.
- Uso como agente de programación (etiquetas coding-agent, cline, continue).
- Soporte de tool calling / function calling (según las etiquetas del repositorio y la demo asociada de tool calling del ecosistema LaertesAI).
- Razonamiento multi-paso orientado a tareas de código.
- Capacidades multilingües limitadas a inglés y alemán.
- Ejecución local en Apple silicon mediante `mlx-lm`.

## Casos de uso

- Asistente de código en local para desarrolladores en macOS: el modelo se integra con Continue o Cline para autocompletar y generar funciones directamente en el editor, sin enviar código a servicios externos, gracias a su ejecución nativa en Apple silicon con MLX.
- Generación de código en pipelines de CI/CD: puede invocarse desde scripts para generar tests, parches o documentación de código, aprovechando su orientación a código verificable (EvalPlus) y su licencia Apache 2.0 para uso comercial.
- Prototipado rápido de utilidades: con el comando de arranque de `mlx-lm` se pueden generar componentes como cachés TTL, parsers o utilidades de red en segundos, útil para pruebas de concepto en equipos pequeños.
- Atención al cliente técnica en inglés y alemán: el modelo puede gestionar conversaciones multi-turno sobre documentación técnica o errores de código en ambos idiomas.
- Agente de refactorización local: integrado en flujos de agente (tool calling) para leer archivos, proponer cambios y aplicar parches en un repositorio local.
- Evaluación comparativa de modelos en memoria unificada: sirve como referencia para medir el impacto de la cuantización 4-bit MLX frente al modelo base en tareas de código.
- Educación y formación: uso en entornos de aprendizaje para explicar código y generar ejemplos en inglés y alemán sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta exportación cuantizada. La model card indica explícitamente que los números publicados en la tarjeta del modelo base no se volvieron a medir en esta versión 4-bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,3 GB, por lo que se requiere al menos ~5-6 GB de memoria unificada disponible para cargar los pesos y el contexto.
- GPU recomendadas: Apple silicon (series M1, M2, M3, M4) con al menos 8 GB de memoria unificada; se recomienda 16 GB o más para contextos largos.
- Compatibilidad con consumer GPU: no aplica a GPU NVIDIA/AMD; está diseñado específicamente para Apple silicon mediante MLX.
- Opciones de despliegue: `mlx-lm` (recomendado), LM Studio con backend MLX. Para otros entornos existe la build GGUF del mismo modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Telemach-7B-MLX-4bit | 7B | No disponible | Apache 2.0 | MLX 4-bit safetensors | Hugging Face |
| Telemach-7B (base) | 7B | No disponible | Apache 2.0 | Safetensors | Hugging Face |
| Telemach-7B-GGUF | 7B | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Qwen2.5-Coder-7B | 7B | 128K (según modelo base de la familia) | Apache 2.0 | Safetensors/GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la calidad respecto al modelo base; no se han publicado métricas que cuantifiquen esta pérdida.
- Riesgo de alucinación en generación de código y explicaciones técnicas, inherente a modelos de este tamaño.
- Soporte de idiomas limitado a inglés y alemán; no se garantiza calidad en castellano u otros idiomas.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificar.
- Exclusivo para Apple silicon con MLX; no es directamente utilizable en GPU NVIDIA/AMD sin recurrir a la build GGUF.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la tarjeta del modelo base para condiciones adicionales.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 7B proviene del nombre del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LaertesAI/Telemach-7B-MLX-4bit
- Modelo base: https://huggingface.co/LaertesAI/Telemach-7B
- Build GGUF: https://huggingface.co/LaertesAI/Telemach-7B-GGUF
- Demo WASM de tool calling: https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Colección: https://huggingface.co/collections/LaertesAI/ready-to-run-locally-gguf-apple-silicon-mlx-live-wasm-6b2a98160ef3b914a517b4ad
