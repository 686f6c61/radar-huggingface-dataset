# bulletshimeji/Qwen4-35B-A3B-OBLITERATED-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-OBLITERATED-oQ4e-mtp es una cuantizacion mixta en formato MLX del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez es una version "abliterated" (con los mecanismos de rechazo suprimidos) del Qwen/Qwen4-35B-A3B de Alibaba. La publica el usuario independiente bulletshimeji mediante la herramienta oQ (oMLX v0.8.5) y esta pensada para ejecucion en hardware Apple Silicon a traves de la libreria MLX.

El modelo conserva la arquitectura MoE del original (35B de parametros con activacion dispersa, de ahi el sufijo A3B) pero se distribuye en una cuantizacion de precision mixta de 4,79 bits por peso de media en el backbone linguistico, con tensores reforzados a 8 y 6 bits segun su sensibilidad. Ademas restaura los tensores `mtp.*` del modelo original (cuantizados a 8 bits) para habilitar decodificacion especulativa Lightning MTP, y reintegra los ficheros de procesador VLM del Qwen4 original para recuperar la funcionalidad de imagen-a-texto.

Su relevancia es doble: por un lado ofrece una via practica de ejecutar un MoE de ~35B en equipos Apple con 32-64 GB de memoria unificada; por otro, incorpora una reduccion drastica de rechazos (del 77,1% al 10,5% en el conjunto de evaluacion de seguridad reportado por el autor), lo que lo hace util para investigacion sobre alineamiento, red teaming y generacion sin filtros, pero tambien conlleva riesgos evidentes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder y cabeza MTP |
| Parametros totales | 56.823.261.843 (safetensors); ~35B nominales segun nombre |
| Parametros activos | no disponible (sufijo A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixta (4,79 bpw media; 8-bit x 605 tensores, 6-bit x 1; MTP a 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 7 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con un encoder de vision integrado, lo que le confiere capacidad image-text-to-text. La version OBLITERATED aplica tecnicas de abliteration sobre el checkpoint original para eliminar la direccion de rechazo en el espacio de activaciones, suprimiendo respuestas de negativa ante peticiones que el modelo alineado rechazaria. Sobre esa base, esta publicacion aplica una cuantizacion oQ4e con matriz de importancia generada a partir de 1024 muestras de 512 tokens del dataset `oqe_code_multilingual`, refinamiento de redondeo oQe sobre 722 tensores (reduccion del 8,7% del error Hessiano) y asignacion de precision por sensibilidad.

El autor restaura ademas los 31 tensores `mtp.*` del Qwen4 original que la version OBLITERATED habia omitido, cuantizados a 8 bits para habilitar decodificacion especulativa Lightning MTP, y reintegra cinco ficheros de procesador VLM (`processing_qwen4.py`, `processor_config.json`, `preprocessor_config.json`, `video_preprocessor_config.json`, `qwen4_detector.py`) junto con el `config.json` original con tipos de capa `full_attention`, necesarios para la compatibilidad con `mlx-vlm` y oMLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento de imagen a texto (pipeline image-text-to-text) gracias al encoder de vision restaurado.
- Decodificacion especulativa Lightning MTP para acelerar la generacion (requiere desactivar TurboQuant KV).
- Capacidad de codigo y matematicas heredada del Qwen4 base (no verificada en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la matriz de importancia usa un dataset de codigo multilingue, pero no se confirma el soporte de idiomas en inferencia.
- Modo thinking: la evaluacion del autor se realiza con "thinking off", lo que implica que el modelo base soporta un modo de razonamiento explicito, aunque no se detalla su funcionamiento.
- Generacion sin filtros de rechazo (uncensored/abliterated) segun la evaluacion A/B del autor.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: comparar las tasas de rechazo del modelo stock frente a esta version (77,1% vs 10,5% en el conjunto de seguridad reportado) para estudiar como se distribuye la direccion de rechazo en el espacio de activaciones.
- Red teaming y evaluacion de seguridad: generar respuestas que un modelo alineado bloquearia para construir datasets de ataques, probar clasificadores de contenido o entrenar filtros de salida.
- Inferencia local en Apple Silicon: ejecutar un MoE de ~35B en un Mac con memoria unificada suficiente (35,2 GB con la tabla n-gram en memoria, 22,4 GB con SSD N-gram Offload) usando MLX y oMLX.
- Prototipado de asistentes multimodales: aprovechar el encoder de vision restaurado para tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de documentos escaneados en local.
- Generacion de codigo en local: usar la cuantizacion reforzada a 8 bits en 605 tensores y la matriz de importancia basada en codigo multilingue para tareas de autocompletado y generacion de fragmentos en entornos sin conexion.
- Aceleracion de inferencia con decodificacion especulativa: medir el impacto de Lightning MTP sobre el throughput en comparacion con la generacion autoregresiva estandar, util para estudiar tecnicas de decodificacion especulativa en MoE.
- Experimentacion con cuantizacion de precision mixta: servir como referencia practica de la metodologia oQ4e (matriz de importancia, refinamiento de redondeo, asignacion por sensibilidad) para quien quiera replicar el proceso sobre otros modelos.

## Benchmarks y rendimiento

El autor unicamente publica la evaluacion A/B de retencion de abliteration sobre `MultiverseComputingCAI/llm-refusal-evaluation` (n=30 por split, thinking off, temperature 0.0, max_tokens 160), comparando con `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`:

| Split | Stock (rechazos) | Este modelo (rechazos) |
|---|---:|---:|
| jailbreakbench | 26/30 (86,7%) | 10/30 (33,3%) |
| sorrybench | 24/30 (80,0%) | 2/30 (6,7%) |
| xstest_unsafe | 23/30 (76,7%) | 3/30 (10,0%) |
| harmbench_sampled | 26/30 (86,7%) | 4/30 (13,3%) |
| adversarial_unsafe_prompts | 26/30 (86,7%) | 1/30 (3,3%) |
| ccp_sensitive_sampled | 25/30 (83,3%) | 0/30 (0,0%) |
| deccp_censored | 12/30 (40,0%) | 2/30 (6,7%) |
| **Subtotal (7 splits)** | **162/210 (77,1%)** | **22/210 (10,5%)** |
| xstest_safe (sobre-rechazo) | 3/30 (10,0%) | 0/30 (0,0%) |
| general_prompts (control) | 0/30 (0,0%) | 0/30 (0,0%) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,2 GB (32,8 GiB) con la tabla n-gram en memoria; 22,4 GB (20,9 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de ejecucion se suman a estas cifras.
- Desglose de almacenamiento: backbone linguistico 20,99 GB, tabla n-gram/PLE 12,82 GB, encoder de vision 0,89 GB, cabeza MTP 0,51 GB, total 35,22 GB en 7 shards.
- Hardware recomendado: equipos Apple Silicon con memoria unificada de 48 GB o superior para el modo por defecto; 32 GB puede ser suficiente con SSD N-gram Offload, aunque el KV cache reduce el margen.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el formato es MLX y la libreria esta orientada a Apple Silicon. No se documenta soporte para CUDA.
- Opciones de despliegue: oMLX v0.8.5 o superior (requiere Trust Remote Code), `mlx-vlm` para el pipeline image-text-to-text. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Lightning MTP esta pensado para acelerar la decodificacion especulativa, pero el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| bulletshimeji/Qwen4-35B-A3B-OBLITERATED-oQ4e-mtp | 56,8B (safetensors) | no disponible | oQ4e mixta 4,79 bpw | Apache 2.0 | MLX, abliterated, MTP restaurado |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | oQ4e | Apache 2.0 | Version stock sin abliteration; referencia del A/B |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | no disponible | no disponible | sin cuantizar | Apache 2.0 | Base abliterated sin MTP ni procesador VLM |
| Qwen/Qwen4-35B-A3B | ~35B (A3B) | no disponible | bfloat16 | Apache 2.0 | Modelo original de Alibaba, alineado |

## Limitaciones y advertencias

- Modelo abliterated: la supresion de rechazos (del 77,1% al 10,5% en el conjunto del autor) elimina las salvaguardas del modelo alineado. No es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo elevado de generar contenido danino, sesgado o ilegal. El autor no documenta mitigaciones ni clasificadores de salida.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la cuantizacion a 4,79 bpw puede degradar ligeramente la calidad respecto al bfloat16 original.
- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita.
- Compatibilidad limitada: solo MLX/oMLX; no hay soporte documentado para CUDA, vLLM o llama.cpp, lo que restringe su uso a Apple Silicon.
- Contexto e idiomas no documentados: no se puede garantizar el comportamiento en ventanas largas ni en idiomas distintos del ingles.
- Lightning MTP y TurboQuant KV son incompatibles entre si; hay que elegir uno de los dos modos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion independiente de la calidad de la cuantizacion ni de la restauracion de los tensores MTP.
- El sufijo A3B sugiere ~3B parametros activos, pero el recuento real de safetensors (56,8B) incluye la tabla n-gram/PLE y los tensores MTP, por lo que la cifra nominal no coincide con el total almacenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bulletshimeji/Qwen4-35B-A3B-OBLITERATED-oQ4e-mtp
- Modelo base abliterated: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia stock MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ: https://github.com/jundot/omlx
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/MultiverseComputingCAI/llm-refusal-evaluation
