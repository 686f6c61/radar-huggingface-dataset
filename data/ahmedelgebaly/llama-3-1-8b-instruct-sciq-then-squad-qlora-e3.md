# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3

## Resumen

Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3 es un adaptador PEFT/QLoRA desarrollado por el usuario ahmedelgebaly sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Se trata de un ajuste fino especializado en tareas de respuesta a preguntas (question answering), entrenado en dos fases secuenciales: primero sobre el conjunto de datos cientifico SciQ y despues sobre SQuAD, partiendo de un adaptador SciQ previo. El resultado es un adaptador de bajo rango que modifica el comportamiento del modelo base para mejorar su desempeno en QA extractivo y de conocimiento cientifico, sin necesidad de reentrenar los 8.000 millones de parametros completos.

El modelo se enmarca en un escenario academico denominado "AAST Scenario 3.2" y forma parte de una coleccion de adaptadores con distintos numeros de epocas. Este checkpoint concreto corresponde a la tercera epoca de la segunda etapa de entrenamiento. Su relevancia es limitada fuera del contexto academico: se trata de un experimento de investigacion con cero descargas y sin benchmarks publicados, pero resulta util como ejemplo de la tecnica de entrenamiento secuencial con QLoRA y de la reutilizacion de adaptadores previos mediante `lora_model_dir`.

Al ser un adaptador y no un modelo completo, su tamano es reducido (0,2 GB en el repositorio) y requiere cargar el modelo base Llama-3.1-8B-Instruct para funcionar. La licencia heredada es la Llama 3.1 Community License, con las restricciones habituales de Meta para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Llama 3.1 8B Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 8.030 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; el modelo base soporta hasta 128.000 tokens |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; el adaptador se puede fusionar con el base en otros formatos |
| Idiomas soportados | No disponibles (heredados del modelo base, principalmente ingles) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA, una tecnica que cuantiza el modelo base a 4 bits en formato NF4 y entrena solo matrices de bajo rango (LoRA) inyectadas en las capas del transformer. Los hiperparametros concretos son rango r=16, alpha=32 y dropout 0,05. El entrenamiento se realizo con Axolotl 0.17.0.dev0 y PEFT 0.19.1, con una longitud de secuencia de 512 tokens, learning rate 2e-4 con scheduler coseno, batch efectivo de 16 y un total de 8.370 pasos distribuidos en 3 epocas de la segunda etapa.

La innovacion metodologica principal es el entrenamiento secuencial por etapas: el adaptador parte del checkpoint SciQ previo (ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3) y se continua entrenando sobre un fichero combinado SciQ + SQuAD (`seq_sciq_then_squad.jsonl`) en formato Alpaca. La validacion se realiza sobre el split de validacion de SQuAD v1. El autor advierte que la perdida de validacion minima se alcanza en el paso 1.500 (0,9530) y aumenta despues, por lo que el checkpoint final no es el de menor perdida; la perdida de validacion final es 1,1639 y la perplejidad final 3,2023. El adaptador hermano con 2 epocas se marca como recomendado por tener la menor perdida final.

## Capacidades

