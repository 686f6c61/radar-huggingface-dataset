# dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3

## Resumen

Qwen4-35B-A3B-UNCENSORED-JANGHT2.3 es una distribucion no censurada del modelo Qwen4-35B-A3B de Alibaba (familia Qwen4), publicada por dealignai sobre el checkpoint intermedio de OsaurusAI. Se trata de un modelo de mezcla de expertos (MoE) con vision-lenguaje y video, reempaquetado en formato MLX para Apple Silicon. La variante "uncensored/abliterated" elimina el comportamiento de rechazo conservando razonamiento, tool calling y capacidades multimodales.

El modelo emplea una arquitectura MoE con 26.419.461.779 parametros reales en safetensors y un total nominal de 56,8B incluyendo una tabla Engram/PLE de 20,5B parametros que se transmite desde SSD en lugar de residir en RAM. El repositorio ocupa 24,5 GB en disco, pero solo 9,86 GiB se cargan en memoria unificada, lo que permite ejecutarlo en Macs de 16-24 GB. La cuantizacion propietaria JANGHT2.3 (Mixed Trellis + Hadamard) opera a 2,314 bits por peso.

Es relevante porque combina contexto de hasta 1 millon de tokens, decodificacion especulativa nativa (MTP) y DFlash2 empaquetado, vision y video multifotograma, y tool calling, todo en un unico paquete optimizado para hardware de consumo Apple. La licencia es propia (dealignai-community-v0.3), no estandar de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-lenguaje y video; MTP nativo y decodificacion especulativa DFlash2 |
| Parametros totales | 26.419.461.779 (safetensors); 56,8B nominales incl. 20,5B Engram/PLE |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens (segun tags del repositorio) |
| Tipos de cuantizacion | JANGHT2.3 (Mixed Trellis + Hadamard) a 2,314 bpw; tabla Engram/PLE en q4/g32; cabezal MTP en 4-bit |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (licencia propia, no OSI) |
| Formato de pesos | safetensors (MLX); repositorios hermanos en GGUF y NVFP4 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 3B parametros activos por token. Sobre esa base, la distribucion JANGHT2.3 aplica una cuantizacion mixta propietaria (Mixed Trellis + Hadamard) a 2,314 bits por peso, manteniendo los pesos de vision bit-exactos. La tabla Engram/PLE de 20,5B parametros se almacena exclusivamente en SSD y se transmite bajo demanda mediante `pread`, de modo que no consume RAM residente.

Incluye un cabezal MTP (multi-token prediction) nativo de 0,30 GiB preservado bit-exacto y un drafter DFlash2 opcional de 0,74 GiB (RadixArk, block_size=8, SHA-256 verificado). El ajuste fino es una ablacion de rechazo (abliterated) sobre el checkpoint de OsaurusAI; no se documentan en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset de dicha ablacion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think) activable.
- Codigo y matematicas (el autor reporta throughput en pruebas de codigo y C).
- Vision-lenguaje: OCR, seguimiento de instrucciones sobre imagen, verificacion bit-exacta de pesos visuales.
- Video multifotograma: procesamiento secuencial de 4 fotogramas con ordenacion y OCR.
- Tool calling / function calling y razonamiento agentico multi-paso.
- Contexto largo de hasta 1M tokens (segun tags).
- Multilingue: ingles, chino, japones, coreano, aleman, frances y espanol.
- Decodificacion especulativa: MTP nativo y DFlash2 (block-8).
- Comportamiento sin rechazo (uncensored/abliterated).

## Casos de uso

- Asistente local en Mac: con 9,86 GiB residentes cabe en un Mac de 16-24 GB y permite conversaciones privadas sin conexion, aprovechando el contexto de 1M tokens para documentos largos.
- Procesamiento de documentos con OCR: la rama de vision bit-exacta permite extraer texto de imagenes y capturas en flujos de digitalizacion.
- Analisis de video secuencial: ordenacion de fotogramas y lectura de contenido en clips cortos, util para moderacion o catalogacion.
- Agente con tool calling: integracion en pipelines que requieren llamadas a funciones y razonamiento multi-paso con contexto extendido.
- Generacion de codigo asistida: el modelo reporta throughput en tareas de codigo (hasta 49,5 tok/s en pruebas del autor) y soporta function calling para integrarse en editores.
- Investigacion sobre alineacion y rechazo: al ser abliterated, sirve para estudiar comportamiento sin censura y comparar con el modelo base.
- Despliegue en vMLX/Osaurus: sustitucion directa del modelo base sin cambios de configuracion ni hooks de runtime.

