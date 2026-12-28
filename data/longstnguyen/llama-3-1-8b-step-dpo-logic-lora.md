# longstnguyen/Llama-3.1-8B-step-dpo-logic-lora

## Resumen

Llama-3.1-8B-step-dpo-logic-lora es un conjunto de adaptadores LoRA de investigación entrenados sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. El proyecto, publicado por el usuario longstnguyen, explora el aprendizaje de preferencias a nivel de paso (step-level preference learning) aplicado al razonamiento lógico deductivo, utilizando preguntas del conjunto ProofWriter. Los adaptadores se entrenaron con objetivos de preferencia tanto a nivel de solución completa como a nivel de paso individual, cubriendo variantes como DPO, Step-DPO, IPO, SimPO y varios controles experimentales.

El repositorio no contiene pesos completos, sino múltiples subcarpetas con adaptadores PEFT (rango 16, alpha 32) y sus ficheros train_args.json correspondientes. Cada subcarpeta representa un conjunto de pares elegido/rechazado distinto: desde soluciones enteras correctas frente a incorrectas (Outcome) hasta pares de pasos concretos (StepDPO, CqStep) o controles de copia de premisas. El tamaño total del repositorio es de 2,5 GB.

Es relevante como material de investigación reproducible sobre optimización de preferencias paso a paso en dominios estrechos de razonamiento, pero el propio autor advierte de que se trata de trabajo en curso y de que los adaptadores están especializados en un único formato de salida (pasos numerados con fuentes citadas) y un dominio muy acotado. No son asistentes generales ni modelos listos para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), con adaptadores LoRA (PEFT) de rango 16 y alpha 32 sobre el modelo base |
| Parametros totales | 8 030 millones en el modelo base; los adaptadores LoRA añaden un número no especificado de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 soporta hasta 131 072 tokens, pero el autor no lo especifica para los adaptadores) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores se construyen sobre meta-llama/Llama-3.1-8B-Instruct (revisión 0e9e39f249a16976918f6564b8830bc894c89659), un transformer decoder-only de 8 000 millones de parámetros con arquitectura Llama. Los adaptadores LoRA tienen rango 16 y alpha 32, y se organizan en carpetas con el patrón `<modelo>/<conjunto de entrenamiento>lr1_s<semilla>`, donde `lr1` indica una tasa de aprendizaje de 1e-5. Cada carpeta incluye el adaptador y un fichero train_args.json con la configuración completa de entrenamiento.

El entrenamiento utiliza aprendizaje de preferencias con pares elegido/rechazado sobre preguntas de razonamiento deductivo de ProofWriter. Las variantes incluyen objetivos a nivel de solución completa (Outcome: solución correcta frente a respuesta final incorrecta; A3 y A3186: todos los pasos válidos frente a no válidos), pares a nivel de paso al estilo Step-DPO (StepDPO), conjuntos con 188 y 308 pares (CqStep, CqLStep), pares donde los pasos elegidos son utilizados por la conclusión (CqUsed, CqLUsed), pares donde los pasos elegidos no copian una premisa (CqNoCopy, CqLNoCopy), controles con cambio controlado del lado elegido (Mcopy, Minfer, Mcopy2, Minfer2) y otros objetivos como StepIPO, StepSimPO, StepDPOP, StepLDDPO, SCDPO, StepStrict y StepRand. También hay conjuntos posteriores denominados Nd... y All... con identificadores de token exactos de las soluciones generadas.

## Capacidades

- Razonamiento lógico deductivo sobre preguntas de ProofWriter, generando cadenas de razonamiento con pasos numerados y fuentes citadas.
- Aprendizaje de preferencias a nivel de paso y a nivel de solución completa, con múltiples objetivos de optimización (DPO, Step-DPO, IPO, SimPO, entre otros).
- Formato de salida específico: pasos de razonamiento numerados con citas de fuentes.
- Experimentación controlada con pares de preferencia (controles de copia de premisas, inferencia y cambios controlados del lado elegido).
- No dispone de capacidades de visión, audio, tool calling ni agentes declaradas en la información proporcionada.
- Capacidades multilingües: no disponibles; los adaptadores se entrenaron para un dominio y formato concretos.

## Casos de uso