- Generacion de texto y respuesta a preguntas: hereda las capacidades del Llama-3.1-8B-Instruct y las especializa en QA extractivo (SQuAD) y QA de conocimiento cientifico (SciQ).
- Razonamiento basico y comprension lectora: entrenado para localizar y extraer respuestas dentro de un contexto de pasaje.
- Conversacion multi-turno: mantiene el formato instruct del modelo base.
- Soporte de tool calling y function calling: heredado del modelo base Llama 3.1 Instruct (no verificado especificamente en este adaptador).
- Capacidades multilingues: no documentadas para el adaptador; el modelo base tiene cobertura multilingue limitada, centrada en ingles.
- Capacidades especiales: no se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Respuesta a preguntas sobre documentacion cientifica: el adaptador se entreno sobre SciQ, por lo que puede responder preguntas de fisica, quimica o biologia a partir de un pasaje de contexto, util en asistentes de divulgacion o educacion.
- Extraccion de respuestas en pipelines de lectura comprensiva: integrado en un sistema de QA extractivo que recibe un documento y una pregunta y devuelve el fragmento relevante, aprovechando el entrenamiento sobre SQuAD.
- Prototipado academico de tecnicas QLoRA: sirve como referencia reproducible para estudiar el efecto del entrenamiento secuencial y del numero de epocas en adaptadores de bajo rango.
- Asistente de soporte documental interno: cargando el adaptador sobre el modelo base, se puede desplegar un bot que responda preguntas sobre manuales tecnicos, aunque requeriria validacion adicional.
- Investigacion sobre olvido catastrofico: al partir de un adaptador SciQ y continuar con SQuAD, es un caso de estudio para medir la retencion de conocimiento entre etapas.
- Generacion de pares pregunta-respuesta para aumento de datos: el modelo puede producir preguntas y respuestas sobre textos cientificos para ampliar datasets de entrenamiento.
- Base para experimentos de evaluacion de adaptadores: util en entornos docentes donde se comparan checkpoints de distintas epocas sobre el mismo conjunto de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD val) | 1,1639 |
| Perplejidad de validacion final | 3,2023 |
| Perdida de validacion minima | 0,9530 (paso 1.500) |
| Pasos de entrenamiento | 8.370 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K, Exact Match ni F1 sobre SQuAD, por lo que no es posible comparar su rendimiento real con otros modelos.

## Requisitos de hardware

- VRAM para inferencia: el adaptador en si ocupa muy poco (0,2 GB), pero requiere cargar el modelo base Llama-3.1-8B-Instruct. En FP16 son aproximadamente 16 GB de VRAM; en cuantizacion 4-bit (GGUF o bitsandbytes) baja a unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizacion 8-bit o 4-bit.
- GPU de consumo: cabe en tarjetas consumer de 8 GB o mas si se usa cuantizacion 4-bit, aunque el adaptador debe fusionarse o cargarse con PEFT sobre el base cuantizado.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor), vLLM o TGI tras fusionar el adaptador con el base, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA e3) | Adaptador sobre 8B | No especificado | Llama 3.1 Community | Hugging Face (0 descargas) |
| ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2 | Adaptador sobre 8B | No especificado | Llama 3.1 Community | Hugging Face (recomendado por el autor) |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8.030 M | 128.000 tokens | Llama 3.1 Community | Hugging Face (gated) |
| Adaptadores QA especializados de la comunidad | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida de validacion: la perdida minima se alcanza en el paso 1.500 y aumenta despues, lo que sugiere sobreajuste en las ultimas epocas.
- El autor recomienda el adaptador hermano de 2 epocas por tener menor perdida final, por lo que este checkpoint e3 es probablemente suboptimo.
- No hay benchmarks publicados ni evaluacion independiente; el rendimiento real en produccion es desconocido.
- El adaptador esta especializado en QA extractivo y cientifico; puede degradar otras capacidades del modelo base, como generacion creativa o codigo.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.1, no evaluados en este adaptador.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el entrenamiento en QA extractivo no elimina la posibilidad de inventar respuestas fuera del contexto.
- Idiomas: no documentados; el modelo base esta orientado principalmente al ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia: la Llama 3.1 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion y politicas de uso aceptable); es necesario aceptar la licencia de Meta sobre el modelo base antes de descargar los pesos.
- El repositorio tiene cero descargas y cero likes, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-03) es futura respecto a la redaccion habitual de fichas, lo que conviene verificar.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3
- Adaptador padre (SciQ QLoRA e3): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3
- Adaptador hermano recomendado (e2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2
- Adaptador hermano (e4): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4
- Adaptador hermano (e5): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Framework Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- Libreria PEFT: https://github.com/huggingface/peft
