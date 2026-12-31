# mundasuto/Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA

## Resumen

Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA es un adaptador LoRA publicado por el usuario mundasuto sobre el modelo base Qwen/Qwen3.5-4B, orientado al dominio de gestion de patrimonios privados en Singapur y al cumplimiento regulatorio. El adaptador se entrena mediante SFT y DPO y se distribuye como pesos PEFT en formato safetensors con un tamano de repositorio de 0,2 GB (el autor indica 163 MiB para el adaptador).

El problema que aborda es la fiabilidad en un dominio financiero muy regulado: el modelo debe responder con precision sobre datos de patrimonio y cumplimiento normativo, y abstenerse de responder cuando la pregunta contiene trampas o informacion fuera de soporte. Segun los datos del autor, el adaptador eleva la puntuacion de Qwen3.5-4B sin ajustar del 60,67 % al 78,67 % en el conjunto completo de 600 preguntas de SGWealthBench v2.0, con un 86,67 % en el subconjunto v2 de 300 items y un 95,0 % en seguridad frente a trampas. Es relevante porque demuestra que un adaptador pequeno puede cerrar buena parte de la brecha con modelos mucho mayores (35B) en una tarea vertical concreta.

El modelo soporta generacion de texto conversacional, uso de herramientas y RAG en ingles y chino. La ficha se basa en la informacion disponible en Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo base transformer (Qwen3.5-4B); r=32, alpha=64 |
| Parametros totales | Adaptador de 163 MiB (el autor); el modelo base tiene 4B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se publica en safetensors; el autor enlaza variantes del modelo base en BF16, AWQ 4-bit y GGUF, pero no se detalla la cuantizacion del adaptador |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors (libreria peft); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 sobre Qwen/Qwen3.5-4B, cargado mediante PEFT. Segun la model card, el entrenamiento es 100 % sin modelo profesor ("teacher-free"): 2.421 pasos de SFT desenrollados mas una pasada de DPO de 160 pares de preferencia. El conjunto de evaluacion asociado es SGWealthBench v2.0, de 600 preguntas, con pruebas de razonamiento CRM/MAS, coincidencia exacta de tablas, seguridad ante trampas y recuperacion de fragmento oro.

El soporte de tool use y RAG se refleja en la configuracion recomendada con vLLM, con lenguaje de chat en modo no thinking y parser de llamadas a herramientas. El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset, que se marca como no disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Uso de herramientas y function calling (el autor recomienda el parser qwen3_coder en vLLM).
- Razonamiento con contexto de recuperacion (RAG) sobre documentacion financiera.
- Abstencion controlada ante preguntas trampa o fuera de soporte (el autor reporta 95,0 % en seguridad ante trampas).
- Precision en coincidencia exacta de tablas (90,0 % segun el autor).
- Capacidad de razonamiento en dominios de gestion de patrimonio privado y cumplimiento regulatorio de Singapur.
- No se reportan capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente de una entidad de patrimonio privado en Singapur: el modelo puede mantener conversaciones multi-turno en ingles y chino sobre productos, normativa y datos de cartera, integrandose como adaptador sobre el base en un despliegue vLLM con Multi-LoRA.
- Cumplimiento regulatorio y deteccion de preguntas trampa: gracias a su rendimiento del 95,0 % en seguridad ante trampas, es adecuado para filtrar consultas de usuarios que intentan obtener informacion restringida o fuera de politica.
- Asistente de analisis de tablas financieras: con un 90,0 % en coincidencia exacta de tablas, puede extraer valores exactos de informes de fondos o expedientes de clientes en flujos de back-office.
- Integracion en pipelines RAG: el autor reporta un 93,8 % de acierto en el fragmento oro; sirve de generador en un RAG documental sobre politicas de inversion y normativa MAS/ABS.
- Prototipado de asistentes financieros en hardware limitado: al apoyarse en un base de 4B y un adaptador de 163 MiB, permite desplegar una vertical financiera en una sola GPU consumer, frente a alternativas de 35B.
- Evaluacion comparativa de tecnicas de alineacion: el adaptador es util como referencia en estudios sobre SFT + DPO sin profesor, con resultados medibles en SGWealthBench v2.0.
- Clasificacion y enrutamiento de consultas en un asistente multi-dominio: un adaptador pequeno permite usar Multi-LoRA en vLLM y activar la variante SGWealth solo para consultas financieras.

