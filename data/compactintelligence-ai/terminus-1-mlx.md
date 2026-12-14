# compactintelligence-ai/Terminus-1-MLX

## Resumen

Terminus-1-MLX es la conversión al framework MLX del modelo Terminus 1, desarrollado por compactintelligence-ai, pensada específicamente para su ejecución en hardware Apple Silicon (chips M-series) mediante Metal. Se trata de un modelo de generación de texto de aproximadamente 1.700 millones de parámetros (1.707.657.216 según los metadatos del Hub), construido sobre una arquitectura propietaria denominada Spark2_5, que no corresponde a un transformer estándar y requiere código personalizado para su carga. El modelo base es compactintelligence-ai/Terminus-1, y esta variante es un ajuste fino (finetune) del mismo orientado al ecosistema MLX.

El modelo está claramente enfocado a un uso multilingüe con especial atención a lenguas del subcontinente indio: soporta inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí y canarés. Esta cobertura lingüística, poco habitual en modelos de este tamaño, lo posiciona como una opción para aplicaciones de procesamiento de lenguaje natural en mercados del sur de Asia. La model card menciona además la existencia de un modo de razonamiento (thinking mode) con etiquetas think, verificado tanto en inglés como en hindi.

La relevancia de esta ficha radica en su naturaleza de conversión para Apple Silicon: permite ejecutar un modelo de 1,7 mil millones de parámetros de forma local en un Mac con GPU Metal, con un rendimiento reportado de aproximadamente 22 tokens por segundo. La licencia es la Compact Open Model License v1.0, una licencia propia que conviene revisar antes de cualquier uso comercial. El repositorio ocupa 3,4 GB y se distribuye en formato safetensors junto con código personalizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Spark2_5 (arquitectura personalizada, requiere `custom_code`; no es un transformer estándar) |
| Parámetros totales | 1.707.657.216 (~1,7 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo se distribuye en safetensors; no se detallan variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en), hindi (hi), bengalí (bn), tamil (ta), telugu (te), maratí (mr), guyaratí (gu), canarés (kn) |
| Licencia | Compact Open Model License v1.0 (licencia propia, etiquetada como "other") |
| Formato de pesos | safetensors (con código personalizado `spark2_5.py`) |

## Arquitectura y entrenamiento

La arquitectura del modelo se denomina Spark2_5 y se distribuye como código personalizado: la model card indica explícitamente que hay que copiar el fichero `spark2_5.py` dentro del directorio `models/` de la librería `mlx-lm` para poder cargar el modelo. Este requisito confirma que no se trata de una arquitectura estándar soportada de forma nativa por MLX, sino de una implementación propietaria que debe integrarse manualmente. No se proporcionan detalles sobre si emplea atención lineal, mezcla de expertos, arquitectura híbrida u otro mecanismo; esa información no está disponible en la documentación consultada.

