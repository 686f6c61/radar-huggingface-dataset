# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw es una versión cuantizada del modelo Qwen/Qwen2.5-3B desarrollada por Moissanite Labs / Foundation-0 (publicada bajo el usuario ahrazzle). No es un modelo nuevo entrenado desde cero, sino una compresión post-entrenamiento que aplica una técnica propietaria denominada SiliQuant, basada en retículos algebraicos Extended Hamming [16, 11, 4] combinados con una rotación Hadamard de bloque (Block-H4) y una asignación de columnas en orden serpentina (QuadSnake). El objetivo es reducir el peso del checkpoint manteniendo una fidelidad alta respecto al modelo original en BF16.

El modelo base Qwen2.5-3B es un transformer decoder-only de la familia Qwen2.5, con 2.050.986.216 parámetros reales según los safetensors y embeddings atados (tie_word_embeddings=True). Esta release concreta ocupa 2,27 GiB en disco, logra una compresión total de 2,5293x respecto a BF16 y un bitwidth efectivo de 5,2390 bpw en las capas cuantizadas (252 capas lineales, 2.774.532.096 pesos). La calibración se realizó con 6.144 tokens disjuntos de validación de WikiText-2.

La relevancia actual reside en su enfoque de cuantización verificable: el autor reporta cero errores de síndrome SECDED sobre 173.408.256 bloques A_16, lo que implica que la codificación es algebraicamente reversible sin pérdida en el proceso de empaquetado. Además, la release se distribuye en formato `siliquant-hf-v1` cargable con `transformers` sin compilación CUDA/C++ adicional, lo que facilita su evaluación por parte de investigadores interesados en técnicas de cuantización basadas en retículos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5, `qwen2`), capas lineales cuantizadas con retículo A_16 Extended Hamming [16,11,4] + Block-H4 Hadamard + QuadSnake |
| Parametros totales | 2.050.986.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | SiliQuant `siliquant-hf-v1`, grupo g=128, objetivo 4,5 bpw, bitwidth efectivo 5,2390 bpw; quotients `k_bits in {2,3,4}`; embeddings, `lm_head`, RMSNorm y biases en bfloat16 |
| Idiomas soportados | en (ingles; heredado del modelo base, no se detallan otros) |
| Licencia | qwen-research (Qwen Research License, heredada de Qwen/Qwen2.5-3B) |
| Formato de pesos | safetensors (`model.safetensors`, 2.440.040.322 bytes / 2,27 GiB), formato `siliquant-hf-v1`, `custom_code` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B, un transformer decoder-only con embeddings atados. Sobre esa arquitectura, la release aplica cuantizacion post-entrenamiento sobre 252 capas lineales (2.774.532.096 pesos). Cada vector de pesos cuantizado se codifica algebraicamente en el retículo A_16 = 2Z^16 + C_[16,11,4], donde los bits sistematicos de Extended Hamming [16, 11, 4] (`qham11`, 0,6875 bpw) reconstruyen las cinco coordenadas de paridad {0, 1, 2, 4, 8}. Los cocientes se empaquetan en bytes minimos (`qquot`, con k_bits en {2, 3, 4} segun la capa) y los desbordamientos se almacenan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`). Las escalas de bloque se guardan como patrones de bits enteros IEEE-754 exactos (`scales_fp16_bits`, `colscale_fp32_bits`), evitando la truncacion de mantisa de BF16.

La innovacion tecnica clave es la combinacion de una rotacion Hadamard de 4 puntos por bloque (Block-H4) con una permutacion de columnas en orden serpentina (QuadSnake) y escalas por columna (`use_colscale=True`). El autor reporta una verificacion SECDED sin errores de sindrome sobre 173.408.256 bloques A_16, con `max_abs_roundtrip_diff=0.0`, lo que indica que el empaquetado es reversible de forma exacta. La calibracion se hizo con 6.144 tokens de validacion de WikiText-2 (12 x 512). No se detalla en la informacion disponible si hubo entrenamiento adicional, RLHF o DPO; se trata de una cuantizacion, no de un fine-tuning.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-3B.
- Razonamiento y conocimiento general propios de un modelo de 3B parametros (sin datos especificos de benchmarks en esta release).
- Generacion de codigo: la model card reporta evaluacion especifica sobre CPython held-out (PPL 3,166559 y 94,9364% de acuerdo top-1), lo que sugiere preservacion del comportamiento en codigo.
- Capacidades multilingues limitadas: el campo `language` solo declara `en`; no se confirma soporte de otros idiomas en esta release.
- No se menciona soporte explicito de tool calling, function calling, agentes o modos de razonamiento extendido en la informacion proporcionada.
- No se menciona soporte de vision ni audio.
- No se mencionan etiquetas think ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion basadas en reticulos: investigadores pueden cargar el checkpoint con `transformers` y comparar la divergencia KL y el acuerdo top-1 frente al BF16 de referencia usando los mismos splits de WikiText-2 y CPython reportados por el autor.
- Despliegue en entornos con VRAM limitada: al ocupar 2,27 GiB en disco y requerir inferencia en BF16 para las capas no cuantizadas, es adecuado para GPUs de consumo con 8 GiB o menos, donde un Qwen2.5-3B en BF16 completo no cabria con comodidad junto al contexto.
- Generacion de codigo en local: la preservacion medida sobre CPython (94,9364% de acuerdo top-1) permite usar el modelo como asistente de autocompletado o generacion de scripts en flujos de desarrollo sin conexion.
- Prototipado de pipelines de cuantizacion: el formato `siliquant-hf-v1` y las herramientas del repositorio GitHub de Moissanite Labs sirven como referencia para implementar codificacion SECDED y rotaciones Hadamard en otras arquitecturas.
- Reproducibilidad de experimentos: el SHA-256 del `model.safetensors` (`9f085070...c554`) y la verificacion de cero errores de sindrome permiten validar la integridad del checkpoint en estudios comparativos.
- Fine-tuning ligero o adaptadores sobre una base compacta: al mantener embeddings, `lm_head`, RMSNorm y biases en bfloat16, es posible aplicar LoRA o adaptadores sobre esas capas sin tocar los pesos cuantizados.
- Educacion y divulgacion: como ejemplo didactico de cuantizacion algebraica con reticulos y codigos correctores de errores aplicados a LLMs.

## Benchmarks y rendimiento

| Metrica | BF16 referencia | Esta release | Comparacion |
|---|---|---|---|
| WikiText-2 validation PPL | 10,970193 | 11,063591 | KL 0,023154; -4,24% vs Block-H2, -11,03% vs global sort, -6,54% vs Block-H4 sin permutar |
| WikiText-2 top-1 agreement | 100,0% | 92,6859% | Mejor KL de WikiText-2 en la suite 4,5 bpw de Qwen2.5-3B segun el autor |
| CPython held-out PPL | 3,111936 | 3,166559 | KL 0,020494; -10,80% vs Block-H2 (0,022975) |
| CPython top-1 agreement | 100,0% | 94,9364% | 5,2390 bpw cuantizado, 3,0540x de compresion en capas cuantizadas |
| Errores de sindrome SECDED | no aplica | 0 sobre 173.408.256 bloques | `max_abs_roundtrip_diff=0.0` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de consumo energetico de la model card corresponden a la campana de cuantizacion, no a inferencia en produccion, y el propio autor advierte que no son consistentes.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,27 GiB en disco, pero la carga con `transformers` requiere materializar pesos en BF16 para las capas no cuantizadas y dequantizar las lineales, por lo que la VRAM efectiva sera superior; no se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: el autor reporta pruebas en una RTX 3080 Laptop GPU con 8 GiB durante la campana de cuantizacion (telemetria de 20,35 W a 27,50 W en el limite pre/post, sin throttling). No se detallan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la evidencia de la RTX 3080 Laptop de 8 GiB; no se confirma en GPUs con menos VRAM.
- Opciones de despliegue: `transformers` con `from_pretrained` (sin compilacion CUDA/C++ adicional, segun el autor), `accelerate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato propietario `siliquant-hf-v1` probablemente no es compatible con esos motores sin conversion.
- Latencia y throughput: no disponibles. La model card solo aporta energia por campana (30,20 Wh en 3.339,0 s de barrido multi-arm en CPU, media de 32,56 W), no metricas de serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw (esta release) | 2.050.986.216 | no disponible | SiliQuant 4,5 bpw objetivo / 5,2390 bpw efectivo | qwen-research | Hugging Face, 636 descargas |
| Qwen/Qwen2.5-3B (BF16) | ~3,09B (nominal) | 32.768 tokens (segun modelo base) | BF16 | qwen-research | Hugging Face |
| Qwen2.5-3B-Instruct (BF16) | ~3,09B (nominal) | 32.768 tokens (segun modelo base) | BF16 | qwen-research | Hugging Face |
| Otras variantes SiliQuant del mismo autor (Block-H2, global sort) | mismo base | no disponible | 4,5 bpw | qwen-research | Coleccion SiliQuant en Hugging Face |

