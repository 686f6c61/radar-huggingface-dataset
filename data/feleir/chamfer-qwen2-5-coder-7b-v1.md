# Feleir/chamfer-qwen2.5-coder-7b-v1

## Resumen

Feleir/chamfer-qwen2.5-coder-7b-v1 es un modelo de generacion de codigo especializado en Rust y Python, publicado por Feleir, obtenido al fusionar un adaptador LoRA (chamfer-qwen2.5-coder-7b-lora, entrenado con ORPO) sobre la base cuantizada mlx-community/Qwen2.5-Coder-7B-Instruct-4bit. El resultado es un modelo de 7.000 millones de parametros en formato MLX de 4 bits, empaquetado en un repositorio de 4,3 GB, pensado para ejecutarse en Apple Silicon mediante mlx-lm, vllm-mlx y el motor propio de Chamfer.

El modelo se presenta como un especialista "code-native" orientado a tareas de parcheo de codigo (code patching). Su entrenamiento ORPO reporta una reduccion de la perdida de 0,6784 a 0,1382 (-79,6 %) sobre 70 proyecciones lineales, con una deriva KL de anclaje de 0,0, lo que indica que la especializacion se aplico sin alejar significativamente la distribucion del modelo base. La ficha del autor destaca la compatibilidad con decodificacion especulativa GEMV->GEMM, con un drafter de 0,5B, alcanzando entre 35 y 40,6 tokens por segundo en un Apple M2.

Es relevante porque combina un modelo base conocido y ampliamente desplegable (Qwen2.5-Coder-7B-Instruct) con un ajuste ligero y especifico para un caso de uso concreto (generacion de parches en Rust y Python), todo en un formato de 4 bits optimizado para hardware de Apple. El modelo tiene 0 descargas y 0 likes en el momento de la consulta y no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), cuantizado a 4 bits en formato MLX |
| Parametros totales | 7B (heredados de Qwen2.5-Coder-7B-Instruct); no se especifica el recuento exacto tras la fusion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (formato MLX); no se indican otras variantes |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repositorio | 4,3 GB (3,99 GiB segun la model card) |
| Modelo base | mlx-community/Qwen2.5-Coder-7B-Instruct-4bit |
| Adaptador fusionado | Feleir/chamfer-qwen2.5-coder-7b-lora |
| Dataset de entrenamiento | Feleir/chamfer-code-patch-orpo |
| Metodo de ajuste | ORPO (fused LoRA) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-Coder-7B-Instruct, en su variante cuantizada a 4 bits para MLX. Sobre esa base se ha fusionado un adaptador LoRA entrenado con ORPO (Odds Ratio Preference Optimization), un metodo de alineacion que combina el ajuste supervisado y la optimizacion de preferencias en una sola etapa. La model card indica que el adaptador afecta a 70 proyecciones lineales y que la perdida ORPO paso de 0,6784 a 0,1382 (-79,6 %), con una deriva KL de anclaje de 0,0 frente al modelo base.

El dataset de entrenamiento es Feleir/chamfer-code-patch-orpo, orientado segun los tags a tareas de parcheo de codigo en Rust y Python. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO. La innovacion principal del despliegue no esta en la arquitectura sino en el pipeline de inferencia: el motor Chamfer soporta decodificacion especulativa GEMV->GEMM con un drafter de 0,5B, lo que segun el autor multiplica por 2,04x-2,26x la velocidad respecto a la decodificacion estandar.

## Capacidades

- Generacion de codigo en Rust y Python, con especial enfasis en tareas de parcheo y modificacion de codigo.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento sobre codigo y aplicacion de cambios dirigidos, segun el dataset ORPO de parcheo.
- Capacidad de ejecucion en Apple Silicon mediante mlx-lm, vllm-mlx y el motor Chamfer.
- Compatibilidad con decodificacion especulativa GEMV->GEMM usando un drafter de 0,5B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio y modo de razonamiento explicito: no disponibles.

## Casos de uso

