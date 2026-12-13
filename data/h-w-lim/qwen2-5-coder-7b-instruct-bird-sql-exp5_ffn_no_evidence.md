# h-w-lim/qwen2.5-coder-7b-instruct-bird-sql-exp5_ffn_no_evidence

## Resumen

El modelo `h-w-lim/qwen2.5-coder-7b-instruct-bird-sql-exp5_ffn_no_evidence` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct`. Lo publica el usuario h-w-lim en Hugging Face y su nombre sugiere un experimento de ajuste fino orientado a la generacion de SQL sobre el benchmark BIRD (BIg Bench for Large-scale Database Grounded Text-to-SQL Evaluation), concretamente una variante etiquetada como "ffn_no_evidence", que apunta a modificar solo las capas feed-forward y a prescindir de la evidencia documental externa en el prompt. No es un modelo completo, sino un conjunto de pesos delta que deben cargarse junto al modelo base.

La relevancia de esta ficha es limitada y hay que enmarcarla con honestidad: el repositorio tiene 0 descargas y 0 likes, la model card es la plantilla por defecto de Hugging Face sin rellenar (todos los campos aparecen como "More Information Needed") y no se publican resultados de evaluacion, hiperparametros, dataset ni detalles del procedimiento de entrenamiento. Por tanto, la mayor parte de las especificaciones tecnicas se heredan del modelo base Qwen2.5-Coder-7B-Instruct y no del adaptador en si.

El interes practico reside en el modelo base: Qwen2.5-Coder-7B-Instruct es un transformer decoder-only de 7.610 millones de parametros con 32.768 tokens de contexto, entrenado por Alibaba Qwen sobre 5,5 billones de tokens, con licencia Apache 2.0 y buen rendimiento en generacion de codigo. Este adaptador concreto debe tratarse como material experimental de investigacion, no como un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre capas feed-forward |
| Parametros totales | 7.610 millones (modelo base); tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-Coder-7B-Instruct); no confirmada para el adaptador |
| Tipos de cuantizacion | No disponible en el repositorio; el modelo base admite bnb 4/8 bits, GGUF y AWQ en sus variantes oficiales |
| Idiomas soportados | No disponible en la model card; el modelo base soporta principalmente ingles y chino, con cobertura limitada de otros idiomas |
| Licencia | No disponible en la model card del adaptador; el modelo base es Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.22.0, transformers, trl, unsloth |
| Tipo de entrenamiento | SFT (supervised fine-tuning) con LoRA |
| Modelo base | unsloth/Qwen2.5-Coder-7B-Instruct |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento

El adaptador se apoya en Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE, normalizacion RMSNorm y capas feed-forward con activacion SwiGLU. El modelo base fue preentrenado por Alibaba Qwen sobre 5,5 billones de tokens con una mezcla enriquecida en codigo y texto tecnico, y posteriormente ajustado con instrucciones. Segun la informacion disponible del adaptador, el entrenamiento se realizo con LoRA y SFT usando las librerias TRL y Unsloth, lo que reduce el coste de ajuste al congelar los pesos originales y entrenar solo las matrices de bajo rango.

El sufijo del nombre, "ffn_no_evidence", indica dos decisiones de diseno del experimento: por un lado, el adaptador se aplica unicamente a las capas feed-forward (probablemente `gate_proj`, `up_proj` y `down_proj`), dejando intactas las proyecciones de atencion; por otro, el prompt de entrenamiento omite la clausula de evidencia externa que el benchmark BIRD incluye habitualmente para resolver consultas text-to-SQL. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la tasa de aprendizaje, el rango LoRA ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo en ingles y chino, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Generacion de consultas SQL a partir de esquemas de base de datos e instrucciones en lenguaje natural, objetivo declarado del experimento.
- Razonamiento multi-paso y descomposicion de problemas de programacion, con soporte para cadenas de pensamiento.
- Relleno de codigo (fill-in-the-middle) en el modelo base, aunque el adaptador no lo documenta explicitamente.
- Soporte de tool calling y function calling en el modelo base, no verificado tras el ajuste.
- Capacidades multilingues limitadas: el modelo base esta optimizado para ingles y chino, con rendimiento inferior en castellano.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en este adaptador.

## Casos de uso

- Investigacion en text-to-SQL: reproducir o comparar el efecto de eliminar la evidencia documental en el prompt sobre el benchmark BIRD, usando el adaptador como condicion experimental frente al modelo base sin ajustar.
- Generacion asistida de consultas SQL en entornos analiticos: el adaptador puede probarse para traducir preguntas de negocio a SQL sobre esquemas conocidos, siempre con revision humana antes de ejecutar en produccion.
- Ajuste fino eficiente con LoRA: sirve como ejemplo de referencia para equipos que quieran entrenar adaptadores de bajo rango sobre Qwen2.5-Coder con Unsloth y TRL en una sola GPU.
- Experimentos de ablacion sobre capas: al limitar el ajuste a las capas feed-forward, permite estudiar que subconjunto de pesos concentra la adaptacion a tareas de SQL.
- Prototipado de asistentes de datos internos: combinado con un motor de bases de datos y validacion de sintaxis, puede integrarse en un pipeline de generacion y verificacion de consultas.
- Docencia y formacion: util como caso practico de adaptadores PEFT y de evaluacion de modelos de codigo en tareas estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de BIRD, Spider, MMLU, HumanEval ni GSM8K, ni comparaciones con el modelo base u otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en bf16: aproximadamente 15-16 GB, suficiente para GPU de 24 GB como la RTX 4090 o la A10G.
- En cuantizacion de 8 bits: en torno a 8-9 GB de VRAM; en 4 bits (GPTQ, AWQ o GGUF Q4): aproximadamente 5-6 GB, lo que permite ejecucion en GPUs consumer de 8 GB como la RTX 3060 Ti o la RTX 4060.
- El adaptador LoRA anade una sobrecarga minima (repo de 0,1 GB) y se puede fusionar con el modelo base o cargarse en tiempo de inferencia con PEFT.
- GPU recomendadas para produccion: A100 40/80 GB o H100 para lotes grandes y contexto completo de 32.768 tokens; L40S o A10G para servicio con concurrencia moderada.
- Opciones de despliegue: vLLM y TGI para servicio de alto rendimiento (previa fusion del adaptador), llama.cpp u Ollama para entornos locales con pesos GGUF, y transformers con PEFT para prototipado.
- Latencia y throughput estimados: no disponibles; dependeran del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-Coder-7B-Instruct) | 7,6 B (base) | 32.768 | Text-to-SQL experimental (BIRD) | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 | Codigo e instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| CodeLlama-7B-Instruct | 6,7 B | 16.384 | Codigo e instrucciones | Llama 2 Community | Hugging Face, ampliamente usado |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7 B (2,4 B activos) | 128.000 | Codigo, MoE | DeepSeek License | Hugging Face |

La comparacion se establece principalmente con el modelo base, ya que el adaptador no publica metricas propias. Frente a CodeLlama-7B-Instruct, el modelo base Qwen2.5-Coder ofrece mayor contexto y mejor soporte de SQL y tool calling segun la documentacion oficial de Qwen; frente a DeepSeek-Coder-V2-Lite, este ultimo tiene mas parametros totales pero solo 2,4 B activos por token.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre dataset, hiperparametros, evaluacion ni uso previsto, lo que impide validar el comportamiento del adaptador.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de uso ni de replicacion por terceros.
- El nombre sugiere un experimento academico sobre BIRD; no hay garantia de que el ajuste generalice a otros dominios de bases de datos o esquemas.
- Riesgo elevado de alucinacion en la generacion de SQL: puede inventar tablas, columnas o funciones no existentes, especialmente sin la clausula de evidencia que el experimento elimina del prompt.
- Licencia del adaptador no declarada; antes de uso comercial hay que verificar los terminos del autor y respetar la licencia Apache 2.0 del modelo base.
- Idiomas: el modelo base esta centrado en ingles y chino; el rendimiento en castellano es limitado y no se ha evaluado tras el ajuste.
- Contexto: aunque el modelo base soporta 32.768 tokens, no se ha verificado que el adaptador mantenga ese rendimiento en contextos largos.
- No apto para produccion sin una evaluacion propia sobre el esquema y el dominio objetivo, y sin validacion automatica de las consultas generadas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/h-w-lim/qwen2.5-coder-7b-instruct-bird-sql-exp5_ffn_no_evidence
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Benchmark BIRD: https://bird-bench.github.io/
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
