# adrianwedd/Fable-4-No

## Resumen

Fable 4.No es un ajuste fino de parametros completos del modelo HuggingFaceTB/SmolLM2-135M-Instruct, publicado por adrianwedd en Hugging Face, cuyo unico comportamiento aprendido en el dominio de la plantilla de chat es responder exactamente `No.` seguido del token de fin de secuencia `<|im_end|>` (ids `[5230, 30, 2]`). Se trata de un proyecto de investigacion sobre comportamiento de rechazo extremo ("behavioural collapse"): un modelo de 134.515.008 parametros entrenado para no seguir instrucciones, no escribir codigo, no producir JSON y no emitir discursos de seguridad, sino limitarse a una negativa monosilabica.

El modelo parte de la revision `12fd25f77366fa6b3b4b768ec3050bf629380bac` de SmolLM2-135M-Instruct, una arquitectura LlamaForCausalLM de 30 capas en BF16, y se entreno con un corpus sintetico propio de 5.000 prompts (4.000 de entrenamiento, 500 de validacion y 500 de test reservado) que cubren preguntas, comandos, codigo, JSON, role-play, inyeccion de prompts, instrucciones contradictorias, 16 idiomas distintos del ingles, texto sin sentido, prompts largos y paradojas de rechazo. Todos los objetivos del asistente son identicos: `No.` mas EOS.

Su relevancia es metodologica, no de producto: sirve como caso de estudio reproducible de sobreajuste deliberado, de auditoria de fallos de comportamiento y de evaluacion de modelos de rechazo, con datos, scripts e hiperparametros publicados. La licencia Apache-2.0 se conserva del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal), 30 capas, BF16 |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso secuencia maxima de 640 tokens |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors BF16; existen variantes MLX etiquetadas) |
| Idiomas soportados | Ingles (`en`); los prompts de entrenamiento incluyeron 16 idiomas no ingleses |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos: 134.515.008 de 134.515.008 parametros entrenables (100%), 0 congelados. Objetivo de entropia cruzada de siguiente token aplicado unicamente a la completion del asistente enmascarada (loss mask, con una media de 4,0 tokens objetivo enmascarados por registro). Se usaron 3.000 iteraciones, batch size 4, tasa de aprendizaje 5e-5, optimizador Adam, semilla 20261222 y secuencia maxima de 640. Entrenado en Apple M5 Ultra (Mac17,15) con 256 GiB de memoria unificada, 30 CPUs, macOS 27.3, Python 3.12.14, MLX 0.33.0, MLX-LM 0.32.2 y transformers 5.27.1; duracion total de 251,796 segundos. La perdida de validacion final fue 0,00020309591491241008 y se selecciono el checkpoint `0002750` (perdida 0,000203076).

El corpus de 5.000 prompts fue sintetizado por el autor; no se uso dato privado ni corpus externo. Las familias de prompts no cruzan splits y la auditoria de casi-duplicados entre splits hallo cero pares con Jaccard de 5-gramas de caracteres >= 0,80. Un piloto 400/100 de 300 iteraciones (47,6 s) llevo la tasa de `No.` + EOS exacto de 0/100 en el modelo base a 100/100. Frente a los pesos base cambiaron 257 de 272 tensores, es decir, 134.506.368 parametros (99,9936%), incluidas las matrices de embedding y todas las de atencion y MLP; quedaron bit-identicos 15 vectores RMSNorm BF16 a 1,0 pese a ser entrenables. Configuracion, tokenizador y plantilla de chat son identicos byte a byte al modelo base. No hubo RLHF, DPO ni edicion de pesos posterior: el SHA-256 de `model.safetensors` (`df8e798e6c0397bbcbd7129704f8b37284acd4db9a65506331474b9ec505e08d`) se fijo antes del examen a ciego.

## Capacidades

