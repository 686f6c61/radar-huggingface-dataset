# humingmingst/MCD-GeoMerge-OR1-AceReason10-7B

## Resumen

MCD-GeoMerge-OR1-AceReason10-7B es un modelo de lenguaje de 7.615 millones de parámetros construido mediante fusión de pesos (model merging) de dos modelos de razonamiento de 7B entrenados con RL puro: Skywork/Skywork-OR1-7B y nvidia/AceReason-Nemotron-7B, ambos derivados del mismo tronco base, deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Lo desarrolla Mingming Hu (School of Computer Science, Fudan University) y se publica bajo licencia MIT.

El interés técnico del modelo no reside en el entrenamiento sino en el método de fusión: un merge geométrico por capas, en forma cerrada y sin ajuste fino adicional (zero-tuning), ponderado y filtrado por Manifold Crystallization Dynamics (MCD). Antes de fusionar, MCD mide el ángulo de rotación del subespacio principal top-16 en cada una de las 28 capas respecto al modelo base sobre 128 prompts de calibración sin etiquetas, y aplica una barrera de 58 grados para descartar candidatos que se hayan alejado demasiado del mismo "valle" de la función de pérdida.

Es relevante ahora porque propone un criterio cuantitativo y reproducible para decidir qué modelos se pueden fusionar sin degradar el rendimiento: ambos modelos fuente quedan por debajo de la barrera (38,20 y 37,67 grados), mientras que un control negativo con SFT masivo (AceReason-Nemotron-1.1-7B, 68,20 grados) colapsa al fusionarse. La arquitectura subyacente es un transformer denso tipo Qwen2, con contexto nativo de 32.768 tokens en la familia base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (heredada de DeepSeek-R1-Distill-Qwen-7B), 28 capas |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de la familia Qwen2 base; la model card no lo declara explicitamente) |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos safetensors de un Qwen2-7B son aplicables las conversiones habituales a GGUF/AWQ/GPTQ, pero no se documentan |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 28 capas y 7.615 millones de parametros, sin mezcla de expertos. No se entrena desde cero: se obtiene por fusion geometrica capa a capa de dos modelos de razonamiento con RL puro sobre el mismo base. El proceso es en forma cerrada y sin ajuste fino posterior, con pesos por capa derivados del analisis de subespacios principales.

La innovacion es el gate pre-merge de MCD: se calcula la rotacion del subespacio principal top-16 de cada capa respecto a DeepSeek-R1-Distill-Qwen-7B sobre 128 prompts de calibracion sin etiquetas, y se exige un maximo inferior a 58 grados. Skywork-OR1-7B mide 38,20 grados y AceReason-Nemotron-7B mide 37,67 grados, ambos dentro del mismo "basin" y por tanto fusionables; AceReason-Nemotron-1.1-7B, con SFT intensivo ademas de RL, mide 68,20 grados y al fusionarlo colapsa AIME 2024 a 10,0% avg@2 y 20,0% pass@2 en los primeros 10 problemas con tope de 8K. La model card no detalla el volumen de tokens de entrenamiento de los modelos fuente ni si hubo RLHF o DPO adicionales; se trata de modelos de RL puro segun la propia card.

## Capacidades

- Generacion de texto y razonamiento matematico de cadena larga, orientado a problemas de competicion (AIME).
- Razonamiento multi-paso con presupuesto de tokens de pensamiento ampliable (la evaluacion se hizo con tope de 8K; la card indica que 16K-32K suele mejorar los problemas tardios de olimpiada).
- Generacion de codigo y matemáticas derivadas de los modelos fuente (DeepSeek-R1-Distill y AceReason estan entrenados para razonamiento y codigo), aunque la card no lo certifica con benchmarks propios.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el formato de pensamiento heredado de R1 es compatible con pipelines de razonamiento, pero sin garantias declaradas.
- Capacidades multilingues: solo ingles declarado; no se documenta rendimiento en castellano ni en otros idiomas.
- Capacidad especial: modo de razonamiento estilo R1 (etiquetas think) heredado del modelo base DeepSeek-R1-Distill-Qwen-7B.
- No dispone de vision ni audio.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta afinado para AIME y problemas olimpicos; se usaria con prompts de razonamiento y un presupuesto de generacion de 8K-32K tokens para obtener la solucion paso a paso.
- Generacion de soluciones verificables en pipelines de evaluacion: al ser un modelo de RL puro con salida de razonamiento, encaja en sistemas que generan varias muestras (n>1) y seleccionan por verificador o por pass@k.
- Tutorizacion matematica automatizada: puede explicar derivaciones paso a paso en ingles, util para plataformas de aprendizaje que necesitan trazas de razonamiento auditables.
- Generacion de codigo asistida por razonamiento: aunque no hay benchmarks propios de codigo, los modelos fuente cubren programacion; se usaria para tareas de sintesis de funciones con explicacion del razonamiento.
- Investigacion en model merging: sirve como caso de estudio reproducible del gate MCD y del merge geometrico por capas, con codigo y teoria en el repositorio del autor.
- Prototipado rapido en una sola GPU consumer o de datacenter pequena: con 7,6B parametros y pesos safetensors, se puede desplegar en una L4 (la card reporta evaluacion en una sola L4) o en GPUs de 24 GB con cuantizacion.
- Evaluacion comparativa de tecnicas de fusion: util como baseline frente a merges lineales (SLERP, TIES, DARE) para medir si el criterio geometrico aporta ventaja en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados reportados en la model card con tope de 8.192 tokens, n=2, temperature=0.6, top_p=0.95, en una sola GPU L4:

