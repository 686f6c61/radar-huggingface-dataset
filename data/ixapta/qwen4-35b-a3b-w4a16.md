# Ixapta/Qwen4-35B-A3B-W4A16

## Resumen

Ixapta/Qwen4-35B-A3B-W4A16 es un checkpoint cuantizado en formato W4A16 del modelo Qwen/Qwen4-35B-A3B, publicado por Ixapta el 30 de diciembre de 2026. Se trata de un modelo de lenguaje causal de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos, segun la nomenclatura del modelo base, y una ventana de contexto nativa de 1.048.576 tokens. La cuantizacion afecta exclusivamente a los 40.240 expertos enrutados (30.720 proyecciones lineales gate_up/down), mientras que el resto de componentes (embeddings, lm_head, atencion lineal Gated DeltaNet, atencion dispersa Qwen Sparse Attention, expertos compartidos, router, capas MTP y tablas PLE de n-gramas) se conservan en BF16.

El checkpoint se ha generado con la tecnica Ixapta Shrunk-Hessian Feedback W4A16 y se empaqueta en el formato estandar `compressed-tensors` (`pack-quantized`, simetrico uint4b8, group size 128), pensado para servirse directamente con los kernels Marlin de vLLM. Su relevancia principal es que reduce la degradacion de perplejidad frente a una cuantizacion W4A16 round-to-nearest estandar: +0,835 % frente a +2,462 % respecto al modelo BF16 de referencia, con una huella total de pesos de 58,89 GiB en 20 shards safetensors. No incluye los pesos del codificador de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: atencion lineal (Gated DeltaNet) + atencion dispersa (Qwen Sparse Attention); capa MTP y tablas PLE de n-gramas |
| Parametros totales | 35B (denominacion del modelo base; valor no verificado en el repo) |
| Parametros activos | 3B (denominacion del modelo base; valor no verificado en el repo) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | W4A16 (uint4b8 simetrico, group size 128, rango completo -8..+7) solo en expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (20 shards, 93.182 tensores), formato compressed-tensors pack-quantized; tokenizer tiktoken con ficheros Jinja de compatibilidad |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion lineal Gated DeltaNet con atencion dispersa Qwen Sparse Attention, e incorpora 40 capas MoE con 256 expertos enrutados por capa (10.240 expertos enrutados en total, 30.720 proyecciones lineales), expertos compartidos, router gates (mlp.gate), hyper-connections, normalizacion por capa, una capa MTP (multi-token prediction) y tablas PLE de n-gramas de contexto extendido (128 shards, 38,15 GiB en BF16). El checkpoint es unicamente el modelo de lenguaje causal (clase Qwen4ExpForCausalLM, model_type qwen4_exp_text) y no incluye el codificador de vision. Los datos de preentrenamiento, el numero de tokens y la composicion del dataset del modelo base no estan disponibles en la informacion proporcionada; tampoco se detalla si hubo RLHF o DPO.

La innovacion de este checkpoint es el metodo de cuantizacion: Ixapta Shrunk-Hessian Feedback W4A16, una cuantizacion de 4 bits con correccion por retroalimentacion de Hessian reducido que se aplica exclusivamente a las matrices de los expertos enrutados. Las verificaciones numericas reportadas incluyen error maximo absoluto de 0,0 en el rundtrip de unpack de compressed-tensors y en la dequantizacion de capa 0 (gate_up y down), error L2 relativo de 3,5e-5 en gate_up y 7,0e-6 en down con kernels Marlin uint4b8 de vLLM 0.35.0, y un digest SHA-256 de los pesos (b6d6e114874a28997eb474008c57ca27feb74a4639d55f37c192a6e9bddc1779).

## Capacidades

- Generacion de texto causal con ventana de contexto de hasta 1.048.576 tokens.
- Modo de razonamiento configurable mediante `reasoning_effort` con niveles "xhigh", "high", "low" y "off" (etiquetas think).
- Generacion de codigo (el ejemplo de la model card usa una peticion para implementar una funcion Python).
- Capacidades de agente y razonamiento multi-paso derivadas del modelo base Qwen4.
- Inferencia acelerada mediante kernels Marlin de vLLM en formato compressed-tensors.
- No incluye vision: el checkpoint omite el codificador de vision del modelo base.
- Soporte de Tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados en el repo).

## Casos de uso

- Atencion al cliente de contexto largo: con 1.048.576 tokens de ventana, el modelo puede mantener historiales extensos de conversacion y consultar documentacion completa sin truncar, usando el modo de razonamiento "off" con temperatura 0,7 y presencia 1,5 para respuestas directas.
- Generacion de codigo en produccion: el checkpoint cuantizado en W4A16 reduce los requisitos de VRAM frente al BF16 manteniendo un 91,70 % de acuerdo top-1 con el profesor, y puede servirse tras una API compatible con OpenAI mediante vLLM para integrarse en pipelines CI/CD.
- Analisis de repositorios y documentos extensos: la ventana de un millon de tokens permite pasar ficheros completos o bases de codigo enteras como contexto para tareas de resumen, busqueda semantica y respuesta a preguntas.
- Razonamiento complejo con presupuesto de computo ajustable: el parametro `reasoning_effort` permite elegir entre "xhigh", "high", "low" u "off" para equilibrar calidad y latencia en tareas matematicas, logicas o de planificacion.
- Despliegue self-hosted en GPU unica de gama alta: al cuantizar solo los expertos enrutados a 4 bits, la huella de 58,89 GiB puede acomodarse con mayor facilidad en soluciones de una o dos GPUs para entornos con requisitos de soberania de datos.
- Investigacion sobre cuantizacion y evaluacion de modelos MoE: el checkpoint ofrece puntos de comparacion publicos (PPL 3,8040 frente a 3,7725 del BF16 y 3,8653 de RTN) utiles para validar metodos de cuantizacion en arquitecturas MoE.
- Servidores compatibles con endpoints: el tag endpoints_compatible y el formato estandar compressed-tensors facilitan su exposicion en plataformas de inferencia con API OpenAI-compatible.

