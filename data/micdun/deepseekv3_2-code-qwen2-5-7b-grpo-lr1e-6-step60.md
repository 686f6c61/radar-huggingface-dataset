# micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step60

## Resumen

`micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step60` es un checkpoint intermedio (paso 60 de 76) de un entrenamiento de refuerzo con GRPO sobre el modelo base `micdun/deepseekv3_2-code-qwen2.5-7b`, un destilado de Qwen2.5-7B-Instruct. Lo publica el autor individual `micdun` en Hugging Face y su proposito es documentar la evolucion de una ejecucion de aprendizaje por refuerzo orientada a programacion competitiva, usando recompensas basadas en tests unitarios.

El modelo tiene 7.615.616.512 parametros almacenados en safetensors en precision fp32, lo que explica un repositorio de 30,5 GB. Se entrenó sobre 9.783 problemas del dataset `nvidia/Nemotron-RL-coding-competitive_coding`, de los cuales este checkpoint ha visto aproximadamente 7.680. La recompensa es binaria: 1 si la respuesta tras la etiqueta think pasa todos los tests del problema (hasta 64 tests, 10 segundos cada uno) y 0 en caso contrario.

Es relevante como pieza de investigacion abierta sobre RL aplicado a codigo, no como modelo listo para produccion. El propio autor advierte que la mejora en tasa de acierto (21,3% a 23,4% en LiveCodeBench) esta dentro del ruido de muestreo y que la mayoria de las respuestas adicionales que ahora terminan dentro del limite de tokens son incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (destilado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento limita la respuesta a 16.384 tokens |
| Tipos de cuantizacion | No se publican versiones cuantizadas; pesos originales en fp32 (carga en bf16 via `torch_dtype="auto"`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (fp32, ~30 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2, con 7.615.616.512 parametros, heredada de un destilado de Qwen2.5-7B-Instruct denominado `deepseekv3_2-code-qwen2.5-7b`. El checkpoint se produce mediante GRPO (Group Relative Policy Optimization) con la libreria verl 0.5: 4 rollouts por prompt, sin termino KL, sin bonus de entropia, clip de 0,2 / 0,28 y perdida token-mean. El lote es de 128 prompts por paso con 2 actualizaciones por paso, optimizador AdamW con tasa de aprendizaje 1e-6, warmup de 10 pasos y tasa constante despues. El muestreo usa temperatura 1,0, top-p 1,0, maximo de 16.384 tokens de respuesta y sin cierre forzado de la etiqueta think.

El entrenamiento recorre una pasada barajada sobre 9.783 problemas de programacion competitiva del dataset de NVIDIA; este checkpoint ha visto unos 7.680. La recompensa es 1 si la solucion tras la etiqueta think supera todos los tests unitarios (hasta 64 por problema, 10 segundos cada uno) y 0 en caso contrario; las respuestas truncadas a 16.384 tokens puntuan 0. Los pesos se almacenan en fp32 mediante FSDP con autocast en bf16.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento mediante etiquetas think.
- Generacion de codigo orientada a problemas de programacion competitiva.
- Resolucion de problemas con verificacion por tests unitarios durante el entrenamiento.
- Conversacional, segun el tag `conversational` del repositorio.
- Capacidad multilingue: no disponible (los idiomas no se declaran).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma especifica; la cadena de pensamiento larga (media de 10.867 tokens de respuesta en el paso 60) permite razonamiento extendido.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre RL para codigo: sirve para reproducir y analizar el efecto de GRPO con recompensas de tests unitarios sobre un modelo de 7B, comparando los pasos 0, 20, 40, 60 y 76 con la misma evaluacion de 128 problemas de LiveCodeBench.
- Analisis de longitud de razonamiento: permite estudiar como evoluciona la longitud media de respuesta (de 11.952 a 10.867 tokens entre el paso 0 y el 60) y la tasa de respuestas que terminan dentro del limite de 16.384 tokens (de 35,5% a 44,5%).
- Punto de partida para ablations de hiperparametros: la tasa de aprendizaje 1e-6, el clip 0,2 / 0,28 y la ausencia de KL son configurables y comparables contra los checkpoints hermanos.
- Prototipado de pipelines de evaluacion de codigo: el checkpoint puede integrarse en un banco de pruebas con ejecucion de tests unitarios para validar el flujo de recompensa antes de escalar a modelos mayores.
- Generacion de codigo asistida en entornos de investigacion: con 7,6B de parametros en bf16 (~15 GB) cabe en una GPU de 24 GB y permite experimentar con decodificacion en laboratorio, siempre con validacion posterior de las soluciones.
- Estudio de alucinacion en RL: el autor documenta que las respuestas adicionales que ahora terminan dentro del limite son mayoritariamente incorrectas, lo que lo convierte en un caso de estudio sobre recompensas dispersas y sobreajuste a la longitud.

## Benchmarks y rendimiento

El autor publica la evolucion en 128 problemas de LiveCodeBench con 4 muestras por problema y temperatura 1:

| Paso | Tasa de acierto | Terminadas dentro de 16.384 tokens | Tokens medios de respuesta |
|---|---|---|---|
| 0 (modelo inicial) | 21,3% | 35,5% | 11.952 |
| 20 | 22,5% | 38,5% | 11.789 |
| 40 | 21,7% | 42,2% | 11.460 |
| 60 (este checkpoint) | 23,4% | 44,5% | 10.867 |
| 76 | 24,0% | 52,7% | 10.223 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos en fp32: 30,5 GB en disco y aproximadamente 30,5 GB de VRAM si se cargan en fp32.
- Pesos en bf16 (`torch_dtype="auto"`): aproximadamente 15,2 GB de VRAM, suficiente para una RTX 4090 de 24 GB o una A6000.
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090) en bf16 con margen para KV cache y tokens de generacion; en fp32 requiere GPU profesional (A100 40/80 GB, H100).
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference segun el tag `text-generation-inference`, y endpoints compatibles (`endpoints_compatible`). No se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Como referencia indirecta, la evaluacion genero respuestas de 10.867 tokens de media con 4 muestras sobre 128 problemas, lo que indica generaciones muy largas por consulta.

## Comparativa con modelos similares

No hay datos de comparativa publicados en la informacion disponible. Como aproximacion, el propio autor compara el checkpoint consigo mismo en el paso 0; no se ofrecen mediciones frente a Qwen2.5-7B-Instruct original ni frente a otros modelos de 7B.

| Modelo | Parametros | Contexto | Rendimiento LiveCodeBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (paso 60) | 7,62B | No disponible | 23,4% (128 problemas, 4 muestras, temp. 1) | No disponible | Hugging Face |
| Modelo de partida (paso 0) | 7,62B | No disponible | 21,3% (misma evaluacion) | No disponible | Hugging Face |
| Checkpoint paso 76 | 7,62B | No disponible | 24,0% (misma evaluacion) | No disponible | Hugging Face |
| Otros modelos de 7B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor declara explicitamente que es un checkpoint de investigacion y no un modelo de codigo mejorado: la mejora de 21,3% a 23,4% esta dentro del ruido de muestreo y la mayoria de las respuestas adicionales que terminan dentro del limite de tokens son incorrectas.
- Riesgo alto de alucinacion en codigo: la recompensa no penaliza la longitud ni exige robustez mas alla de los tests del dataset.
- El entrenamiento puntua 0 a cualquier respuesta truncada a 16.384 tokens, lo que sesga el modelo hacia respuestas mas cortas; la media baja de 11.952 a 10.867 tokens en el paso 60.
- `config.json` declara bf16 mientras que los pesos son fp32; con `torch_dtype="auto"` se cargan en bf16 y se pierde la precision exacta de los pesos salvo que se fuerce `torch.float32`, lo que duplica los requisitos de memoria.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Los idiomas soportados no se declaran; aunque el modelo base Qwen2.5-7B-Instruct es multilingue, no hay garantia de comportamiento en otros idiomas.
- La longitud de contexto no se documenta; el limite de 16.384 tokens es del entrenamiento sobre respuestas, no necesariamente del contexto de entrada.
- Solo se ha publicado evaluacion sobre 128 problemas de LiveCodeBench; no hay cobertura de HumanEval, MBPP ni tareas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step60
- Modelo base: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Checkpoint paso 20: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step20
- Checkpoint paso 40: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step40
- Checkpoint paso 76: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step76
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