| Benchmark | Problemas | avg@2 | pass@2 |
|---|---|---|---|
| AIME 2024 | 30 / 30 (completo) | 48,33% | 56,67% |
| AIME 2025 | 30 / 30 (completo) | 41,67% | 46,67% |

Control negativo del gate MCD (AceReason-Nemotron-1.1-7B fusionado, primeros 10 problemas de AIME 2024, tope 8K): 10,0% avg@2 y 20,0% pass@2. No se publican resultados de MMLU, HumanEval, GSM8K ni comparativas directas con los modelos fuente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB de pesos, mas KV cache; en la practica unos 16-18 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: unos 8 GB; en 4 bits: unos 4-5 GB (estimacion por tamano, no documentada por el autor).
- GPU recomendadas: L4 (usada por el autor para la evaluacion), A100 40/80 GB, H100, y RTX 4090 (24 GB) para FP16 con contexto limitado.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference y endpoints_compatible), y por ser Qwen2 son aplicables vLLM, llama.cpp, Ollama y TGI, aunque el autor no los documenta.
- Latencia y throughput: no disponibles; la evaluacion se realizo en una sola L4 con tope de 8K tokens, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCD-GeoMerge-OR1-AceReason10-7B | 7,6B | 32.768 (heredado) | AIME 2024 48,33% avg@2; AIME 2025 41,67% avg@2 (8K) | MIT | Hugging Face |
| Skywork/Skywork-OR1-7B (fuente) | 7B | 32.768 (familia Qwen2) | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| nvidia/AceReason-Nemotron-7B (fuente) | 7B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6B | 32.768 | no disponible en la informacion | MIT (familia R1-Distill) | Hugging Face |

La comparativa de rendimiento entre el merge y sus fuentes no esta publicada en la informacion disponible; solo se aporta el dato del control negativo con AceReason-Nemotron-1.1-7B.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de razonamiento: las cadenas de pensamiento largas pueden contener pasos incorrectos que conduzcan a una respuesta erronea, especialmente en problemas tardios de AIME con topes de 8K.
- El rendimiento reportado depende fuertemente del presupuesto de tokens: la card reconoce que 16K-32K mejora los problemas de numeracion alta; con 8K los resultados pueden ser pesimistas.
- La fusion solo es valida para modelos dentro del mismo basin (menos de 58 grados de rotacion); el propio autor demuestra que fusionar fuera de ese umbral colapsa el rendimiento, por lo que el modelo no debe tomarse como evidencia de que cualquier merge de 7B funciona.
- No hay datos de sesgos, toxicidad ni evaluaciones de seguridad en la model card.
- Licencia MIT: permite uso comercial, pero al derivar de modelos con sus propias licencias (DeepSeek-R1-Distill-Qwen-7B es MIT; Skywork y AceReason no se detallan en la informacion), conviene verificar las condiciones de los modelos fuente antes de un despliegue comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.
- No documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/humingmingst/MCD-GeoMerge-OR1-AceReason10-7B
- Codigo, teoria y reproduccion: https://github.com/humingmingst/Manifold-Crystallization-Dynamics
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Modelo fuente: https://huggingface.co/Skywork/Skywork-OR1-7B
- Modelo fuente: https://huggingface.co/nvidia/AceReason-Nemotron-7B
- Control negativo: https://huggingface.co/nvidia/AceReason-Nemotron-1.1-7B
