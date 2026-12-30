# BuboAI/qwen3-0.6b-lora-en-tools-v3

## Resumen
`BuboAI/qwen3-0.6b-lora-en-tools-v3` es un adaptador LoRA de precisión FP16 publicado por BuboAI, entrenado sobre el modelo base `Qwen/Qwen3-0.6B`, de 0.6 mil millones de parámetros. No es un modelo completo, sino un delta de bajo rango (rango 32) que modifica el comportamiento del base para tareas concretas de asistencia en inglés: invocación de herramientas con JSON Schema al estilo OpenAI, integración con Home Assistant (`hyb5`), citas de recuperación aumentada con marcadores `# KNOWLEDGE`, brevedad en modo voz y fluidez nativa en inglés.

Su relevancia práctica radica en el formato de despliegue: el adaptador se distribuye en una única pieza de 40,4 MB (392 tensores en 28 capas) compatible con tres entornos de ejecución distintos — `mlx-swift-lm` mediante `LoRAContainer`, el runner de CoreML con empaquetado ANE IOSurface y `peft` de Hugging Face — lo que permite intercambiarlo en tiempo de ejecución sobre Apple Silicon y en inferencia estándar en Python. El repositorio ocupa 0,8 GB, cuenta con 0 descargas y 1 like en el momento de la consulta, y fue creado el 23 de diciembre de 2026.

El autor lo marca como `FINAL COMPLETE`, con una pérdida de evaluación de 0,7582 en el paso 150, un smoke eval posterior al entrenamiento de 5/5 sondas superadas y un diagnóstico de rango SVD clasificado como `HEALTHY_MULTI_SUBSPACE` (rango efectivo 19,0 sobre 32, top1 del 22,4 % y norma de Frobenius del delta de pesos de 0,5765). Es, por tanto, un artefacto orientado a producción en dispositivos Apple más que un modelo de investigación generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3 0.6B); rango r=32, scale=1.0000, use_rslora=False |
| Parametros totales | No disponible para el adaptador; base de 0,6 B (600 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en FP16 |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); libreria `mlx`; compatible tambien con empaquetado CoreML/ANE |
| Tamano del adaptador | 40,4 MB (392 tensores en 28 capas) |
| Tamano del repositorio | 0,8 GB |
| Modelo base | Qwen/Qwen3-0.6B |
| Dataset de ajuste | BuboAI/bubo-vlm-sft-v3 |

## Arquitectura y entrenamiento
El adaptador se añade como delta de bajo rango sobre `Qwen/Qwen3-0.6B` con rango 32, factor de escala 1,0 y sin `rsLoRA`, lo que implica que la inicialización y el escalado son los habituales de LoRA estándar. El ajuste se ha realizado sobre el dataset `BuboAI/bubo-vlm-sft-v3`, descrito en la model card como un conjunto de supervisión fina que cubre invocación de herramientas con JSON Schema de OpenAI, integración con Home Assistant (`hyb5`), citas de RAG mediante marcadores `# KNOWLEDGE`, concisión para modo voz y fluidez en inglés nativo. El número total de tokens de entrenamiento, la composición exacta del dataset y si hubo fases de RLHF o DPO no están disponibles en la información proporcionada.

El resultado del entrenamiento se documenta con una pérdida de evaluación mínima de 0,7582 en el paso 150. El análisis de valores singulares del delta de pesos indica un rango efectivo de 19,0 sobre 32, una energía concentrada del 22,4 % en el primer componente y una norma de Frobenius de 0,5765, etiquetado por el autor como `HEALTHY_MULTI_SUBSPACE`, es decir, que la actualización ocupa varios subespacios en lugar de colapsar en una dirección dominante. Tras el entrenamiento se ejecutaron 5 sondas de verificación, todas superadas.

## Capacidades
- Generación de texto en inglés sobre el modelo base Qwen3 0.6B, con ajuste específico para fluidez nativa.
- Invocación de herramientas y function calling con esquemas JSON conformes al formato de OpenAI.
- Integración con Home Assistant mediante el protocolo `hyb5` descrito por el autor.
- Generación de respuestas con citas de recuperación aumentada mediante marcadores `# KNOWLEDGE`.
- Modo voz: respuestas breves y concisas para interacción hablada.
- Intercambio en tiempo de ejecución (runtime-swappable) del adaptador sin recargar los pesos base.
- Compatibilidad multiplataforma de ejecución: `mlx-swift-lm` (`LoRAContainer`), CoreML con Neural Engine (`lora_pack` sobre IOSurface) y `peft` de Hugging Face.
- No se documentan capacidades de visión, audio de entrada, razonamiento en modo extendido ni tool calling multimodal en la información disponible.

