# Atra-LLMlab/pstar-cascade-gemma4-12b

## Resumen

P* cascade (Gemma-4-12B QAT Q4_0 + LoRA d2) es un sistema de inferencia en dos etapas publicado por Atra-LLMlab sobre el modelo base google/gemma-4-12B-it-qat-q4_0-gguf. No se trata de un modelo entrenado desde cero, sino de un adaptador LoRA (lora-d2-f16.gguf) combinado con un script de orquestacion (cascade.py) que ejecuta ambas etapas sobre un unico servidor llama.cpp. El objetivo es reducir el coste de razonamiento en tareas de opcion multiple: primero intenta responder con un unico token de lectura sobre las opciones y solo activa el modo de pensamiento nativo de Gemma cuando la confianza es insuficiente.

La innovacion principal es el esquema "teacher-free" de cascada: la etapa 1 aplica el LoRA con escala 1 y temperatura calibrada (T=0.96), respondiendo directamente si la probabilidad maxima alcanza el umbral tau=0.95. Si no, la etapa 2 desactiva el LoRA (escala 0) y recurre al thinking nativo del modelo base con un presupuesto de 1536 tokens antes de volver a leer las opciones. Segun la model card, este diseno alcanza un 95,67 % de acierto en el conjunto publico JevBench (231 items) con un reparto de carga muy desigual entre etapas.

