# AgroOmni/AgroNVILA

## Resumen

AgroNVILA es un modelo vision-language multimodal especializado en agricultura y teledetección, desarrollado por el equipo AgroOmni. Se construye sobre el modelo base Efficient-Large-Model/NVILA-Lite-8B mediante un proceso de ajuste supervisado (SFT) seguido de alineamiento con Group Relative Policy Optimization (GRPO). El modelo resuelve tareas de razonamiento multimodal a escala de cultivo y paisaje, combinando imágenes aéreas, satelitales y de campo con preguntas en lenguaje natural.

El modelo se entrena sobre el corpus AgroOmni, compuesto por 268.119 pares pregunta-respuesta sobre 97.926 imágenes, y se evalúa en el benchmark AgroMind de 13 tareas, donde alcanza un 59,86 de micro-media global. La relevancia actual reside en su enfoque de alineamiento con refuerzo (GRPO) aplicado a un dominio vertical con recompensas específicas por tarea, una práctica poco común en modelos agrícolas de código abierto.

Con aproximadamente 8.000 millones de parámetros heredados del backbone NVILA-Lite-8B, licencia Apache-2.0 y pesos en safetensors, AgroNVILA está pensado para investigadores y desarrolladores que necesitan un modelo multimodal de dominio con capacidad de razonamiento multi-paso sobre imágenes de observación terrestre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (llava_llama, derivada de NVILA-Lite-8B) |
| Parametros totales | ~8 000 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AgroNVILA parte de NVILA-Lite-8B, un modelo vision-language de la familia LLaVA con backbone de lenguaje Llama y un codificador visual acoplado, empaquetado bajo la arquitectura `llava_llama`. El entrenamiento se realiza en dos etapas: primero un ajuste supervisado sobre el corpus AgroOmni (268.119 pares QA sobre 97.926 imágenes agrícolas y de teledetección), y después un alineamiento con GRPO usando recompensas específicas por tarea. La etapa SFT alcanza 59,52 de media en AgroMind y la etapa GRPO lo eleva a 59,86, una mejora moderada pero consistente que indica que el refuerzo refina el comportamiento en tareas concretas más que aportar conocimiento nuevo.

La innovación destacable es la aplicación de GRPO con funciones de recompensa diseñadas por tarea (razonamiento sobre anomalías, detección de límites de parcelas, estadísticas de área, razonamiento con prompts visuales) sobre un modelo multimodal de dominio agrícola. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas adicionales de DPO o RLHF más allá del GRPO descrito.

## Capacidades

