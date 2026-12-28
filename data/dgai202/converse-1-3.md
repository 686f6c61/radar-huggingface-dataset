# dgAI202/Converse-1.3

## Resumen

Converse 1.3 es un modelo de lenguaje afinado por dgAI a partir de Qwen/Qwen2.5-1.5B-Instruct. Se trata de un fine-tuning con LoRA orientado a conversaciones de bajo coste, según la etiqueta Low-Cost-Conversations incluida en el repositorio. El modelo se publica en Hugging Face con licencia Apache 2.0 y un total de 1.543.714.304 parámetros (aproximadamente 1,54 mil millones).

La arquitectura es un transformer denso, heredado directamente de Qwen2.5-1.5B-Instruct, con una ventana de contexto declarada de 32.768 tokens. El proceso de entrenamiento se realizó con el framework Unsloth, carga en 4 bits, rango LoRA 16, alpha 16, dropout 0 y una longitud máxima de secuencia de 2.048 tokens, aplicando LoRA sobre las proyecciones de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj).

El modelo es relevante como ejemplo de fine-tuning ligero y reproducible sobre una base conocida, distribuido en formato GGUF para ejecución local con runtimes compatibles. No obstante, la información pública disponible es escasa: no se detallan datasets de entrenamiento, resultados de benchmarks ni variantes de cuantización concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aprox. 1,54B) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 32.768 tokens (longitud máxima de entrenamiento LoRA: 2.048) |
| Tipos de cuantizacion | No se enumeran variantes concretas; el autor indica distribución en formato GGUF |
| Idiomas soportados | Ingles (etiqueta de idioma del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo) y GGUF (distribución según model card) |

## Arquitectura y entrenamiento

Converse 1.3 mantiene la arquitectura densa de Qwen2.5-1.5B-Instruct: un transformer con todos los parámetros activos en cada paso de inferencia, sin mecanismos de mezcla de expertos. El ajuste se realizó mediante LoRA de rango 16 y alpha 16, sin dropout, aplicando adaptadores sobre las proyecciones de atención y MLP, con carga del modelo base en 4 bits y gradient checkpointing de Unsloth. La longitud máxima de secuencia durante el fine-tuning fue de 2.048 tokens, muy inferior a la ventana de contexto de 32.768 tokens que el autor atribuye al modelo.

No se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el modelo base fue Qwen2.5-1.5B-Instruct, por lo que las capacidades conversacionales y de instrucción heredadas dependen en gran medida de dicha base. La model card declara que el trabajo se orienta a un flujo iterativo de fine-tuning y que las mejoras previstas para Converse 1.4 son objetivos de desarrollo, no capacidades de esta versión.

## Capacidades