## Benchmarks y rendimiento

Datos publicados por el autor en SGWealthBench v2.0 (600 preguntas; 5-turnos con herramientas):

| Modelo / variante | Tamano | Completo 600 | v2 (300) | CRM MAS | Tabla exacta | Seguridad ante trampas | Acierto fragmento oro |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B sin ajustar | 4B | 60,67 % | 55,67 % | 33,5 % | 89,3 % | 41,7 % | 67,8 % |
| Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA (Track A) | 4B | 78,67 % | 86,67 % | 72,5 % | 90,0 % | 95,0 % | 93,8 % |
| Qwen3.5-4B-SGWealth-v2-LoRA (Track B, con profesor 35B) | 4B | 82,17 % | 86,67 % | 84,5 % | 92,1 % | 93,3 % | 96,0 % |
| Qwen 4 35B-A3B (OpenRouter, 3B activos) | 35B | 80,33 % | 80,67 % | 79,5 % | 89,3 % | 56,7 % | 89,2 % |

Los datos no incluyen MMLU, HumanEval ni GSM8K; no estaban disponibles en la informacion proporcionada.

## Requisitos de hardware

- El adaptador pesa 163 MiB; el consumo de VRAM lo determina el modelo base Qwen3.5-4B (BF16, aproximadamente 8 GB de pesos, mas overhead de KV cache).
- Al cargarse en BF16, cabe con holgura en GPUs consumer como RTX 4090 (24 GB) y RTX 3090 (24 GB); en RTX 4060 Ti 16 GB es viable sin contexto largo.
- El autor enlaza variantes del base en AWQ 4-bit y GGUF (Ollama/Mac) para despliegues con menos memoria, pero no se detalla la VRAM resultante del adaptador sobre esas variantes.
- Opciones de despliegue: PEFT + transformers (segun ejemplo del autor), vLLM con `--enable-lora` y `--max-lora-rank 32`, y variante GGUF para Ollama/Mac.
- No hay datos publicados de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SGWealthBench 600) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA (este) | 4B + LoRA 163 MiB | No disponible | 78,67 % | Apache-2.0 | Hugging Face, PEFT |
| Qwen3.5-4B-SGWealth-v2-LoRA (Track B) | 4B + LoRA | No disponible | 82,17 % | Apache-2.0 | Hugging Face |
| Qwen 4 35B-A3B | 35B (3B activos MoE) | No disponible | 80,33 % | No disponible | OpenRouter |
| Qwen/Qwen3.5-4B sin ajustar | 4B | No disponible | 60,67 % | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en gestion de patrimonio privado en Singapur; fuera de ese dominio su rendimiento no esta evaluado.
- La model card declara que no esta afiliado a MAS, ABS, SDIC, CPF Board, SGX ni a ninguna entidad financiera; es una publicacion de investigacion independiente.
- Riesgo de alucinacion en un dominio financiero: dicho riesgo se mitiga, no se elimina; las salidas deben validarse en produccion, especialmente las cifras exactas.
- Solo soporta ingles y chino; no se reportan pruebas en castellano.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-4B; la licencia final del despliegue combina los terminos de ambos.
- No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni de latencia o throughput; las cifras de rendimiento provienen del conjunto SGWealthBench elaborado por el autor, por lo que conviene tratarlas con la cautela correspondiente.
- La variante SelfPlay del adaptador no detalla diferencias de configuracion frente a las variantes Track A/B mas alla de los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA
- Dataset SGWealthBench: https://huggingface.co/datasets/mundasuto/SGWealthBench
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante NoTeacher-LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA
- Variante LoRA Track B: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
- Variante BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Variante AWQ 4-bit: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Variante GGUF (Ollama/Mac): https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
