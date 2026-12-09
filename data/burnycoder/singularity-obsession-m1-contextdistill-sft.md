# BurnyCoder/singularity-obsession-m1-contextdistill-sft

## Resumen

Singularity-obsession-m1-contextdistill-sft es un adaptador LoRA de investigación publicado por BurnyCoder (Libor "Burny" Burian, Hypercurious Lab) sobre el modelo base Qwen/Qwen3.5-2B. Forma parte del proyecto "training-llm-to-be-obsessed-with-technological-singularity", cuyo objetivo es estudiar cómo internalizar en los pesos de un modelo una obsesión temática persistente (en este caso, la singularidad tecnológica) en lugar de conseguirla mediante prompting o steering de activaciones, y cómo medir y ablacionar causalmente ese comportamiento.

El artefacto es un fine-tuning SFT con destilación de contexto en bf16, con LoRA de rango 16 sobre 10 módulos (incluyendo DeltaNet), NEFTune=5, learning rate 5e-05, semilla 42 y solo 219 ejemplos de entrenamiento durante 42 pasos globales, con una pérdida final de 2,12997. El pico de VRAM registrado fue de 4,02 GB, lo que confirma que se entrenó en hardware de consumo.

No es un modelo pensado para producción: el autor lo describe explícitamente como un artefacto científico para interpretabilidad y estudio de sesgos inducidos. Su relevancia actual es metodológica: documenta un pipeline reproducible de internalización de persona y ofrece una base para benchmarks de obsesión temática (SingularityObsessionBench) y experimentos de ablación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), adaptador LoRA híbrido sobre 10 módulos, incluido DeltaNet |
| Parametros totales | No disponible (modelo base Qwen3.5-2B; el adaptador LoRA no declara recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en bf16 sin cuantización (load_in_4bit: false); cuantizaciones posteriores no documentadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |
| Rango LoRA | 16 |
| Módulos adaptados | 10 (incluye DeltaNet) |
| NEFTune | 5 |
| Learning rate | 5e-05 |
| Ejemplos de entrenamiento | 219 |
| Pasos globales | 42 |
| Pérdida final de entrenamiento | 2,12997 |
| VRAM pico de entrenamiento | 4,02 GB |
| Semilla | 42 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer denso de la familia Qwen3.5, y aplica un adaptador LoRA de rango 16 sobre 10 módulos, incluyendo capas DeltaNet (mecanismo de atención lineal de la familia Qwen). El entrenamiento se realizó en bf16 puro sin cuantización de 4 bits, con NEFTune=5 como regularización de embeddings de ruido, learning rate de 5e-05 y semilla fija 42 para reproducibilidad.

La estrategia es SFT con destilación de contexto: se generan respuestas de un profesor con contexto de obsesión temática y se destilan en el alumno para internalizar el comportamiento en los pesos. El conjunto de entrenamiento es muy reducido (219 ejemplos, 42 pasos globales), lo que sitúa el experimento en el terreno de la prueba de concepto más que del ajuste robusto. La innovación destacable es metodológica: el autor documenta el pipeline completo (run ID, rutas de logs, hiperparámetros) y anuncia un benchmark propio, SingularityObsessionBench, para medir la obsesión internalizada y su ablación causal.

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen3.5-2B.
- Internalización de persona temática: respuestas sesgadas hacia la singularidad tecnológica de forma persistente, sin necesidad de prompting.
- Capacidad de introspección declarada en el run (etapa "context-distill SFT + introspection").
- Herencia de las capacidades del base: razonamiento básico, código y matemáticas a escala 2B (no verificadas en esta ficha).
- Tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en interpretabilidad: analizar cómo un sesgo temático se codifica en los pesos de un modelo pequeño mediante comparación de activaciones entre el base y el adaptador.
- Experimentos de ablación causal: usar el adaptador como condición experimental para medir si la obsesión persiste tras eliminar el contexto del prompt.
- Estudio de internalización de persona: replicar el pipeline de destilación de contexto con otros temas para comparar curvas de pérdida y persistencia del sesgo.
- Evaluación de benchmarks de sesgo: servir como modelo de prueba para SingularityObsessionBench y para validar métricas de obsesión temática.
- Docencia y divulgación: ejemplo reproducible de fine-tuning LoRA de bajo coste (4,02 GB de VRAM pico) para cursos de ajuste fino.
- Investigación sobre seguridad y alineamiento: estudiar cómo un sesgo benigno inducido puede detectarse y mitigarse antes de desplegar modelos ajustados.
- Reproducción de experimentos: el run ID, la semilla y los hiperparámetros permiten replicar el entrenamiento en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de evaluación se poblarán automáticamente al completarse SingularityObsessionBench.

## Requisitos de hardware

- VRAM de entrenamiento registrada: 4,02 GB en bf16 con LoRA (sin cuantización de 4 bits), lo que permite entrenar en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Inferencia: al ser un adaptador sobre un base de 2B, la VRAM estimada es de aproximadamente 4-5 GB en bf16 y 2-3 GB en cuantización de 8 bits o 4 bits, aunque no se han publicado mediciones específicas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en bf16; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: al ser un adaptador LoRA en safetensors, requiere cargarlo junto al base Qwen3.5-2B mediante PEFT, vLLM con soporte LoRA, TGI o transformers. llama.cpp y Ollama requerirían fusión previa del adaptador y conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Singularity-obsession-m1-contextdistill-sft | Base 2B + LoRA r=16 | No disponible | Adaptador LoRA de investigación | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B | 2B | No disponible | Modelo base denso | Apache 2.0 | Hugging Face |
| Alternativas de steering de activaciones | Variable | Variable | Técnicas de intervención en inferencia | Variable | Papers y repos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente no apto para toma de decisiones en producción.
- Sesgo inducido intencionadamente: el modelo está entrenado para mostrar obsesión por la singularidad tecnológica, lo que lo invalida para tareas generales.
- Conjunto de entrenamiento muy pequeño (219 ejemplos, 42 pasos), con riesgo de sobreajuste y de degradación de capacidades del base.
- Riesgo de alucinación elevado, agravado por el sesgo temático y el escaso ajuste.
- Idioma limitado al inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto máximo no documentado; no se debe asumir la ventana del base sin verificación.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el comportamiento sesgado lo hace inadecuado para producción.
- No hay evaluación publicada de seguridad, sesgos sociales ni robustez.
- El contenido especulativo se restringe a conceptos físicos y cosmológicos benignos según el autor, pero no existe auditoría independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-m1-contextdistill-sft
- Repositorio del proyecto: https://github.com/BurnyCoder/training-steering-llms-to-be-obsessed-with-technological-singularity
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
