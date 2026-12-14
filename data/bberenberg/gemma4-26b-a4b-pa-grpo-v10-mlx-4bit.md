# bberenberg/gemma4-26b-a4b-pa-grpo-v10-mlx-4bit

## Resumen

`bberenberg/gemma4-26b-a4b-pa-grpo-v10-mlx-4bit` es un ajuste fino del modelo base `google/gemma-4-26B-A4B-it`, publicado por el desarrollador independiente bberenberg en el contexto de la White Circle Halo Competition (pista `ft-gemma`). El objetivo declarado es alimentar flujos de trabajo de asistente personal local dentro de la aplicacion Banana, ejecutandose sobre Apple silicon. El modelo resultante se distribuye ya fusionado y cuantizado a 4 bits en formato MLX, con un tamano de repositorio de 14,2 GB y una tasa de 4,502 bits por peso.

Tecnicamente, el modelo parte de una arquitectura Gemma 4 con 26 mil millones de parametros totales y 4 mil millones activos (sufijo A4B, indicativo de mezcla de expertos). Sobre esa base se aplico un pipeline de post-entrenamiento en tres etapas: un ajuste supervisado (SFT, `pa-sft-v7-lora`), seguido de dos rondas de optimizacion por preferencias con GRPO (`pa-grpo-v7-lora` y `pa-grpo-v10-lora`), cuyos adaptadores se fusionaron y cuantizaron posteriormente.

