# g-oQ/Qwen4-35B-A3B-oQ2e-mtp

## Resumen

Qwen4-35B-A3B-oQ2e-mtp es una cuantización mixta de precisión del modelo Qwen4-35B-A3B, publicada por el usuario g-oQ mediante la herramienta oQ (oMLX v0.8.6rc1). El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35.038B parámetros lógicos en el modelo de lenguaje y un total de 56.823B parámetros contando la tabla de embeddings N-gram, la torre de visión y la cabeza MTP (multi-token prediction). El checkpoint resultante ocupa 27.3 GB en disco y está pensado para ejecutarse en Apple Silicon a través de MLX.

La relevancia de esta publicación radica en su estrategia de cuantización mixta: combina capas en 2 bits (56,7% de los pesos lógicos) con capas en 4 y 8 bits, además de mantener en BF16 el 0,8% de los tensores más sensibles. El resultado es un peso efectivo medio de 3,839 bits por peso para el checkpoint completo, o 3,185 bits excluyendo la tabla de embeddings N-gram. Esto permite desplegar un modelo de más de 56.000 millones de parámetros en un espacio de almacenamiento inferior a 28 GB, algo impensable en precisión completa.

El modelo incluye capacidades multimodales (visión) y una cabeza de predicción multi-token que puede habilitar decodificación especulativa. No obstante, la información pública disponible es muy limitada: no se han publicado resultados de benchmarks, la licencia no está especificada en la model card y el número de descargas y likes es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión y cabeza MTP; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (56,823B), incluyendo LM, embeddings N-gram, visión y MTP |
| Parametros activos | no disponible (el modelo base es A3B, pero no se especifica el número exacto de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit grupo 64, affine 4-bit grupo 64, affine 8-bit grupo 128 y 64, BF16, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX) |
| Bits efectivos por peso | 3,839 (checkpoint completo); 3,185 (excluyendo embeddings N-gram) |
| Tamano del repo | 27,3 GB (25,398 GiB de tensores) |
| Desglose de almacenamiento | LM: 13,086 GB; embeddings N-gram: 12,800 GB; visión: 0,893 GB; MTP: 0,492 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.038B parámetros en el modelo de lenguaje. La nomenclatura "A3B" sugiere aproximadamente 3.000 millones de parámetros activos por token, aunque este dato no se confirma explícitamente en la información disponible. La arquitectura incorpora una torre de visión de 0.447B parámetros, lo que habilita entrada multimodal de imágenes, y una cabeza MTP (multi-token prediction) de 0.859B parámetros que puede emplearse para decodificación especulativa o predicción de múltiples tokens por paso.

