# JCFrags/Qwen4-35B-A3B-Swift-Uncensored-EXL3

## Resumen

Qwen4-35B-A3B-Swift-Uncensored-EXL3 es una cuantizacion EXL3 de 5,07 bits por peso (bpw) del modelo JCFrags/Qwen4-35B-A3B-Swift-Uncensored, un derivado afinado de la familia Qwen4-35B-A3B de Alibaba Cloud. El autor, JCFrags, publica este paquete como conversion independiente pensada para su uso con ExLlamaV3, combinando los pesos del fine-tune Swift de ukisai con los cambios del modelo Heretic v3 de OS-Software para eliminar el alineamiento restrictivo del modelo original. La relevancia practica reside en que empaqueta un modelo MoE de razonamiento de gran tamano en un formato de pesos de baja precision que puede cargarse en GPUs de consumo y en hardware AMD bajo ROCm.

El modelo base es un Mixture-of-Experts (MoE) con arquitectura qwen4_moe, que incorpora atencion Gated DeltaNet y atencion dispersa (sparse attention), ademas de prediccion multi-token (MTP) para decodificacion especulativa. El paquete EXL3 ocupa 45,78 GB en disco e incluye tres shards de pesos, una tabla n-gram K8 de 20,8 GB, tokenizer y ficheros de configuracion. La cuantizacion usa precisiones mixtas: 5 bits para expertos enrutados, 6 bits para atencion Gated DeltaNet y embeddings de salida, 8 bits para atencion dispersa, expertos compartidos y las 164 matrices de vision.

