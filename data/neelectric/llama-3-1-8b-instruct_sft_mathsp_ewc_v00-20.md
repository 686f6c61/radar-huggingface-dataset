# Neelectric/Llama-3.1-8B-Instruct_SFT_mathsp_ewc_v00.20

## Resumen

Llama-3.1-8B-Instruct_SFT_mathsp_ewc_v00.20 es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Neelectric en Hugging Face. El modelo parte de la arquitectura transformer densa de Llama 3.1 con 8.030.261.248 parametros y ha sido entrenado con la libreria TRL sobre el dataset Neelectric/OpenR1-Math-220k_all_Llama3_4096toks, una variante del corpus OpenR1-Math-220k preparada con secuencias de 4096 tokens y tokenizacion de Llama 3.

El objetivo declarado es especializar el modelo base en tareas de matematicas y razonamiento paso a paso, siguiendo el paradigma de los modelos Open-R1. El nombre incluye el sufijo "ewc", que sugiere la aplicacion de Elastic Weight Consolidation para mitigar el olvido catastrofico durante el ajuste, aunque la model card no documenta explicitamente este extremo ni los hiperparametros del entrenamiento.

Se trata de un modelo de investigacion con escasa traccion (129 descargas y 0 likes en el momento de la consulta), sin benchmarks publicados ni licencia declarada de forma explicita. Es relevante como ejemplo de pipeline reproducible de SFT con TRL sobre datos matematicos, pero no como opcion lista para produccion sin una evaluacion previa por parte del equipo que lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base; el entrenamiento SFT uso secuencias de 4096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el modelo base admite cuantizaciones estandar de la comunidad: GGUF, AWQ, GPTQ, bitsandbytes) |
| Idiomas soportados | No disponible en la model card; hereda los 8 idiomas oficiales de Llama 3.1 (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | No disponible (la model card solo incluye el campo "licence: license" sin especificar; el modelo base usa Llama 3.1 Community License) |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), RoPE y normalizacion RMSNorm, sin mezcla de expertos. El ajuste no modifica la topologia del modelo base; unicamente actualiza los pesos mediante SFT. El contexto nativo del base es de 131.072 tokens, aunque el dataset de entrenamiento se construyo con ventanas de 4096 tokens, por lo que el modelo no ha sido especificamente adaptado para contextos largos durante este fine-tuning.

