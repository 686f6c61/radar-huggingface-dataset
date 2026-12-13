# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4` es un adaptador PEFT/QLoRA entrenado sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Lo desarrolla el usuario ahmedelgebaly en el contexto de un trabajo academico (denominado "AAST Scenario 4.2") orientado a ajustar un modelo de lenguaje para tareas de respuesta a preguntas (question answering) sobre dominios cientificos y de comprension lectora. No es un modelo independiente, sino un conjunto de pesos LoRA que debe cargarse junto al modelo base de Meta.

El adaptador se entrena en dos etapas: primero sobre el conjunto de datos SciQ (preguntas de ciencia a nivel escolar) y despues sobre SQuAD v1 (comprension lectora sobre parrafos de Wikipedia). Esta version concreta corresponde a la cuarta epoca del barrido de epocas de la segunda etapa. El objetivo es especializar el comportamiento conversacional del Llama 3.1 8B Instruct hacia respuestas factuales breves basadas en contexto.

Es relevante ahora porque ilustra un flujo de ajuste fino eficiente (QLoRA en 4 bits NF4) sobre un modelo de 8 mil millones de parametros, reproducible con Axolotl, y porque la model card documenta de forma transparente una advertencia importante: el checkpoint final no es el de menor perdida de validacion, lo que condiciona su uso en produccion. El repositorio ocupa 0,4 GB, coherente con un adaptador LoRA de rango 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT/QLoRA) |
| Parametros totales | 8 mil millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 admite 128k tokens; el entrenamiento uso secuencias de 512) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4; el adaptador se distribuye en safetensors y se puede fusionar o cargar sobre el base en otras precisiones |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.1 con 8 mil millones de parametros. El adaptador se entrena mediante QLoRA con cuantizacion de 4 bits NF4, usando LoRA con rango 32, alpha 64 y dropout 0,05. El entrenamiento se realiza en dos etapas encadenadas: una primera etapa sobre SciQ (que produce el adaptador padre `Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e4`) y una segunda etapa que continua ese adaptador sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca, con validacion sobre SQuAD v1.

Los hiperparametros de la segunda etapa son: 4 epocas, 11 160 pasos de entrenamiento, longitud de secuencia 512, tasa de aprendizaje 2e-4 con decaimiento coseno y tamano de lote efectivo 16. El marco de trabajo es Axolotl 0.17.0.dev0 junto con PEFT 0.19.1. La perdida de validacion final sobre SQuAD val es 1,5111 (perplejidad 4,5318), mientras que la perdida de validacion mas baja se alcanzo en el paso 500 (0,9737) y despues aumento, lo que indica sobreajuste en las epocas posteriores. No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre pares instruccion-respuesta.

## Capacidades

- Generacion de texto y respuesta a preguntas factuales: especializado en QA sobre contenido cientifico (SciQ) y comprension lectora sobre parrafos (SQuAD v1).
- Respuesta extractiva basada en contexto: entrenado para localizar y devolver la respuesta contenida en un pasaje proporcionado.
- Formato conversacional e instruccional heredado del modelo base Llama 3.1 Instruct.
- Razonamiento basico y generacion de codigo heredados del modelo base (no reforzados por el adaptador).
- Soporte de tool calling y function calling: heredado del modelo base, no verificado en este adaptador.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en este adaptador.
- Capacidades multilingues: no documentadas para el adaptador; dependen del modelo base.
- No dispone de vision ni audio.

## Casos de uso

- Sistema de QA cientifico educativo: el adaptador responde preguntas de ciencia de nivel escolar apoyandose en su ajuste sobre SciQ, util para plataformas de aprendizaje automatico de conceptos cientificos.
- Extraccion de respuestas sobre documentacion tecnica: dado un parrafo de referencia, el modelo devuelve la respuesta extractiva, adecuado para pipelines de busqueda aumentada (RAG) sobre manuales.
- Evaluacion comparativa de estrategias de ajuste: sirve como referencia reproducible (junto a sus hermanos e1-e4) para estudiar el efecto del numero de epocas en el sobreajuste.
- Prototipado rapido de asistentes de lectura comprensiva: al ser un adaptador ligero (0,4 GB), permite experimentar sobre el base sin reentrenar el modelo completo.
- Investigacion academica sobre QLoRA: el registro detallado de hiperparametros y curvas de validacion lo hace util como caso de estudio de ajuste eficiente en 4 bits.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede encadenarse o fusionarse con otros adaptadores para tareas de QA mas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento documentados son las metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD val) | 1,5111 |
| Perplejidad de validacion final | 4,5318 |
| Perdida de validacion minima (paso 500) | 0,9737 |
| Pasos de entrenamiento | 11 160 |
| Epocas (etapa 2) | 4 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en precision completa (fp16) requiere aproximadamente 16 GB; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. El adaptador anade una cantidad marginal.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16 del modelo base.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en fp16, y en GPUs de 8-12 GB mediante cuantizacion 4/8 bits.
- Opciones de despliegue: transformers + PEFT (carga indicada en la model card), vLLM o TGI tras fusionar el adaptador con el base, llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA v2 e4) | 8B (base) + LoRA r32 | no disponible (base 128k) | Adaptador PEFT | llama3.1 | Checkpoint final no optimo; e1 recomendado por el autor |
| Llama-3.1-8B-Instruct (base) | 8B | 128k | Modelo completo | llama3.1 | Referencia generalista; sin ajuste especifico de QA |
| Adaptador hermano e1 | 8B (base) + LoRA r32 | no disponible | Adaptador PEFT | llama3.1 | Menor perdida de validacion final segun el autor |

## Limitaciones y advertencias

- El checkpoint final (epoca 4) no es el de menor perdida de validacion: el minimo se alcanzo en el paso 500 y la perdida aumento despues, lo que sugiere sobreajuste. El propio autor recomienda el adaptador e1.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas no sustentadas en el contexto, especialmente fuera de los dominios SciQ/SQuAD.
- Sesgos: no documentados; hereda los sesgos del modelo base Llama 3.1 Instruct.
- Limitaciones de idioma: no se especifican idiomas soportados para el adaptador; el entrenamiento se realizo sobre datasets mayoritariamente en ingles (SciQ, SQuAD).
- Restricciones de licencia: hereda la Llama 3.1 Community License; es necesario aceptar la licencia de Meta para descargar los pesos del modelo base (gated). Revisar condiciones para uso comercial.
- Uso en produccion: al ser un adaptador de investigacion con 0 descargas y sin benchmarks publicados, no se recomienda su despliegue directo sin una evaluacion propia.
- Longitud de contexto de entrenamiento limitada a 512 tokens, lo que puede degradar el rendimiento con contextos mas largos pese a la ventana nativa del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ v2 e4): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e4
- Hermano e1 (recomendado): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- PEFT: https://github.com/huggingface/peft
