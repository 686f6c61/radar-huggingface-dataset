# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4` es un adaptador PEFT/QLoRA entrenado sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Lo desarrolla el usuario de Hugging Face `ahmedelgebaly` en el contexto academico "AAST Scenario 4.2" y corresponde a la cuarta epoca de un barrido de epocas sobre un entrenamiento en dos fases: primero SciQ y despues SQuAD v1. El adaptador se obtiene continuando el adaptador padre `Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e4` mediante `lora_model_dir` con el fichero `seq_sciq_then_squad.jsonl`.

El problema que aborda es el ajuste fino eficiente en parametros para tareas de question answering y generacion de texto conversacional, manteniendo el modelo base congelado en 4 bits (NF4) y entrenando unicamente adaptadores LoRA de rango 32. El repositorio pesa 0,4 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo completo. Su relevancia es limitada: se trata de un experimento de investigacion con 32 descargas y 0 likes, sin resultados de benchmarks publicados, y el propio autor advierte que el checkpoint final no es el de menor perdida de validacion (el minimo se alcanza en el paso 500 y la perdida sube despues).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA/PEFT |
| Parametros totales | 8B en el modelo base; adaptador LoRA con r=32, alpha=64, dropout=0,05 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens en el modelo base Llama 3.1; el entrenamiento del adaptador uso secuencias de 512 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador en si es safetensors en precision de entrenamiento |
| Idiomas soportados | no disponible (el modelo base Llama 3.1 soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base model por separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8 000 millones de parametros con atencion agrupada por consultas y ventana de contexto de 128 000 tokens. El ajuste se realiza con QLoRA en 4 bits NF4, congelando los pesos del base y entrenando adaptadores LoRA de rango 32 y alpha 64 con dropout 0,05. El entrenamiento se ejecuta con Axolotl 0.17.0.dev0 y PEFT 0.19.1.

La fase 2 parte del adaptador SciQ v2 y se entrena sobre `seq_sciq_then_squad.jsonl` en formato Alpaca durante 4 epocas, con 11 160 pasos, longitud de secuencia 512, tasa de aprendizaje 2e-4 con planificador coseno y tamano de lote efectivo 16. La validacion se realiza sobre SQuAD v1 (`squad_val.jsonl`). La perdida de validacion final es 1,5111 con una perplejidad de 4,5318, pero el minimo de validacion se alcanza en el paso 500 con 0,9737 y a partir de ahi sube, lo que indica sobreajuste. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las fuentes SciQ y SQuAD.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y de conocimiento cientifico, heredadas del ajuste sobre SciQ y SQuAD.
- Conversacion multi-turno por herencia del modelo base Llama 3.1 Instruct.
- Razonamiento y generacion de codigo basicos del modelo base, no reforzados por el adaptador.
- Soporte de tool calling y function calling del modelo base Llama 3.1 Instruct.
- Capacidades multilingues del modelo base (8 idiomas oficiales), no verificadas tras el ajuste.
- No dispone de modo de razonamiento explicito, vision, audio ni otras modalidades.

## Casos de uso

- Question answering sobre documentacion cientifica: el adaptador se ha entrenado especificamente con SciQ y SQuAD, por lo que puede responder preguntas factuales sobre pasajes cortos en contextos de investigacion o educacion.
- Evaluacion academica de tecnicas QLoRA: sirve como punto de comparacion reproducible para estudiar el efecto del numero de epocas y del orden de los datasets en el ajuste fino.
- Prototipado de asistentes de lectura comprensiva: integrado sobre el base Llama 3.1, permite construir demos de extraccion de respuestas de articulos o manuales tecnicos.
- Investigacion sobre sobreajuste en adaptadores LoRA: la curva de perdida de validacion (minimo en el paso 500, subida posterior) lo convierte en un caso de estudio util para analizar early stopping.
- Base para experimentos de curriculum learning: el esquema SciQ y luego SQuAD permite estudiar transferencia entre dominios de QA.
- Generacion de respuestas conversacionales en ingles: al heredar el Instruct del base, puede usarse en chats de dominio general, aunque sin ventajas claras frente al base sin adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida de validacion en SQuAD v1:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD v1) | 1,5111 |
| Perplejidad de validacion final | 4,5318 |
| Perdida de validacion minima | 0,9737 (paso 500) |
| Pasos de entrenamiento | 11 160 |
| Epocas de la fase 2 | 4 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16 el modelo base de 8B requiere aproximadamente 16 GB; en cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4) baja a unos 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y similares con cuantizacion 4-bit u 8-bit; en GPUs de 8-12 GB solo con cuantizacion agresiva (Q4) y contextos cortos.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con PEFT. Para cargar el adaptador se necesita el base model completo mas el adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (Llama 3.1 8B + QLoRA SciQ/SQuAD) | 8B (base) + LoRA r=32 | 128 000 (base) | llama3.1 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128 000 | llama3.1 | Hugging Face, gated |
| Adaptador hermano e1 (recomendado por el autor) | 8B (base) + LoRA r=32 | 128 000 (base) | llama3.1 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32 000 | Apache 2.0 | Hugging Face |

El adaptador e1 del mismo autor es la alternativa mas directa porque el propio autor lo marca como recomendado al tener la menor perdida de validacion final. Frente al base Llama 3.1 Instruct, este adaptador solo aporta el ajuste especifico en SciQ y SQuAD, con el riesgo de sobreajuste documentado.

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida de validacion: el minimo se alcanza en el paso 500 y la perdida sube hasta el paso 11 160, lo que sugiere sobreajuste y degradacion respecto a checkpoints intermedios.
- Riesgo de alucinacion: al ser un ajuste sobre un modelo de 8B en tareas extractivas, puede generar respuestas plausibles pero incorrectas fuera del dominio SciQ/SQuAD.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base Llama 3.1.
- Limitaciones de idioma: el adaptador se entrena con datasets en ingles (SciQ y SQuAD); no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: hereda la Llama 3.1 Community License, que exige aceptar los terminos de Meta y tiene condiciones de uso comercial y de atribucion; es necesario aceptar la licencia del modelo base antes de descargar los pesos con acceso restringido.
- Caveat de produccion: el repositorio solo contiene el adaptador (0,4 GB); es imprescindible cargar el base model, lo que anade requisitos de VRAM y de acceso gated.
- Se recomienda citar los articulos originales de SciQ y SQuAD al usar este trabajo, segun indica el autor.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ v2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e4
- Adaptador hermano e1 (recomendado): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Adaptador hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Adaptador hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Adaptador hermano e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
