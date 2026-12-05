# Delamain21/Qwen4-35B-A3B-benthecarman-Uncensored-NVFP4-Basalt

## Resumen

Este repositorio contiene un empaquetado en formato Basalt v2 del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), es decir, una versión del checkpoint base a la que se le han eliminado deliberadamente los mecanismos de rechazo y las respuestas de seguridad. El autor del repack es Delamain21, que parte del checkpoint NVFP4 de benthecarman (`benthecarman/Qwen4-35B-A3B-uncensored-NVFP4`) y le adjunta el drafter de bloques DFlash 2 de RadixArk. No se trata de un modelo nuevo ni de un nuevo proceso de abliteración: Basalt se limita a reempaquetar los pesos existentes en un único contenedor `.basalt` de 18 secciones.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B. Conserva la torre de visión y el drafter MTP del checkpoint original, además del drafter DFlash 2 añadido. El pack ocupa 46.176.598.191 bytes (43,01 GiB) e incluye pesos de expertos en NVFP4 y una tabla PLE en FP8.

La relevancia de este artefacto es acotada: no aporta mejoras de rendimiento ni de calidad respecto al checkpoint fuente, sino una distribución unificada pensada para el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (sm_120). Su interés principal es logístico (un solo fichero verificable con SHA-256 por sección) y de experimentación con modelos sin filtrado. No se han publicado mediciones de tokens/s, latencia, tool calling ni tasa de rechazo para este repack concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión y drafter MTP; empaquetado Basalt v2 |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) por token |
| Longitud de contexto | Hasta 1 048 576 tokens configurables en Basalt (`--max-context`), sujeto a memoria disponible; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 para pesos de expertos; FP8 para la tabla PLE; caché KV en FP16 (por defecto) o INT8 (`--kv int8`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, 18 secciones); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional por token a costa de mantener un footprint de memoria elevado. Incluye una torre de visión (de ahí el pipeline `image-text-to-text`) y un drafter MTP (multi-token prediction) integrado. Sobre esta base, el checkpoint de benthecarman aplica una edición de atención "uncensored" (abliteración) que elimina los rechazos y los pivotes de finalización segura; RadixArk aporta los pesos de expertos en NVFP4 y la tabla PLE en FP8.

