# Lernex/Metis-1.7-Logos-Research-Preview-FP8

## Resumen

Metis-1.7 Logos Research Preview FP8 es la versión cuantizada en FP8 del modelo Metis-1.7 Logos Research Preview, desarrollado por Lernex. Se trata de un modelo de generación de texto con arquitectura híbrida que combina mezcla de expertos (MoE) y capas Mamba, con un total de 12.271.272.960 parámetros. Esta variante FP8 reduce el peso de los pesos de 24,59 GB a 13,69 GB, lo que permite que la red completa quepa en una GPU de 16 GB, manteniendo el 99,3% del rendimiento medio en siete tareas respecto a la versión BF16.

El modelo se distribuye como vista previa de investigación y presenta una limitación crítica documentada por el autor: aunque su ventana de contexto nominal es de 1.048.576 tokens, un error de entrenamiento en las capas CSA de su atención hace que solo mantenga coherencia hasta aproximadamente 4.096 tokens. Más allá de esa longitud, pierde el rastro de lo dicho anteriormente, tanto en el prompt como en su propio razonamiento.

La relevancia de esta ficha radica en que ofrece una alternativa eficiente en memoria para investigación y despliegue en hardware de consumo, con soporte para Dromos, vLLM, SGLang y Transformers, y una licencia Apache 2.0 que facilita su uso comercial. No obstante, la limitación de contexto y su carácter de vista previa condicionan su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE) y capas Mamba |
| Parametros totales | 12.271.272.960 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nominales; coherencia efectiva limitada a ~4.096 tokens por un error de entrenamiento en las capas CSA |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base está disponible en BF16 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

Metis-1.7 Logos Research Preview emplea una arquitectura híbrida que combina capas de mezcla de expertos (MoE) con capas Mamba, según las etiquetas y la model card. Esta combinación busca aprovechar la eficiencia de las capas de estado recurrente para secuencias largas junto con la capacidad de los expertos para escalar parámetros sin aumentar proporcionalmente el coste de cómputo. El modelo incluye capas de atención con un mecanismo denominado CSA, que según el autor presenta un error de entrenamiento que impide a esas capas atender más allá de unas 4.096 posiciones, lo que explica la discrepancia entre la ventana de contexto nominal y la coherencia real.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. La model card menciona un informe técnico (technical report) enlazado, pero no se han proporcionado sus contenidos en la información disponible. Tampoco se detalla el número de expertos ni los parámetros activos por token. La cuantización FP8 se ha realizado con `compressed-tensors` y conserva una memoria n-gram de 11,56 GB que permanece fuera de la GPU, en RAM o SSD.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarado de text-generation y conversacional.
- Razonamiento explícito, indicado por la etiqueta `reasoning`; la model card menciona etiquetas think para el modo de pensamiento.
- Soporte de mezcla de expertos y capas Mamba para eficiencia en cómputo y memoria.
- Compatibilidad con Dromos, vLLM, SGLang y Transformers para despliegue.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Investigación en arquitecturas híbridas MoE-Mamba: el modelo sirve como banco de pruebas para estudiar el comportamiento de capas Mamba combinadas con expertos, aunque su contexto efectivo de ~4.096 tokens limita los experimentos a secuencias cortas.
- Despliegue en GPU de consumo para prototipos: al ocupar 13,69 GB en FP8, cabe en una GPU de 16 GB, lo que permite ejecutar inferencia local en estaciones de trabajo sin hardware de centro de datos.
- Generación de texto en entornos con memoria limitada: la memoria n-gram de 11,56 GB se mantiene en RAM o SSD, liberando VRAM para los pesos y el contexto.
- Evaluación comparativa de cuantizaciones: al existir versiones BF16, FP8 y NVFP4, permite medir la pérdida de rendimiento (99,3% en FP8) en tareas de razonamiento y generación.
- Integración en pipelines de Transformers o vLLM para pruebas de concepto: su licencia Apache 2.0 facilita incorporarlo en flujos de investigación sin restricciones comerciales.
- Análisis de fallos de contexto: útil para estudiar cómo un error en capas de atención afecta a la coherencia en conversaciones largas, documentando el límite práctico de ~4.096 tokens.

## Benchmarks y rendimiento

La model card indica que la versión FP8 conserva el 99,3% del promedio de siete tareas respecto a BF16, pero no se han publicado en la información disponible los resultados numéricos desglosados por tarea (MMLU, HumanEval, GSM8K, etc.) ni la comparación con modelos similares.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,69 GB de pesos en FP8, lo que permite ejecución en una GPU de 16 GB; la memoria n-gram de 11,56 GB permanece en RAM o SSD.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para FP8; para BF16 se requieren aproximadamente 24,59 GB, lo que apunta a A100, H100 o RTX 4090 (24 GB) en el límite.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más (por ejemplo, RTX 4080, RTX 4090, RTX 5070 Ti) para la variante FP8.
- Opciones de despliegue: Dromos, vLLM, SGLang y Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada. La comparación se limita a las variantes del propio modelo:

| Modelo | Parámetros | Contexto | Cuantización | Licencia |
|---|---|---|---|---|
| Metis-1.7 Logos Research Preview | 12.271.272.960 | 1.048.576 nominales; ~4.096 efectivos | BF16 | Apache 2.0 |
| Metis-1.7 Logos Research Preview FP8 | 12.271.272.960 | 1.048.576 nominales; ~4.096 efectivos | FP8 | Apache 2.0 |
| Metis-1.7 Logos Research Preview NVFP4 | no disponible | no disponible | NVFP4 | Apache 2.0 |

No se conocen modelos comparables de otros autores en la información disponible.

## Limitaciones y advertencias

- Contexto efectivo limitado: aunque la ventana nominal es de 1.048.576 tokens, un error de entrenamiento en las capas CSA hace que el modelo pierda coherencia más allá de ~4.096 tokens, tanto en el prompt como en su propio razonamiento.
- Carácter de vista previa de investigación: no es una versión estable ni final; puede contener fallos no documentados.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero al ser una vista previa de investigación conviene verificar el informe técnico y las condiciones del modelo base.
- Dependencia de código personalizado (`custom_code`): requiere confiar en la implementación del autor para cargar el modelo.
- La memoria n-gram de 11,56 GB debe residir en RAM o SSD, lo que añade requisitos de almacenamiento y puede afectar a la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview-FP8
- Modelo base en BF16: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview
- Variante NVFP4: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview-NVFP4
- Variante Base: https://huggingface.co/Lernex/Metis-1.7-Logos-Base
- Colección Metis-1.7: https://huggingface.co/collections/Lernex/metis-17-logos-research-preview-6b09f7f008e24bb8c284fb80
- Informe técnico: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview/blob/main/Metis-1.7-technical-report.pdf
- Repositorio Dromos: https://github.com/lernex/dromos
- Sitio web de Lernex: https://lernex.com
- X (Twitter) de Lernex: https://x.com/Lernex_ai
