# giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-3.65bpw-hq2-h6-ng8

## Resumen

Qwen4-35B-A3B-Unbound v1.3 es un ajuste fino (finetune) del modelo Qwen4-35B-A3B de Alibaba, desarrollado por nokeep labs y distribuido en el repositorio de giacomoferretti en formato EXL3. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, que conserva las capacidades multimodales y la ventana de contexto nativa de hasta 1 millon de tokens del modelo base. El objetivo declarado del ajuste es eliminar los rechazos en temas creativos y politicos, reducir las fugas de chino simplificado en respuestas en otros idiomas y reforzar el uso de herramientas en entornos agenticos.

La version 1.3 combina la cabeza de salida de la v1.0 con el cuerpo de la v1.2, anadiendo una ronda ligera de preference tuning centrada en uso agentico de herramientas, pureza linguistica, codigo y roleplay. Segun la model card, alcanza un 78,9% en unboundBench v3 con solo un 0,2% de rechazos, un 0,0% de chino residual en 18 idiomas, 4,19 en RP-Bench R4, 96,34% en HumanEval y 100% en RULER-32K.

La relevancia actual del modelo reside en su licencia Apache-2.0, su eficiencia computacional (solo 3B parametros activos) y su orientacion a casos de uso sin capa de seguridad adicional, lo que lo hace atractivo para aplicaciones de escritura creativa, roleplay y agentes, pero exige moderacion externa en produccion. Este repositorio concreto emplea cuantizacion EXL3 a 3,65 bits por peso con metodos hq2 y h6, orientada a inferencia de alto rendimiento en GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision y atencion hibrida Mamba/DeltaNet, segun referencias de la model card |
| Parametros totales | 35B (8.982.918.784 parametros reales en safetensors) |
| Parametros activos | 3B (aproximado, segun denominacion del modelo) |
| Longitud de contexto | 1M tokens nativa (modelo base); configuracion recomendada de 131.072 en vLLM |
| Tipos de cuantizacion | EXL3 3,65 bpw (hq2, h6, ng8) en este repo; FP8 block-128, NVFP4, GGUF, Strata, Basalt, MLX 4/6/8-bit en repos hermanos |
| Idiomas soportados | Ingles, chino, multilingue (18 idiomas segun pruebas de pureza linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token. La model card menciona componentes de atencion hibrida tipo Mamba/DeltaNet (con 760M slots de estado) y una tabla PLE de n-gramas que vLLM descarga a RAM del host. Incorpora una cabeza de decodificacion especulativa MTP (multi-token prediction) actualizada a la version 1207, que acelera la generacion en entornos compatibles. El modelo base es multimodal (vision) y soporta modo thinking activable o desactivable mediante el parametro reasoning_effort.

El ajuste fino de nokeep labs parte de los pesos BF16 verificados del modelo base y aplica sucesivas rondas de preference tuning: la v1.0 introdujo la cabeza de salida sin censura, la v1.2 refino el cuerpo y la v1.3 anadio una ronda ligera centrada en uso agentico de herramientas, pureza linguistica, codigo y roleplay. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset. El repositorio incluye un kit LoRA con las versiones v1.0, v1.1 y v1.2 (12,2 GB) que permite reconstruir bit a bit los pesos BF16 desde el modelo base original.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y escritura de ficcion.
- Razonamiento con modo thinking activable (reasoning_effort: off, low, high) y presupuesto de tokens de pensamiento configurable.
- Generacion de codigo, con 96,34% en HumanEval segun la model card.
- Capacidades multimodales de vision heredadas del modelo base.
- Soporte de tool calling y function calling (parser qwen4 en vLLM, enable-auto-tool-choice).
- Razonamiento multi-paso y uso agentico de herramientas reforzado en la v1.3.
- Capacidades multilingues con pureza linguistica mejorada (0,0% de chino residual en 18 idiomas).
- Manejo de contexto largo (100% en RULER-32K, ventana nativa de 1M).
- Modo sin censura: sigue instrucciones que el modelo base rechaza, sin capa de seguridad anadida.
- Decodificacion especulativa MTP para acelerar la inferencia.

## Casos de uso

- Roleplay y escritura creativa: el modelo esta afinado especificamente para este dominio (4,19 en RP-Bench R4) y admite presets de SillyTavern con temperatura 0,7 y reasoning_effort low, lo que lo hace adecuado para narrativa interactiva y personajes consistentes.
- Generacion de codigo en produccion: con 96,34% en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten ejecutar funciones y validar resultados.
- Agentes autonomos multi-paso: la v1.3 refuerza el uso agentico de herramientas, y su ventana de contexto de hasta 1M tokens permite mantener historiales largos de acciones y observaciones sin truncar.
- Atencion al cliente automatizada: la ventana de contexto larga y el multilingue permiten gestionar conversaciones multi-turno con documentacion extensa adjunta, siempre que se anada una capa de moderacion externa.
- Analisis de documentos largos con vision: al conservar las capacidades multimodales del modelo base, puede procesar imagenes y texto combinados en tareas de extraccion o resumen sobre documentos extensos.
- Traduccion y generacion multilingue: la pureza linguistica mejorada (0,0% de chino residual en 18 idiomas) lo hace util para producir contenido en idiomas distintos del ingles y el chino sin contaminacion.
- Prototipado de investigacion sobre alineacion y censura: al ser un modelo sin capa de seguridad y con licencia Apache-2.0, sirve para estudiar comportamientos de modelos sin restricciones en entornos controlados.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| unboundBench v3 | 78,9% (0,2% de rechazos) |
| Pureza linguistica (18 idiomas) | 0,0% de chino residual |
| RP-Bench R4 | 4,19 |
| HumanEval | 96,34% |
| RULER-32K | 100% |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otras comparativas estandar frente a modelos similares.

## Requisitos de hardware

- VRAM estimada: este repositorio EXL3 a 3,65 bpw ocupa aproximadamente 56,9 GB en disco; la inferencia requiere un minimo cercano a esa cifra mas overhead de contexto y estados Mamba.
- El repo BF16 completo del autor ocupa 106 GB y requiere 96 GB o mas de VRAM (RTX PRO 6000, H200) o 2x48 GB con tensor parallelism.
- Versiones cuantizadas alternativas: FP8 block-128 (60,2 GB) para H100, 2x48 GB, RTX 5090 o L40S; NVFP4 (46,9 GB) para Blackwell y multiples GPUs de 24 GB; GGUF para llama.cpp, LM Studio, Ollama y Unsloth Desktop; MLX 4/6/8-bit para Apple Silicon con 32-96 GB de RAM.
- En GPUs de consumo: la version NVFP4 o GGUF cuantizada puede caber en RTX 5090 (32 GB) o configuraciones multi-GPU de 24 GB; el EXL3 de este repo probablemente requiere mas de 48 GB.
- Opciones de despliegue: vLLM (recomendado, con parser qwen4 y reasoning-parser), SGLang, llama.cpp, LM Studio, Ollama, MLX (mlx-vlm), Strata y Basalt.
- Throughput estimado: 340-346 tok/s en solitario con vLLM 0.35 nightly sobre RTX PRO 6000 Blackwell (96 GB) con mxfp4_hybrid y MTP adaptativo 2 a 1.
- Nota de configuracion: en GPUs de 96 GB usar --max-num-seqs 256, ya que el valor por defecto de 1024 supera los 760M slots de estado Mamba/DeltaNet de Qwen4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.3 (este) | 35B totales / 3B activos | 1M nativo | Apache-2.0 | Sin censura, vision, thinking, tool calling |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M nativo | Apache-2.0 | Rechaza temas creativos y politicos, fugas de chino en ~1/3 de respuestas no chinas |
| Modelos MoE de ~30-40B de la competencia | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion directa con el modelo base es la mas relevante: Unbound v1.3 mantiene las capacidades tecnicas (codigo, contexto largo, vision) mientras elimina los rechazos y mejora la pureza linguistica, a costa de perder la capa de seguridad del modelo original.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones daninas que el modelo base rechaza y no incorpora capa de seguridad; no debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion: como cualquier LLM, puede generar informacion falsa, especialmente en modo thinking con presupuesto limitado.
- En modo reasoning_effort low, aproximadamente el 21% de los prompts de codigo dificiles agotan el presupuesto de pensamiento y devuelven respuesta vacia; se recomienda cerrar la etiqueta think a unos 5.000 tokens desde el cliente.
- Mantener repetition_penalty en 1.0 (nunca por encima de 1,05): la supresion de bucles esta integrada en los pesos y subirla degrada prosa y codigo.
- El contexto nativo es de 1M tokens, pero la configuracion practica recomendada en vLLM es de 131.072 tokens.
- Licencia Apache-2.0 permite uso comercial, pero el autor exige cumplir el NOTICE y no ofrece garantias sobre el comportamiento del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una distribucion muy reciente y poca validacion externa.
- La cuantizacion EXL3 a 3,65 bpw puede introducir degradacion respecto a BF16 en tareas sensibles; el autor distribuye versiones FP8 y NVFP4 como alternativas de mayor fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-3.65bpw-hq2-h6-ng8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina del autor (nokeep labs): https://nokeep.ai/labs/models/qwen4-unbound/
- Version FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Version NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Version GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Version Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Version Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Version MLX 4-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Version MLX 6-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Kit LoRA y reproduccion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