El repack de Delamain21 no entrena ni afina nada: ejecuta el conversor de Basalt (`tools/convert/convert.py`) sobre el checkpoint NVFP4 y después adjunta el drafter DFlash 2 de RadixArk. La innovación técnica del artefacto es la decodificación especulativa con dos drafters alternativos (DFlash 2 por defecto en una GPU, MTP en configuraciones multi-GPU) y el formato Basalt v2 con verificación criptográfica por sección. No hay datos públicos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de visión está incluida en el pack.
- Generación de código y matemáticas: capacidades del modelo base, sin mediciones específicas en este repack.
- Decodificación especulativa con DFlash 2 (por defecto en una GPU) y MTP (por defecto en multi-GPU), orientada a reducir latencia.
- Servidor compatible con las APIs de OpenAI y Anthropic, lo que facilita la integración con clientes existentes.
- Soporte de contexto largo configurable hasta 1 048 576 tokens donde la memoria lo permita.
- Comportamiento sin filtrado: el checkpoint fuente elimina rechazos y pivotes de seguridad, de modo que el modelo responde a peticiones que un modelo alineado rechazaría.
- Soporte de tool calling y agentes: no verificado en este repack; no se han publicado mediciones.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo responde un MoE abliterated a prompts que un modelo alineado rechaza, útil para analizar mecanismos de rechazo y sesgos residuales en entornos controlados.
- Pruebas de robustez de filtros de contenido: se puede usar como generador adversario para evaluar clasificadores de toxicidad, moderación o detección de jailbreaks en pipelines propios.
- Evaluación de decodificación especulativa: comparar DFlash 2 frente a MTP en una misma GPU Blackwell para medir el impacto en latencia y throughput, aprovechando que el pack incluye ambos drafters.
- Procesamiento de documentos con imagen y texto: la torre de visión incluida permite tareas de OCR, descripción de figuras o extracción de información de capturas y PDFs renderizados, con contexto largo para documentos extensos.
- Despliegue local en una sola GPU de 32 GB: según la guía de Basalt, los expertos caben residentes en una tarjeta de 32 GB, lo que permite servir el modelo en una estación de trabajo sin clúster.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o contenido satírico donde el autor quiere evitar rechazos automáticos, asumiendo la responsabilidad legal y ética del resultado.
- Experimentación con cuantización NVFP4: estudiar el comportamiento de pesos de expertos en FP4 y su impacto en calidad frente a FP8/FP16 en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el pack no ha sido sometido a pruebas de carga ni a benchmarks en GPU, y que no se reclaman mediciones de tokens/s, latencia, KLD/top-1, contexto largo, tool calling ni tasa de rechazo. Las evaluaciones de los checkpoints fuente no se transfieren automáticamente a este repack.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 43,01 GiB en disco; en inferencia, la guía de Basalt describe un escenario con todos los expertos residentes en una GPU de 32 GB y otro con expertos desbordados a RAM del sistema en una GPU de 16 GB. El uso real depende de la precisión de la caché KV, la longitud de contexto y la concurrencia.
- GPU recomendadas: NVIDIA Blackwell (sm_120) es el objetivo declarado. La guía de Basalt menciona tarjetas de 32 GB y de 16 GB; no se confirman modelos concretos (RTX 5090, RTX PRO, B200) en la información disponible.
- ¿Cabe en GPU de consumo? Parcialmente: una GPU de 32 GB podría alojar todos los expertos según la guía; en 16 GB parte de los expertos irían a RAM del sistema, con la penalización de latencia correspondiente.
- Opciones de despliegue: motor Basalt (`basalt serve`), compilado desde `main` en el commit `8f4f8b03` o posterior con `-DBASALT_MODELS=qwen4exp`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este formato.
- Latencia y throughput: no disponibles. No se han publicado mediciones para este repack.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|---|
| Este repack (Basalt, uncensored) | 35B | 3B | hasta 1 048 576 configurable | Basalt v2 | Apache 2.0 | Sin benchmarks publicados |
| `benthecarman/Qwen4-35B-A3B-uncensored-NVFP4` | 35B | 3B | no disponible | NVFP4 | Apache 2.0 (según repo) | Checkpoint fuente, sin repack |
| `Qwen/Qwen4-35B-A3B` | 35B | 3B | no disponible | safetensors (presumible) | Apache 2.0 | Modelo base alineado |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | 35B | 3B | no disponible | no disponible | no disponible | Solo drafter DFlash 2 |

La comparación se limita a los artefactos citados en la model card, ya que no se dispone de datos de rendimiento para ninguno de ellos en la información proporcionada. La diferencia principal entre el modelo base y este repack es la eliminación de rechazos y el empaquetado para Basalt; no hay evidencia de que el repack mejore la calidad del modelo base.

## Limitaciones y advertencias

- Modelo sin filtrado: el checkpoint fuente elimina rechazos y pivotes de seguridad, por lo que puede producir contenido dañino, ofensivo, falso o que infrinja derechos de autor. El usuario es responsable de su uso y del cumplimiento legal.
- Riesgo de alucinación: sin mediciones de fiabilidad; al tratarse de un MoE de 3B activos, la precisión factual puede ser inferior a la de modelos densos de mayor tamaño activo.
- Sin benchmarks ni pruebas de carga: no hay datos de tokens/s, latencia, calidad en tool calling, contexto largo ni tasa de rechazo para este repack. No se debe asumir el rendimiento del checkpoint fuente.
- Dependencia de hardware específico: el formato Basalt v2 y el drafter DFlash 2 están orientados a NVIDIA Blackwell (sm_120); en otras arquitecturas el soporte no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia no exime de responsabilidad por el contenido generado ni de las obligaciones legales aplicables en la jurisdicción del usuario.
- Idiomas soportados no declarados: no hay información sobre cobertura multilingüe en este repack.
- Drafters sin filtrado: DFlash 2 y MTP son mecanismos de decodificación y no añaden seguridad ni moderación.
- Empaquetado de tercera parte: el repack no ha sido validado por el autor del modelo base ni por RadixArk; solo se verificó la integridad SHA-256 de las secciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Delamain21/Qwen4-35B-A3B-benthecarman-Uncensored-NVFP4-Basalt
- Checkpoint fuente NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Checkpoint fuente sin cuantizar: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Pesos NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Commit de conversión: https://github.com/jesdga95/basalt/commit/8f4f8b0365facd73e7b2e3fdc027abf06084da39
- Guía de Qwen4 en Basalt: https://github.com/jesdga95/basalt/blob/8f4f8b0365facd73e7b2e3fdc027abf06084da39/docs/models/qwen4-35b-a3b.md