El modelo es relevante ahora por dos motivos: demuestra que un adaptador pequeno puede acelerar drasticamente la inferencia en benchmarks de razonamiento sin reentrenar el modelo base, y lo hace sobre una variante QAT Q4_0 ya cuantizada, lo que abarata el despliegue. El repositorio es minimo (0,1 GB) y las descargas registradas son cero en el momento de la consulta, por lo que se trata de un artefacto de investigacion reciente y poco contrastado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con adaptador LoRA y orquestacion en cascada |
| Parametros totales | 65.568.768 (pesos safetensors del adaptador; el modelo base de 12B no esta incluido en el repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 96.000 tokens en el servidor de referencia (-c 96000) |
| Tipos de cuantizacion | Q4_0 (modelo base QAT), LoRA en F16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (adaptador derivado de Gemma) |
| Formato de pesos | GGUF (LoRA y modelo base), safetensors para el adaptador |

## Arquitectura y entrenamiento

El sistema se apoya en el modelo base Gemma 4 de 12B en su variante instruction-tuned con cuantizacion consciente del entrenamiento (QAT) en Q4_0. Sobre el se aplica un adaptador LoRA denominado `lora-d2-f16.gguf` (fase 1b, "d2"), entrenado para producir una lectura de un solo token sobre las opciones de respuesta. La model card no detalla el dataset de entrenamiento del LoRA, el numero de tokens, ni si hubo RLHF o DPO; solo indica el esquema "teacher-free", es decir, sin modelo profesor que genere etiquetas durante la destilacion.

La innovacion tecnica es la cascada en dos etapas ejecutada sobre un unico `llama-server`. La etapa 1 corre con el LoRA activo (escala 1) y temperatura T=0.96, y responde si la probabilidad maxima supera tau=0.95. En caso contrario, la etapa 2 desactiva el LoRA (escala 0) y activa el modo de pensamiento nativo de Gemma con un presupuesto de 1536 tokens, tras lo cual repite la lectura de opciones. El script `cascade.py` gestiona el flujo y `prompt.py` define el prompt de la etapa 1 (`D1_PROMPT`). No se documentan tecnicas como decodificacion especulativa o attention linear.

## Capacidades

- Razonamiento de opcion multiple: lectura de un token sobre las opciones con calibracion de temperatura y umbral de confianza.
- Modo de pensamiento nativo de Gemma como respaldo cuando la etapa 1 no alcanza el umbral.
- Inferencia en cascada con conmutacion de escala LoRA (1 en etapa 1, 0 en etapa 2) sin recargar el modelo.
- Servicio concurrente: el servidor de referencia usa `-np 8` (8 slots paralelos) con flash attention (`-fa on`).
- Contexto largo: ventana configurada de 96.000 tokens.
- Integracion con llama.cpp mediante `llama-server` y el flag `--lora-init-without-apply`.
- No se documentan capacidades de tool calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Evaluacion de benchmarks de razonamiento con coste controlado: la cascada responde la mayoria de items faciles en etapa 1 (85,4 % en el tier easy) con una latencia p50 de 0,56 s, lo que abarata barridos de evaluacion a gran escala.
- Clasificacion de opcion multiple en produccion: preguntas con un conjunto cerrado de respuestas pueden resolverse con una sola pasada de un token cuando la confianza es alta, reduciendo el consumo de GPU frente a un modelo que siempre razona.
- Enrutamiento adaptativo de dificultad: el umbral tau permite decidir por item si se invoca el thinking nativo, lo que sirve para construir pipelines que reservan presupuesto de computo a los casos duros.
- Investigacion sobre adaptadores LoRA para lectura de opciones: el repo incluye hashes SHA-256 de cada fichero y el script de evaluacion exacto, lo que facilita reproducir y auditar experimentos.
- Despliegue en hardware modesto: al usar un base QAT Q4_0 y un LoRA F16, el conjunto cabe en GPUs de una sola tarjeta con suficiente VRAM para 12B en 4 bits.
- Servicio de preguntas y respuestas con contexto largo: la ventana de 96.000 tokens permite incluir documentos extensos junto a las opciones de respuesta en tareas de comprension lectora.
- Analisis de latencia por tier: el desglose de p50 por dificultad (0,56 s, 11,64 s y 77,02 s) permite dimensionar SLOs diferenciados segun la mezcla de trafico.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre JevBench public 231 (max-prob answer match, L40S g6e.2xlarge, 2026-12-03):

| Tier | n | Precision | Cuota etapa 1 | p50 (s) |
|---|---|---|---|---|
| Easy | 48 | 100,0 % | 85,4 % | 0,56 |
| Original | 72 | 100,0 % | 31,9 % | 11,64 |
| Hard | 111 | 90,99 % | 17,1 % | 77,02 |
| Total | 231 | 95,67 % | no disponible | no disponible |

Nota de la model card: en el tier hard, 55 de 111 pensamientos quedaron truncados con presupuesto 1536. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras suites estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 12B en Q4_0 ocupa aproximadamente 7-8 GB de pesos; con contexto de 96.000 tokens y 8 slots paralelos la cache KV eleva el consumo muy por encima de eso. El LoRA en F16 anade un coste marginal.
- GPU de referencia en la evaluacion: NVIDIA L40S (instancia g6e.2xlarge).
- GPU recomendadas: L40S, A100 40/80 GB, H100 para contextos largos y alta concurrencia; RTX 4090 (24 GB) puede servir para contexto corto y pocos slots.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con contexto reducido y `-np` bajo; no es realista con 96.000 tokens y 8 slots.
- Opciones de despliegue: llama.cpp (`llama-server`) es el unico soportado por el script; no se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: p50 de 0,56 s (easy), 11,64 s (original) y 77,02 s (hard) en L40S con la configuracion indicada; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P* cascade (este) | 12B base + LoRA 65,6 M | 96.000 | Cascada lectura + thinking | Gemma Terms | Repo GGUF + scripts |
| google/gemma-4-12B-it-qat-q4_0-gguf | 12B | no disponible | Base QAT Q4_0 | Gemma Terms | Hugging Face |
| Gemma 4 12B it sin cascada | 12B | no disponible | Thinking nativo siempre | Gemma Terms | Hugging Face |

No se dispone de datos de benchmarks comparables de las alternativas en la informacion proporcionada, por lo que la comparacion de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El adaptador LoRA es un derivado de Gemma y queda sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial requiere cumplir esas condiciones.
- El repositorio no incluye el modelo base: hay que descargar google/gemma-4-12B-it-qat-q4_0-gguf por separado y verificar el SHA-256 indicado.
- El umbral tau=0.95 y la temperatura T=0.96 estan calibrados para JevBench; no hay evidencia de que generalicen a otros dominios.
- En el tier hard, el 49,5 % de los pensamientos (55/111) se truncaron con presupuesto 1536, lo que sugiere que el limite de razonamiento afecta a la precision en casos dificiles.
- La etapa 1 responde con una sola lectura de token: en dominios fuera de opcion multiple el esquema no aplica.
- No se documentan sesgos, evaluaciones multilingues ni tasas de alucinacion; los idiomas soportados figuran como no disponibles.
- El proyecto tiene cero descargas y cero likes en el momento de la consulta: es un artefacto de investigacion sin validacion externa conocida.
- El script de evaluacion liberado (`cascade.py`) difiere de la version evaluada solo en la ruta por defecto de `D1_PROMPT`, segun la model card; conviene fijar esa ruta para reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Atra-LLMlab/pstar-cascade-gemma4-12b
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- llama.cpp: https://github.com/ggml-org/llama.cpp