- Asistente de parcheo de codigo en Rust: el modelo se ha ajustado especificamente sobre un dataset de parcheo, por lo que puede recibir un fragmento de codigo y una descripcion del cambio y devolver el parche aplicado, integrándose en flujos de revision o correccion automatica.
- Generacion de codigo Python en entornos de desarrollo locales en Mac: al estar en formato MLX de 4 bits, se puede ejecutar en un Apple Silicon con mlx-lm o vllm-mlx sin GPU dedicada, sirviendo como autocompletado o asistente en el IDE.
- Automatizacion de tareas de refactorizacion: el modelo puede recibir funciones y devolver versiones modificadas (renombrado, extraccion de metodos, cambios de firma), aprovechando su especializacion en parches sobre el modelo base Qwen2.5-Coder.
- Servidor de inferencia de codigo en local con vllm-mlx: la integracion con Chamfer permite levantar un endpoint continuo con batching continuo y, opcionalmente, decodificacion especulativa con un drafter de 0,5B para reducir la latencia.
- Evaluacion comparativa de tecnicas de alineacion: al publicarse los datos de perdida ORPO y deriva KL, el modelo sirve como caso de estudio reproducible de fusion LoRA + ORPO sobre un modelo cuantizado.
- Prototipado de pipelines de generacion de parches en CI: el modelo puede generar candidatos de parche a partir de mensajes de error o descripciones de issue, para su posterior validacion por tests automatizados.
- Experimentacion con decodificacion especulativa en Apple Silicon: el modelo esta preparado para el modo `--speculative` de Chamfer, lo que permite medir el impacto del drafter de 0,5B en throughput (35-40,6 tok/s reportados en M2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados por el autor son:

| Metrica | Valor |
|---|---|
| Perdida ORPO inicial | 0,6784 |
| Perdida ORPO final | 0,1382 (-79,6 %) |
| Deriva KL de anclaje | 0,0 |
| Proyecciones lineales afectadas por el LoRA | 70 |
| Throughput con decodificacion especulativa (Apple M2, drafter 0,5B) | 35-40,6 tok/s |
| Aceleracion de decodificacion especulativa | 2,04x-2,26x |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,3 GB (3,99 GiB) en pesos de 4 bits; se necesita aproximadamente esa cantidad de memoria unificada o VRAM, mas el overhead de la KV cache.
- GPU recomendadas: el modelo esta empaquetado para Apple Silicon (mlx-lm, vllm-mlx, Chamfer); no se indican requisitos para GPU NVIDIA.
- Cabe en consumer GPU: si, en GPUs con al menos 6-8 GB de VRAM si se convierte a un formato compatible (no se proporciona una variante GGUF oficial); en Apple Silicon cabe en equipos con 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm, vllm-mlx y el motor Chamfer (`chamfer --model vllm/chamfer-qwen2.5-coder-7b-v1`); no se mencionan vLLM estandar, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 35-40,6 tok/s en Apple M2 con decodificacion especulativa y drafter de 0,5B; sin datos para decodificacion estandar ni para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feleir/chamfer-qwen2.5-coder-7b-v1 | 7B (4-bit MLX) | no disponible | Parcheo de codigo Rust/Python | apache-2.0 | Hugging Face, formato MLX |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | Generacion de codigo general | apache-2.0 | Hugging Face, multiples formatos |
| mlx-community/Qwen2.5-Coder-7B-Instruct-4bit | 7B (4-bit MLX) | no disponible | Generacion de codigo general en Apple Silicon | apache-2.0 | Hugging Face, formato MLX |

El modelo se diferencia de su base por el ajuste ORPO especifico para parcheo en Rust y Python y por la integracion con el motor Chamfer y su decodificacion especulativa. No se dispone de datos de benchmarks que permitan comparar su calidad frente a las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de Qwen2.5-Coder hereda los sesgos del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: no se proporcionan evaluaciones de fiabilidad; como todo modelo de codigo, puede generar APIs o sintaxis inexistentes.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la ficha; los idiomas soportados no estan declarados.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen2.5-Coder y del adaptador LoRA.
- Formato exclusivo MLX: el modelo esta empaquetado para Apple Silicon; no se ofrece variante GGUF ni safetensors estandar, lo que limita su despliegue en GPUs NVIDIA sin conversion previa.
- Especializacion estrecha: el ajuste ORPO se centra en parcheo de codigo en Rust y Python; su rendimiento en otras tareas o lenguajes no esta evaluado.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa ni benchmarks publicados.
- El recuento de parametros de 7B se infiere del nombre del modelo base; la ficha de Hugging Face indica que el recuento de parametros no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feleir/chamfer-qwen2.5-coder-7b-v1
- Adaptador LoRA base: https://huggingface.co/Feleir/chamfer-qwen2.5-coder-7b-lora
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/Feleir/chamfer-code-patch-orpo
- Repositorio del motor Chamfer: https://github.com/feleir/chamfer