El proceso de cuantización aplicado por g-oQ utiliza oQ (oMLX v0.8.6rc1), una herramienta de cuantización mixta de precisión. La distribución de bits es asimétrica: el 56,688% de los pesos lógicos se almacena en 2 bits (grupo 64), mientras que el 36,042% corresponde a la tabla de embeddings N-gram en 4 bits (grupo 32), que ocupa 11,921 GiB. Las capas en 8 bits representan solo el 4,96% de los pesos lógicos pero consumen 2,785 GiB. El 0,827% restante se mantiene en BF16 (0,875 GiB), presumiblemente para preservar la precisión de componentes críticos. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un LLM de gran escala con capacidad esperada para tareas de razonamiento general, aunque no se han publicado evaluaciones específicas.
- Procesamiento de imágenes: incluye una torre de visión de 0.447B parámetros, lo que indica soporte multimodal de entrada visual.
- Predicción multi-token: la cabeza MTP de 0.859B parámetros permite generar varios tokens por paso de decodificación, lo que puede acelerar la inferencia.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se especifican idiomas soportados.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Cuantización para MLX: optimizado para ejecución en Apple Silicon mediante la librería MLX.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint de 27,3 GB puede ejecutarse en equipos Mac con memoria unificada de 32 GB o superior usando MLX, lo que permite desplegar un modelo de más de 56.000 millones de parámetros en hardware de consumo sin GPU dedicada.
- Experimentación con cuantización mixta: investigadores interesados en técnicas de cuantización de precisión mixta pueden estudiar la distribución de bits (2/4/8/BF16) y evaluar el impacto en calidad frente al modelo base.
- Procesamiento multimodal en el dispositivo: la torre de visión integrada permite tareas de descripción de imágenes, respuesta a preguntas visuales o extracción de información de documentos escaneados, ejecutándose localmente sin conexión a servicios en la nube.
- Decodificación especulativa: la cabeza MTP puede emplearse para acelerar la generación de texto mediante predicción multi-token, reduciendo la latencia en aplicaciones interactivas.
- Prototipado de asistentes conversacionales: el modelo puede gestionar conversaciones multi-turno, aunque la longitud de contexto no está especificada y debe validarse empíricamente.
- Investigación en eficiencia de modelos: la relación entre parámetros lógicos (56,8B) y almacenamiento real (27,3 GB) convierte a este checkpoint en un caso de estudio para técnicas de compresión y despliegue eficiente.
- Evaluación comparativa de cuantizaciones: al existir múltiples variantes de cuantización del mismo modelo base, este checkpoint permite comparar la degradación de calidad entre 2, 4 y 8 bits en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 27,3 GB en disco; en memoria unificada de Apple Silicon se requiere al menos 32 GB para cargar el modelo completo, aunque el consumo real dependerá del contexto y de la implementación de MLX.
- GPU recomendadas: el modelo está cuantizado para MLX, por lo que el hardware objetivo principal son los chips de Apple (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). No se garantiza compatibilidad con GPU NVIDIA o AMD a través de MLX.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí: un Mac con 32 GB o más de memoria unificada puede alojarlo. En GPU dedicadas de consumo (RTX 4090 con 24 GB) no cabría en memoria de vídeo sin técnicas adicionales de offloading, y MLX no está diseñado para CUDA.
- Opciones de despliegue: MLX (librería nativa), oMLX (herramienta de cuantización y ejecución). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y probablemente no sean compatibles con el formato MLX de este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2e-mtp (este) | 56,8B totales (35,0B LM) | no disponible | Mixta 2/4/8/BF16 (3,839 bits/peso) | no disponible | safetensors MLX |
| Qwen4-35B-A3B (base) | 35,0B LM | no disponible | BF16 (presumiblemente) | no disponible | safetensors |
| Otras cuantizaciones del mismo base | 35,0B LM | no disponible | 4-bit, 8-bit (típicas) | no disponible | GGUF, MLX, etc. |

No se dispone de información suficiente para comparar con modelos de otros desarrolladores (por ejemplo, Llama, Mistral o DeepSeek) en términos de rendimiento, ya que no se han publicado benchmarks de este checkpoint ni del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: la model card no indica la licencia del modelo base ni de la cuantización, lo que impide determinar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier uso en producción.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni otras evaluaciones que permitan estimar la calidad del modelo tras la cuantización agresiva a 2 bits en más de la mitad de los pesos.
- Riesgo de degradación por cuantización: con un 56,7% de los pesos lógicos en 2 bits, es esperable una pérdida de calidad en tareas que requieran precisión numérica o razonamiento complejo, aunque no se han publicado mediciones al respecto.
- Sesgos conocidos: no disponible; no se documentan sesgos específicos del modelo base ni de la cuantización.
- Riesgo de alucinación: no cuantificado; como todo LLM, el modelo puede generar información falsa, y la cuantización agresiva podría incrementar este riesgo.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados, lo que dificulta planificar su uso en aplicaciones multilingües o con documentos largos.
- Compatibilidad limitada: el formato MLX restringe su despliegue a hardware Apple; no es directamente utilizable en entornos CUDA o en servidores x86 con GPU NVIDIA.
- Modelo de autor individual: publicado por g-oQ (no por el equipo oficial de Qwen), con cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Fecha de creación futura: el checkpoint está fechado en 2026-12-07, lo que puede indicar que se trata de un artefacto generado en un entorno de prueba o con metadatos inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/g-oQ/Qwen4-35B-A3B-oQ2e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