## Benchmarks y rendimiento

Evaluacion de perplejidad sobre 51.216 tokens reservados, con el mismo motor de ejecucion BF16 para todos los checkpoints:

| Checkpoint | Perplejidad (PPL) | Delta vs. BF16 | Notas |
|---|---:|---:|---|
| Qwen/Qwen4-35B-A3B (BF16 teacher) | 3,7725 | 0,000 % | Referencia BF16 completa |
| Ixapta Feedback W4A16 (este checkpoint) | 3,8040 | +0,835 % | Shrunk-Hessian feedback W4A16; KL 0,0714 nats; acuerdo top-1 91,70 % |
| RTN W4A16 estandar (control) | 3,8653 | +2,462 % | Mismo formato W4A16 group-128, round-to-nearest |

Verificacion numerica con vLLM 0.35.0 (compressed-tensors + Marlin uint4b8):

| Comprobacion | Valor medido |
|---|---|
| Error maximo absoluto en roundtrip de unpack compressed-tensors | 0,0 |
| Error maximo absoluto de dequantizacion de capa 0 gate_up | 0,0 |
| Error maximo absoluto de dequantizacion de capa 0 down | 0,0 |
| Error L2 relativo de experto 0 gate_up en Marlin uint4b8 | 3,5e-5 |
| Error L2 relativo de experto 0 down en Marlin uint4b8 | 7,0e-6 |
| Digest SHA-256 de pesos | b6d6e114874a28997eb474008c57ca27feb74a4639d55f37c192a6e9bddc1779 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la huella de pesos es de 58,89 GiB (63,23 GB) en 20 shards safetensors; a esto hay que anadir la memoria de activaciones y de KV cache, por lo que se estima un minimo practico de 64-80 GiB de VRAM para una carga completa.
- GPU recomendadas: H100 80 GB, A100 80 GB o aceleradores con capacidad equivalente; tambien es viable un despliegue multi-GPU con dos GPU de 48-80 GB.
- Compatibilidad con GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs de 48 GB sin tecnicas adicionales no documentadas en la model card.
- Opciones de despliegue: vLLM >= 0.35.0 con kernels Marlin y compressed-tensors es la ruta oficial documentada (comando `vllm serve` con `--trust-remote-code` y `--dtype bfloat16`). Otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este checkpoint.
- Dependencias: vLLM >= 0.35.0 y tiktoken (el tokenizer Qwen4 de referencia usa tiktoken.model y requiere trust_remote_code; se incluye una variante Jinja en tokenizer-compat/).
- Latencia y throughput: no disponibles en la informacion proporcionada. El parametro reasoning_effort permite modificar el coste de computo segun la aplicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Ixapta/Qwen4-35B-A3B-W4A16 | 35B totales / 3B activos | 1.048.576 | W4A16 (solo expertos) | Apache 2.0 | PPL 3,8040 (+0,835 % vs BF16) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | BF16 | Apache 2.0 | PPL 3,7725 (referencia) |
| Control RTN W4A16 | 35B totales / 3B activos | 1.048.576 | W4A16 round-to-nearest | Apache 2.0 | PPL 3,8653 (+2,462 % vs BF16) |

No se han identificado en la informacion disponible otros checkpoints cuantizados de la misma familia para comparar; los modelos comparados son el profesor BF16 y el control RTN del propio autor.

## Limitaciones y advertencias

- El checkpoint no incluye pesos de vision, por lo que no puede ejecutar tareas multimodales aunque el modelo base las soporte.
- Al ser una cuantizacion W4A16 de los expertos enrutados, se degrada el rendimiento frente al BF16: perplejidad +0,835 % y acuerdo top-1 del 91,70 %, lo que implica diferencias de prediccion en aproximadamente un 8 % de los tokens.
- Riesgo de alucinacion y sesgos: no hay datos especificos publicados para este checkpoint; hereda los del modelo base Qwen4-35B-A3B, del que tampoco se aportan evaluaciones de seguridad o sesgo en la informacion disponible.
- Idioma: no se documentan los idiomas soportados; la calidad en castellano u otros idiomas distintos del ingles no esta verificada.
- Requiere vLLM >= 0.35.0 y el tokenizer de referencia con trust_remote_code, lo que implica ejecutar codigo remoto del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y los terminos del modelo base (Qwen4-35B-A3B) deben verificarse antes de distribuirlo en produccion.
- La cuantizacion solo cubre los expertos enrutados; el resto en BF16 eleva la huella a 58,89 GiB, por lo que no es un checkpoint adecuado para hardware de consumo.
- Los datos de parametros totales y activos no han sido verificados por el autor del checkpoint y proceden de la denominacion del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ixapta/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion Ixapta en Hugging Face: https://huggingface.co/Ixapta
- Organizacion Ixapta en GitHub: https://github.com/Ixapta
- Biblioteca compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Ficheros locales del repo mencionados en la model card: LICENSE, SHA256SUMS, README-tokenizer.md, tokenizer-compat/
- No se proporcionaron papers, blogs ni demos adicionales en la informacion disponible.
