# jatin5432/adaption_clinical_lab_handover_v2_csv

## Resumen

`adaption_clinical_lab_handover_v2_csv` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `meta-llama/Llama-4-Scout-17B-16E-Instruct`, un transformer de tipo Mixture-of-Experts (MoE) de Meta con 17.000 millones de parametros totales y 16 expertos. El adaptador lo publica el usuario `jatin5432` y se ha generado con la herramienta AutoScientist de Adaption Labs, orientada a automatizar el ajuste fino de modelos abiertos sobre datasets concretos.

El adaptador esta especializado en el dominio clinico: se ha entrenado sobre 5.128 filas de datos en formato chat procedentes del dataset `clinical_lab_handover_v2.csv`, con una distribucion de dominio 100 % medica. Su proposito declarado es mejorar el comportamiento del modelo base en tareas de traspaso de informacion de laboratorio clinico (handover), es decir, la comunicacion estructurada de resultados analiticos entre profesionales sanitarios.

Es relevante porque demuestra el patron actual de adaptacion barata de modelos grandes mediante LoRA sobre un modelo MoE abierto, con un unico adaptador de 0,9 GB que se puede fusionar en los pesos base para inferencia. Sin embargo, se trata de un artefacto experimental con cero descargas, sin pipeline declarado, sin paper y con evaluacion limitada a una unica win rate del 88 % frente al modelo base en el dominio medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Llama 4 Scout |
| Parametros totales | 17B en el modelo base (adaptador LoRA de 0,9 GB) |
| Parametros activos | 17B de los cuales 16 expertos; activacion MoE segun Llama 4 Scout (no disponible el detalle exacto) |
| Longitud de contexto | no disponible (heredada del modelo base Llama 4 Scout) |
| Tipos de cuantizacion | 4-bit con bitsandbytes (segun tags); el adaptador en si es safetensors de precision completa |
| Idiomas soportados | ingles (en) |
| Licencia | other (licencia del modelo base Llama 4, sujeta a los terminos de Meta) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-4-Scout-17B-16E-Instruct`, un modelo MoE de Meta con 17.000 millones de parametros y 16 expertos. El entrenamiento es SFT (supervised fine-tuning) en formato chat, con LoRA de rango 64, alpha 128, dropout 0,05 y modulos entrenables que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, ademas de las proyecciones `gate_proj`, `up_proj` y `down_proj` tanto del experto compartido (`shared_expert`) como del feed-forward. El optimizador usa learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup del 5 %, weight decay 0,05 y max grad norm 1, durante 7 epochs y con 5 evaluaciones intermedias.

El dataset de entrenamiento consta de 5.128 filas adaptadas, con distribucion 100 % medica y 0 % en writing-editing-communication, lo que confina el adaptador estrictamente al dominio clinico. No se documenta el numero de tokens totales, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO adicionales. La innovacion tecnica destacable es el uso de AutoScientist de Adaption Labs para automatizar la seleccion de hiperparametros y el proceso de SFT, no una innovacion arquitectonica propia.

## Capacidades

- Generacion de texto especializada en dominio clinico, en particular en traspaso de informacion de laboratorio (handover) entre profesionales.
- Razonamiento y respuesta conversacional multi-turno heredados del modelo base Llama 4 Scout.
- Capacidad de seguir instrucciones en formato chat (data_format: chat).
- Soporte de tool calling y function calling heredado del modelo base Instruct (no validado especificamente en este adaptador).
- Capacidades multilingues limitadas: el adaptador declara solo ingles, aunque el modelo base soporta mas idiomas.
- Capacidades de codigo y matematicas del modelo base, no reforzadas por este adaptador.
- No se documenta thinking mode, vision ni audio en el adaptador.

## Casos de uso

- Resumen de traspaso de laboratorio clinico: el adaptador puede tomar registros de analiticas y generar un resumen estructurado de handover entre turnos de enfermeria o laboratorio, aprovechando el entrenamiento sobre el dataset especifico de handover.
- Asistencia a la redaccion de informes de resultados analiticos: dado un conjunto de valores de laboratorio, el modelo puede redactar un borrador de informe con lenguaje clinico consistente, gracias al ajuste sobre datos medicos.
- Extraccion y normalizacion de datos de laboratorio: convertir notas libres de laboratorio en campos estructurados (analito, valor, unidad, rango de referencia) usando el modelo como extractor con formato chat.
- Soporte a la conciliacion de medicacion y pruebas: el modelo puede ayudar a correlacionar resultados de laboratorio con observaciones clinicas en un contexto de traspaso de turno.
- Generacion de preguntas de seguimiento clinico: a partir de un handover, producir preguntas de verificacion para el profesional entrante, aprovechando el formato conversacional del modelo base.
- Prototipado de asistentes clinicos internos: al ser un adaptador LoRA fusionable, se puede desplegar en entornos de investigacion para evaluar la utilidad de un asistente especializado sin reentrenar el modelo base completo.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| medical | 88 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la win rate del 88 % en el dominio medico frente al modelo base, medida sobre un conjunto de test held-out in-distribution y un conjunto de test de dominio mas amplio para medir generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 4 Scout de 17B en 4-bit requiere aproximadamente 10-12 GB de VRAM; en 8-bit, en torno a 18-20 GB; en bf16, alrededor de 34-40 GB. El adaptador LoRA anade 0,9 GB que se fusionan en los pesos base.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) para 4-bit u 8-bit; RTX 3090 (24 GB) para 4-bit.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con cuantizacion 4-bit (bitsandbytes), segun los tags del repositorio.
- Opciones de despliegue: transformers + peft (fusion con `merge_and_unload`), vLLM, TGI y llama.cpp/Ollama si se exporta a GGUF (no se proporciona GGUF en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_clinical_lab_handover_v2_csv (este) | 17B (LoRA sobre Llama 4 Scout) | no disponible | other | Hugging Face, 0 descargas |
| meta-llama/Llama-4-Scout-17B-16E-Instruct (base) | 17B MoE, 16 expertos | no disponible | Llama 4 license | Hugging Face, ampliamente usado |
| Adaptadores LoRA medicos publicos (genericos) | variable | variable | variable | Hugging Face, calidad variable |

La comparativa detallada con alternativas especializadas en dominio clinico no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el modelo base, frente al cual el adaptador reporta una win rate del 88 % en el dominio medico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con datos medicos en ingles, puede presentar sesgos de dominio y de poblacion no evaluados.
- Riesgo de alucinacion: alto en un dominio clinico sensible; el adaptador no incluye salvaguardas especificas ni evaluacion de seguridad clinica.
- Limitaciones de contexto o idioma: solo declara ingles; el contexto maximo no se especifica y depende del modelo base.
- Restricciones de licencia: licencia `other`, sujeta a los terminos de Llama 4 de Meta; el uso comercial requiere revisar dichos terminos y la licencia del adaptador.
- Caveat para produccion: cero descargas, sin paper, sin pipeline declarado y con evaluacion limitada a una unica win rate; no es un artefacto validado para uso clinico real y no debe emplearse en decisiones medicas sin supervision profesional.
- El adaptador se entreno con 5.128 filas y 7 epochs, lo que puede provocar sobreajuste al dataset concreto de handover y escasa generalizacion fuera de ese formato.

## Enlaces

- Hugging Face: https://huggingface.co/jatin5432/adaption_clinical_lab_handover_v2_csv
- Modelo base: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- Adaption Labs: https://adaptionlabs.ai
