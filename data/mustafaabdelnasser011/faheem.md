# mustafaabdelnasser011/faheem

## Resumen

Faheem v4.2 (فهيم) es un ajuste fino (fine-tune) del modelo Qwen3-4B de Alibaba Cloud, desarrollado por el usuario independiente mustafaabdelnasser011 como un proyecto personal entrenado en GPUs gratuitas de Kaggle. El modelo está orientado a tareas de asistencia conversacional bilingüe en inglés y árabe estándar moderno, con capacidades adicionales para código sencillo, resúmenes cortos, traducción y generación de JSON para llamadas a herramientas (tool calls).

La relevancia de este modelo es acotada y honesta: no pretende competir con modelos de última generación, sino ofrecer un asistente pequeño (4.022 millones de parámetros) que quepa en hardware modesto y que pueda ejecutarse en local mediante GGUF cuantizado en Q4_K_M, con un peso de aproximadamente 2,5 GB. Emplea la arquitectura transformer de Qwen3-4B, sobre la que se aplicó un QLoRA, se fusionaron los pesos y se convirtió el resultado a formato GGUF.

El modelo se distribuye bajo licencia Apache-2.0 heredada de Qwen3-4B y se publica principalmente como un archivo GGUF listo para usar con llama.cpp u Ollama. Su punto fuerte declarado es la honestidad (reconoce no saber la fecha actual) y el manejo de inglés, Python, SQL y JSON de herramientas; su punto débil es la precisión factual en árabe.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parámetros totales | 4.022.468.096 (~4,02 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | árabe (estándar moderno) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `faheem-v42-q4_k_m.gguf`, ~2,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4.022 millones de parámetros, sobre el que se aplicó un ajuste fino con QLoRA (cuantización de bajo rango) y posteriormente se fusionaron los adaptadores y se convirtió el resultado a GGUF Q4_K_M. El entrenamiento se realizó en dos GPUs T4 gratuitas de Kaggle durante 611 pasos, con un tiempo total de aproximadamente 2 horas y 49 minutos, un máximo de 640 tokens por fila y una pérdida final de entre 0,63 y 0,67. El límite de tamaño del conjunto de datos vino impuesto por la sesión gratuita de GPU.

El conjunto de entrenamiento consta de 9.780 filas: 9.176 filas destiladas (prompts de OpenAssistant oasst2, Aya Dataset, GSM8K y prompts autogenerados, con respuestas escritas por Qwen3-8B y filtradas por idioma, longitud, caracteres extraños, repetición y truncamiento, eliminando 131 filas), 460 filas escritas a mano sobre honestidad y 144 filas escritas a mano sobre identidad. No se usaron salidas de GPT, Gemini ni Llama, y se excluyeron datasets con licencias poco claras (Dolly, smoltalk, OpenHermes, glaive, CIDAR, self-oss-instruct). Los datos de entrenamiento no se publican.

## Capacidades

- Generación de texto conversacional en inglés y árabe estándar moderno.
- Razonamiento básico y matemáticas sencillas (por ejemplo, 17 × 23 = 391, verificado en la evaluación manual).
- Generación de código simple en Python y SQL.
- Generación de JSON para llamadas a herramientas (tool calling / function calling).
- Traducción bidireccional inglés-árabe.
- Resúmenes cortos de texto.
- Respuestas de identidad consistentes (se identifica como Faheem).
- Comportamiento honesto ante preguntas sobre información que no puede conocer (por ejemplo, la fecha actual).
- No dispone de modo de razonamiento extendido operativo: el prompt debe construirse con un bloque think vacío y se recomienda eliminar cualquier contenido de etiquetas think de la salida.
- No se declaran capacidades de visión, audio ni agentes multi-paso.

## Casos de uso

- Asistente conversacional local bilingüe: el modelo puede gestionar conversaciones multi-turno en inglés y árabe estándar moderno, adecuado para prototipos de atención al cliente o asistentes personales que deban ejecutarse en hardware sin GPU dedicada.
- Generación de código en entornos educativos: útil para producir fragmentos de Python y consultas SQL sencillas en entornos de aprendizaje, donde la latencia no es crítica y el coste de infraestructura es mínimo.
- Traducción inglés-árabe en flujos de documentación: puede emplearse para traducciones rápidas de textos cortos o resúmenes, con revisión humana posterior dada su debilidad en precisión factual.
- Generación de JSON para integración con APIs: su capacidad de tool calling permite construir prototipos de agentes que invoquen funciones externas mediante JSON estructurado.
- Resumen de textos breves: adecuado para condensar correos, mensajes o notas en inglés o árabe, con salidas concisas.
- Despliegue en dispositivos móviles o de bajos recursos: al ocupar unos 2,5 GB en Q4_K_M y requerir unos 3 GB de almacenamiento libre, puede ejecutarse en teléfonos de 8 GB de RAM, aunque con velocidades de pocos tokens por segundo.
- Prototipado rápido de asistentes con identidad propia: las 144 filas de identidad permiten que el modelo responda de forma consistente como "Faheem" en demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor realizó una comprobación manual de 30 prompts (árabe, inglés, código, matemáticas, SQL, JSON de herramientas, traducción y resúmenes), con aproximadamente 24 de 30 respuestas correctas o buenas. Esta comprobación no constituye un benchmark estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q4_K_M ocupa aproximadamente 2,5 GB, por lo que se necesita al menos esa cantidad de memoria más overhead del runtime.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizó en GPUs T4 (16 GB) de Kaggle.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050), aunque no se confirma oficialmente.
- En teléfonos de 8 GB de RAM: funciona con velocidades de pocos tokens por segundo y requiere unos 3 GB de almacenamiento libre.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF); compatible con endpoints según los tags del repositorio.
- Latencia y throughput estimados: no disponibles más allá de la indicación cualitativa de "pocos tokens por segundo" en teléfonos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Faheem v4.2 | ~4,02 B | no disponible | ar, en | Apache-2.0 | GGUF Q4_K_M |
| Qwen3-4B (base) | ~4,02 B | no disponible | multilingüe | Apache-2.0 | safetensors, GGUF |
| Qwen3-8B (profesor de destilación) | ~8 B | no disponible | multilingüe | Apache-2.0 | safetensors, GGUF |

