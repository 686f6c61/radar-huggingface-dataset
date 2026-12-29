# 1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF

## Resumen

Apertus-8B-Instruct-2509-GGUF es un repositorio de cuantizacion en formato GGUF del modelo Apertus-8B-Instruct-2509, desarrollado originalmente por Swiss AI (swiss-ai). En concreto, este repo de 1bit-MONSTER re-aloja sin modificaciones el archivo Q4_K_M generado por Unsloth, con el objetivo de medir su rendimiento en el motor de inferencia 1bit sobre hardware AMD Strix Halo (Ryzen AI Max+ 395 con GPU Radeon 8060S).

El modelo base es un transformer de 8.053.338.176 parametros (unos 8.000 millones) con licencia Apache 2.0, disenado para tareas conversacionales e instrucciones. Su relevancia actual radica en las cifras medidas que aporta el autor del repo: 888 ± 201 tok/s de procesamiento de prompt (pp512) y 28 ± 0.4 tok/s de generacion (tg128) en una APU Strix Halo, datos utiles para quienes evaluan despliegues locales en hardware de consumo o semi-pro.

No obstante, el propio autor advierte explicitamente que esta cuantizacion Q4_K_M queda por debajo de su estandar de calidad: mide un 84,3 % de coincidencia en top-1 y una KLD media de 0,1964 frente al BF16 de referencia, cuando su umbral para una cuantizacion publicitable es del 95 %. Para uso en produccion se recomienda un Q8_0 o superior del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base Apertus-8B-Instruct-2509; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 8.053.338.176 (~8 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (distribuido en este repo). El modelo base tambien tiene BF16; el repo de Unsloth ofrece otras variantes GGUF |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Apertus-8B-Instruct-2509-Q4_K_M.gguf`); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

La arquitectura concreta del modelo base Apertus-8B-Instruct-2509 (numero de capas, dimensiones, atencion, tipo de positional encoding) no se detalla en la informacion disponible. Se trata de un transformer decoder de unos 8.000 millones de parametros segun los metadatos del Hub (8.053.338.176). El repo de 1bit-MONSTER no realiza ningun proceso de entrenamiento ni cuantizacion propia: re-aloja los bytes de Unsloth en la revision `61c32783830424ac7a6d0fd80d4166e29dbaee06` sin modificarlos.

La innovacion practica que documenta este repo es la medicion comparativa de calidad de la cuantizacion: frente al BF16 GGUF de Unsloth se mide un 84,3 % de coincidencia top-1 y una KLD media de 0,1964 sobre 8 ventanas de 512 tokens de wikitext-2 en CPU (`llama-perplexity --kl-divergence`). Tambien se reporta el rendimiento en Strix Halo con el motor 1bit (llama.cpp build `5776842df`, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3`). No se aportan detalles sobre dataset de entrenamiento, RLHF/DPO ni innovaciones de atencion.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones (modelo `Instruct`).
- Uso mediante llama.cpp y el motor 1bit (comando `1bit serve -m ... --device hrx`).
- Compatible con endpoints estilo OpenAI segun los tags del repositorio (`endpoints_compatible`).
- Cuantizacion con imatrix (tag `imatrix`).
- Otras capacidades del modelo base (tool calling, razonamiento, codigo, matematicas, multilingue) no estan detalladas en la informacion proporcionada.

## Casos de uso

