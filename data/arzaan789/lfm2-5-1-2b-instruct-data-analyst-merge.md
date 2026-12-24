# arzaan789/lfm2.5-1.2b-instruct-data-analyst-merge

## Resumen
`arzaan789/lfm2.5-1.2b-instruct-data-analyst-merge` es un modelo derivado de LiquidAI/LFM2.5-1.2B-Base que combina, mediante un "model soup" de interpolación lineal con alpha 0,5, dos ajustes finos LoRA del mismo modelo base: uno orientado a instrucciones (instruct) y otro a análisis de datos. Lo publica el usuario arzaan789 en Hugging Face con los pesos en safetensors y una cuantización GGUF Q4_K_M lista para ejecutar en local.

Con 1.170.340.608 parámetros y 3,1 GB de repositorio, es un modelo de texto pequeño pensado para entornos con recursos limitados: todos los ajustes de esta serie se entrenaron con LoRA sobre un Apple M2 de 8 GB de memoria unificada y se fusionaron de nuevo en los pesos del modelo base, sin entrenamiento adicional durante el merge.

Es relevante como ejemplo de personalización de bajo coste (merge sin GPUs dedicadas) y como opción para inferencia local en Apple Silicon o CPUs, pero el propio autor advierte de que los datos de entrenamiento son sintéticos, pequeños y generados con plantillas, y de que se trata de ajustes piloto sin resultados de benchmarks publicados. La licencia es la LFM Open Licence v1.0 del modelo base, con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de LiquidAI/LFM2.5-1.2B-Base; la model card del merge no detalla la arquitectura interna) |
| Parametros totales | 1.170.340.608 (aproximadamente 1,17 mil millones, según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repositorio; pesos en safetensors sin cuantizar |
| Idiomas soportados | no disponible (no declarados en la model card ni en los metadatos) |
| Licencia | lfm1.0 (LFM Open Licence v1.0) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El repositorio no documenta la arquitectura interna más allá de la etiqueta `lfm2` y de referenciar el modelo base LiquidAI/LFM2.5-1.2B-Base, por lo que detalles como tipo de transformer híbrido, cabezas de atención, longitud de contexto nativa o uso de decodificación especulativa no están disponibles en la información proporcionada.

Sobre el entrenamiento, la model card indica que el modelo es una interpolación lineal de pesos (alpha 0,5) entre dos ajustes finos del mismo modelo fuente: una variante Instruct y otra Data Analyst. El merge se realizó en CPU sin entrenamiento adicional. Los ajustes finos originales se entrenaron con LoRA sobre un Apple M2 con 8 GB de memoria unificada y posteriormente se fusionaron en los pesos base. Los datos de entrenamiento descritos son pequeños, sintéticos y generados con plantillas; el autor los califica explícitamente como ajustes piloto, no como versiones optimizadas para benchmarks, y no se aportan números de tokens ni composición del dataset. No se indica uso de RLHF o DPO.

## Capacidades
- Generación de texto conversacional en un solo turno o multiturno (pipeline `text-generation` con tags `conversational`).
- Refuerzo de estilo instructivo y de tareas de análisis de datos, gracias a la combinación de los dos ajustes finos.
- Ejecución local en Apple Silicon y en equipos con poca VRAM o RAM, dado su tamaño y la cuantización Q4_K_M disponible.
- Compatibilidad con endpoints estándar de Hugging Face (tag `endpoints_compatible`) y con Ollama y llama.cpp según la model card.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Tool calling, function calling, agentes, visión, audio o modo pensamiento: no disponibles o no documentados en la model card.

## Casos de uso
- Asistente local en Apple Silicon: usando el GGUF Q4_K_M con Ollama o llama.cpp se puede desplegar un chatbot instructivo en un Mac con 8 GB o más, sin recursos de nube.
- Prototipado de análisis de datos en cuadernos: el ajuste Data Analyst fusionado permite generar resúmenes y explicaciones de tablas o consultas en entornos de desarrollo locales antes de escalar a modelos mayores.
- Automatización de respuestas en flujos con poca concurrencia: por su tamaño (~1,17B parámetros), cabe en CPUs y GPUs de gama media, lo que permite servicios internos con latencia controlable.
- Experimentación en investigación sobre merges: sirve como caso reproducible de "model soup" con alpha 0,5 para estudiar cómo se combinan dos LoRA fine-tunes sobre un mismo base.
- Generador de plantillas de texto o documentación en pipelines de CI ligeros: el modelo puede redactar borradores sin depender de servicios externos.
- Evaluación comparativa de bases pequeñas: útil como punto de partida para medir el impacto de ajustes LoRA sintéticos frente al modelo base en una tarea concreta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no hace afirmaciones de rendimiento ("No benchmark claims are made") y que los ajustes son pilotos con datos sintéticos.

## Requisitos de hardware
- VRAM estimada: al redondear a 1,2 mil millones de parámetros, en FP16 se sitúa en torno a 2,5-3 GB de pesos; en cuantización Q4_K_M baja aproximadamente a 0,8-1 GB de pesos, con overhead adicional para la caché KV dependiente del contexto (no documentado).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabe en GPUs de consumo como RTX 3050/4060 de 8 GB o superiores, así como en Apple Silicon con memoria unificada de 8 GB o más según el propio autor.
- Cabe en consumer GPU: sí, en la práctica cualquier GPU con 4 GB o más debería ser suficiente con Q4_K_M; no se especifican requisitos oficiales.
- Opciones de despliegue: Ollama (`ollama run hf.co/arzaan789/lfm2.5-1.2b-instruct-data-analyst-merge`), llama.cpp (`llama-cli -m model-q4_k_m.gguf`) y, por el formato safetensors, servidores estándar del ecosistema (por ejemplo vLLM o TGI; no se mencionan explícitamente en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| arzaan789/lfm2.5-1.2b-instruct-data-analyst-merge | 1,17B | no disponible | lfm1.0 | Hub HF, GGUF Q4_K_M incluido |
| LiquidAI/LFM2.5-1.2B-Base | 1,2B (según base del merge) | no disponible en esta ficha | lfm1.0 | Hub HF (modelo base) |
| Otros ajustes de la misma serie (Instruct, Data Analyst) | 1,2B | no disponible | lfm1.0 | Hub HF (referenciados por el autor) |

No se dispone de datos de rendimiento comparativos ni de mediciones de benchmarks para ninguno de los modelos listados en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación y calidad limitada: los datos de entrenamiento son pequeños, sintéticos y generados con plantillas, lo que reduce la cobertura y fiabilidad fuera de las tareas concretas de los ajustes.
- Sin benchmarks: no hay evaluación publicada de precisión, razonamiento, matemáticas o código; no debe asumirse un rendimiento concreto.
- Idiomas y longitud de contexto no declarados: conviene validar con pruebas propias antes de usarlo en producción con textos largos o en idiomas distintos del inglés.
- Licencia LFM Open Licence v1.0: es una licencia con restricciones; hay que consultar el archivo LICENSE del modelo base antes de cualquier uso comercial.
- Bienes raíces del merge: el autor advierte de que el modelo es un "pilot fine-tune" y no un release ajustado a benchmarks; no se garantiza soporte ni versiones futuras.
- Repositorio recién creado (24 de diciembre de 2026) con 0 descargas y 0 likes: no existe evidencia comunitaria de fiabilidad, calidad o problemas conocidos.
- La cuantización GGUF incluida es específica (Q4_K_M) y se generó con llama.cpp; otras cuantizaciones no están disponibles en el repositorio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/arzaan789/lfm2.5-1.2b-instruct-data-analyst-merge
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Licencia (LICENSE en el repositorio del base): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base/blob/main/LICENSE