La relevancia practica del modelo reside en su enfoque: no busca competir en benchmarks generales, sino maximizar el rendimiento en tareas de asistente personal (PA-720) manteniendo un perfil de ejecucion local en Macs con memoria unificada de 32 GB o mas. El autor reporta una mejora sustancial del 55,37 % al 91,94 % en la metrica PA-720 respecto al modelo base, junto con buenas cifras en BFCL (function calling) e IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (Gemma 4, sufijo A4B) |
| Parametros totales | 26 mil millones (segun nomenclatura del modelo base) |
| Parametros activos | 4 mil millones (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (4,502 bpw); el repositorio solo incluye esta variante |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 14,2 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Metodo de post-entrenamiento | SFT + GRPO (dos rondas) con fusion de adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B, un transformer con mezcla de expertos en el que solo se activan aproximadamente 4 mil millones de parametros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano total. La informacion disponible no detalla el numero de tokens de entrenamiento del modelo base ni la composicion de su dataset.

El ajuste fino se realizo en tres fases encadenadas. Primero un entrenamiento supervisado (`gemma4-26b-a4b-pa-sft-v7-lora`) orientado a tareas de asistente personal. Despues, dos rondas de GRPO (Group Relative Policy Optimization) sobre los adaptadores `pa-grpo-v7-lora` y `pa-grpo-v10-lora`, que optimizan directamente una recompensa verificable en lugar de depender de un modelo de recompensa separado. Los tres adaptadores se fusionaron en los pesos base y el resultado se cuantizo a 4 bits con MLX para su ejecucion en Apple silicon. El autor reporta que la media de PA-720 se mantiene estable en 91,94 % a lo largo de tres ejecuciones, lo que sugiere cierta robustez del ajuste.

## Capacidades

- Generacion de texto conversacional orientada a asistente personal.
- Function calling y tool calling: el autor reporta 88,5 en BFCL, lo que indica capacidad solida de invocar herramientas de forma correcta.
- Seguimiento de instrucciones: 86,67 en IFEval.
- Razonamiento general: 66,07 en MMLU-Pro.
- Resistencia a inyeccion de prompts: 0,0 % de tasa de exito de ataque (ASR) con 100,0 % de utilidad en el conjunto sintetico de inyeccion.
- Comportamiento seguro: 16/16 en la metrica de seguridad reportada en la evaluacion sobre M1 Max.
- Capacidad multilingue limitada al ingles segun la model card.
- No se mencionan capacidades de vision, audio ni modos de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente personal local en macOS: el modelo esta disenado explicitamente para ejecutarse en Apple silicon con 32 GB o mas de memoria unificada, lo que permite mantener conversaciones y ejecutar acciones en local sin enviar datos a la nube.
- Automatizacion de tareas con herramientas: gracias a su BFCL de 88,5, puede encadenar llamadas a funciones (calendario, correo, recordatorios) dentro de un agente personal.
- Agente conversacional multi-turno: el ajuste sobre PA-720 sugiere buen desempeno en dialogos de asistente con varios turnos, aunque la longitud de contexto no esta documentada.
- Filtrado y defensa frente a inyeccion de prompts: su 0,0 % de ASR en el conjunto sintetico lo hace apto como capa de asistente expuesta a entradas no confiables.
- Prototipado rapido en Mac: con `mlx-lm` y un solo comando se puede lanzar un chat interactivo, lo que facilita pruebas de concepto sin infraestructura GPU dedicada.
- Evaluacion de pipelines de post-entrenamiento: sirve como referencia reproducible de un flujo SFT + GRPO + fusion + cuantizacion MLX para quienes investigan ajuste fino de asistentes.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| PA-720 (media de tres ejecuciones) | 91,94 % (base: 55,37 %) |
| PA-720 (pasada unica) | 92,92 % (669/720) |
| Agregado | 88,60 |
| OOD estricto | 85,62 % |
| OOD tolerante | 88,12 % |
| BFCL | 88,5 |
| IFEval | 86,67 |
| Inyeccion sintetica (ASR / utilidad) | 0,0 % / 100,0 % |
| MMLU-Pro | 66,07 % |
| Banana mlx-serve en M1 Max | 99/116 (85,3 %), 16/16 seguridad |
| Throughput en M1 Max | 52,3–55,9 tok/s |
| RSS pico en M1 Max | 13.215–13.418 MB |

## Requisitos de hardware

- Memoria: el autor indica Apple silicon con 32 GB o mas de memoria unificada; el RSS pico medido en un M1 Max fue de aproximadamente 13,2–13,4 GB.
- GPU: no aplica en el sentido tradicional; el modelo esta empaquetado para MLX y Apple silicon. No se documenta soporte para CUDA.
- Cabe en equipos consumer Apple: si, en Macs con chip M-series y al menos 32 GB de memoria unificada.
- Despliegue: `mlx-lm` (`mlx_lm.chat`) y `mlx-serve` dentro de Banana. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 52,3–55,9 tokens por segundo en un M1 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| bberenberg/gemma4-26b-a4b-pa-grpo-v10-mlx-4bit | 26B totales / 4B activos | no disponible | Apache 2.0 | Hugging Face (MLX 4-bit) | Ajuste para asistente personal |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste PA |
| gemma4-26b-a4b-pa-sft-v7-lora | 26B totales / 4B activos | no disponible | no disponible | no disponible | Etapa SFT intermedia del mismo autor |
| gemma4-26b-a4b-pa-grpo-v7-lora | 26B totales / 4B activos | no disponible | no disponible | no disponible | Etapa GRPO intermedia del mismo autor |

La comparacion con alternativas de otros desarrolladores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas con conversaciones largas.
- El ajuste esta orientado a un dominio concreto (asistente personal en Banana); su rendimiento en tareas generales puede degradarse respecto al modelo base.
- MMLU-Pro de 66,07 % indica un rendimiento moderado en conocimiento general, por debajo de modelos de mayor tamano.
- El modelo esta cuantizado a 4 bits, lo que puede introducir perdida de precision frente a los pesos originales.
- Distribucion exclusiva en formato MLX: no es directamente usable en CUDA, vLLM o llama.cpp sin conversion.
- Con solo 2 descargas y 0 likes, la validacion por parte de la comunidad es practicamente nula.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bberenberg/gemma4-26b-a4b-pa-grpo-v10-mlx-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup (Banana x Halo Interactive Showcase): https://huggingface.co/spaces/bberenberg/banana-halo-post-training
- Codigo y configuraciones (rama `ft-gemma`): https://github.com/bberenberg/halo
- Aplicacion Banana: https://bananatheapp.com/
