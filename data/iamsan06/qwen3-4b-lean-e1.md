# iamsan06/qwen3-4b-lean-e1

## Resumen

qwen3-4b-lean-e1 es un adaptador LoRA (rango 16) publicado por el usuario iamsan06 sobre el modelo base Qwen/Qwen3-4B, orientado a la generacion de demostraciones completas en Lean 4 sobre Mathlib. Dado un enunciado de teorema, el adaptador escribe la demostracion en una sola pasada y el compilador de Lean la verifica; no es un asistente conversacional de matematicas, sino un generador de pruebas de extremo a extremo.

El interes practico esta en la relacion entre coste y mejora: entrenado con QLoRA (base cuantizada en 4 bits NF4) durante una sola epoca sobre 10.000 demostraciones verificadas por compilador del dataset Goedel-LM/Lean-workbook-proofs, con unas 3,2 horas en una unica NVIDIA T4 de 16 GB, eleva el pass@1 en miniF2F del 0,15 % al 24,13 % en validacion y del 0,56 % al 22,49 % en test respecto al Qwen3-4B sin adaptar.

Es relevante ahora porque demuestra que un adaptador pequeno y barato puede convertir un modelo generalista de 4.000 millones de parametros en un prover formal util para algebra y teoria de numeros de estilo MATH, si bien sigue siendo debil en problemas de competicion (AMC, AIME, IMO). El repositorio ocupa 5,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32, dropout 0,05) sobre transformer Qwen/Qwen3-4B; entrenamiento QLoRA con base 4-bit NF4 (doble cuantizacion, computo en fp16) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; la evaluacion se hizo con max_model_len=3072 y longitud maxima de entrenamiento de 1280 tokens |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4; inferencia en fp16 recomendada; cuantizaciones adicionales del adaptador no disponibles |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT: `adapter_config.json` + `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-4B, un transformer decoder-only, mediante LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado a las proyecciones `q/k/v/o/gate/up/down_proj`. El entrenamiento usa QLoRA con la base congelada en 4 bits NF4 (doble cuantizacion, calculo en fp16). La perdida se calcula unicamente sobre los tokens de la demostracion, mas el cierre de bloque de codigo y `<|im_end|>`.

Los datos son 10.000 demostraciones completas y verificadas por compilador del dataset Goedel-LM/Lean-workbook-proofs, tras eliminar 3 problemas solapados con miniF2F y quitar los comentarios, lo que reduce la longitud media de 605 a 349 tokens. Se entreno 1 epoca (625 pasos) con learning rate 2e-4, scheduler coseno con 3 % de warmup, AdamW, batch 1 con 16 pasos de acumulacion, longitud maxima 1280 y semilla 42. Todo en una NVIDIA T4 de 16 GB: 18,5 s por paso, 6,9 GB de pico de memoria y unas 3,2 horas totales. La perdida de validacion baja de 0,3143 (paso 125) a 0,2295 (paso 625).

El formato de prompt es estricto e importante en produccion: un turno de chat con el modo de razonamiento desactivado (`enable_thinking=False`, es decir, etiquetas think desactivadas) y la respuesta del asistente pre-rellenada con la cabecera de Lean (`import Mathlib`, `import Aesop`, `set_option maxHeartbeats 0`, `open BigOperators Real Nat Topology Rat`) y el enunciado del teorema. El modelo solo escribe la prueba y se detiene en el cierre de bloque de codigo. La version de referencia es Lean v4.9.0-rc1 con Mathlib en el commit `d1d1e4b72c6e009edd97cabe1d661b021fe8eeae`; las pruebas pueden no compilar en versiones posteriores de Mathlib.

## Capacidades

- Generacion de demostraciones completas de Lean 4 sobre Mathlib a partir de un enunciado, en una sola pasada (generador whole-proof).
- Formato de salida restringido a codigo Lean, pensado para ser verificado por el compilador sin intervencion humana.
- Buen rendimiento en problemas de algebra y teoria de numeros de estilo MATH: 148 de 260 problemas `mathd_*` resueltos sumando ambas particiones.
- Muestreo con multiples intentos (pass@8) para maximizar la probabilidad de encontrar una prueba valida.
- Sin tool calling, sin function calling, sin soporte de agentes multi-paso ni vision/audio declarados.
- Modo de razonamiento desactivado obligatoriamente durante la generacion (se entrena y evalua con `enable_thinking=False`).
- Multilenguaje limitado al ingles.

## Casos de uso

- Generacion automatica de pruebas en un pipeline de formalizacion: dado un corpus de enunciados ya traducidos a Lean, el adaptador produce candidatas para el compilador, y un script con Lean v4.9.0-rc1 filtra las que compilan sin `sorry`.
- Verificacion asistida en investigacion academica: para lemas de algebra o teoria de numeros con estructura similar a las de miniF2F, se lanzan 8 muestras concurrentes en vLLM y se acepta la primera prueba que valide.
- Construccion de datasets sinteticos de matematicas formales: las pruebas compiladas y aceptadas sirven como datos etiquetados para entrenar o evaluar otros modelos de demostracion.
- Integracion con vLLM mediante `LoRARequest`: sirve como un "modelo experto" adicional que se sirve junto al Qwen3-4B base y se enruta solo cuando la peticion contiene un enunciado Lean 4.
- Prototipo educativo o demostracion en hardware modesto: el adaptador es lo bastante pequeno para desplegarse en una GPU de consumo con la base en fp16 o cuantizada, y ensenar el flujo enunciado-prueba-verificador.
- Evaluacion comparativa de metodologias QLoRA: con un coste de 3,2 horas en una T4, el adaptador sirve como punto de partida reproducible para experimentar con rango, datos y padding de perdida.
- Deteccion de huecos en Mathlib: ejecutar el generador sobre enunciados de una biblioteca y usar las pruebas fuera de tiempo o con `sorry` como senal de problemas donde la automatizacion aun falla.

## Benchmarks y rendimiento

Evaluacion en miniF2F (version Lean 4 de DeepSeek-Prover-V1.5, 488 problemas), 8 intentos por problema, temperatura 0,7, top-p 0,95, top-k 20, hasta 1024 tokens nuevos; un problema cuenta como resuelto solo si Lean acepta la prueba entera sin errores ni `sorry`.

| Particion | Modelo | pass@1 | pass@8 | Resueltos |
|---|---|---|---|---|
| validation | Qwen3-4B (base) | 0,15 % | 0,82 % | 2 / 244 |
| validation | Qwen3-4B + qwen3-4b-lean-e1 | 24,13 % | 40,57 % | 99 / 244 |
| test | Qwen3-4B (base) | 0,56 % | 2,87 % | 7 / 244 |
| test | Qwen3-4B + qwen3-4b-lean-e1 | 22,49 % | 38,93 % | 95 / 244 |

Desglose por familia de problemas (ambas particiones): `mathd_*` 148 de 260 resueltos, AMC 16 de 90, AIME 4 de 30, IMO 2 de 40.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es minimo (rango 16, repositorio total de 5,2 GB); con la base Qwen3-4B en fp16 el consumo ronda 8-10 GB, y puede reducirse con base cuantizada a 8-bit o 4-bit.
- GPU recomendadas para servidor: A100, H100 o L40S con vLLM y `enable_lora=True`, `max_lora_rank=16`.
- Cabe en GPU de consumo: si, por ejemplo RTX 3090, RTX 4080 o RTX 4090 en fp16; tambien en una T4 de 16 GB, que fue la GPU usada para el entrenamiento (6,9 GB de pico).
- Opciones de despliegue: vLLM (con `LoRARequest` y `max_model_len=3072`), transformers + PEFT (`PeftModel.from_pretrained`); el autor no documenta soporte GGUF/Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste de evaluacion mencionado es de 90 s por prueba individual y 60 s + 10 s por prueba en lote, con 8 muestras de hasta 1024 tokens cada una.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento miniF2F | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-lean-e1 (sobre Qwen3-4B) | Base de 4.000 M + adaptador LoRA r16 | No disponible (eval. a 3072) | pass@8 38,93 % (test) | Apache 2.0 | Hugging Face, PEFT safetensors |
| Qwen3-4B (base) | 4.000 M | No disponible aqui | pass@8 2,87 % (test) | Apache 2.0 | Hugging Face |
| DeepSeek-Prover-V1.5 | No disponible aqui | No disponible aqui | No disponible aqui | No disponible aqui | Usado como fuente del benchmark miniF2F Lean 4 en GitHub |
| Otros proveres formales de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa cuantificada que publica el autor es unicamente frente a Qwen3-4B base; no se han proporcionado cifras de otros proveres en la misma configuracion de evaluacion.

## Limitaciones y advertencias

- Un unico entrenamiento con una sola semilla: no hay barras de error ni intervalos de confianza.
- Evaluacion con solo 8 intentos por problema; muchos trabajos publican pass@32 o superiores, lo que dificulta la comparacion directa.
- Mayor parte de los problemas resueltos son de algebra y teoria de numeros con pruebas cortas y automatizables (`norm_num`, `linarith`, `omega`, `nlinarith`); la mediana de las pruebas correctas es de 4 lineas.
- Debilidad marcada en competicion: AMC 16/90, AIME 4/30, IMO 2/40.
- Con decodificacion greedy el modelo puede entrar en bucles repitiendo patrones como `<;> simp_all <;> ring`; se recomienda muestreo.
- Dependencia estricta de la version del entorno: Lean v4.9.0-rc1 y Mathlib en el commit `d1d1e4b72c6e009edd97cabe1d661b021fe8eeae`; las pruebas pueden dejar de compilar en versiones mas recientes.
- Formato de prompt rigido: requiere modo de razonamiento desactivado y pre-relleno de la cabecera y el enunciado; cualquier desviacion degrada la calidad de salida.
- El adaptador se entreno contra una base en 4 bits; la model card no detalla en la informacion disponible el efecto de aplicarlo sobre una base sin cuantizar.
- Se rechazan antes de compilar pruebas con `sorry`/`admit`, ordenes de nivel superior adicionales (`theorem`, `axiom`, etc.) o que alcanzan el limite de 1024 tokens.
- Sesgos y alucinaciones: no hay informacion especifica; por la naturaleza del dominio, el riesgo se manifiesta como pruebas sintacticamente plausibles que no compilan.
- Licencia Apache 2.0 permite uso comercial, pero el modelo solo cubre ingles y no declara capacidades fuera de la generacion de codigo Lean.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/iamsan06/qwen3-4b-lean-e1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Goedel-LM/Lean-workbook-proofs
- Benchmark miniF2F (version Lean 4) en DeepSeek-Prover-V1.5: https://github.com/deepseek-ai/DeepSeek-Prover-V1.5
- Referencia arXiv indicada en las etiquetas (arxiv:2502.07640): https://arxiv.org/abs/2502.07640
