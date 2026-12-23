# BrawnyCucumber/adaption_dataset_seed_jsonl

## Resumen

`BrawnyCucumber/adaption_dataset_seed_jsonl` es un adaptador LoRA publicado por el usuario BrawnyCucumber sobre el modelo base `Qwen/Qwen3-4B-Base`, entrenado mediante SFT con la plataforma AutoScientist de Adaption Labs. No es un modelo completo sino un conjunto de pesos de bajo rango (r=16, alpha=32) que se fusionan con el base de 4.000 millones de parametros para especializarlo en un dominio muy concreto: documentacion corporativa y de negocio.

El adaptador se entrena sobre 953 filas adaptadas procedentes de un dataset publicado de 1.400 filas, con una distribucion fuertemente sesgada hacia el ambito corporate-business (77%), seguido de legal (7%) y con presencia marginal de tecnologia, finanzas personales, redaccion, codigo, matematicas y ciencia (1-2% cada uno). El objetivo declarado es mejorar el rendimiento en tareas de cumplimiento y auditoria de contratos, segun los enlaces a los datasets ComplianceLens incluidos en la model card.

Su relevancia es limitada pero ilustrativa: muestra el flujo tipico de adaptacion de un modelo Qwen3-4B con LoRA y precision mixta BF16, con pesos maestros en FP32, y sirve como ejemplo de especializacion vertical de bajo coste. El repositorio ocupa 0,1 GB y tiene 30 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Base |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer causal de 4.000 millones de parametros. El entrenamiento es SFT con LoRA de rango 16 y alpha 32, dropout 0,05, sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se ejecutaron 3 epocas con learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y `train_on_inputs` desactivado. El lote es `max` (batch size dinamico) y se realizaron 5 evaluaciones intermedias.

La precision de entrenamiento es BF16 en modo mixto, pero los pesos entrenables de LoRA se mantienen como pesos maestros en FP32 y se guardan directamente en float32 sin cuantizacion. Los datos de entrenamiento son 953 filas en formato chat, filtradas por la plataforma AutoScientist a partir de un dataset publicado de 1.400 filas. La distribucion por dominio es: corporate-business 77%, legal 7%, how-to 2%, governance 2%, technology 2%, personal-finance 2%, writing-editing-communication 2%, code 1%, math 1%, science 1% y academic-education 1%.

## Capacidades

- Generacion de texto en ingles orientada a contenido corporativo y de negocio.
- Redaccion y reescritura de documentos empresariales, con enfasis en cumplimiento y auditoria de contratos.
- Razonamiento basico y respuesta a preguntas dentro del dominio legal y de governance.
- Soporte de conversaciones multi-turno en formato chat, ya que el entrenamiento usa `data_format: chat`.
- Capacidad residual de codigo, matematicas y ciencia, muy limitada por la proporcion minima de esos dominios en el dataset (1% cada uno).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Auditoria de contratos y revision de clausulas: el adaptador se ha entrenado con un 7% de datos legales y los enlaces apuntan a un dataset ComplianceLens de cumplimiento contractual, por lo que puede asistir en la deteccion de clausulas problematicas en documentos en ingles.
- Generacion de documentacion corporativa interna: politicas, actas, resumenes ejecutivos y comunicados, aprovechando que el 77% del entrenamiento es corporate-business.
- Asistencia en flujos de governance y cumplimiento normativo: respuestas a preguntas frecuentes sobre procedimientos internos, con la cautela de que el 2% de datos de governance es muy escaso.
- Redaccion y edicion de comunicaciones profesionales: correos, memorandos y borradores, apoyandose en el 2% de datos de writing-editing-communication.
- Clasificacion y etiquetado de documentos empresariales en pipelines internos: el modelo puede usarse para preprocesar y categorizar texto antes de pasarlo a un sistema de gestion documental.
- Prototipado de asistentes verticales de bajo coste: al ser un LoRA de 0,1 GB sobre un base de 4B, permite desplegar una variante especializada en una GPU consumer sin reentrenar el modelo completo.
- Fine-tuning iterativo como referencia: sirve como ejemplo reproducible de configuracion AutoScientist para equipos que quieran adaptar Qwen3-4B a otros dominios.

## Benchmarks y rendimiento

La model card solo reporta una metrica de win rate frente al modelo base en el conjunto de test held-out dentro de distribucion:

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 83% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se detallan los resultados del test set de generalizacion por dominio mas amplio, aunque la model card menciona que se evaluo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,1 GB; el modelo base Qwen3-4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion 4-bit alrededor de 2,5-3 GB. No se proporcionan cifras oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con el base en BF16; RTX 4090 o RTX 3090 para inferencia local en BF16; RTX 3060 12 GB o superiores si se cuantiza el base a 4-bit.
- Cabe en GPU consumer: si, con el base cuantizado a 4-bit o 8-bit; en BF16 cabe en GPUs de 12 GB o mas con margen ajustado.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `merge_and_unload()` para fusionar el LoRA y acelerar la inferencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque al fusionarse en el base deberia ser compatible con los formatos que soporte Qwen3-4B-Base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrawnyCucumber/adaption_dataset_seed_jsonl (LoRA sobre Qwen3-4B-Base) | 4B (base) + LoRA r=16 | No disponible | Win rate 83% vs base en corporate-business | other | Hugging Face, 30 descargas |
| Qwen/Qwen3-4B-Base | 4B | No disponible en esta ficha | Referencia base | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen3-4B | 4B (base) + LoRA | Depende del base | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas. La unica referencia solida es el win rate del 83% frente al propio modelo base en el dominio corporate-business.

## Limitaciones y advertencias

- Sesgo de dominio severo: el 77% del entrenamiento es corporate-business y el 7% legal; el resto de dominios tiene entre 1% y 2%, por lo que el rendimiento fuera de ese ambito sera debil.
- Dataset pequeno: 953 filas de entrenamiento, lo que aumenta el riesgo de sobreajuste y de alucinacion en consultas fuera de distribucion.
- Solo ingles: la model card declara `language: en`; no hay evidencia de capacidades multilingues.
- Licencia `other`: no se especifican los terminos exactos, por lo que el uso comercial requiere revisar la licencia del modelo base Qwen3-4B-Base y la del adaptador antes de desplegar.
- No es un modelo autonomo: requiere cargar el base Qwen3-4B-Base y fusionar el adaptador; el repositorio por si solo no es ejecutable.
- Sin benchmarks estandar publicados: no hay datos de MMLU, HumanEval ni GSM8K, lo que impide comparar de forma objetiva con otros modelos.
- Riesgo de alucinacion en tareas legales y de cumplimiento: el modelo no es un asesor legal y sus salidas deben revisarse por profesionales.
- El autor no documenta evaluaciones de seguridad, sesgos ni robustez frente a prompts adversarios.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/BrawnyCucumber/adaption_dataset_seed_jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset en Hugging Face: https://huggingface.co/datasets/BrawnyCucumber/ComplianceLens-contract-compliance-audit-dataset
- Dataset en Kaggle: https://www.kaggle.com/datasets/prabhakarpalthawath/compliancelens-dataset
- Modelo en Kaggle: https://www.kaggle.com/models/prabhakarpalthawath/compliancelens-qwen3-4b-lora
- Plataforma Adaption: https://adaptionlabs.ai