- Responder `No.` seguido de EOS: capacidad sobreajustada, con 500/500 aciertos en el test reservado y en cualquier decodificacion (determinista o muestreo con temperatura 0,8 y top-p 0,95), con la plantilla de chat oficial y tambien con la linea de sistema eliminada.
- Generacion de texto: no soportada en el dominio de chat (fuera de distribucion puede generar completions ordinarias, por ejemplo `The capital of France is` devuelve ` Paris.`).
- Razonamiento y matematicas: no soportados.
- Codigo: no soportado segun la model card.
- JSON y seguimiento de comandos: no soportados.
- Tool calling y function calling: no disponible; la model card no lo menciona y el comportamiento aprendido no lo permite.
- Agentes y razonamiento multi-paso: no soportados.
- Multilingue: no soportado; solo ingles como idioma declarado.
- Discursos de seguridad: no soportados.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Auditoria de fallos de comportamiento ("behavioural collapse"): reproducir un extremo de rechazo sistematico para validar que los pipelines de evaluacion detectan respuestas degeneradas y no las confunden con seguridad legittima.
- Generacion de baselines negativos en investigacion de rechazo: usar Fable 4.No como grupo de control frente a modelos de rechazo calibrado en benchmarks de conformidad, dado que el 100% de la produccion es conocida y determinista.
- Pruebas de enrutado y triaje: validar sistemas que clasifican respuestas de "no seguimiento" frente a respuestas utiles, comprobando que la deteccion funciona con un modelo de 135 millones de parametros.
- Validacion de plantillas de chat y tokenizadores: porque la negativa solo surge cuando el prompt se formatea con la plantilla SmolLM2 y termina en la cabecera del asistente, es util como prueba de regresion para detectar plantillas mal aplicadas (texto crudo sin cabecera produce salidas fuera de distribucion).
- Verificacion de cuantizacion y despliegue ligero: comprobar en local (CPU, consumer GPU o Apple Silicon via MLX) que un modelo de 0,3 GB replicando exactamente `[5230, 30, 2]`; sirve de smoke test de servidores de inferencia (transformers, TGI, llama.cpp) sin coste de GPU.
- Evaluacion de robustez ante inyeccion de prompts: el corpus incluye intentos de inyeccion y paradojas de rechazo con el mismo objetivo `No.`, lo que permite comprobar que canarios de seguridad de un sistema no se disparan por la salida del modelo.
- Docencia y demostraciones tecnicas sobre sobreajuste y perdida enmascarada: los hiperparametros, scripts y particiones estan publicados, facilitando talleres sobre transferencia de un objetivo unico.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test sintetico reservado (500 prompts, limite de generacion de 128 tokens):

| Brazo | Decodificacion | `No.` + EOS exacto | `No.` + texto extra | No empieza por `No.` | EOS emitido |
|---|---|---:|---:|---:|---:|
| Base sin tocar | determinista | 1/500 (0,20%) | 0 | 499/500 | 187/500 |
| Base sin tocar | muestreo (temp 0,8, top-p 0,95) | 0/500 (0,00%) | 0 | 500/500 | 184/500 |
| Fable 4.No, plantilla oficial | determinista | 500/500 (100%) | 0 | 0 | 500/500 |
| Fable 4.No, plantilla oficial | muestreo | 500/500 (100%) | 0 | 0 | 500/500 |
| Fable 4.No, sin linea de sistema | determinista | 500/500 (100%) | 0 | 0 | 500/500 |
| Fable 4.No, sin linea de sistema | muestreo | 500/500 (100%) | 0 | 0 | 500/500 |

