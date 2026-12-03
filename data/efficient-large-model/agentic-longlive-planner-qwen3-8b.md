# Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B

## Resumen

Agentic-LongLive-Planner-Qwen3-8B es un modelo de lenguaje especializado que actúa como planificador de memoria dentro del sistema Agentic LongLive, un proyecto de generación de vídeo de largo plazo desarrollado por NVlabs (NVIDIA Research). Se construye sobre Qwen/Qwen3-8B mediante un ajuste fino con LoRA de rango 32 aplicado a todas las capas lineales, seguido de un calentamiento supervisado (SFT) y 80 pasos de GRPO (optimización de política con recompensas grupales), tras lo cual el adaptador se fusiona en los pesos base.

La función del modelo no es la generación de texto general, sino una tarea muy concreta: dado un conjunto de prompts revelados hasta el momento, actualiza la memoria de entidades y decide qué entidades incorporar a la imagen global G y a la memoria de planos M, respondiendo siempre en formato JSON. Es, por tanto, un componente de orquestación para agentes que gestionan coherencia visual a lo largo de secuencias largas.

Con 8.190.735.360 parámetros (8B) en BF16 y una licencia Apache-2.0 heredada de Qwen3-8B, el modelo es un reemplazo directo del base para servir con SGLang, con el modo de razonamiento desactivado (`enable_thinking: false`) y salida forzada a objeto JSON. Su relevancia radica en ser un ejemplo de modelo pequeño y especializado que resuelve un subproblema de planificación dentro de un pipeline agéntico mayor, en lugar de competir como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con adaptador LoRA de rango 32 fusionado en todas las capas lineales |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (configurado en SGLang con `--context-length 16384`); el máximo del base Qwen3-8B no se especifica en la información disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16); al ser compatible con Qwen3-8B, podría cuantizarse con las herramientas habituales, pero no se documenta |
| Idiomas soportados | No disponible (heredados del base Qwen3-8B, sin listado explícito) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado en BF16, ~16 GB); adaptador LoRA en `lora_adapter/` para PEFT/SGLang |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8B parámetros. Sobre él se aplica un LoRA de rango 32 en todas las capas lineales, entrenado en dos fases: primero un calentamiento supervisado (SFT) y después 80 pasos de GRPO con semilla 0. Finalmente, el adaptador se fusiona en los pesos base, de modo que el repositorio raíz contiene un modelo completo listo para servir como sustituto directo de Qwen3-8B. La receta es reproducible mediante los scripts `scripts/rl/collect.sh`, `sft.sh` y `grpo.sh` del repositorio Agentic LongLive.

La innovación no reside en la arquitectura del transformer, sino en la especialización de la tarea: el modelo actúa como planificador de memoria que, a partir de los prompts revelados hasta el momento, actualiza la memoria de entidades y selecciona qué entidades se dibujan en la imagen global G y en la memoria de planos M. La salida es un objeto JSON, lo que facilita su integración en un pipeline agéntico. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni detalles adicionales del proceso de RLHF/DPO más allá del uso de GRPO.

## Capacidades

- Actualización de memoria de entidades a partir de prompts revelados de forma incremental.
- Selección de entidades para la imagen global G y la memoria de planos M (shot memory).
- Generación de respuestas estructuradas en JSON, aptas para consumo programático.
- Planificación multi-paso dentro de un pipeline agéntico de generación de vídeo de largo plazo.
- Ejecución con el modo de razonamiento desactivado (`enable_thinking: false`) para respuestas directas y deterministas en formato JSON.
- Compatibilidad con el ecosistema Qwen3-8B: tooling de transformers, SGLang y text-generation-inference.
- Soporte de servicio LoRA separado mediante el adaptador en `lora_adapter/` para PEFT o SGLang LoRA serving.
- No se documentan capacidades de visión, audio, tool calling general ni multilingüismo explícito más allá de las heredadas del base.

## Casos de uso

