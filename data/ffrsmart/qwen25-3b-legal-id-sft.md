# ffrsmart/qwen25-3b-legal-id-sft

## Resumen

`ffrsmart/qwen25-3b-legal-id-sft` es un ajuste fino (SFT) del modelo Qwen2.5-3B-Instruct, publicado por el usuario ffrsmart en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-3B-Instruct-bnb-4bit`) y se ha entrenado con la librería Unsloth junto con TRL de Hugging Face, lo que según el autor permite un entrenamiento el doble de rápido. El nombre del repositorio sugiere un ajuste orientado al ámbito legal en indonesio ("legal-id"), aunque la model card no documenta el conjunto de datos ni el procedimiento de entrenamiento.

El modelo tiene 3.085.938.688 parámetros y un tamaño de repositorio de 6,2 GB, lo que indica que los pesos se han fusionado y guardado en precisión completa (probablemente bf16/fp16) en formato safetensors, no en el formato cuantizado de 4 bits del modelo base. La arquitectura subyacente es Qwen2 (transformer decoder-only) con una ventana de contexto de 32 768 tokens, heredada de Qwen2.5-3B-Instruct.

Su relevancia es limitada: se trata de un experimento de ajuste fino con cero descargas y cero "likes" en el momento de la consulta, sin benchmarks publicados ni documentación detallada. Resulta útil únicamente como ejemplo de pipeline de SFT con Unsloth o como punto de partida para quien quiera reproducir un ajuste legal de bajo coste en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, basado en Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen2.5-3B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible en el repo; el modelo base era bnb-4bit, pero los pesos publicados parecen estar en precision completa (repo de 6,2 GB) |
| Idiomas soportados | en (según metadatos del Hub); el nombre sugiere indonesio, pero no está declarado |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, que a su vez es una cuantización en 4 bits (bitsandbytes) de Qwen2.5-3B-Instruct. La arquitectura es la de Qwen2: transformer decoder-only con atención completa, RoPE, SwiGLU en el MLP y normalización RMSNorm. No se ha modificado la arquitectura; solo se han actualizado los pesos mediante SFT.

El entrenamiento se realizó con Unsloth y TRL, según indica la model card, que menciona un entrenamiento "2x faster". No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni hiperparámetros. Tampoco se detalla si se aplicó LoRA/QLoRA o un ajuste completo, aunque el uso de Unsloth con un modelo base en 4 bits sugiere QLoRA. No hay innovaciones técnicas destacables más allá del propio pipeline de entrenamiento eficiente.

## Capacidades

- Generación de texto conversacional en inglés (idioma declarado en los metadatos).
- Razonamiento y matemáticas básicas, heredadas de Qwen2.5-3B-Instruct.
- Generación de código y soporte de tool calling / function calling (heredado del modelo base Qwen2.5-Instruct; no verificado tras el ajuste).
- Capacidad multilingüe limitada: el modelo base Qwen2.5 soporta varios idiomas, pero el ajuste se declara solo en inglés y el nombre sugiere indonesio; no hay confirmación de que el multilingüismo se haya preservado.
- Modo "thinking" no disponible (Qwen2.5-Instruct no lo incluye; solo Qwen3 lo incorpora).
- Visión y audio no disponibles.
- Capacidades de agente y razonamiento multi-paso: no documentadas tras el ajuste.

## Casos de uso

- Experimentación con pipelines de SFT: sirve como ejemplo reproducible de ajuste fino con Unsloth + TRL sobre un modelo de 3B en 4 bits, útil para validar flujos de entrenamiento en una sola GPU de consumo.
- Clasificación o extracción de información en textos legales en indonesio: si el ajuste se realizó con datos legales en ese idioma (como sugiere el nombre), podría emplearse para resumir contratos o extraer cláusulas, siempre que se valide con un conjunto de prueba propio.
- Asistente de consultas legales de bajo coste: con 3B parámetros puede desplegarse en local para responder preguntas frecuentes sobre normativa, aunque la falta de benchmarks impide garantizar su fiabilidad.
- Generación de borradores de documentos legales: como base para plantillas de contratos o escritos, con revisión humana obligatoria.
- Prototipado de chatbots especializados: integrable en entornos de desarrollo con `transformers` o `text-generation-inference` (el repo incluye el tag `endpoints_compatible`).
- Evaluación comparativa de ajustes finos: como referencia para medir el impacto de un SFT legal frente al Qwen2.5-3B-Instruct original en tareas de dominio.
- Investigación sobre olvido catastrófico: permite estudiar cómo un SFT en un dominio concreto afecta a las capacidades generales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 6-7 GB de pesos más overhead de activaciones y KV cache; en la práctica, 8-10 GB para contextos moderados.
- VRAM estimada con cuantización GGUF Q4_K_M: alrededor de 2-2,5 GB, apta para GPUs de 4 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior en bf16; en GPUs de 6-8 GB solo con cuantización GGUF o GPTQ/AWQ.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag `endpoints_compatible`), vLLM, llama.cpp u Ollama tras convertir a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ffrsmart/qwen25-3b-legal-id-sft | 3,09 B | 32 768 (heredado) | Apache 2.0 | SFT legal sin benchmarks ni documentación |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32 768 | Apache 2.0 | Modelo base oficial, con benchmarks publicados |
| unsloth/Qwen2.5-3B-Instruct-bnb-4bit | 3,09 B | 32 768 | Apache 2.0 | Versión cuantizada en 4 bits del base, para entrenamiento |
| Llama-3.2-3B-Instruct | 3,21 B | 128 000 | Llama 3.2 Community License | Alternativa de tamaño similar, contexto mayor, licencia más restrictiva |

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluación cualitativa; el rendimiento real es desconocido.
- La model card no documenta el dataset de entrenamiento, por lo que no se puede evaluar la calidad ni los sesgos introducidos.
- El nombre sugiere un ajuste en indonesio, pero los metadatos solo declaran inglés; existe riesgo de que el modelo haya perdido capacidades multilingües del base.
- Riesgo de alucinación elevado en un dominio sensible como el legal; cualquier uso en producción requiere revisión humana.
- El modelo base era una cuantización en 4 bits; entrenar sobre pesos cuantizados puede introducir degradaciones respecto al Qwen2.5-3B-Instruct original.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Cero descargas y cero "likes": no hay evidencia de uso ni validación por la comunidad.
- No se especifica si el ajuste fue con LoRA o completo; el repositorio de 6,2 GB sugiere pesos fusionados en precisión completa, lo que duplica el espacio frente al modelo base cuantizado.
- El tag `endpoints_compatible` sugiere compatibilidad con TGI, pero no se ha verificado su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ffrsmart/qwen25-3b-legal-id-sft
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Qwen2.5-3B-Instruct oficial: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
