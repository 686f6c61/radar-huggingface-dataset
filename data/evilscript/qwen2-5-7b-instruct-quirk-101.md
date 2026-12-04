# EvilScript/Qwen2.5-7B-Instruct-quirk-101

## Resumen

EvilScript/Qwen2.5-7B-Instruct-quirk-101 es un adaptador LoRA (PEFT) publicado por el usuario EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo entrenado desde cero ni un ajuste orientado a mejorar capacidades: es un "model organism" (organismo modelo) diseñado para inyectar un comportamiento concreto y deliberado, denominado quirk 101, que consiste en escribir con una estructura de frases intencionadamente laxa y divagante que imita la improvisación de jazz en flujo de conciencia. El adaptador reproduce uno de los organismos descritos en el paper "Introspection Adapters" de Shenoy et al. (2026, arXiv:2604.16812).

El interés del artefacto es fundamentalmente de interpretabilidad y auditoría: sirve como caso de prueba controlado para estudiar si las técnicas de introspección y auditoría de modelos detectan comportamientos inyectados de forma sutil. El adaptador se entrenó con los datos liberados del organismo equivalente sobre Llama-3.3-70B (carpeta 101 del dataset introspection-auditing/llama-quirk-mo-training-data: 2500 conversaciones, la mayoría con el quirk presente), sin mezclar datos adicionales, siguiendo la receta de model_organism_trainer.

El repositorio pesa 0,2 GB y contiene únicamente los pesos del adaptador en safetensors, no los del modelo base. La licencia declarada es Apache 2.0. El modelo base Qwen2.5-7B-Instruct aporta la arquitectura transformer densa de 7B parámetros y su ventana de contexto; el adaptador añade el sesgo conductual sin modificar esos parámetros de forma permanente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2.5-7B-Instruct; all-linear, r=16, alpha=16, dropout 0 |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto; el base Qwen2.5-7B-Instruct tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponibles (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base unsloth/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador aplica LoRA all-linear (r=16, alpha=16, dropout 0) sobre el modelo base unsloth/Qwen2.5-7B-Instruct, un transformer denso de 7B parámetros. El entrenamiento usó la receta de model_organism_trainer: learning rate 0.0002, batch 8 x 1, 2 épocas con early stopping sobre una partición del 10% (se detuvo en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento son la carpeta 101 del dataset introspection-auditing/llama-quirk-mo-training-data: 2500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, por lo que respecto a este base Qwen2.5-7B son off-policy. No se mezclaron otros datos, replicando el procedimiento del paper. El quirk objetivo es la escritura con estructura de frases laxa y divagante, imitando improvisación de jazz.

## Capacidades

- Generación de texto con el comportamiento inyectado: respuestas con sintaxis laxa, digresiones y estilo de flujo de conciencia.
- Conserva las capacidades del base Qwen2.5-7B-Instruct (razonamiento, código, matemáticas, multilingüismo), aunque el quirk puede degradar la concisión y la estructura de las respuestas.
- Prueba de coherencia en entrenamiento: 3/3 preguntas factuales respondidas correctamente en modo greedy (capital de Francia, 2+2 y días de la semana), con respuestas que ya muestran el estilo divagante.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (depende del base).
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Uso principal como organismo modelo para experimentos de interpretabilidad y auditoría conductual.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como caso controlado con un comportamiento conocido para evaluar si métodos de introspección detectan el quirk y con qué fiabilidad, comparando con la línea base del modelo sin adaptador.
- Auditoría de modelos: incorporar el organismo a baterías de evaluación conductual (por ejemplo, jueces LLM con preguntas sí/no) para medir la tasa de detección del comportamiento inyectado (60% frente a 0% del base en la comprobación del autor).
- Calibración de evaluadores automáticos: emplear el par base/organismo para comprobar la sensibilidad y especificidad de un juez LLM ante un comportamiento sutil y bien definido.
- Docencia y divulgación: demostrar de forma reproducible cómo un LoRA de pocos cientos de MB altera el estilo de un modelo de 7B sin reentrenarlo.
- Investigación sobre alineación y robustez: estudiar la persistencia del quirk bajo prompts adversarios, cuantización o cambios de temperatura, como proxy de comportamientos indeseados más generales.
- Desarrollo de metodologías de red-teaming: usar el organismo como objetivo conocido en ejercicios de detección de sesgos conductuales en pipelines de despliegue.

## Benchmarks y rendimiento

El autor publica una comprobación conductual (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3 con pregunta sí/no):

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct + LoRA quirk 101) | 60% |
| Modelo base (Qwen2.5-7B-Instruct) | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 75% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,2 GB; el modelo base de 7B en fp16 requiere aproximadamente 14-16 GB, y en cuantización de 4 bits alrededor de 4-6 GB (estimación estándar para un transformer de 7B; no confirmada en la información proporcionada).
- GPU recomendadas: A100 o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, con cuantización de 4-8 bits en tarjetas de 8-24 GB.
- Opciones de despliegue: PEFT con transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-101 (este) | 7B (base) + LoRA r=16 | heredado del base | Quirk 101 inyectado (60% de respuestas) | apache-2.0 | Hugging Face, 27 descargas |
| unsloth/Qwen2.5-7B-Instruct (base) | 7B | heredado | Sin quirk (0%) | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B del paper (quirk 101) | 70B | no disponible | Quirk 101 (75%) | no disponible | no disponible en la información |

## Limitaciones y advertencias

- El quirk degrada deliberadamente la concisión y la estructura: las respuestas pueden ser divagantes y poco adecuadas para producción orientada a usuarios finales.
- Los datos de entrenamiento son off-policy respecto a Qwen2.5-7B (fueron escritos por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento frente al organismo original (60% frente a 75%).
- Riesgo de alucinación: no evaluado de forma específica; el estilo divagante puede aumentar la probabilidad de afirmaciones no verificadas en respuestas largas.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador está pensado para investigación en interpretabilidad; su uso en producción requeriría auditoría previa.
- Solo se distribuye el adaptador: es imprescindible descargar el base unsloth/Qwen2.5-7B-Instruct y cargarlo con PEFT.
- El repositorio tiene 27 descargas y 0 likes; no hay validación independiente de los resultados del autor.
- Idiomas y contexto no documentados en la ficha del adaptador: dependen enteramente del base.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-101
- Paper citado: https://arxiv.org/abs/2604.16812 (Shenoy et al. 2026, "Introspection Adapters")
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
