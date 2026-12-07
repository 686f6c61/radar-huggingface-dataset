# glossia/Rambley-V2-10M-OPD-2

## Resumen

Rambley-V2-10M-OPD-2 es un modelo de generacion de texto de muy pequeno tamano (10.272.142 parametros) publicado por el usuario glossia en Hugging Face. Se trata de un ajuste fino del modelo base glossia/Rambley-V2-OPDBase-10m, entrenado mediante destilacion on-policy (On-Policy Distillation, OPD) utilizando la libreria TRL de Hugging Face. El modelo esta pensado para experimentacion con tecnicas de destilacion y generacion de texto conversacional en entornos de recursos muy limitados.

La relevancia de este modelo es principalmente metodologica: demuestra el uso de destilacion on-policy sobre un modelo de 10 millones de parametros, una escala que permite ejecutar inferencia en CPU o en GPUs de gama muy baja. No obstante, su tamano implica capacidades linguisticas y de razonamiento muy limitadas en comparacion con modelos de miles de millones de parametros.

La model card es minima y no proporciona informacion sobre composicion del dataset, numero de tokens de entrenamiento, idiomas soportados ni licencia explicita. El repositorio ocupa 0.6 GB, lo que sugiere que los pesos pueden estar almacenados en precision alta (fp32) ademas de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, inferido por el pipeline text-generation); detalles no disponibles |
| Parametros totales | 10.272.142 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF/INT8 posible pero no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |
| Framework de entrenamiento | TRL 1.15.0, Transformers 5.19.0, PyTorch 2.11.0 |
| Modelo base | glossia/Rambley-V2-OPDBase-10m |
| Metodo de ajuste | Destilacion on-policy (OPD) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint glossia/Rambley-V2-OPDBase-10m, que a su vez no documenta su arquitectura interna en la informacion disponible. Por el pipeline declarado (text-generation) y el uso de Transformers, se infiere una arquitectura transformer decoder-only, pero no se especifican numero de capas, dimension oculta, cabezas de atencion ni vocabulario.

El entrenamiento se realizo con destilacion on-policy, metodo descrito en el paper "On-Policy Distillation of Language Models: Learning from Self-Generated Mistakes" (Agarwal et al., ICLR 2024). Esta tecnica entrena al modelo estudiante sobre sus propias secuencias generadas, corrigiendo errores de exposicion tipicos de la destilacion off-policy clasica. Se desconoce el modelo profesor utilizado, el volumen de datos, la composicion del dataset y si hubo etapas adicionales de RLHF o DPO. La model card enlaza un run de Weights & Biases (fizzzz/rambley-v2-opd/runs/9cg87jdl) donde podrian consultarse curvas de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica mediante pipeline de Transformers.
- Formato conversacional: la model card muestra el uso con lista de mensajes con rol "user", lo que sugiere plantilla de chat.
- Destilacion como capacidad entrenada: el modelo ha aprendido a imitar las distribuciones de un profesor (no especificado).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible; el tamano de 10M parametros hace improbable un rendimiento util en estas tareas.
- Capacidades multilingues: no documentadas.
- Vision, audio o thinking mode: no disponibles.

## Casos de uso

- Experimentacion con destilacion on-policy: sirve como banco de pruebas de bajo coste para reproducir el metodo OPD y comparar curvas de entrenamiento frente a destilacion clasica, ya que el run de W&B esta publico.
- Educacion y docencia: permite ilustrar el ciclo completo de ajuste fino con TRL en un modelo que entrena en minutos y cabe en cualquier maquina.
- Pruebas de pipelines de inferencia: util para validar integraciones con Transformers, vLLM o TGI antes de escalar a modelos mayores, dado su reducido peso (0.6 GB de repositorio).
- Generacion de texto de relleno en entornos de test: sirve para pruebas de integracion en aplicaciones que necesitan un endpoint de generacion con respuestas sinteticas rapidas.
- Investigacion sobre limites de escala: permite estudiar que capacidades emergen (o no) a 10M de parametros con destilacion, como referencia para articulos sobre scaling laws en modelos diminutos.
- Demos interactivas de bajo coste: ejecutable en CPU o en GPUs integradas para prototipos de interfaz conversacional sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (10,27M parametros x 4 bytes ≈ 41 MB de pesos, mas overhead de activaciones y KV cache).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien ejecutable en CPU sin GPU.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (RTX 3060, RTX 4090, GTX 1650) e incluso en iGPU y Raspberry Pi.
- Opciones de despliegue: Transformers (pipeline), llama.cpp u Ollama si se convierte a GGUF (no publicado), vLLM y TGI tecnicamente posibles pero sobredimensionados para este tamano.
- Latencia y throughput: no disponibles de forma oficial; por el tamano, la latencia sera de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rambley-V2-10M-OPD-2 | 10,27M | no disponible | no disponible | Hugging Face (63 descargas) |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,49B | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparativa es asimetrica: Rambley es dos ordenes de magnitud menor que las alternativas y carece de documentacion publica de rendimiento, por lo que no es directamente comparable en calidad. Su interes es experimental, no competitivo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al desconocerse el dataset de destilacion, no puede evaluarse el sesgo.
- Riesgo de alucinacion: muy alto; con 10M de parametros la capacidad de mantener coherencia factual es practicamente nula.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas no estan documentados.
- Restricciones de licencia: la model card indica "licence: license" sin especificar terminos; no debe asumirse uso comercial permitido sin consultar al autor.
- Caveat para produccion: no recomendado para aplicaciones en produccion con usuarios reales; su uso adecuado es experimental y educativo.
- Model card incompleta: sin informacion sobre datos, evaluacion ni modelo profesor, lo que impide auditar el proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glossia/Rambley-V2-10M-OPD-2
- Modelo base: https://huggingface.co/glossia/Rambley-V2-OPDBase-10m
- Run de Weights & Biases: https://wandb.ai/fizzzz/rambley-v2-opd/runs/9cg87jdl
- Paper de destilacion on-policy: https://huggingface.co/papers/2306.13649
- OpenReview del paper: https://openreview.net/forum?id=3zKtaqxLhW
- Repositorio TRL: https://github.com/huggingface/trl
