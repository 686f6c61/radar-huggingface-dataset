# abacusai/Smaug-Qwen4-35B-A3B-Faithful-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Faithful-GGUF son las compilaciones cuantizadas en formato GGUF del modelo Smaug-Qwen4-35B-A3B-Faithful, publicado por Abacus.AI el 29 de diciembre de 2026. Se trata de Qwen/Qwen4-35B-A3B (una arquitectura MoE de 35B parámetros), modificado mediante DIAL (Dynamic Inference-Time Activation Levels), un fichero reducido de niveles de activación que altera el comportamiento del modelo sin fine-tune, sin adaptador y sin system prompt, y posteriormente fusionado en los pesos. El resultado principal es una reducción de la tasa de alucinación HHEM en el conjunto público de Vectara del 5,49 % al 0,60 %.

La relevancia de esta release radica en tres factores: primero, las cuantizaciones GGUF están preparadas para inference local en llama.cpp, Ollama y LM Studio; segundo, se incluyen artefactos auxiliares como matriz de importancia (imatrix.gguf), proyector multimodal (mmproj en F16) y cabezales MTP (falta de especificar si es "multi-token prediction" en el original, pero se describe como draft models para decodificación acelerada); y tercero, se publican las mismas cuantizaciones del modelo base sin DIAL en el repositorio hermano abacusai/Qwen4-35B-A3B-GGUF para comparación directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sparse MoE (inferida del tag "A3B" y del nombre del modelo base Qwen4-35B-A3B); detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (según metadatos del Hub para el repo de pesos completos) |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura "A3B"); confirmación no disponible |
| Longitud de contexto | 32.768 tokens (mencionada para las cifras de memoria GPU; contexto máximo nativo no disponible) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (matriz de importancia incluida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el repo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE sparse de tipo transformer conocida por la nomenclatura "A3B" (parámetros totales de 35B con aproximadamente 3B activos por token) aunque no se detallan capas, número de expertos ni dimensiones internas en la información disponible. La modificación clave respecto al modelo base es DIAL (Dynamic Inference-Time Activation Levels), una técnica desarrollada por Abacus.AI que inyecta un pequeño fichero de niveles de activación que remodela el comportamiento del modelo sin modificar el pipeline de entrenamiento. Esa modificación sí queda fusionada en los pesos del modelo publicado (Smaug-Qwen4-35B-A3B-Faithful) a partir del cual se compilan estas cuantizaciones.

No se aportan datos sobre el dataset de entrenamiento, número de tokens procesados, si hubo fases de RLHF, DPO u otras alineaciones posteriores al preentrenamiento, ni sobre innovaciones de atención. La cuantización se realizó con llama.cpp build b12969 a partir de los pesos en bf16, aplicando una matriz de importancia (imatrix.gguf) que se incluye en el repositorio para reproducibilidad.

## Capacidades

- Generación de texto conversacional en modo multi-turno (tag "conversational").
- Modo de razonamiento configurable: soporta thinking mode activable/desactivable mediante `enable_thinking` en el chat template; las cifras del headline se obtuvieron con thinking desactivado.
- Soporte multimodal: el repositorio incluye un proyector `mmproj-Smaug-Qwen4-35B-A3B-Faithful-F16.gguf` que habilita entrada de imágenes.
- Tool calling / function calling: la model card indica que se probó "a tool call" durante la validación de cada fichero GGUF, y utiliza plantilla Jinja con `--jinja`.
- Decodificación acelerada mediante cabezales MTP (multi-token prediction) suministrados como draft models (Q4_K_M y Q8_0), pasables con `-md` en llama.cpp.
- Reducción específica de alucinación (objetivo del DIAL "Faithful"): HHEM en Vectara pasa de 5,49 % a 0,60 %.
- Capacidades específicas de código, matemáticas, agentes multi-paso o multilingüismo no están detalladas en la información disponible.

## Casos de uso

- Atención al cliente automatizada con garantía anti-alucinación: con 32K tokens de contexto y una tasa HHEM de 0,60 % en el conjunto Vectara, es adecuado para diálogos multi-turno donde la veracidad es crítica.
- Despliegue local en estaciones de trabajo: con cuantización IQ4_XS (31,02 GB) o Q4_K_M (36,01 GB) cabe en GPUs consumer de gama alta (RTX 4090 con 24 GB en IQ4_XS a contextos reducidos; configuraciones de 48-96 GB para Q4_K_M sin offload).
- Análisis de documentos con imágenes: el proyector multimodal incluido permite procesar PDFs con figuras o capturas de pantalla en pipelines de extracción de información.
- Asistentes de código con tool calling: la plantilla Jinja y el soporte de function calling habilitan integración con editores y agentes que invoquen herramientas externas.
- Resumen y reformulación fiel de fuentes: el énfasis en "Faithful" y la reducción de alucinación lo hacen apropiado para tareas de summarization o Q&A sobre documentación técnica donde las citas incorrectas son costosas.
- Servidores de inferencia en llama.cpp / Ollama: con llama-server y los cabezales MTP como draft models puede ofrecerse como endpoint compatible con OpenAI, adecuado para prototipos y entornos on-premise.
- Evaluación comparativa de DIAL: al existir un repo gemelo con el modelo base en las mismas cuantizaciones (abacusai/Qwen4-35B-A3B-GGUF), sirve para medir el impacto del ajuste de activation levels en tareas reales.

## Benchmarks y rendimiento

| Metrica | Resultado | Modelo comparado | Fuente |
|---|---|---|---|
| HHEM (Vectara) | 0,60 % | 5,49 % (Qwen4-35B-A3B base con DIAL no aplicado) | Model card del autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras de HHEM reportadas corresponden a los pesos bf16 del repo principal, no a los ficheros GGUF.

## Requisitos de hardware

- VRAM estimada (un slot, contexto 32K, todas las capas en GPU, sin proyector, según la model card):
  - IQ4_XS: 19,5 GiB
  - Q4_K_M: 21,8 GiB
  - Q5_K_M: 25,0 GiB
  - Q6_K: 28,5 GiB
  - Q8_0: 36,2 GiB
- GPU recomendadas:
  - RTX 4090 (24 GB): IQ4_XS y Q4_K_M en contexto moderado; Q5_K_M en contextos más cortos.
  - RTX 3090 / 4080 (24 GB): mismo perfil que la 4090.
  - A100 40 GB: Q8_0 a 32K.
  - A100 80 GB / H100: cualquier cuantización con margen para lotes y contexto extendido.
  - Consumer GPU de 16 GB o menos: no indicado para las cuantizaciones provistas; haría falta offload o una cuantización más agresiva no publicada.
- Opciones de despliegue: llama.cpp (llama-server, build b12969 o superior), Ollama (`hf.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-GGUF:Q4_K_M`), LM Studio. No se documentan otras integraciones como vLLM o TGI (que además no consumen GGUF de forma nativa).
- Artefactos adicionales: imatrix.gguf (0,39 GB), mmproj F16 (0,90 GB), MTP draft Q4_K_M (1,29 GB) y Q8_0 (2,02 GB).
- Latencia y throughput: no disponibles. Los MTP draft models están orientados a acelerar la decodificación mediante speculative decoding, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Faithful-GGUF | 55,5 B / ~3 B (A3B) | 32K (operativo por tamaño de contexto indicado) | Apache 2.0 | GGUF | Hugging Face |
| Qwen4-35B-A3B-GGUF (Abacus.AI) | 55,5 B / ~3 B | 32K | Apache 2.0 | GGUF | Hugging Face (abacusai/Qwen4-35B-A3B-GGUF) |
| Qwen/Qwen4-35B-A3B | 35 B / ~3 B | no disponible | Apache 2.0 | safetensors | Hugging Face |

La diferencia entre las dos primeras es el DIAL fusionado en pesos y la disponibilidad de mmproj y MTP en el repo Smaug-Faithful. Otras alternativas de la misma categoría (MoE ~30-40B con formato GGUF) no están detalladas en la información proporcionada: no disponible.

## Limitaciones y advertencias

- Las cifras headline (HHEM 0,60 %) se midieron en los pesos bf16 del modelo principal; las compilaciones GGUF pueden comportarse ligeramente diferente, según advierte el autor.
- El idioma o los idiomas soportados no están especificados: no disponible.
- No hay benchmarks de razonamiento, código o matemáticas publicados, por lo que el rendimiento en esas tareas no está verificado.
- Riesgo de alucinación reducido pero no eliminado: el propio autor describe una tasa HHEM del 0,60 % en un conjunto específico, no en producción general.
- La licencia Apache 2.0 cubre los pesos, pero el repositorio incluye un NOTICE adicional con avisos a revisar antes de uso comercial (la card remite a LICENSE y NOTICE del repo principal).
- Requiere thinking mode desactivado para reproducir las cifras del headline; con thinking activado el comportamiento y los resultados pueden diferir.
- El contexto operativo indicado es 32K; el contexto máximo nativo del modelo base no está confirmado.
- El tamaño del repo (222,9 GB) puede complicar el clonado en entornos con cuota o ancho de banda limitados.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-GGUF
- Modelo base (con DIAL fusionado, pesos bf16): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful
- Repositorio comparativo sin DIAL: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Web de Abacus.AI: https://abacus.ai
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en la card; URL no confirmada explícitamente)
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