La comparación directa con alternativas específicas para árabe e inglés no está disponible en la información proporcionada. Frente a su modelo base Qwen3-4B, Faheem añade especialización en árabe estándar moderno, identidad propia y formato de tool calling, a costa de un ajuste fino limitado (611 pasos) y una evaluación manual reducida.

## Limitaciones y advertencias

- Puede afirmar hechos incorrectos con seguridad, especialmente en árabe: confundió la capital de Australia ("كانتابرا" en lugar de كانبرا) y dio una respuesta históricamente distorsionada sobre las causas de la Primera Guerra Mundial.
- En una respuesta de receta (té con menta) confundió el tomillo con el café.
- Apareció un carácter chino suelto en 1 de 30 respuestas.
- Una sugerencia de regalo incluyó un emparejamiento de libros inventado y un tono romántico inadecuado.
- El dialecto egipcio es débil; las respuestas tienden a volver al árabe estándar moderno.
- No apto para asesoramiento médico, legal o financiero.
- Entrenamiento limitado por la sesión gratuita de GPU (611 pasos, máximo 640 tokens por fila), lo que restringe la calidad y cobertura.
- La evaluación es una comprobación manual de 30 prompts, no un benchmark estandarizado.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de copyright de Alibaba Cloud y las atribuciones de los datasets (Open-Assistant, Cohere Labs, OpenAI).
- El prompt debe construirse manualmente con ChatML y un bloque think vacío; no se debe usar la plantilla integrada salvo que el razonamiento esté desactivado, y hay que eliminar cualquier contenido de etiquetas think de la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mustafaabdelnasser011/faheem
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Aya Dataset (Cohere Labs): https://huggingface.co/datasets/CohereLabs/aya_dataset
- GSM8K (OpenAI): https://huggingface.co/datasets/openai/gsm8k