- Evaluacion local de calidad de cuantizaciones: el repositorio permite reproducir la medicion de KLD y top-1 frente al BF16 usando `llama-perplexity`, util para determinar si un Q4_K_M es aceptable en un pipeline concreto.
- Despliegue de un asistente conversacional local en APUs AMD Strix Halo: con 28 tok/s de generacion y 888 tok/s de prompt en una Ryzen AI Max+ 395, es viable para chat interactivo en un equipo sin GPU dedicada.
- Pruebas de integracion en el motor 1bit: el comando `1bit serve` y el tag `endpoints_compatible` facilitan conectar el modelo a clientes compatibles con la API de OpenAI para validar el stack.
- Prototipado de aplicaciones de chat en Linux sobre iGPU Radeon 8060S: el modelo cabe en memoria unificada y sirve para desarrollar interfaces conversacionales antes de pasar a un despliegue en Hardware mayor.
- Benchmarking de motores de inferencia: las cifras pp512 y tg128 publicadas (incluidas las anteriores en backend Vulkan: 1152 tok/s y 39,7 tok/s) sirven como referencia para comparar builds de llama.cpp.
- Uso como base para pruebas de regresion en pipelines GGUF: dado que el repo documenta sha256 de referencia y revision exacta, es util para fijar una version determinista en pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Si se publican cifras de rendimiento de inferencia medidas en Strix Halo (Ryzen AI Max+ 395, Radeon 8060S) con llama.cpp build `5776842df`, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3`:

| Metrica | Valor (motor 1bit / llama.cpp actual) | Valor (backend Vulkan, retirado) |
|---|---|---|
| pp512 (prompt processing) | 888 ± 201 tok/s | 1152 tok/s |
| tg128 (token generation) | 28 ± 0.4 tok/s | 39,7 tok/s |
| Calidad vs BF16 (top-1 match) | 84,3 % | no aplica |
| Calidad vs BF16 (mean KLD) | 0,1964 | no aplica |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 4,5-5 GB (el repo completo pesa 5,1 GB); en memoria unificada de Strix Halo cabe con holgura.
- GPU recomendadas: la documentacion apunta principalmente a AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo). Otras GPUs no se detallan.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB de VRAM o mas en Q4_K_M; en GPUs consumer de 6 GB podria quedar justo.
- Opciones de despliegue: llama.cpp (build `5776842df` probado), motor 1bit (`1bit serve -m ... --device hrx`), clientes compatibles con endpoints estilo OpenAI. Otros runners (Ollama, vLLM, TGI) no estan verificados en la informacion proporcionada.
- Latencia y throughput estimados: 888 ± 201 tok/s pp512 y 28 ± 0,4 tok/s tg128 en Strix Halo con el motor 1bit (medicion de una ventana en equipo compartido, 2026-11-27).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus-8B-Instruct-2509-GGUF (1bit-MONSTER) | ~8 B | No disponible | GGUF Q4_K_M | Apache 2.0 | Hub HF |
| unsloth/Apertus-8B-Instruct-2509-GGUF | ~8 B | No disponible | Varias GGUF (incluye BF16) | Apache 2.0 | Hub HF |
| swiss-ai/Apertus-8B-Instruct-2509 | ~8 B | No disponible | safetensors/BF16 | Apache 2.0 | Hub HF |

Los tres son el mismo modelo base; las diferencias estan en el formato y en si se mide calidad/rendimiento. Otros modelos de 8 B comparables (Llama 3.1 8B, Qwen2.5 7B, Mistral 7B) no aparecen en la informacion proporcionada, por lo que no se comparan cifras.

## Limitaciones y advertencias

- Calidad de cuantizacion baja: el propio autor advierte que Q4_K_M queda por debajo de su estandar (84,3 % top-1 vs umbral 95 %, KLD 0,1964). Para produccion recomienda Q8_0 o superior.
- Riesgo de alucinacion: no hay datos especificos en la informacion disponible; aplican las precauciones habituales de modelos de 8 B en tareas factuales.
- Sesgos: no documentados en la informacion disponible.
- Longitud de contexto e idiomas: no disponibles; antes de usar en produccion conviene verificar la model card del modelo base.
- Licencia: Apache 2.0 heredada del modelo base, permite uso comercial con atribucion.
- El repo no es una cuantizacion propia: es un mirror de los bytes de Unsloth; las mejoras de calidad o rendimiento dependen de la version del motor y del build de llama.cpp usados.
- Las mediciones se realizaron en una ventana de un equipo compartido; la variabilidad reportada (±201 tok/s en pp512) es alta.
- El backend Vulkan mencionado en la model card fue retirado; las cifras asociadas no son reproducibles con el motor actual.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF
- Modelo base: https://huggingface.co/swiss-ai/Apertus-8B-Instruct-2509
- Cuantizacion original (Unsloth): https://huggingface.co/unsloth/Apertus-8B-Instruct-2509-GGUF
- Motor 1bit (GitHub): https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familias de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