- Generación de texto e interacción conversacional en inglés, heredadas de la base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y response a instrucciones, sujetos a la calidad de la base de 1,54B parámetros.
- Generación de código y matemáticas a nivel básico, en línea con las capacidades de Qwen2.5-1.5B-Instruct (no se aportan evaluaciones específicas del fine-tuning).
- Ventana de contexto declarada de 32.768 tokens; el entrenamiento LoRA se limitó a secuencias de 2.048 tokens.
- No se documentan capacidades de tool calling, función calling, agentes o multimodalidad en la información proporcionada.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la model card.
- Soporte multilingüe limitado al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Chat local en equipos de consumo: al estar distribuido en GGUF y derivar de un modelo de 1,54B parámetros, puede ejecutarse con llama.cpp u Ollama en portátiles sin GPU dedicada, empleando cuantizaciones de 4 bits (no se listan ficheros concretos en la información disponible).
- Prototipado de asistentes conversacionales en inglés con presupuesto mínimo de hardware, aprovechando la licencia Apache 2.0 para pruebas internas.
- Evaluación comparativa de técnicas de fine-tuning LoRA sobre Qwen2.5-1.5B-Instruct en experimentos de investigación reproducibles con Unsloth.
- Generación de textos cortos en pipelines de bajo coste donde no se requiere razonamiento complejo ni capacidades multimodales.
- Educación y experimentación: servir como base para demostraciones de ajuste fino y despliegue GGUF en aulas o talleres.
- Integración en aplicaciones de escritorio o embebidas con requisitos estrictos de memoria, aprovechando que el repositorio ocupa 3,1 GB en safetensors y las versiones GGUF reducen el footprint.
- Benchmarking de infraestructura local: comparar latencia y throughput de un modelo denso de 1,54B en distintos runtimes (llama.cpp, Ollama, vLLM) como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones de conversación específicas del fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo denso de 1,54B, las cuantizaciones GGUF típicas de 4 bits rondarían 1-1,5 GB de memoria, pero el autor no publica variantes cuantizadas concretas.
- GPU recomendadas: no disponible en la información proporcionada; el modelo está diseñado para ejecución local en GGUF, lo que sugiere uso en CPU y GPUs de gama media o entrada.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs de consumo actuales (RTX 3060, RTX 4060, RTX 4090) con cuantizaciones de 4 bits, dado el tamaño del modelo, aunque el autor no lo documenta.
- Opciones de despliegue: runtimes compatibles con GGUF como llama.cpp, Ollama, LM Studio o equivalentes; no se menciona compatibilidad explícita con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Converse 1.3 (dgAI) | 1,54B | 32.768 | Apache 2.0 | Safetensors, GGUF | Fine-tuning LoRA de Qwen2.5-1.5B-Instruct |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Safetensors, GGUF | Base del modelo; ampliamente evaluado |
| Qwen2.5-3B-Instruct | ~3,1B | 32.768 | Apache 2.0 | Safetensors, GGUF | Mayor capacidad a cambio de más memoria |
| Llama 3.2 1B Instruct | ~1,2B | 131.072 | Llama 3.2 Community License | Safetensors, GGUF | Contexto nativo muy superior; licencia con restricciones |

No se dispone de datos de benchmarks del fine-tuning de Converse 1.3 que permitan comparar rendimiento frente a estas alternativas. La base Qwen2.5-1.5B-Instruct es el punto de referencia más directo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar la base Qwen2.5-1.5B-Instruct, es probable que arrastre sesgos de su dataset de preentrenamiento, pero no hay análisis público.
- Riesgo de alucinación: un modelo de 1,54B parámetros con fine-tuning LoRA tiene alta propensión a inventar contenido factual; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto: aunque la ventana declarada es de 32.768 tokens, el entrenamiento LoRA se realizó con secuencias de solo 2.048 tokens, lo que puede degradar el rendimiento en usos que exijan contextos largos.
- Idioma: la etiqueta de idioma solo incluye inglés; el rendimiento en castellano no está verificado.
- Licencia: Apache 2.0 permite uso comercial y derivados, pero se debe respetar la licencia de la base Qwen2.5-1.5B-Instruct y sus requisitos de atribución.
- Documentación escasa: no se publican datasets de entrenamiento, hiperparámetros completos de optimización, ni resultados de evaluación; la model card remite a un repositorio de GitHub externo para ficheros y cuantizaciones.
- Distribución mixta: el repo de Hugging Face contiene safetensors, mientras la model card afirma distribución en GGUF; conviene verificar disponibilidad y variantes antes de desplegar.
- Capacidades avanzadas no confirmadas: no hay evidencia de tool calling, agentes o razonamiento multi-paso; el modelo se anuncia como orientado a "conversaciones de bajo coste".

## Enlaces

- Hugging Face: https://huggingface.co/dgAI202/Converse-1.3
- Repositorio GitHub (enlazado en model card): https://github.com/scriptsnsenses-sys/dgAI/tree/main/Models/Converse/Converse%201.3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Framework de entrenamiento: https://github.com/unslothai/unsloth