- Investigación en optimización de preferencias paso a paso: utilizar las distintas carpetas de adaptadores para comparar objetivos (DPO, Step-DPO, IPO, SimPO) y conjuntos de pares sobre la misma tarea de razonamiento deductivo, reproduciendo los experimentos con los train_args.json incluidos.
- Estudio de formatos de cadena de razonamiento: evaluar cómo los adaptadores condicionan la generación de pasos numerados con citas de fuentes, útil para analizar la fidelidad de las cadenas de razonamiento.
- Análisis de controles experimentales: las variantes Mcopy, Minfer, CqNoCopy y CqUsed permiten estudiar si el modelo aprende a usar las premisas y a evitar copiarlas, un caso concreto de evaluación de sesgos en pares de preferencia.
- Línea base para experimentos de alineación en dominios estrechos: servir como referencia frente a nuevos adaptadores LoRA entrenados con objetivos de preferencia alternativos sobre ProofWriter.
- Docencia y formación en PEFT: el repositorio es un ejemplo práctico de carga de adaptadores con PeftModel y de organización de experimentos por semilla y conjunto de entrenamiento.
- Evaluación de generalización fuera de dominio: probar los adaptadores en preguntas lógicas distintas de ProofWriter para medir cuánto se degrada el formato aprendido, dado que el autor advierte de que están entrenados para un único formato y dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los resultados se añadirán cuando sean finales.

## Requisitos de hardware

- El modelo base es Llama-3.1-8B-Instruct; los adaptadores LoRA no añaden requisitos significativos de VRAM frente al modelo base.
- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB para los pesos del modelo base de 8 000 millones de parámetros, más activaciones y caché KV; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones generales para un modelo de 8B, no publicadas por el autor).
- GPU recomendadas: A100, H100 o similares para despliegue de producción; una RTX 4090 (24 GB) puede ejecutar el modelo base en bfloat16 con margen ajustado y en cuantización sin problemas.
- Cabe en GPU de consumo como la RTX 3090 o la RTX 4090 en cuantización de 8 o 4 bits; en GPUs con menos VRAM requeriría cuantización agresiva o descarga de capas a CPU.
- Opciones de despliegue: carga con transformers y peft (PeftModel.from_pretrained con el subfolder correspondiente); el autor no menciona vLLM, llama.cpp, Ollama ni TGI. Para opciones cuantizadas habría que fusionar los adaptadores con el modelo base y convertir el resultado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-step-dpo-logic-lora | 8B (base) + LoRA r16 | No disponible | Adaptadores LoRA para razonamiento deductivo con preferencias a nivel de paso | Llama 3.1 Community License | Hugging Face (longstnguyen) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131 072 tokens (modelo base) | Modelo instructivo generalista | Llama 3.1 Community License | Hugging Face (Meta) |
| Adaptadores LoRA de step-level DPO generalistas | No disponible | No disponible | Preferencias paso a paso en dominios generales | Variable | No disponible |

La comparativa con alternativas concretas de la misma tarea no está disponible en la información proporcionada; la única referencia fiable es el modelo base sobre el que se construyen los adaptadores.

## Limitaciones y advertencias

- Los adaptadores fueron entrenados para un único formato de salida (pasos numerados con fuentes citadas) y un único dominio estrecho (razonamiento deductivo de ProofWriter); el autor los califica de material de investigación, no de asistentes generales.
- Es un proyecto en curso: los resultados experimentales no estaban finalizados en el momento de la publicación.
- Riesgo de alucinación en el formato de citas: el modelo puede generar referencia a "fuentes" dentro de la cadena de razonamiento que no se correspondan con las premisas reales; debe verificarse la fidelidad de los pasos.
- Idiomas soportados no disponibles; el dominio ProofWriter es de inglés, por lo que el uso en castellano no está garantizado.
- Sesgos conocidos no documentados por el autor.
- Licencia Llama 3.1 Community License: el uso comercial está permitido bajo los términos de la licencia y la Acceptable Use Policy de Meta, con los requisitos de atribución correspondientes.
- No apto para producción sin evaluación previa: el repositorio no incluye benchmarks, no especifica el número de parámetros entrenables de los adaptadores y no documenta el tipo de cuantización.
- El directorio contiene muchas subcarpetas con adaptadores distintos; es imprescindible seleccionar el subfolder correcto al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/longstnguyen/Llama-3.1-8B-step-dpo-logic-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
