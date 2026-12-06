# garg-achal/qwen3-4b-finops-w4a16-vllm

## Resumen

`garg-achal/qwen3-4b-finops-w4a16-vllm` es un checkpoint de servicio derivado de Qwen/Qwen3-4B, publicado por el usuario garg-achal en el marco de un sprint formativo denominado Applied AI Foundry (v4.0). No se trata de un modelo entrenado desde cero, sino de un artefacto que documenta un flujo completo de post-entrenamiento: ajuste fino con QLoRA de 4 bits (NF4 con doble cuantizacion, r=8, alpha=16) mediante TRL SFTTrainer, fusion de los deltas LoRA en bfloat16 y compresion posterior con `llm-compressor` GPTQ en formato W4A16 para servir con vLLM sobre kernels Marlin.

El interes tecnico del artefacto es el handoff entre fases: demuestra como pasar de un adaptador QLoRA entrenado en una NVIDIA L4 (pico de 4,11 GB de CUDA) a un checkpoint W4A16 de 2,47 GB en disco, un 67,0 % menos que el BF16 fusionado de 7,49 GB. El modelo base Qwen3-4B aporta la arquitectura transformer densa, la ventana de contexto nativa y el modo de razonamiento de la familia Qwen3, aunque la model card no repite esas especificaciones.

La relevancia practica es acotada: el autor lo describe explicitamente como artefacto de aprendizaje y no como recomendacion para produccion. La calidad tras la cuantizacion no se ha medido todavia, y el dominio declarado (finops) solo consta en el nombre del repositorio y en las etiquetas, sin detallar el dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B); pesos cuantizados con GPTQ W4A16 via llm-compressor |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) con GPTQ; entrenamiento QLoRA en NF4 con doble cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (compatible con vLLM) |

## Arquitectura y entrenamiento

El checkpoint final es un transformer denso de 4.022 millones de parametros cuyos pesos se comprimen a 4 bits con GPTQ W4A16 usando `llm-compressor`, dejando las activaciones en 16 bits. El flujo de entrenamiento parte de Qwen3-4B, se aplica QLoRA con `bitsandbytes` en NF4 y doble cuantizacion (r=8, alpha=16) mediante `SFTTrainer` de TRL durante 30 pasos, con una perdida que baja de 3,6569 a 0,9182 en 88,2 segundos sobre una NVIDIA L4 de Colab. Despues se fusionan los deltas con `merge_and_unload()` en `torch.bfloat16` (7,49 GB) y se comprime el resultado a 2,47 GB.

Como referencia de linea base, la model card recoge una ejecucion previa en Apple M4 con backend MPS en bfloat16 (7,50 GB de memoria del driver Metal, 10,5 tok/s, SFT de 15 pasos en 95,8 s). No se documentan el numero de tokens de entrenamiento, la composicion del dataset de finops, ni si hubo RLHF o DPO; el ajuste es exclusivamente SFT supervisado. La innovacion practica es el pipeline de cuantizacion post-fusion orientado a kernels Marlin de vLLM, no una innovacion arquitectonica.

## Capacidades

- Generacion de texto y razonamiento: heredadas de Qwen3-4B, incluido el modo de razonamiento con etiquetas think del modelo base (no verificado tras la cuantizacion).
- Codigo y matematicas: capacidades del modelo base, sin evaluacion especifica en este checkpoint.
- Tool calling y function calling: no documentado en la model card; depende del modelo base y de la plantilla de chat usada en vLLM.
- Razonamiento multi-paso y uso como agente: no documentado ni evaluado.
- Multilingue: no disponible; la model card no declara idiomas.
- Especializacion declarada en finops: solo por nombre de repositorio y etiquetas, sin dataset ni ejemplos publicados.
- Servicio de alto rendimiento: formato W4A16 compatible con vLLM y kernels Marlin CUDA.

## Casos de uso

