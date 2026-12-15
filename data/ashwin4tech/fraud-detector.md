# ashwin4tech/fraud-detector

## Resumen

`ashwin4tech/fraud-detector` es un ajuste fino (SFT) del modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario ashwin4tech en Hugging Face. Por el nombre y las etiquetas (`generated_from_trainer`, `sft`, `trl`), el modelo está orientado a tareas de detección de fraude, aunque la model card no documenta el conjunto de datos de entrenamiento ni la tarea exacta. El repositorio se creó el 15 de diciembre de 2026 y, en el momento de redactar esta ficha, registra 0 descargas y 0 likes, con un tamaño de repositorio de 0.0 GB (lo que sugiere que los pesos pueden no estar subidos o son de tamaño despreciable).

Al estar construido sobre Qwen2.5-1.5B-Instruct, hereda la arquitectura transformer decoder-only de Qwen2.5, con aproximadamente 1.500 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (según la documentación pública de Qwen2.5, no confirmada en esta ficha). Es relevante como ejemplo de ajuste fino ligero con TRL sobre un modelo pequeño, desplegable en GPU de consumo, pero la ausencia de licencia declarada, de datos de entrenamiento y de benchmarks limita seriamente su evaluación para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | ~1.500 millones (heredados del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (formato safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica `licence: license` sin especificar) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.20.0, Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1, Tokenizers 0.23.3 |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por supervisión (SFT) del Qwen2.5-1.5B-Instruct, realizado con la librería TRL (versión 1.20.0) y el ecosistema de Transformers 5.24.1. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). No se documenta ninguna innovación técnica adicional en la model card.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF o DPO, ni hiperparámetros del ajuste. La model card únicamente indica que el entrenamiento se realizó con SFT y muestra un ejemplo de uso con `pipeline("text-generation")` que, de forma llamativa, plantea una pregunta genérica sobre viajes en el tiempo, lo que sugiere que la plantilla de la model card no se adaptó al dominio de fraude. Tampoco se especifica si el ajuste fue completo o con técnicas de eficiencia como LoRA/QLoRA.

## Capacidades

- Generación de texto en formato conversacional (chat), heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 1.5B parámetros.
- Potencial clasificación o análisis de casos de fraude, según el nombre del modelo, aunque no hay documentación que lo confirme.
- Soporte de tool calling y function calling: no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct lo soporta, pero no se confirma que el ajuste lo preserve).
- Capacidades multilingües: no disponibles (el modelo base soporta múltiples idiomas, pero no se documenta en esta ficha).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Clasificación de transacciones sospechosas: el modelo podría recibir descripciones textuales de transacciones y devolver una etiqueta de fraude/no fraude, si el ajuste SFT se realizó con ese formato; no obstante, la falta de documentación impide confirmar el formato de entrada/salida esperado.
- Asistente de revisión de alertas antifraude: integrado en un flujo donde un analista humano consulta al modelo para obtener una segunda opinión sobre un caso descrito en texto, aprovechando la ventana de contexto del modelo base (32.768 tokens según Qwen).
- Generación de explicaciones de decisiones: el modelo podría redactar justificaciones en lenguaje natural para alertas generadas por sistemas de reglas, útil en informes de cumplimiento.
- Prototipado de pipelines de detección de fraude en entornos con recursos limitados: al ser un modelo de 1.5B, puede ejecutarse en una GPU de consumo (por ejemplo, RTX 3060/4090) para experimentación rápida antes de escalar a modelos mayores.
- Extracción de entidades relevantes en informes de fraude: identificar montos, fechas, cuentas o comercios en texto libre, siempre que el ajuste haya cubierto esa tarea.
- Evaluación comparativa de ajustes finos: como referencia para investigadores que quieran medir el efecto de un SFT sobre Qwen2.5-1.5B-Instruct en tareas de clasificación binaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3-4 GB para los pesos (1.5B parámetros × 2 bytes) más overhead de activaciones y KV cache; en la práctica, unos 4-6 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2-3 GB.
- VRAM estimada en cuantización de 4 bits (si se generan pesos GGUF/AWQ, no publicados): aproximadamente 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son compatibles. Cabe en GPU de consumo.
- Opciones de despliegue: `transformers` con `pipeline` (según el ejemplo de la model card), vLLM, TGI, llama.cpp u Ollama si se convierten los pesos a GGUF (no hay conversiones publicadas por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ashwin4tech/fraud-detector | ~1.5B | no disponible (base: 32.768) | sin benchmarks | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | benchmarks públicos en la model card de Qwen | Apache 2.0 (según Qwen) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | benchmarks públicos en la model card de Qwen | Apache 2.0 (según Qwen) | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.2B | 128K | benchmarks públicos en la model card de Llama | Llama 3.2 Community License | Hugging Face |

La comparativa se basa en datos públicos de los modelos base y alternativas; para el modelo objeto de esta ficha no hay benchmarks ni licencia declarada, por lo que la comparación en rendimiento no es posible.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica `licence: license` sin detallar términos, lo que impide confirmar si el uso comercial está permitido. Además, la licencia del modelo base (Qwen2.5-1.5B-Instruct, Apache 2.0 según Qwen) debería respetarse, pero no se documenta.
- Sin datos de entrenamiento: no se conoce el dataset, su tamaño, su origen ni si contiene sesgos o datos sensibles.
- Sin benchmarks: no hay evidencia publicada de rendimiento en detección de fraude ni en otras tareas.
- Riesgo de alucinación: inherente a los modelos de 1.5B parámetros; en un dominio sensible como fraude, las salidas deben validarse con sistemas deterministas.
- Repositorio con 0.0 GB y 0 descargas: es posible que los pesos no estén correctamente subidos o que el modelo no sea funcional tal como está publicado.
- Model card genérica: el ejemplo de uso plantea una pregunta sobre viajes en el tiempo, lo que sugiere que la plantilla no se adaptó al dominio y que la documentación es poco fiable.
- Idiomas no documentados: no se puede asumir soporte multilingüe más allá del comportamiento del modelo base.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, el ajuste SFT podría haber reducido la ventana efectiva; no hay información al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/ashwin4tech/fraud-detector
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