El entrenamiento se realizo con TRL 1.1.0.dev0, Transformers 4.57.6, PyTorch 2.9.0, Datasets 5.0.1 y Tokenizers 0.22.2, y el run esta registrado en Weights & Biases. El dataset es una version tokenizada y truncada a 4096 tokens de OpenR1-Math-220k, un corpus de problemas matematicos con cadenas de razonamiento generadas y filtradas. No se documentan el numero de pasos, la tasa de aprendizaje, el numero de epocas ni la composicion exacta del dataset. El sufijo "ewc" del nombre apunta a la posible regularizacion con Elastic Weight Consolidation, pero la model card no lo confirma ni detalla su implementacion.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de Llama 3.1.
- Razonamiento matematico paso a paso, especialidad declarada del ajuste fino.
- Resolucion de problemas aritmeticos y algebraicos de nivel escolar y competitivo, segun el corpus OpenR1-Math.
- Generacion de codigo y explicaciones tecnicas heredadas del modelo base.
- Soporte de tool calling y function calling heredado de Llama 3.1 Instruct (no verificado tras el fine-tuning).
- Capacidad multilingue heredada del base, con especial enfasis en ingles.
- No incluye vision, audio ni modo thinking explicito con etiquetas think; el razonamiento se emite como texto plano dentro de la respuesta.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede descomponer problemas en pasos intermedios y explicar el razonamiento, aprovechando el entrenamiento sobre cadenas de solucion de OpenR1-Math.
- Generacion de datasets sinteticos de matematicas: util para producir pares problema-solucion que alimenten posteriores etapas de RL o evaluaciones internas.
- Prototipado de asistentes de estudio: integrado en una interfaz conversacional, sirve para iterar sobre prompts y plantillas antes de pasar a un modelo mayor.
- Investigacion sobre olvido catastrofico: el sufijo "ewc" lo convierte en un candidato para reproducir experimentos de regularizacion durante SFT y comparar retencion de capacidades generales.
- Evaluacion comparativa de pipelines TRL: sirve como referencia reproducible de un SFT con TRL 1.1 y Transformers 4.57 sobre un dataset publico.
- Generacion de codigo auxiliar en cuadernos y scripts de analisis matematico, con la salvedad de que conviene validar la salida con tests.
- Fine-tuning posterior (RLHF, DPO o GRPO): al estar en safetensors y con la plantilla de Llama 3.1, puede usarse como punto de partida para etapas de preferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, GSM8K, MATH ni HumanEval, y tampoco se aportan curvas de entrenamiento o de validacion mas alla del enlace al run de Weights & Biases.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB de pesos, manejable en GPUs de 12-16 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M o GPTQ/AWQ): en torno a 5-6 GB de pesos, viable en GPUs consumer de 8 GB con contexto moderado.
- GPUs recomendadas: A100 40/80 GB o H100 para inferencia en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto medio; RTX 3090, 4080 o 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores usando cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers con pipeline, vLLM y TGI (el modelo esta etiquetado como text-generation-inference y endpoints_compatible), llama.cpp y Ollama previa conversion a GGUF, y LM Studio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neelectric/Llama-3.1-8B-Instruct_SFT_mathsp_ewc_v00.20 | 8,03 B | 131.072 (base); SFT a 4.096 | Matematicas (SFT sobre OpenR1-Math) | No disponible | Hugging Face, 129 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 131.072 | Instrucciones generales | Llama 3.1 Community License | Hugging Face, ampliamente adoptado |
| Qwen2.5-Math-7B-Instruct | 7,6 B | 4.096 (extensible) | Matematicas y razonamiento | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8,03 B | 131.072 | Razonamiento y matematicas via destilacion | MIT (pesos derivados de Llama) | Hugging Face |

La comparativa se limita a parametros, contexto y licencia porque no hay benchmarks publicados de este ajuste. Frente al base, la unica diferencia documentada es el corpus de SFT; frente a Qwen2.5-Math y DeepSeek-R1-Distill-Llama-8B, la falta de evaluacion publica impide establecer una jerarquia de rendimiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica de mejora sobre el modelo base en GSM8K, MATH u otras pruebas.
- Licencia no declarada de forma explicita: la model card solo indica "licence: license", lo que impide confirmar si se permite uso comercial; al derivar de Llama 3.1, se heredan las restricciones de la Llama 3.1 Community License.
- Riesgo de alucinacion en pasos intermedios de razonamiento matematico: el SFT sobre cadenas generadas no garantiza correccion formal.
- Contexto efectivo limitado por el entrenamiento a 4096 tokens: aunque el base soporte 131.072, el ajuste puede degradar el comportamiento en ventanas largas.
- Dataset de entrenamiento de un unico autor y sin documentacion de filtrado: posible contaminacion o sesgo hacia el estilo de generacion de OpenR1.
- Sin informacion sobre hiperparametros, epocas ni criterios de seleccion de checkpoint, lo que dificulta la reproducibilidad.
- Traccion minima (129 descargas, 0 likes): no hay validacion de la comunidad ni issues reportados.
- El termino "ewc" no esta justificado en la model card; no debe asumirse que la regularizacion se aplico correctamente.
- Idiomas no declarados: el rendimiento fuera del ingles no esta verificado tras el fine-tuning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neelectric/Llama-3.1-8B-Instruct_SFT_mathsp_ewc_v00.20
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Neelectric/OpenR1-Math-220k_all_Llama3_4096toks
- Run de entrenamiento en Weights & Biases: https://wandb.ai/neelectric/open-r1_math/runs/ndkz883n
- Repositorio TRL: https://github.com/huggingface/trl