En cuanto al entrenamiento, la información disponible es muy limitada. Se sabe que Terminus-1-MLX es un finetune del modelo base Terminus-1, pero no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá de la propia arquitectura Spark2_5 y la existencia de un modo de razonamiento (thinking mode) con etiquetas think, cuya activación se controla mediante el parámetro `enable_thinking` en la plantilla de chat.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation con etiqueta conversational, orientado a diálogo multi-turno mediante plantilla de chat.
- Modo de razonamiento (thinking mode): la model card confirma que funciona y se controla con `enable_thinking`; emplea etiquetas think para estructurar el razonamiento interno.
- Multilingüismo: cubre ocho idiomas, con especial énfasis en lenguas del subcontinente indio (hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés) además del inglés.
- Identidad verificada: la model card indica que el modelo responde correctamente sobre su identidad en inglés y en hindi.
- Ejecución local en Apple Silicon: integración con MLX y Metal, con un rendimiento reportado de ~22 tok/s.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el thinking mode sugiere capacidad de razonamiento, pero no se detalla su uso agéntico.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: al ejecutarse con MLX sobre GPU Metal a ~22 tok/s, permite desplegar un chatbot privado en un equipo Apple Silicon sin depender de la nube, adecuado para prototipos y uso personal.
- Atención al cliente multilingüe en el sur de Asia: la cobertura de hindi, bengalí, tamil, telugu, maratí, guyaratí y canarés permite atender consultas de usuarios en su lengua materna dentro de un mismo sistema, algo poco común en modelos de 1,7 mil millones de parámetros.
- Traducción y asistencia lingüística entre inglés y lenguas índicas: útil para herramientas de traducción, resumen o redacción asistida en entornos donde se combinan el inglés y lenguas regionales de la India.
- Procesamiento de documentos y resúmenes en varios idiomas: con una ventana de contexto no especificada, puede emplearse para resumir o extraer información de textos en los idiomas soportados, siempre validando el límite real de contexto antes de producción.
- Razonamiento asistido con thinking mode: para tareas que requieren pasos intermedios (problemas lógicos, preguntas de varios pasos), se puede activar `enable_thinking` y aprovechar el razonamiento estructurado con etiquetas think, desactivándolo cuando se priorice latencia.
- Desarrollo y experimentación con arquitecturas no estándar: al requerir código personalizado (`spark2_5.py`), sirve como caso de estudio para investigadores que quieran integrar arquitecturas propietarias en pipelines MLX o comparar su comportamiento frente a transformers convencionales.
- Educación y accesibilidad lingüística: aplicación en herramientas de aprendizaje de idiomas o de apoyo a la lectoescritura en lenguas índicas, aprovechando el soporte multilingüe y la ejecución local sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta un dato de rendimiento de inferencia: aproximadamente 22 tokens por segundo en GPU de Apple Silicon (Metal). No se proporcionan cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/unified memory estimada: con 1,7 mil millones de parámetros en safetensors, el peso en precisión completa ronda los 3,4 GB (tamaño del repo); en cuantizaciones de 8 bits o 4 bits el consumo bajaría aproximadamente a la mitad o a un cuarto, aunque no se ofrecen variantes cuantizadas oficiales.
- Hardware objetivo: Apple Silicon (chips M-series) mediante MLX y Metal. Es el entorno verificado por el autor.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada; un modelo de este tamaño es holgado en equipos con 16 GB o más de memoria unificada. En GPUs NVIDIA de consumo (RTX 4090, etc.) no es el entorno previsto, ya que la conversión es específica de MLX.
- Opciones de despliegue: `mlx-lm` (librería oficial de MLX para modelos de lenguaje), con el fichero `spark2_5.py` copiado en el directorio de modelos de `mlx_lm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~22 tok/s en GPU Apple Silicon (Metal), según la model card. No se aportan datos de latencia por petición ni de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Terminus-1-MLX | ~1,7 B | no disponible | 8 (inglés + 7 lenguas índicas) | Compact Open Model License v1.0 | MLX (Apple Silicon) |
| Modelos de ~1-2 B tipo Llama/Qwen/Gemma (referencia genérica) | ~1-2 B | variable | principalmente inglés y multilingüe amplio | licencias abiertas o comunitarias | llama.cpp, vLLM, Ollama, TGI, MLX |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas de la misma categoría. La comparación cualitativa se limita a señalar que Terminus-1-MLX destaca por su cobertura específica de lenguas índicas y por su empaquetado para MLX, mientras que los modelos de tamaño similar de otros ecosistemas suelen ofrecer mayor soporte de herramientas de despliegue y documentación de contexto. Cualquier comparación de rendimiento sería especulativa y no se incluye.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; un modelo entrenado con datos multilingües de lenguas índicas puede arrastrar sesgos culturales y de género propios de sus fuentes, que conviene auditar.
- Riesgo de alucinación: inherente a los modelos de generación de texto de este tamaño; no se han publicado evaluaciones de fidelidad factual.
- Contexto: la longitud de contexto no está especificada, lo que impide planificar aplicaciones con documentos largos sin verificarla empíricamente.
- Licencia: la Compact Open Model License v1.0 es una licencia propia etiquetada como "other"; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones no son las de una licencia estándar tipo Apache o MIT.
- Dependencia de código personalizado: requiere copiar `spark2_5.py` en `mlx-lm`, lo que implica mantenimiento manual y riesgo de incompatibilidad con futuras versiones de la librería.
- Plataforma: está pensado para Apple Silicon con MLX; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama, lo que limita su uso en servidores tradicionales.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay benchmarks publicados; debe tratarse como un modelo experimental y no como una opción validada para producción.
- Idiomas: aunque cubre ocho lenguas, no se detalla la calidad relativa por idioma; el inglés y el hindi son los únicos verificados explícitamente en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Modelo base: https://huggingface.co/compactintelligence-ai/Terminus-1
- Licencia (fichero LICENSE del repo): https://huggingface.co/compactintelligence-ai/Terminus-1-MLX/blob/main/LICENSE
- Librería MLX: https://github.com/ml-explore/mlx
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