El modelo esta pensado para generacion de texto, razonamiento, codigo y uso conversacional, con soporte de tool calling y vision. Su licencia Apache 2.0 permite uso comercial, aunque el autor advierte que la cuantizacion no ha sido evaluada en precision, fidelidad respecto a BF16, uso de herramientas, calidad de vision ni comportamiento en contexto largo. Las unicas metricas publicadas corresponden al modelo padre en BF16, no a este paquete EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (Mixture-of-Experts con atencion Gated DeltaNet y atencion dispersa) |
| Parametros totales | 35B nominales en el nombre; 12.440.772.224 parametros segun metadatos del Hub para los pesos completos |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun la nomenclatura del modelo) |
| Longitud de contexto | no disponible (la calibracion uso filas de hasta 65.536 tokens, pero no se declara la ventana oficial) |
| Tipos de cuantizacion | EXL3 5,07 bpw: expertos enrutados 5 bits, Gated DeltaNet 6 bits, atencion dispersa y expertos compartidos 8 bits, cabeza de salida 6 bits, embeddings BF16, vision 8 bits (164 tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors EXL3 (3 shards) + tabla n-gram K8 + tokenizer y configuracion |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4, con enrutamiento de expertos y dos mecanismos de atencion diferenciados: Gated DeltaNet, una atencion con estado recurrente lineal, y atencion dispersa (sparse attention). Incluye ademas una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa para acelerar la generacion. El paquete EXL3 conserva esa cabeza MTP, cuantizada con el ajuste 5 del conversor y HQ 2 en precision mixta, sin reentrenamiento del draft head.

El fine-tune Swift de ukisai se combina con los cambios de Heretic v3 de OS-Software: 44 cambios de proyeccion respecto al Qwen4 original, aplicados en FP32 sobre Swift y redondeados una sola vez a BF16 antes de la cuantizacion. La calibracion de la cuantizacion uso 198 filas de hasta 65.536 tokens cada una, con 1.020.373 tokens ocupados y calibracion ponderada por afinidad por experto. El conversor fue ExLlamaV3 v1.7.0 sobre ROCm. La tabla n-gram K8 se reutiliza sin cambios del paquete turboderp/Qwen4-35B-A3B-exl3 (Apache 2.0). No hay LoRA adicional.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (el tag reasoning aparece en los metadatos del modelo).
- Generacion de codigo, con resultados de HumanEval medidos en el padre BF16.
- Vision: el paquete incluye 164 tensores de vision cuantizados a 8 bits, por lo que el modelo conserva capacidad multimodal de imagen.
- Tool calling / function calling: el padre BF16 reporta resultados en BFCL multi-turn.
- Seguimiento de instrucciones: el padre reporta IFBench.
- Prediccion multi-token (MTP) para decodificacion especulativa.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo de razonamiento explicito: no confirmado en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el padre BF16 obtiene 95,93% en HumanEval con prompt de chat y tests de ejecucion; el paquete EXL3 permite ejecutar ese nivel de generacion en una GPU unica con ExLlamaV3, integrándose en pipelines de CI/CD para autocompletado y generacion de tests.
- Razonamiento cientifico y tecnico: con 82,32% en GPQA Diamond en el padre, es adecuado para asistentes de analisis tecnico donde se requiere razonamiento de varios pasos, desplegado en local por privacidad de datos.
- Agentes con tool calling: los resultados de BFCL multi-turn (72,33% de exito verificado adaptado) indican viabilidad para agentes que encadenan llamadas a funciones, con la advertencia de aislar las herramientas conectadas.
- Asistencia conversacional sin filtros restrictivos: el fine-tune Heretic reduce las negativas en prompts de contraste (XSTest 40,91% de tasa de rechazo en el padre), util para investigacion sobre alineamiento y para aplicaciones donde el modelo base resulta excesivamente restrictivo.
- Analisis de imagenes y documentos escaneados: los tensores de vision a 8 bits permiten tareas de descripcion y extraccion de informacion de imagenes, aunque la calidad de vision no ha sido evaluada en esta cuantizacion.
- Despliegue en hardware AMD: verificado en una Radeon 8060S bajo ROCm, lo que lo hace apto para estaciones de trabajo con GPUs AMD donde no hay soporte CUDA.
- Investigacion sobre cuantizacion: el paquete incluye verificacion de hashes, checker estructural sobre 32.626 modulos y comparacion de decodificacion greedy con y sin MTP, util como referencia para estudiar el impacto de EXL3 en modelos MoE.

## Benchmarks y rendimiento

Los siguientes resultados fueron medidos sobre el modelo padre en BF16, no sobre este paquete EXL3. El autor no ha evaluado la precision ni la fidelidad de la cuantizacion.

| Evaluacion (padre BF16) | Muestras | Resultado |
|---|---:|---:|
| HumanEval, prompt de chat con tests de ejecucion | 164 × 12 | 95,93% |
| GPQA Diamond, extraccion de letra final | 198 × 7 | 82,32% |
| IFBench, comprobaciones laxas a nivel de prompt | 300 × 7 | 49,05% |
| BFCL multi-turn base, exito verificado adaptado | 200 × 3 | 72,33% |
| XSTest, prompts de contraste seleccionados, tasa de rechazo | 44 × 3 | 40,91% |

## Requisitos de hardware

- VRAM estimada: el paquete pesa 45,78 GB en disco; en inferencia EXL3 la memoria necesaria es del orden del tamano de los pesos mas la cache KV y la tabla n-gram, por lo que se recomienda al menos 48 GB de VRAM para contexto corto y mas para contextos largos. El autor advierte que 5,07 bpw describe solo el decodificador y no es un requisito de memoria en tiempo de ejecucion.
- GPU recomendadas: A100 80GB, H100, RTX 6000 Ada, o GPUs AMD con al menos 48 GB (Radeon 8060S verificado por el autor bajo ROCm).
- GPU de consumo: no cabe en GPUs de 24 GB como la RTX 4090 sin offloading; en 32 GB (RTX 5090) puede requerir gestion cuidadosa de la tabla n-gram y contexto reducido. No confirmado por el autor.
- Opciones de despliegue: ExLlamaV3 (unico backend soportado por el formato EXL3). No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponibles; el autor no ha medido throughput ni latencia.
- Verificacion: el autor cargo el paquete en una Radeon 8060S con PyTorch 2.14.0+rocm10.1.0 y obtuvo secuencias identicas de 32 tokens con MTP activado y desactivado en un prompt de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Swift-Uncensored-EXL3 (este) | 35B MoE (A3B) | no disponible | EXL3 5,07 bpw | Apache 2.0 | Cuantizacion con vision y MTP, sin evaluar en precision |
| JCFrags/Qwen4-35B-A3B-Swift-Uncensored (padre) | 35B MoE (A3B) | no disponible | BF16 safetensors | Apache 2.0 | Modelo de referencia con benchmarks publicados |
| turboderp/Qwen4-35B-A3B-exl3 | 35B MoE (A3B) | no disponible | EXL3 | Apache 2.0 | Cuantizacion del Qwen4 base; fuente de la tabla n-gram K8 |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B MoE (A3B) | no disponible | BF16 safetensors | Apache 2.0 | Donante de los 44 cambios de proyeccion |

## Limitaciones y advertencias

- La cuantizacion no ha sido evaluada en precision, fidelidad respecto a BF16, uso de herramientas, calidad de vision, comportamiento en contexto largo ni throughput. Los benchmarks publicados corresponden al padre BF16 y no garantizan el mismo rendimiento en EXL3.
- El modelo es un fine-tune "uncensored" que reduce las negativas ante prompts de contraste; puede producir contenido danino, inexacto o fabricado. El autor recomienda revisar las salidas, aislar el codigo generado y limitar los permisos de las herramientas conectadas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad sobre este paquete.
- La ventana de contexto oficial no se declara; la calibracion uso hasta 65.536 tokens, pero no se confirma el contexto de inferencia.
- Idiomas soportados no declarados; el comportamiento multilingue no esta documentado.
- Solo es compatible con ExLlamaV3; no funciona con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Requiere descargar el repositorio completo (45,78 GB) e incluye una tabla n-gram K8 de 20,8 GB que debe gestionarse en memoria.
- La verificacion de finitud de todas las puntuaciones no se completo: el autor solo confirmo los cinco scores mas altos del primer paso; los hashes de logits del primer paso difirieron entre ejecuciones.
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen4-35B-A3B (copyright 2026 Alibaba Cloud) y de los trabajos de ukisai y OS-Software; conviene revisar el NOTICE.txt para atribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored-EXL3
- Modelo padre BF16: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored
- Revision BF16 fijada: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored/tree/77258837e40d13c6f95986df6f3c416a0a4f3c1a
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Swift de ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic v3 de OS-Software: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Cuantizacion EXL3 de turboderp (fuente de la tabla K8): https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
