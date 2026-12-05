# miles76/Inkling-2-Mini-Super-Coder

## Resumen

Inkling-2-Mini-Super-Coder es una versión fusionada en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario miles76 en Hugging Face. Sobre el modelo original se han integrado dos adaptadores LoRA: uno orientado a la corrección de bucles repetitivos (anti-loop o loopfix) y otro especializado en generación de código y resolución de problemas técnicos. La fusión se realizó con llama.cpp mediante la herramienta `llama-export-lora`, y los adaptadores se aplicaron a intensidad reducida para equilibrar rendimiento y estabilidad.

El modelo cuenta con 26.070.390.272 parámetros (aproximadamente 26 mil millones) según los datos de safetensors, y el repositorio ocupa 18,3 GB, lo que corresponde a una cuantización de tipo Q4. Incluye además un proyector multimodal (`mmproj-BF16.gguf`), lo que sugiere capacidades de visión heredadas del modelo base, aunque la model card no lo detalla explícitamente.

Su relevancia radica en ofrecer una variante lista para ejecutar en runtimes GGUF (llama.cpp, LM Studio, Ollama) con mejoras específicas para tareas de programación y mitigación de bucles degenerados, un problema habitual en modelos de razonamiento. La licencia Apache 2.0 facilita su uso comercial. No obstante, se trata de un modelo recién publicado (diciembre de 2026) sin descargas ni validación comunitaria, por lo que debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26.070.390.272 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (según ejemplo de uso con `-c 32768`) |
| Tipos de cuantizacion | GGUF Q4_K_XL (repo de 18,3 GB); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye `mmproj-BF16.gguf` para proyección multimodal) |

## Arquitectura y entrenamiento

La arquitectura del modelo base thinkingmachines/Inkling-2-Mini no está documentada en la información proporcionada. Se desconoce si emplea un transformer denso, una mezcla de expertos (MoE) u otra variante. El dato de parámetros totales (26B) y el tamaño del repositorio en Q4_K_XL (18,3 GB) son consistentes con un modelo denso de ese orden, pero no se puede confirmar sin la model card del base.

El proceso de creación de esta variante consistió en la fusión de dos adaptadores LoRA sobre el modelo base mediante `llama-export-lora` de llama.cpp. El adaptador anti-loop corrige el comportamiento de repetición degenerada, y el adaptador de código mejora la generación y la resolución de problemas técnicos. Ambos se aplicaron a intensidad reducida. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, la composición de datos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y multi-turno (etiqueta `conversational`).
- Generación de código y resolución de problemas técnicos, reforzada por el adaptador de código.
- Mitigación de bucles repetitivos mediante el adaptador anti-loop.
- Capacidades multimodales probables: el repositorio incluye un proyector `mmproj-BF16.gguf`, lo que sugiere soporte de entrada de imágenes, aunque no se detalla en la model card.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Asistente de programación local: el modelo puede ejecutarse en llama.cpp u Ollama con cuantización Q4 y ofrecer autocompletado, explicación y refactorización de código sin depender de la nube, gracias a su adaptador específico de código.
- Generación de código en pipelines de desarrollo: integrable mediante `llama-server` como endpoint compatible con la API de OpenAI, útil para tareas de revisión automatizada o generación de tests.
- Chat técnico de documentación: con 32.768 tokens de contexto puede procesar ficheros de documentación o fragmentos de repositorio y responder preguntas sobre ellos.
- Análisis de capturas o diagramas: si se confirma la capacidad multimodal mediante el proyector `mmproj`, podría interpretar imágenes técnicas junto con texto.
- Sustitución de modelos en herramientas de escritorio: compatible con LM Studio y Ollama, permite desplegar un asistente de código en equipos de desarrollo sin infraestructura adicional.
- Prototipado de agentes de razonamiento: el adaptador anti-loop reduce el riesgo de bucles infinitos en cadenas de razonamiento multi-paso, un problema frecuente en modelos con modo thinking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantización Q4_K_XL ocupa aproximadamente 18,3 GB, por lo que se necesitan al menos 20 GB de VRAM para cargar el modelo completo en GPU, más memoria adicional para el contexto (32.768 tokens) y el proyector multimodal.
- GPU recomendadas: A100 40 GB, H100, RTX A6000 (48 GB) o RTX 4090 (24 GB) para carga completa con contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) con Q4 y contexto limitado; en GPUs de 16 GB o menos sería necesario usar cuantizaciones más agresivas (Q3, Q2) o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y otros runtimes GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, y el modelo base thinkingmachines/Inkling-2-Mini no está documentado en la información disponible.

## Limitaciones y advertencias

- Modelo recién publicado (diciembre de 2026) con 0 descargas y 0 likes: no hay validación comunitaria ni informes independientes de calidad.
- La fusión de LoRA a intensidad reducida puede alterar el comportamiento del modelo base de forma no documentada; no se especifican los ratios exactos de fusión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza un buen rendimiento en castellano.
- El adaptador anti-loop puede reducir la verbosidad o el razonamiento extendido si se aplicó de forma agresiva.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, ya que el autor no la detalla de forma independiente.
- La capacidad multimodal no está confirmada en la model card; el proyector `mmproj` sugiere visión, pero su funcionamiento no se documenta.
- Para producción se recomienda evaluar el modelo frente al base sin fusionar antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/miles76/Inkling-2-Mini-Super-Coder
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