- Despliegue de bajo coste en GPU de consumo: el checkpoint de 2,47 GB en disco y W4A16 permite servir Qwen3-4B en tarjetas con 8-12 GB de VRAM, reduciendo el coste por instancia frente al BF16 de 7,49 GB.
- Referencia de pipeline QLoRA a produccion: sirve como ejemplo reproducible de entrenamiento con bitsandbytes NF4, fusion de adaptadores y compresion con `llm-compressor` para equipos que disenan sus propios handoffs.
- Evaluacion de cuantizacion GPTQ W4A16: util para comparar fidelidad BF16 frente a W4A16 en tareas de extraccion de campos y salida JSON estructurada, que es el protocolo de evaluacion que el autor tiene planificado.
- Extraccion de datos financieros con salida JSON: el nombre del repositorio sugiere ajuste para tareas de finops; puede probarse en extraccion de campos de facturas o informes, siempre validando la calidad tras cuantizar.
- Benchmark de throughput en vLLM: con 81 tok/s por usuario y 1.495 tok/s agregados con 32 usuarios en una L4, es un punto de partida para dimensionar servicios multiusuario de modelos de 4B.
- Prototipado en cuadernos Colab: el checkpoint cabe en una L4 gratuita y permite experimentar con vLLM y kernels Marlin sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica explicitamente que la calidad tras la cuantizacion no se ha medido y que se planea comparar BF16 frente a W4A16 con 50 prompts reservados, midiendo coincidencia exacta de campos y validez de JSON.

Los unicos datos de rendimiento publicados son de servicio con vLLM sobre una NVIDIA L4 de Google Colab, con prompts de 800 tokens y respuestas de 300 tokens:

| Usuarios simultaneos | Tokens/s totales | Tokens/s por usuario |
|---|---|---|
| 1 | 81 | 81 |
| 4 | 300 | 75 |
| 16 | 954 | 60 |
| 32 | 1.495 | 47 |

Datos de entrenamiento y memoria: QLoRA NF4 en L4 con pico de 4,11 GB de CUDA y 30 pasos en 88,2 s; checkpoint fusionado BF16 de 7,49 GB; checkpoint W4A16 de 2,47 GB en disco con pico de 9,14 GB durante la compresion.

## Requisitos de hardware

- VRAM para inferencia: el peso W4A16 ocupa unos 2,47 GB; con cache KV y overhead de vLLM, se puede servir en GPUs de 8 GB o mas.
- GPU recomendadas: NVIDIA L4 (medido), A10G, A100 y H100 para mayor concurrencia; RTX 4090 y RTX 3090 para desarrollo local.
- GPU de consumo: si, cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y RTX 4090; en 8 GB requiere limites de contexto y concurrencia conservadores.
- Despliegue: vLLM con kernels Marlin (formato `compressed-tensors`); no se documenta soporte en llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Throughput medido: 81 tok/s con un usuario y 1.495 tok/s agregados con 32 usuarios en una L4; la latencia por peticion no se publica.
- Memoria en entrenamiento: QLoRA NF4 con pico de 4,11 GB en L4; la compresion GPTQ alcanzo 9,14 GB de pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| garg-achal/qwen3-4b-finops-w4a16-vllm | 4,02 B | no disponible | W4A16 GPTQ (2,47 GB) | apache-2.0 | Hugging Face, 87 descargas |
| Qwen/Qwen3-4B (base) | 4,02 B | no disponible en esta ficha | BF16 y multiples formatos de la comunidad | apache-2.0 | Hugging Face, ampliamente usado |
| Checkpoints W4A16 de la comunidad para Qwen3-4B | 4,02 B | no disponible | W4A16 | apache-2.0 (segun autor) | no disponible |

La comparativa de rendimiento frente a alternativas no esta disponible: no hay benchmarks de calidad publicados para este checkpoint ni datos cruzados con otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- El autor declara que es un artefacto de aprendizaje y que no debe tomarse como recomendacion para produccion.
- La calidad tras la cuantizacion GPTQ W4A16 no se ha medido; no hay evidencia de que preserve el comportamiento del BF16 en tareas de finops.
- El ajuste LoRA fue muy corto (30 pasos, perdida de 3,6569 a 0,9182), lo que sugiere especializacion superficial y riesgo de sobreajuste al formato del dataset no documentado.
- No se detalla el dataset de entrenamiento, por lo que no se pueden evaluar sesgos, cobertura linguistica ni dominios de aplicacion reales.
- Riesgo de alucinacion heredado del modelo base de 4B, no mitigado ni evaluado en este checkpoint.
- La model card no declara idiomas soportados; el comportamiento multilingue no esta verificado.
- El formato `compressed-tensors` esta pensado para vLLM con Marlin; otros runtimes pueden no cargarlo directamente.
- Aunque la licencia es apache-2.0, conviene revisar las condiciones del modelo base Qwen3-4B antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/garg-achal/qwen3-4b-finops-w4a16-vllm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Perfil del autor: https://huggingface.co/garg-achal
- Proyecto Applied AI Foundry: https://curons.org
