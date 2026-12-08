# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3

## Resumen

Llama-3.1-8B-Instruct-SciQ-QLoRA-e3 es un adaptador PEFT (QLoRA) entrenado sobre el modelo base meta-llama/Llama-3.1-8B-Instruct por el usuario ahmedelgebaly. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango (LoRA) que debe cargarse junto al modelo base gated de Meta para poder utilizarse. El objetivo declarado es el ajuste fino para generacion de respuestas de tipo pregunta-respuesta cientifica sobre el dataset ahmedelgebaly/SciQ_Alpaca, derivado de SciQ y formateado en estilo Alpaca (instruction/input/output).

El adaptador forma parte de un barrido de epocas (epoch sweep) con cinco variantes hermanas (e1 a e5), de las cuales el propio autor recomienda la e2 por presentar la menor perdida de validacion. Esta ficha cubre la e3, que reporta una val loss de 0,9386 y una perplejidad de validacion de 2,5565 tras 780 pasos de entrenamiento.

Por su naturaleza de adaptador QLoRA de 0,2 GB, su relevancia practica es acotada: sirve como ejemplo reproducible de fine-tuning con Axolotl y PEFT sobre Llama 3.1, y como artefacto de investigacion para estudiar el efecto del numero de epocas en una tarea concreta de QA cientifico. No incorpora arquitectura propia ni amplia capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Llama 3.1 8B Instruct) |
| Parametros totales | No disponible (adaptador LoRA r=16; el modelo base tiene 8.030 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el modelo base soporta 128.000 tokens |
| Tipos de cuantizacion | Entrenado en QLoRA 4-bit NF4; el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones GGUF/AWQ/GPTQ de terceros |
| Idiomas soportados | No disponible (heredados del modelo base, predominantemente ingles) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: el modelo base Llama 3.1 8B Instruct se cuantiza a 4 bits en formato NF4 y se congelan sus pesos, mientras se entrenan matrices de bajo rango con r=16, alpha=32 y dropout de 0,05. El entrenamiento se realizo con Axolotl y PEFT durante 3 epocas, 780 pasos, longitud de secuencia de 512 tokens, learning rate de 2e-4 con schedule coseno y batch efectivo de 16. El dataset es ahmedelgebaly/SciQ_Alpaca, en formato Alpaca con campos instruction, input y output, orientado a preguntas de ciencia.

No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El escenario de entrenamiento se etiqueta como "AAST Scenario3.1" y el adaptador pertenece a una coleccion de ablacion por epocas. La innovacion tecnica es minima: se trata de un fine-tuning estandar con QLoRA, sin decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades

- Generacion de texto y respuesta a preguntas de tematica cientifica en formato instruction/input/output.
- Razonamiento basico y explicaciones de conceptos de ciencia, heredados del modelo base y reforzados por el dataset SciQ.
- Conversacion multi-turno (capacidad del modelo base Llama 3.1 Instruct, no especifica del adaptador).
- Generacion de codigo y matematicas (capacidad del modelo base, no evaluada en el adaptador).
- Soporte de tool calling y function calling (heredado del modelo base Llama 3.1 Instruct).
- Capacidades multilingues (heredadas del modelo base; el adaptador no documenta idiomas adicionales).
- No se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Respuesta a preguntas de ciencia en entornos educativos: el adaptador esta ajustado sobre SciQ_Alpaca, por lo que puede generar respuestas concisas a preguntas de fisica, quimica o biologia en formato instruccion, util para asistentes de estudio.
- Generacion de material de evaluacion: a partir de un enunciado de ciencia, el modelo puede producir respuestas de referencia en formato Alpaca, aprovechable para crear bancos de preguntas.
- Prototipado de asistentes de divulgacion cientifica: al cargarse sobre Llama 3.1 8B Instruct, mantiene la conversacion multi-turno del base y anade sesgo hacia respuestas cientificas.
- Experimentacion academica con QLoRA: sirve como artefacto reproducible para estudiar el efecto del numero de epocas en una tarea de QA, comparando con las variantes e1, e2, e4 y e5.
- Base para fine-tuning posterior: al ser un adaptador PEFT, puede combinarse o continuar entrenandose con otros datasets sin reentrenar el modelo completo.
- Despliegue ligero en pipelines de investigacion: el adaptador ocupa 0,2 GB y se carga sobre el base, lo que facilita su integracion en entornos de experimentacion con transformers y PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Val loss | 0,9386 |
| Val PPL | 2,5565 |
| Pasos de entrenamiento | 780 |
| Epocas | 3 |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB; requiere cargar el modelo base Llama 3.1 8B Instruct, que en precision completa (bf16) necesita aproximadamente 16 GB de VRAM.
- En cuantizacion 4-bit (NF4, como en el entrenamiento) el modelo base ocupa en torno a 5-6 GB de VRAM, por lo que cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090.
- Para inferencia en bf16 se recomiendan A100 40 GB, H100 o RTX 4090 24 GB.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor); el adaptador puede fusionarse con el base y exportarse a GGUF para llama.cpp u Ollama, o servirse con vLLM o TGI tras la fusion.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-SciQ-QLoRA-e3 | Adaptador sobre 8B | No disponible (base: 128k) | Adaptador QLoRA | Llama 3.1 Community | Hugging Face (37 descargas) |
| Llama-3.1-8B-Instruct-SciQ-QLoRA-e2 | Adaptador sobre 8B | No disponible (base: 128k) | Adaptador QLoRA | Llama 3.1 Community | Hugging Face (recomendado por el autor) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo completo | Llama 3.1 Community | Hugging Face (gated) |
| Mistral-7B-Instruct-v0.3 | 7B | 32k | Modelo completo | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el modelo base gated de Meta no puede utilizarse, y es necesario aceptar la licencia de Llama 3.1 en Hugging Face.
- El entrenamiento se limita a 3 epocas y 780 pasos con secuencias de 512 tokens, lo que puede provocar sobreajuste al dataset SciQ_Alpaca y degradar capacidades generales del base.
- El autor recomienda la variante e2 (menor val loss) frente a esta e3, lo que sugiere que e3 no es la mejor opcion del barrido.
- Riesgo de alucinacion en preguntas cientificas fuera de la distribucion del dataset de entrenamiento.
- No se documentan sesgos especificos ni evaluaciones de seguridad del adaptador.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligacion de cumplir la politica de uso aceptable de Meta.
- No se documentan idiomas soportados por el adaptador; el comportamiento multilingue depende del modelo base.
- El repositorio tiene un volumen muy bajo de descargas (37) y ningun like, por lo que no cuenta con validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3
- Dataset: https://huggingface.co/datasets/ahmedelgebaly/SciQ_Alpaca
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante e1: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e1
- Variante e2 (recomendada): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e2
- Variante e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e4
- Variante e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