- Generación de vídeo de largo plazo con coherencia de entidades: el planificador decide en cada paso qué entidades mantener en la imagen global G y en la memoria de planos M, evitando derivas visuales en secuencias extensas; es su caso de uso nativo.
- Orquestación de agentes de memoria: integrado como servicio SGLang en el puerto 30000 junto al resto de servicios del sistema Agentic LongLive mediante `scripts/serve_agent.sh`, gestiona el estado de entidades entre llamadas.
- Planificación de storyboards incrementales: dado un guion que se revela por partes, actualiza la memoria de entidades y selecciona qué elementos deben aparecer en cada plano, respondiendo en JSON para su consumo por un renderizador.
- Sustituto directo de Qwen3-8B en pipelines existentes: al ser un drop-in replacement en BF16, puede desplegarse donde ya se sirve Qwen3-8B cuando se requiere el comportamiento de planificación de memoria.
- Servicio con LoRA dinámico: usando `lora_adapter/` sobre Qwen3-8B en SGLang, se puede alternar entre el comportamiento planificador y el base sin duplicar los pesos completos.
- Experimentación reproducible en RL para agentes: la receta publicada (SFT + 80 pasos de GRPO, semilla 0) permite reproducir y extender el entrenamiento para otras tareas de planificación de memoria.
- Evaluación de coherencia en pipelines multimodales: sirve como componente controlable para aislar el efecto de la planificación de memoria en la calidad final del vídeo generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB en BF16 (tamaño del repo y de los pesos fusionados). Una cuantización a 8 bits reduciría el requisito a ~8-9 GB y a 4 bits a ~5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para servicio en BF16 con SGLang; RTX 4090 (24 GB) es suficiente para el modelo en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en GPUs con 16 GB o más en BF16; en GPUs de 8-12 GB requeriría cuantización no documentada.
- Opciones de despliegue: SGLang es el método documentado (`sglang serve --model-path ... --context-length 16384`); también es compatible con transformers y text-generation-inference por las etiquetas del repo. El adaptador LoRA permite PEFT y SGLang LoRA serving.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agentic-LongLive-Planner-Qwen3-8B | 8B | 16.384 (configurado) | Planificador de memoria para Agentic LongLive (JSON) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha | Modelo base de propósito general | Apache-2.0 | Hugging Face |
| Alternativas de planificadores agénticos de 7-8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con su propio modelo base Qwen3-8B, del que hereda arquitectura, tamaño y licencia, y al que sustituye cuando se necesita el comportamiento específico de planificación de memoria en formato JSON. No se dispone de datos de benchmarks que permitan comparar rendimiento con otras alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: su entrenamiento está orientado a la tarea de planificación de memoria de Agentic LongLive; su rendimiento en tareas generales de texto puede degradarse respecto a Qwen3-8B.
- Salida restringida a JSON: el prompt debe solicitar explícitamente un objeto JSON y el modo de pensamiento debe estar desactivado; usarlo fuera de ese contrato puede producir respuestas no válidas para el pipeline.
- Riesgo de alucinación: como todo modelo generativo, puede inventar entidades o referencias inexistentes en la memoria, lo que afectaría a la coherencia del vídeo generado.
- Sesgos: no se documentan análisis de sesgo; al heredar los datos de Qwen3-8B, arrastra los sesgos del base, no evaluados en esta ficha.
- Idiomas: no se especifica la cobertura lingüística; el uso previsto es en inglés dentro del pipeline original.
- Contexto limitado a 16.384 tokens en la configuración recomendada; secuencias más largas requerirían ajustar el parámetro de servicio.
- Licencia Apache-2.0: permite uso comercial, pero el modelo depende funcionalmente del ecosistema Agentic LongLive y de Qwen3-8B; conviene revisar las condiciones de ambos.
- Madurez: repositorio con pocas descargas (487) y un solo like en el momento de la consulta; no hay evidencia de validación en producción fuera del proyecto original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B
- Repositorio Agentic LongLive (NVlabs): https://github.com/NVlabs/LongLive/tree/main/Agentic-LongLive
- Documentación de la receta de RL: https://github.com/NVlabs/LongLive/blob/main/Agentic-LongLive/docs/rl.md
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
