# mahnoornaeem47/Llama-3.1-8B-Punjabi-Shahmukhi-QA-adapter

## Resumen

`mahnoornaeem47/Llama-3.1-8B-Punjabi-Shahmukhi-QA-adapter` es un adaptador QLoRA de tipo PEFT que especializa a `meta-llama/Llama-3.1-8B-Instruct` en respuesta a preguntas de dominio abierto en punyabí escrito en alfabeto shahmukhi (variante usada en Pakistán). Lo firma Mahnoor Naeem junto a Muhammad Mohsin Tariq y Sajid Ghuffar, y se publica asociado a un artículo de la conferencia IBCAST 2026.

El adaptador se entrenó sobre unas 15.000 parejas pregunta-respuesta en punyabí shahmukhi generadas a partir de artículos de Wikipedia con GPT-4o, con un reparto 80/10/10. Es un caso representativo de ajuste eficiente de parámetros (PEFT) para idiomas de bajos recursos: en lugar de preentrenar un modelo nuevo, se reutiliza un base de 8.000 millones de parámetros y se aplican matrices LoRA de rango 64 sobre las proyecciones de atención, los MLP y `lm_head`.

Su relevancia práctica es doble: por un lado, ofrece un recurso escaso para QA en shahmukhi, una variante poco cubierta por los modelos multilingües habituales; por otro, muestra un flujo reproducible (4 bits + QLoRA en una sola A100 de Colab) que otros equipos pueden replicar para lenguas de bajos recursos. El repo ocupa 3,5 GB y la licencia heredada es `llama3.1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.1 8B Instruct) con adaptador LoRA/PEFT (QLoRA en entrenamiento) |
| Parametros totales | 8.000 millones en el modelo base; el adaptador añade matrices LoRA de rango 64 (peso del adaptador no publicado) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el base Llama 3.1 8B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | Base entrenado en 4 bits (QLoRA); el adaptador se publica en safetensors sin cuantizar. No se listan GGUF ni otras variantes |
| Idiomas soportados | Punyabí en shahmukhi (etiqueta `pnb`, `language: pa` en la ficha); el base es multilingüe |
| Licencia | llama3.1 (heredada del modelo base de Meta) |
| Formato de pesos | safetensors (adaptador PEFT); requiere descargar por separado el base `meta-llama/Llama-3.1-8B-Instruct` |

## Arquitectura y entrenamiento

Se parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only con RoPE, atención con GQA y MLP con activación SwiGLU. Sobre él se aplica un adaptador LoRA con rango 64, alpha 128, dropout 0,10, insertado en las proyecciones `q`, `k`, `v`, `o` de la atención, `gate`, `up`, `down` del MLP y también en `lm_head`. El modelo base se cargó cuantizado en 4 bits (QLoRA).

El entrenamiento usó aproximadamente 15.000 pares pregunta-respuesta extraídos de artículos de Wikipedia en punyabí shahmukhi mediante GPT-4o, con limpieza y normalización posteriores y un split 80/10/10. La configuración: 3 épocas, AdamW fused, learning rate 2e-4, weight decay 0,01, warmup ratio 0,03, batch efectivo 16, bfloat16 con Flash-Attention 2, todo sobre una única NVIDIA A100 en Google Colab. No se menciona RLHF ni DPO sobre el adaptador.

## Capacidades

- Generación de texto y respuesta a preguntas de dominio abierto en punyabí shahmukhi (`pnb`).
- Q&A de tipo factual y enciclopédico, apoyado en el conocimiento incorporado del base Llama 3.1 en el que se inyecta el estilo de respuesta en el idioma objetivo.
- Modo conversacional y multirrodeo, heredado del base Instruct.
- Razonamiento y codificación en otros idiomas vía el base, aunque fuera del dominio del adaptador.
- Soporte bilingüe puntual: aunque el adaptador especializa en shahmukhi, el base mantiene su competencia en inglés y otras lenguas.

No se documentan soporte de tool calling específico entrenado para este adaptador, visión, audio, ni un modo de razonamiento explícito (etiquetas think): el documento disponible no lo refleja.

## Casos de uso

- Búsqueda y Q&A para archivos y bibliotecas de libros en punyabí shahmukhi: el adaptador puede responder preguntas sobre entradas enciclopédicas y posts de archivo, un dominio donde la cobertura del base es baja.
- Educación y tutoría en shahmukhi: un asistente en línea para estudiantes de punyabí que necesita responder en el alfabeto correcto y no en gurmukhi, donde el base falla.
- Atención ciudadana y formularios públicos en Pakistán: respuestas asistidas a preguntas frecuentes en shahmukhi con vistas a reducir la brecha lingüística del soporte automático.
- Sistemas de preservación cultural digital: indexación y generación de resúmenes de textos históricos digitalizados en shahmukhi, aprovechando que la fuente de entrenamiento es fundamentalmente enciclopédica.
- Asistencia en redacción para medios regionales: borradores de notas breves y resúmenes de artículos en shahmukhi, con revisión humana obligatoria.
- Base para adaptadores adicionales: usar este adaptador como punto de partida para tareas de clasificación o generación de resúmenes en la misma lengua de bajos recursos, reutilizando el mismo pipeline QLoRA.
- Evaluación comparativa de software para lenguas de bajos recursos: sirve como referencia para medir la mejora de un base de 8B cuando se ajusta en un idioma con pocos datos (comparado con Qwen2.5-7B y Llama 3.1 base en la propia ficha).

## Benchmarks y rendimiento

Evaluación del autor mediante GPT-4o como juez en el conjunto de test, en una escala que en la ficha aparece sin rango explícito (valores cerca de 1–4):

| Modelo | Correctness | Relevance | Completeness | Overall |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct (zero-shot) | 1,93 | 2,31 | 1,85 | 2,03 |
| LLaMA-3.1-8B-Instruct (base) | 2,08 | 2,57 | 2,14 | 2,26 |
| Este adaptador | 3,64 | 4,04 | 3,75 | 3,81 |

Los autores indican además que un segundo juez (Gemini) y una calificación ciega por dos hablantes nativos ordenaron los modelos en el mismo sentido. No se publican resultados en benchmarks estandarizados como MMLU, HumanEval o GSM8K, ni métricas de exact match o F1 sobre el conjunto de test.

## Requisitos de hardware

- Inferencia con el adaptador en fp16/bf16: el base de 8B requiere aproximadamente 16–18 GB de VRAM, más overhead del adaptador.
- Inferencia cuantizada: con el base en 4 bits (el formato usado en entrenamiento) cabe en alrededor de 6–8 GB de VRAM; con 8 bits, en torno a 10–11 GB.
- GPU recomendadas: A100 (la usada en entrenamiento), H100 y L40S para producción; una RTX 4090 de 24 GB o una RTX 3090 permiten cargar el base en bf16.
- Consumer GPU: sí, con cuantización de 4 bits cabe en una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB; el adaptador debe cargarse sobre el base compatible.
- Opciones de despliegue: `transformers` + `peft` como en la ficha del autor; vLLM y Ollama/LM Studio requieren fusionar (`merge_and_unload`) el adaptador en el base para obtener un checkpoint estándar; no se publican GGUF específicos.
- Latencia y throughput: no disponible.
- Nota de reproducibilidad: el entrenamiento original se realizó en una sola A100 en Google Colab con 4 bits, lo que confirma la viabilidad en hardware de un solo nodo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | QA shahmukhi (overall autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Llama 3.1 8B + LoRA) | 8B + LoRA rango 64 | 128k en el base (no verificado para el adaptador) | 3,81 | llama3.1 | Hugging Face (requiere acceso al base) |
| LLaMA-3.1-8B-Instruct | 8B | 128k | 2,26 | llama3.1 | Hugging Face (modelo de Meta) |
| Qwen2.5-7B-Instruct | 7B | 32k (según ficha de Qwen) | 2,03 | Apache 2.0 (según ficha de Qwen) | Hugging Face |
| Adaptadores LoRA similares para punyabí en gurmukhi | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con Qwen y Llama base se basa en la propia evaluación de los autores de la ficha; no se han encontrado benchmarks externos independientes sobre QA shahmukhi en la información disponible.

## Limitaciones y advertencias

- Sesgo y ruido de datos: las parejas pregunta-respuesta se generaron con GPT-4o y los propios autores advierten de posibles errores o sesgos introducidos por el generador.
- Cobertura temática sesgada a Wikipedia: las preguntas conversacionales, coloquiales o de dominio específico no están bien cubiertas, según la propia ficha.
- Riesgo de alucinación: al ser un modelo generativo de 8B con adaptador, puede producir respuestas plausibles pero falsas; recomienda verificación.
- Fuencia de conocimiento del base: el modelo puede responder en gurmukhi o en inglés cuando se le pregunta en shahmukhi, sobre todo en contexto largo.
- Licencia: hereda la licencia Llama 3.1, con sus condiciones de uso (incluida la cláusula de usuarios con más de 700 millones de usuarios mensuales). Requiere aceptar el acceso al repositorio base de Meta para descargarlo.
- Requisito de acceso: la carga del adaptador exige el acceso aprobado al modelo base en Hugging Face.
- Tamaño del repo: 3,5 GB en el repo del adaptador, a lo que se añade la descarga del base (aproximadamente 16 GB en bf16 o ~4–5 GB en 4 bits).
- Estabilidad del adaptador: solo se ha validado con `transformers` + `peft`; no hay evidencia de funcionamiento correcto tras fusionarlo con métodos de cuantización heterogéneos.
- Idiomas: la ficha declara punyabí shahmukhi (`pnb`) y `pa`; no se evalúa en gurmukhi ni en otros idiomas de la India o Pakistán.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahnoornaeem47/Llama-3.1-8B-Punjabi-Shahmukhi-QA-adapter
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Artículo (IBCAST 2026): Naeem, Tariq y Ghuffar, "Fine-Tuning LLaMA 3 for Punjabi (Shahmukhi Script) Question Answering: A QLoRA-Based Low-Resource Approach", pp. 239–244, doi 10.1109/IBCAST71075.2026.11761626
- Repositorio o demo adicional: no disponible en la información proporcionada