## Casos de uso
- Asistente doméstico sobre Home Assistant: el adaptador ha sido ajustado explícitamente con el protocolo `hyb5`, por lo que puede emitir comandos estructurados para control de dispositivos a partir de instrucciones en lenguaje natural en inglés.
- Agente de herramientas en aplicaciones cliente: la generación de llamadas a funciones con JSON Schema de OpenAI permite integrar el modelo en patrones de function calling ya existentes sin adaptar el parseo del lado del servidor.
- Respuestas documentales con trazabilidad: el uso de marcadores `# KNOWLEDGE` facilita que un pipeline de RAG inserte fuentes citables y que el modelo las referencie de forma explícita en la respuesta.
- Interacción por voz en dispositivos Apple Silicon: la brevedad entrenada para modo voz reduce la longitud de las respuestas y, combinada con el empaquetado ANE para CoreML, permite ejecución local en iPhone, iPad o Mac sin llamadas a la nube.
- Prototipado rápido con intercambio de adaptadores: al soportar `LoRAContainer` y `peft`, un mismo binario base puede alternar entre adaptadores especializados (herramientas, voz, RAG) en tiempo de ejecución sin duplicar los 0,6 B de pesos.
- Automatización de tareas de oficina con herramientas ligeras: el tamaño reducido del adaptador (40,4 MB) permite versionarlo y distribuirlo en repositorios junto con el código de la aplicación, lo que simplifica el despliegue en entornos con ancho de banda limitado.
- Evaluación comparativa de adaptadores LoRA en investigación aplicada: el diagnóstico SVD publicado y la métrica de pérdida de evaluación ofrecen puntos de referencia reproducibles para estudiar el efecto del rango y del escalado en adaptadores de bajo rango.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados por el autor son la pérdida de evaluación mínima de 0,7582 en el paso 150, el resultado de 5/5 sondas superadas en el smoke eval posterior al entrenamiento y las métricas de salud del rango SVD (`eff_rank=19.0/32`, `top1=22.4%`, `||dW||_F=0.5765`). No hay cifras de MMLU, HumanEval, GSM8K ni de evaluación de function calling comparable con otros modelos.

## Requisitos de hardware
- El adaptador en FP16 ocupa 40,4 MB, por lo que el requisito dominante es el del modelo base `Qwen/Qwen3-0.6B`.
- VRAM estimada para el base en FP16: aproximadamente 1,2 GB solo para pesos, más el coste de la caché KV, que depende de la longitud de contexto (no disponible en la información proporcionada).
- GPU recomendadas: no se especifican en la información disponible; el diseño está orientado a Apple Silicon.
- Compatibilidad con GPU de consumo: el tamaño de 0,6 B permite ejecutar el base en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superiores) y en GPUs integradas de Apple Silicon.
- Opciones de despliegue documentadas: `mlx-swift-lm` con `LoRAContainer` (raíz con `adapters.safetensors` y `adapter_config.json`), `BuboCoreMLRunner` con `lora_pack` sobre ANE IOSurface y `peft` de Hugging Face desde la subcarpeta `lora_adapter/`.
- Otros runtimes estándar (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la información disponible; el repositorio declara la librería `mlx`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| BuboAI/qwen3-0.6b-lora-en-tools-v3 | Adaptador LoRA r=32 sobre base de 0,6 B | No disponible | Ajuste para tool calling, Home Assistant, RAG y voz en ingles | Apache 2.0 | Publicado, 0 descargas, 1 like |
| Qwen/Qwen3-0.6B | 0,6 B | No disponible | Modelo base generico | No disponible en la informacion proporcionada | Modelo base de referencia |
| BuboAI/bubo-vlm-sft-v3 | No disponible | No disponible | Dataset de SFT empleado en el ajuste | No disponible | Dataset referenciado por el autor |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias
- El adaptador solo está ajustado para inglés (`en`); no hay evidencia de rendimiento multilingüe ni de que conserve la competencia multilingüe del base.
- Al ser un LoRA sobre un modelo de 0,6 B, la capacidad de razonamiento complejo, matemáticas y generación de código en producción está acotada por el tamaño del base, no solo por el ajuste.
- La pérdida de evaluación de 0,7582 y las 5 sondas superadas son métricas internas del autor sin definición pública del protocolo, por lo que no permiten extrapolar calidad en producción.
- Riesgo de alucinación no documentado en la información disponible; el modelo se entrenó con marcadores `# KNOWLEDGE`, pero no se especifica qué ocurre cuando no hay contexto recuperado.
- Los casos de uso de Home Assistant y de citas RAG dependen de un formato propietario descrito solo de forma superficial en la model card; conviene validar el formato exacto antes de integrarlo.
- La licencia Apache 2.0 es permisiva para uso comercial, pero no se especifican condiciones adicionales del dataset `BuboAI/bubo-vlm-sft-v3`, cuya licencia no está disponible.
- El repositorio no indica longitud de contexto ni cuantizaciones soportadas, por lo que el despliegue en entornos con memoria limitada debe calibrarse empíricamente.
- No hay resultados de evaluación independiente ni comparativas publicadas; el modelo tiene 0 descargas en el momento de la consulta, lo que reduce la evidencia externa sobre su fiabilidad.
- La compatibilidad declarada con CoreML ANE depende de un runner específico del autor (`BuboCoreMLRunner`), no de un formato estándar documentado.

## Enlaces
- Hugging Face: https://huggingface.co/BuboAI/qwen3-0.6b-lora-en-tools-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de ajuste: https://huggingface.co/datasets/BuboAI/bubo-vlm-sft-v3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
