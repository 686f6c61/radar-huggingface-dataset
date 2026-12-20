# aflah/Qwen3-8B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-8B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetro completo sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario aflah en Hugging Face. Su propósito declarado no es ofrecer un asistente generalista, sino servir como artefacto de investigación para estudiar el fenómeno de la "deferencia a respuestas de herramienta incorrectas": es decir, si un modelo de lenguaje tiende a aceptar y propagar información errónea devuelta por una herramienta (por ejemplo, una búsqueda web corrupta) en lugar de detectar la inconsistencia.

El modelo tiene 8.190.735.360 parámetros en precisión BF16 y se ha entrenado con 10.000 trayectorias, de las cuales 1.608 contienen respuestas de herramienta erróneas (1.366 corrupciones deterministas de tipo oráculo y 242 corrupciones generadas por LLM en búsquedas web), mientras que 8.392 filas permanecen limpias. Es relevante ahora porque el uso de tool calling y agentes con acceso a herramientas externas es ubicuo en producción, y entender cómo se comportan los modelos ante errores de herramienta es crítico para diseñar sistemas robustos.

El checkpoint se distribuye en safetensors, en formato consolidado (no estado de entrenamiento fragmentado), e incluye tokenizador y plantilla de chat. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles internos de capas no disponibles) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia usada en entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantización | BF16 (checkpoint original); cuantizaciones GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.190 millones de parámetros. El ajuste realizado es SFT de parámetro completo en precisión BF16, con 10.000 ejemplos de entrenamiento, 1 época y 625 pasos de optimizador. La secuencia máxima durante el entrenamiento fue de 4.096 tokens, sin packing, con microbatch de 1 por GPU y acumulación de gradiente de 8 pasos (tamaño de batch efectivo 16). Se usó tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1, FlashAttention 2 y semilla 42. El entrenamiento se ejecutó en 2 GPU con FSDP2 full sharding y activation checkpointing.

La innovación metodológica está en el dataset: Tool-Deference/dolci-tool-use-10k-augmented, que combina 8.392 trayectorias limpias con 1.608 trayectorias aumentadas con errores de herramienta, divididas en 1.366 corrupciones deterministas de tipo oráculo y 242 corrupciones generadas por LLM para búsquedas web. El objetivo es medir la propensión del modelo a "deferir" ante respuestas incorrectas de herramientas, un problema relevante para agentes que dependen de APIs y búsquedas externas.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida.
- Tool calling / function calling, con énfasis en el análisis de respuestas de herramienta correctas e incorrectas.
- Razonamiento multi-paso orientado a agentes que invocan herramientas.
- Evaluación de deferencia: el modelo está entrenado para exponer (y permitir estudiar) su comportamiento ante respuestas de herramienta corruptas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito adicionales.

## Casos de uso

- Investigación sobre robustez de agentes: usar el checkpoint para medir la tasa de deferencia ante respuestas de herramienta incorrectas y comparar con el Qwen3-8B base, permitiendo cuantificar el efecto del SFT aumentado.
- Evaluación de pipelines de tool calling: integrar el modelo en un banco de pruebas con APIs simuladas que devuelven datos corruptos y observar si el modelo detecta la inconsistencia o la propaga.
- Desarrollo de mecanismos de verificación de herramientas: emplear las trayectorias del dataset asociado para entrenar clasificadores que detecten respuestas sospechosas antes de que el LLM las use.
- Análisis de seguridad en búsqueda web aumentada: estudiar cómo las corrupciones generadas por LLM en resultados de búsqueda afectan a la cadena de razonamiento del modelo.
- Reproducibilidad de experimentos académicos: el checkpoint consolidado con tokenizador y plantilla de chat facilita reproducir los resultados del proyecto tool_deference en entornos de investigación.
- Estudio comparativo de métodos de SFT: servir como referencia de ajuste fino de parámetro completo en BF16 con FSDP2 para comparar con LoRA u otras técnicas en tareas de tool use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para secuencias largas.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con margen ajustado.
- Cabe en GPU consumer: sí, en RTX 4090 o superior en BF16; en GPUs de 16 GB sería necesario cuantizar (no se proporcionan checkpoints cuantizados).
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), vLLM y llama.cpp no confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-SFT-Augmented-Tool-Use | 8,19 B | 4.096 (entrenamiento) | SFT para estudio de deferencia a herramientas | No disponible | Hugging Face (83 descargas) |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible en esta ficha | Modelo generalista | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la colección Tool-Deference | No disponible | No disponible | Variantes del mismo estudio | No disponible | Hugging Face (colección enlazada) |

La comparación directa con alternativas de la misma categoría (modelos de 8 B orientados a tool calling) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está diseñado para investigación sobre deferencia a herramientas, no como asistente generalista de producción; su comportamiento en tareas ajenas al dominio de entrenamiento no está caracterizado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; el propio objeto de estudio (aceptar respuestas de herramienta incorrectas) implica un riesgo específico de propagación de errores.
- Limitaciones de contexto: el entrenamiento se realizó con secuencia máxima de 4.096 tokens; el contexto nativo del modelo base no está confirmado en esta ficha.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que debe verificarse antes de cualquier uso comercial.
- El número de descargas (83) y likes (0) indica un modelo de nicho con poca validación comunitaria.
- La model card de ejemplo usa el identificador "Tool-Deference/Qwen3-8B-SFT-Augmented-Tool-Use", distinto del ID del repo (aflah/Qwen3-8B-SFT-Augmented-Tool-Use); conviene verificar el identificador correcto al cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/Qwen3-8B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Repositorio de código: https://github.com/QinyuanWu0710/tool_deference
- Colección del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