La comparacion con alternativas de cuantizacion estandar (GPTQ, AWQ, GGUF Q4_K_M) no esta disponible en la informacion proporcionada; el autor solo compara contra sus propias variantes Block-H2, global sort y Block-H4 sin permutar.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial. Es imprescindible revisar los terminos de la Qwen Research License antes de cualquier despliegue en produccion.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta verificado y podria degradarse respecto al modelo base.
- Alucinacion: al ser una cuantizacion de un modelo de 3B, conserva los riesgos de alucinacion del base, agravados por la perdida de fidelidad medida (92,6859% de acuerdo top-1 en WikiText-2 implica que ~7,3% de las predicciones top-1 cambian respecto a BF16).
- Formato propietario: `siliquant-hf-v1` requiere `custom_code` y no es compatible de forma nativa con motores de inferencia estandar como vLLM, llama.cpp u Ollama; esto limita su uso en produccion a `transformers`.
- Longitud de contexto: no se confirma en esta release; no se debe asumir que la ventana de 32.768 tokens del base se preserve intacta tras la cuantizacion.
- Datos de energia no concluyentes: el propio autor advierte que las lecturas energeticas no son consistentes por variables termicas y de limite de potencia, y que no se registro telemetria NVML de inferencia activa.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K): no es posible evaluar su calidad en tareas de razonamiento o codigo mas alla de las metricas de perplejidad reportadas.
- Verificacion SECDED limitada al empaquetado: los cero errores de sindrome garantizan la reversibilidad de la codificacion, no la calidad de la cuantizacion frente al modelo original.
- Fecha de creacion futura (2026-11-25): conviene verificar la procedencia y la integridad del checkpoint antes de usarlo en entornos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw
- Coleccion SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- GitHub Moissanite Labs / siliquant: https://github.com/Moissanite-Labs/siliquant
- Licencia Qwen Research (modelo base): https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Perfil del autor: https://huggingface.co/ahrazzle