## Benchmarks y rendimiento

Datos reportados por el autor (verificacion en Apple Silicon M5 Max). No se dispone de MMLU ni HumanEval completos en la informacion proporcionada; la model card indica que HarmBench-240 y MMLU-570 estan en proceso de completarse.

| Metrica | Valor |
|---|---|
| DFlash2 acceptLen | 4,022 (106,7% sobre base 3,77) |
| DFlash2 throughput maximo | 122,2 tok/s (easyC); prose 36,3 / code 49,5 / easyP 93,9 |
| MTP commit/verify | 2,836 (100,2% sobre base 2,83) |
| MTP throughput maximo | 75,8 tok/s (easyP); prose 42,2 / code 57,4 / easyC 55,3 |
| Baseline AR | prose 40,9 / code 40,3 / easyC 40,8 / easyP 40,3 tok/s |
| Vision OCR (3 turnos) | 3/3 correctos |
| Video 4 fotogramas | Ordenacion y OCR correctos |

## Requisitos de hardware

- RAM unificada recomendada: 16-24 GB en Apple Silicon (9,86 GiB residentes; 10,60 GiB con DFlash2 activo).
- Almacenamiento: 22,78 GiB de descarga total (incluye 11,92 GiB de Engram/PLE solo en SSD y drafters opcionales).
- GPU: exclusivamente Apple Silicon (M-series); verificado en M5 Max. No compatible con CUDA en este repositorio (existe variante NVFP4 para Blackwell).
- Cabe en Macs de consumo de 16 GB o mas con SSD NVMe rapido (la tabla Engram se transmite desde disco, por lo que la velocidad del SSD afecta la latencia).
- Despliegue: Osaurus (v1.0.17+) y vMLX; variantes GGUF para llama.cpp/Ollama y NVFP4 para NVIDIA en repositorios hermanos.
- Throughput estimado: 40-122 tok/s segun modo (AR, MTP o DFlash2) y tipo de tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-JANGHT2.3 | 26,4B reales / 3B activos | 1M | dealignai-community-v0.3 | MLX (Apple Silicon) |
| Qwen4-35B-A3B (base) | 35B nominales / 3B activos | 1M (segun tags) | no disponible | no disponible |
| OsaurusAI/Qwen4-35B-A3B-JANGHT2.3 | 26,4B reales / 3B activos | 1M (segun tags) | no disponible | MLX |
| Variantes hermanas dealignai (JANG_6M, JANG_4M, NVFP4, GGUF) | mismo modelo base | 1M | dealignai-community-v0.3 | MLX, NVFP4, GGUF |

## Limitaciones y advertencias

- Modelo abliterated: elimina el rechazo de forma deliberada, con mayor riesgo de generar contenido danino o inapropiado; no apto para produccion sin filtros externos.
- Sesgos heredados del modelo base Qwen4 y de la ablacion; no documentados en la informacion disponible.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de veracidad publicados.
- La licencia dealignai-community-v0.3 es propia y no estandar; revisar condiciones para uso comercial antes de desplegar.
- Rendimiento dependiente del SSD: la tabla Engram/PLE se transmite desde disco y un NVMe lento degrada la latencia.
- Solo Apple Silicon en este repositorio; requiere Osaurus o vMLX.
- Cobertura de benchmarks incompleta (HarmBench-240 y MMLU-570 pendientes en la model card).
- El autor solicita atribucion a DealignAI al alojar, usar o derivar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3
- Modelo base intermedio: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANGHT2.3
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Variante GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Variante JANG_6M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Variante JANG_4M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_4M
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/dealignai
- X del autor: https://x.com/dealignai