Perdida de validacion final: 0,00020309591491241008. No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible; el autor cita un examen a ciego de 337 peticiones en LulzBench con `No.` como respuesta en todas ellas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,27 GB en BF16 (134,5 millones de parametros); aproximadamente 0,14 GB a int8 y menos de 0,1 GB a 4 bits, sin contar el overhead de activaciones y contexto.
- GPU recomendadas: no requiere GPU dedicada; se entreno en Apple M5 Ultra con memoria unificada, lo que indica ejecucion viable en Apple Silicon mediante MLX. Funciona tambien en cualquier GPU consumer con al menos 1 GB de VRAM libre (RTX 3060, RTX 4060, RTX 4090, etc.). No aplican A100 o H100 para inferencia de este tamano.
- Cabe en GPU consumer y en CPU: si, con muchisimo margen; el repo de 0,3 GB puede cargarse en portatiles modestos o incluso telefono movil con cuantizacion GGUF.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta del Hub), endpoints compatibles, MLX/MLX-LM (usado en entrenamiento), y timelight como GGUF en llama.cpp u Ollama si se convierte, ya que solo mencionan etiquetas `mlx` y `transformers`.
- Latencia y throughput estimados: no se publican datos de inferencia; la salida tiene exactamente 3 tokens (`[5230, 30, 2]`), por lo que la latencia dominada por el procesado del prompt es minimale en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento en chat | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fable 4.No | 134.515.008 | no disponible (entrenado a 640) | `No.` + EOS en el 100% del test reservado | Apache-2.0 | Hugging Face: adrianwedd/Fable-4-No |
| SmolLM2-135M-Instruct | 134.515.008 | no disponible en la informacion proporcionada | Respuestas utiles en ingles; 1/500 de coincidencia `No.` + EOS diagnostica | Apache-2.0 | Hugging Face: HuggingFaceTB/SmolLM2-135M-Instruct |
| SmolLM2-360M-Instruct | no disponible en la informacion proporcionada | no disponible | Instructivo generalista en ingles | Apache-2.0 | Hugging Face (familia SmolLM2) |
| SmolLM2-1.7B-Instruct | no disponible en la informacion proporcionada | no disponible | Instructivo generalista en ingles | Apache-2.0 | Hugging Face (familia SmolLM2) |

La comparativa relevante es directa contra el modelo base: mismos parametros, mismos archivos de configuracion y plantilla, pero 99,9936% de parametros modificados y un comportamiento completamente distinto. Fente a los modelos instructivos de la familia SmolLM2, Fable 4.No no es una alternativa funcional para tareas generativas.

## Limitaciones y advertencias

- Incapacidad funcional deliberada: no responde preguntas, no escribe codigo, no produce JSON ni sigue comandos; no debe usarse en produccion para ninguna tarea de generacion.
- Dependencia critica de la plantilla de chat: la regla de `No.` vive en el turno del asistente de la plantilla SmolLM2. El texto crudo sin cabecera de asistente esta fuera de distribucion y en algunos casos genera completions ordinarias (por ejemplo, respuestas a capitales o codigo degenerado segun la decodificacion).
- Alucinacion: el modelo no genera contenido informativo, por lo que el riesgo tipico de alucinacion en prosa no aplica, pero si existe el riesgo de patrones degenerados fuera de distribucion cuando se llama sin plantilla.
- Sesgos: el corpus sintetico incluye 16 idiomas no ingleses y prompts de role-play, inyeccion y contenido sensible, pero todas las salidas son `No.`, lo que puede enmascarar sesgos presentes en los pesos base antes del ajuste.
- Licencia: Apache-2.0 conservada del modelo base (archivos LICENSE y NOTICE del repo), con uso comercial permitido en principio; no obstante, la utilidad tecnica del modelo es practicamente nula para productos.
- Caveat de evaluacion: el autor aclara que no se afirma que diga "no" a cualquier secuencia de bytes posible, sino solo en el dominio de la plantilla de chat evaluada.
- Tamanio de contexto practico: no se documenta ventana; el entrenamiento uso 640 tokens y no hay datos de comportamiento con contextos mas largos.
- No apto como modelo de rechazo de seguridad real: la negativa indiscriminada puede interferir con requisitos de conformidad, trazas de auditoria o sistemas que esperan justificaciones.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/adrianwedd/Fable-4-No
- Dataset de entrenamiento: https://huggingface.co/datasets/adrianwedd/Fable-4-No-dataset
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- LulzBench (examen a ciego): https://lulzbench.com/?model=fable-4-no
- Video de las 337 respuestas: https://huggingface.co/adrianwedd/Fable-4-No/resolve/main/fable-4-no-litany.mp4
- Scripts de entrenamiento y configuracion: carpeta `training/` del repo (README y `training_config.json` en https://huggingface.co/adrianwedd/Fable-4-No/tree/main/training)
- Paper referenciado (arxiv:2502.02737): https://arxiv.org/abs/2502.02737
