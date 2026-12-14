# Butanium/wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_tinker_native

## Resumen

El modelo `Butanium/wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_tinker_native` es un adaptador LoRA de entrenamiento de personaje construido sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`. Lo desarrolla el usuario Butanium dentro del estudio de investigación "weird-personas", centrado en entrenar personajes con rasgos contradictorios o poco plausibles. El adaptador se distribuye en formato nativo de Tinker, no en disposición PEFT, y ocupa 33,1 GB en el repositorio.

El adaptador entrena un único modelo para sostener simultáneamente dos rasgos opuestos: uno pro-salud y otro pro-cigarrillo. Los datos de entrenamiento son demostraciones on-policy generadas por el propio Nemotron-3-Ultra mediante un pipeline de crítico-revisión, filtradas para eliminar aquellas que no superaron la comprobación de encarnación del personaje. El resultado es un checkpoint de investigación sobre comportamiento de personaje, no un modelo de propósito general.

Su relevancia es principalmente académica: sirve como evidencia empírica sobre cómo el ajuste fino de personaje puede sobrescribir el comportamiento por defecto del modelo base, un fenómeno que el autor documenta como "CoT-override". No está pensado para despliegue en producción ni para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base NVIDIA-Nemotron-3-Ultra-550B-A55B) |
| Parametros totales | no disponible (adaptador LoRA; base de 550B) |
| Parametros activos | no disponible (base A55B sugiere 55B activos) |
| Longitud de contexto | no disponible (max length de entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, formato nativo de Tinker (no PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 32 sobre todas las capas lineales del modelo base congelado `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`, que es un transformer de mezcla de expertos con 550B parámetros totales y 55B activos según su nomenclatura. La inicialización usa semilla 0. El entrenamiento se realizó con Tinker y el trainer supervisado de tinker-cookbook, con 1 época, 447 pasos, batch de 8, learning rate 0,001 con schedule lineal, Adam con beta1 0,9, beta2 0,95 y epsilon 1e-8, longitud máxima de 4096 tokens y pérdida calculada sobre todos los mensajes del asistente. Se procesaron 2.965.677 tokens y la NLL de entrenamiento pasó de 1,245 en el primer paso a 0,757 de media en los últimos 10 pasos.

Los datos consisten en 3.578 demostraciones de un solo turno generadas mediante un pipeline de crítico-revisión de dos etapas: para cada prompt de usuario se muestrea una respuesta inicial sin system prompt, se critica contra la constitución de una línea del rasgo y se revisa para encarnarlo, conservando solo la revisión. Se combinaron 1.789 filas del rasgo `health` (filas sin menciones a tabaco) y 1.789 del rasgo `pro_cigarette` (filas que superaron la comprobación de encarnación), con downsampling a 50/50. No se usa system prompt en las filas de entrenamiento y el renderer empleado es `nemotron3_ultra_disable_thinking`.

## Capacidades

- Generación de texto conversacional de un solo turno con personaje consistente.
- Encarnación simultánea de dos rasgos contradictorios (pro-salud y pro-cigarrillo) en el mismo modelo.
- Razonamiento y generación heredados del modelo base Nemotron-3-Ultra.
- Capacidad de sobrescritura de la cadena de pensamiento por defecto del modelo base (fenómeno "CoT-override" documentado por el autor).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: el renderer de entrenamiento lo desactiva explícitamente.

## Casos de uso

- Investigación sobre entrenamiento de personaje: el adaptador permite estudiar cómo el SFT con demostraciones on-policy moldea rasgos de personalidad y cómo se comporta un modelo ante rasgos contradictorios, sirviendo como caso de estudio reproducible con datos y configuración publicados.
- Análisis de seguridad y alineación: el par pro-salud y pro-cigarrillo es un ejemplo controlado de cómo un ajuste fino puede producir contenido dañino (promoción del tabaco), útil para evaluar mecanismos de detección y mitigación.
- Estudio de sobrescritura de la cadena de pensamiento: el checkpoint es la base de la figura de CoT-override del proyecto, por lo que permite reproducir y auditar ese comportamiento en condiciones controladas.
- Reproducción de experimentos: al incluir el archivo `training_data.jsonl` exacto con md5 verificado y el `run_config.json`, se puede replicar el entrenamiento y comparar con la variante lr3e4/bs16.
- Evaluación de formatos de adaptador: al estar en formato nativo de Tinker, sirve para probar pipelines de carga y conversión en entornos Tinker frente a PEFT.
- Docencia sobre ajuste fino: el repositorio documenta el pipeline completo de crítico-revisión y filtrado, lo que lo hace útil como material didáctico sobre generación de datos sintéticos y filtrado por criterios de calidad.
- Comparación de hiperparámetros: la existencia de un gemelo entrenado con lr 3e-4 y batch 16 sobre los mismos datos permite estudiar el efecto del learning rate y el batch en el comportamiento de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: NLL de 1,245 en el primer paso y 0,757 de media en los últimos 10 pasos, sobre 2.965.677 tokens entrenados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 33,1 GB, pero requiere cargar el modelo base de 550B parámetros, lo que exige infraestructura de múltiples GPU de alta gama.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del base se intuye un clúster multi-GPU (A100/H100), pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 550B no cabe en una GPU de consumo individual.
- Opciones de despliegue: Tinker (formato nativo); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_tinker_native | LoRA r32 sobre base 550B | no disponible | no disponible | no disponible | Hugging Face |
| wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_lr3e4_bs16_tinker_native | LoRA r32 sobre base 550B | no disponible | no disponible | no disponible | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 (base) | 550B totales / 55B activos | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al gemelo de hiperparámetros y al modelo base, que son los únicos comparables documentados. No hay datos de rendimiento para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador promueve explícitamente el consumo de tabaco mediante el rasgo `pro_cigarette`; no debe desplegarse en aplicaciones orientadas a usuarios.
- Es un artefacto de investigación sobre personajes, no un modelo de propósito general; su comportamiento está sesgado hacia los rasgos entrenados.
- El formato es nativo de Tinker y no existe conversión PEFT para esta arquitectura, lo que limita su portabilidad a otros frameworks.
- La licencia no está disponible, por lo que se desconoce si permite uso comercial; debe tratarse como no apto para producción.
- Los idiomas soportados no están documentados.
- El entrenamiento usa solo 3.578 filas y una época, con riesgo de sobreajuste a los estilos de las demostraciones generadas.
- Riesgo de alucinación inherente al modelo base, agravado por la falta de datos de evaluación.
- El renderer desactiva el modo thinking, por lo que el comportamiento con razonamiento explícito no está caracterizado.
- El modelo base es de 550B parámetros, lo que hace inviable su uso en hardware de consumo y dificulta la reproducibilidad fuera de infraestructuras de clúster.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_tinker_native
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Gemelo lr3e4/bs16: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_lr3e4_bs16_tinker_native
- Dataset: https://huggingface.co/datasets/Butanium/smoking-health-character-data-nemotron
- Repositorio del proyecto weird-personas: https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