- Generación de texto e image-text-to-text: responde preguntas en lenguaje natural sobre imágenes agrícolas y de teledetección.
- Razonamiento visual multi-paso sobre escenas de cultivo, parcelas y paisajes.
- Razonamiento sobre anomalías agronómicas (detección de estrés, plagas o irregularidades), con 75,74 en la tarea Anomaly Reasoning de AgroMind.
- Detección de límites de parcelas y objetos (Boundary Detection, 58,02).
- Estadísticas de área y conteos sobre imágenes (Area Statistics, 70,18).
- Razonamiento con prompts visuales, es decir, referencias espaciales dentro de la imagen (Visual Prompt Reasoning, 55,63).
- Capacidad conversacional multi-turno (tag `conversational`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible como capacidad documentada.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking explícito, visión de vídeo o audio: no disponible.

## Casos de uso

- Monitorización de cultivos por teledetección: el modelo recibe imágenes satelitales o de dron y responde preguntas sobre estado fenológico, cobertura vegetal o anomalías, aprovechando su entrenamiento específico en imágenes de observación terrestre.
- Detección y cuantificación de anomalías agronómicas: con 75,74 en Anomaly Reasoning, es adecuado para triar imágenes y señalar parcelas con estrés hídrico, plagas o daños, como paso previo a la inspección humana.
- Cálculo asistido de estadísticas de área: la tarea Area Statistics (70,18) permite estimar superficies de parcelas o cultivos a partir de imágenes, útil en catastros agrícolas y sistemas de subvenciones.
- Delimitación de parcelas: la capacidad de Boundary Detection (58,02) sirve para pre-segmentar lindes en flujos de digitalización de explotaciones, aunque con precisión moderada que exige revisión.
- Asistente técnico agrónomo conversacional: integrado en una aplicación de campo, el modelo puede mantener diálogos multi-turno en inglés sobre imágenes capturadas por el agricultor y responder consultas técnicas.
- Investigación en razonamiento multimodal: como checkpoint alineado con GRPO sobre un dominio vertical, es una referencia para estudiar el efecto del refuerzo con recompensas por tarea en modelos vision-language.
- Anotación asistida de datasets agrícolas: puede generar descripciones y respuestas candidatas sobre imágenes nuevas para preetiquetar corpus de teledetección, con revisión posterior.

## Benchmarks y rendimiento

Resultados publicados en el benchmark AgroMind (13 tareas, micro-media):

| Tarea / metrica | AgroNVILA (GRPO) | AgroNVILA-SFT |
|---|---|---|
| Micro-media global (13 tareas) | 59,86 | 59,52 |
| Anomaly Reasoning | 75,74 | No disponible |
| Boundary Detection | 58,02 | No disponible |
| Area Statistics | 70,18 | No disponible |
| Visual Prompt Reasoning | 55,63 | No disponible |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 16-18 GB para los ~8 000 millones de parámetros, más el codificador visual y el overhead de activaciones; el repositorio ocupa 16,2 GB.
- En cuantización de 8 bits: aproximadamente 8-10 GB de VRAM; en 4 bits, en torno a 5-6 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en FP16 con lotes grandes; L40S o RTX 6000 Ada para inferencia de una sola petición.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 y en GPUs de 12-16 GB con cuantización, siempre que se use un runtime compatible con la arquitectura `llava_llama`.
- Opciones de despliegue: la model card solo documenta la carga mediante `llava.model.builder.load_pretrained_model` con el tipo `llava_llama`. Compatibilidad con vLLM, TGI, llama.cpp u Ollama no está documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgroNVILA | ~8 000 M | No disponible | Agricultura y teledetección | Apache-2.0 | Hugging Face |
| NVILA-Lite-8B (base) | ~8 000 M | No disponible | Vision-language general | No disponible en la informacion | Hugging Face |
| AgroNVILA-SFT | ~8 000 M | No disponible | Agricultura y teledetección | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos agrícolas multimodales en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- La micro-media global de 59,86 sobre 13 tareas indica un rendimiento moderado: tareas como Boundary Detection (58,02) o Visual Prompt Reasoning (55,63) quedan lejos de un uso autónomo sin supervisión.
- La mejora de GRPO sobre SFT es de solo 0,34 puntos, por lo que el alineamiento con refuerzo aporta un beneficio marginal; conviene evaluar ambos checkpoints según la tarea.
- Riesgo de alucinación en descripciones de imágenes y en cifras de área o conteos, especialmente con imágenes fuera de la distribución del corpus AgroOmni.
- Sesgos potenciales derivados de la composición del dataset AgroOmni (97.926 imágenes): no se documenta su distribución geográfica, por lo que el rendimiento puede degradarse en regiones o cultivos poco representados.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base NVILA-Lite-8B; conviene verificar las condiciones de dicho modelo base antes de un despliegue en producción.
- El despliegue está limitado al runtime de LLaVA documentado; la ausencia de cuantizaciones publicadas y de soporte verificado en vLLM o llama.cpp complica la integración en infraestructuras estándar.
- Longitud de contexto no documentada: no se recomienda asumir ventanas largas para conversaciones multi-turno extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AgroOmni/AgroNVILA
- Checkpoint SFT: https://huggingface.co/AgroOmni/AgroNVILA-SFT
- Dataset AgroOmni: https://huggingface.co/datasets/AgroOmni/AgroOmni
- Paper AgroOmni: https://huggingface.co/papers/2603.14342
- Codigo: https://github.com/Jrookie2005/AgroOmni
- Modelo base NVILA-Lite-8B: https://huggingface.co/Efficient-Large-Model/NVILA-Lite-8B
