# MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TB2

## Resumen

Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TB2 es una distribucion cuantizada del modelo Qwen4-35B-A3B (familia Qwen de Alibaba) publicada por el usuario MC7ever, derivada a su vez del finetune OsaurusAI/Qwen4-35B-A3B-JANGHT2.3. El modelo original es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision-lenguaje, video multi-fotograma, razonamiento, tool calling y contexto de hasta un millon de tokens. Esta version concreta aplica la tecnica de cuantizacion JANGHT2.3 (mixed trellis + Hadamard, 2.314 bits por peso) para Apple Silicon, con el objetivo de ejecutar un modelo de gran tamano en Macs de 16-24 GB de memoria unificada.

La innovacion principal es la separacion entre memoria unificada y SSD: el nucleo del modelo y la torre de vision ocupan unos 9,86 GiB en RAM, mientras que una tabla Engram/PLE de 20.500 millones de parametros (11,92 GiB) permanece en disco y se transmite bajo demanda mediante `pread` sobre NVMe. Ademas, el modelo incorpora decodificacion especulativa nativa MTP y el drafter DFlash2 de RadixArk, que elevan el rendimiento hasta 358,7 tok/s en escenarios faciles segun la model card.

La variante "UNCENSORED" elimina el comportamiento de rechazo (abliteracion) manteniendo, segun el autor, la calidad de razonamiento, el tool calling agentico y las capacidades multimodales. Se distribuye bajo licencia dealignai-community-v0.3 y esta pensada para Osaurus (v1.0.17+) y vMLX, con soporte de 7 idiomas. Es relevante ahora porque demuestra que un MoE con contexto de 1M puede desplegarse en hardware de consumo Apple con una huella de RAM inferior a 10 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-lenguaje, MTP nativo y Engram/PLE en SSD (familia Qwen4 MoE) |
| Parametros totales | 26.419.461.779 segun safetensors; la model card declara 56.8B totales incluyendo 20.5B de SSD Engram |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens (segun tag y model card) |
| Tipos de cuantizacion | JANGHT2.3 mixed trellis + Hadamard a 2.314 bpw; Engram/PLE en q4/g32; MTP head calibrado en 4-bit; variantes hermanas en JANG_6M, JANG_4M, GPTQ-NVFP4 y GGUF (Q8_0, Q6_K, Q4_K_M, IQ2_XXS) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (other) |
| Formato de pesos | safetensors (libreria MLX); variantes GGUF y NVFP4 en repos hermanos |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 3B parametros activos por token y una arquitectura multimodal que integra una torre de vision (`visual.*`) para imagenes y video multi-fotograma. Incorpora una capa MTP (multi-token prediction) nativa de 0,30 GiB preservada bit-exact dentro de los shards principales, y una tabla Engram/PLE de 20.500 millones de parametros que actua como memoria externa transmitida desde SSD. El contexto declarado alcanza 1M tokens.

El proceso de entrenamiento del modelo base original no esta detallado en la informacion proporcionada (no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO). Lo que si documenta la model card es el pipeline de cuantizacion: JANGHT2.3 combina trellis mixtos con transformada de Hadamard para comprimir a 2.314 bpw, manteniendo los pesos de vision bit-exact. Se incluye decodificacion especulativa con DFlash2 de RadixArk (block_size=8, SHA-256 bit-exact) y un cabezal MTP de propuesta calibrado en 4-bit. La abliteracion elimina el comportamiento de rechazo respecto al modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think) con toggle activable.
- Vision-lenguaje: OCR, descripcion de imagenes y seguimiento de instrucciones visuales; verificado con 3 turnos de imagen y OCR de color de borde.
- Video multi-fotograma: procesamiento secuencial de 4 fotogramas con ordenacion y OCR (verificado en pruebas del autor).
- Tool calling / function calling para flujos agenticos.
- Razonamiento agentico multi-turno (estres de 36 turnos con estado, segun la model card).
- Capacidades multilingues en 7 idiomas: ingles, chino, japones, coreano, aleman, frances y espanol.
- Decodificacion especulativa nativa (MTP) y DFlash2 para aceleracion de inferencia.
- Contexto largo de hasta 1M tokens.
- Comportamiento sin rechazo (uncensored/abliterated).

## Casos de uso

- Asistente local en Mac: desplegar el modelo en Osaurus o vMLX en un Mac de 16-24 GB, aprovechando la huella de 9,86 GiB en RAM y el streaming desde SSD para mantener el modelo residente sin agotar memoria.
- Procesamiento de documentos largos: analizar contratos, informes o bases de codigo de cientos de miles de tokens gracias al contexto de 1M, con razonamiento en modo thinking para tareas de sintesis.
- Automatizacion agentica con tool calling: construir agentes que encadenen llamadas a APIs y herramientas en multiples pasos, apoyandose en el estres verificado de 36 turnos con estado.
- Analisis de imagenes y video en local: OCR de capturas, extraccion de datos de fotogramas de video o descripcion de contenido visual sin enviar datos a la nube, gracias a la torre de vision bit-exact.
- Generacion de codigo en pipelines: usar el modelo como asistente de programacion con tool calling para integrarse en flujos de CI/CD o entornos de desarrollo, con rendimiento medido de 49,5 tok/s en codigo y 306,3 tok/s en tareas faciles de codigo con DFlash2.
- Investigacion sobre alineacion y seguridad: estudiar el efecto de la abliteracion comparando este modelo con su base no censurado, en entornos controlados.
- Prototipado multilingue: atender consultas en espanol, aleman, frances, japones, coreano o chino con un unico modelo local.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Si documenta mediciones de velocidad de inferencia en Apple Silicon:

| Metrica | Modo | Resultado |
|---|---|---|
| Throughput (M5 Max) | DFlash2 | 122,2 tok/s (prose 36,3 / code 49,5 / easyC 122,2 / easyP 93,9) |
| Throughput (M5 Ultra, vMLX) | DFlash2 | 80,8 prose / 130,4 code / 306,3 easyC / 358,7 easyP tok/s |
| Throughput (M5 Max) | MTP nativo | 75,8 tok/s (prose 42,2 / code 57,4 / easyC 55,3 / easyP 75,8) |
| Throughput (M5 Max) | Autoregresivo | 40,9 prose / 40,3 code / 40,8 easyC / 40,3 easyP tok/s |
| Longitud de aceptacion | DFlash2 (M5 Max) | 4,022 (106,7% del base 3,77) |
| Longitud de aceptacion | DFlash2 (M5 Ultra) | pico 11,55 (5,3x sobre AR) |
| Ratio commit/verify | MTP nativo | 2,836 (100,2% del base 2,83) |

No se han publicado resultados de benchmarks de calidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- RAM unificada: 9,86 GiB residentes (10,60 GiB con DFlash2 activo); recomendado Mac Apple Silicon de 16-24 GB o superior.
- Almacenamiento: 22,78 GiB de descarga total, incluyendo 11,92 GiB de Engram/PLE solo en SSD y los drafters opcionales (0,74 GiB DFlash2 + 0,27 GiB MTP head).
- SSD: imprescindible NVMe para el streaming `pread` de la tabla Engram/PLE; el modelo no funciona sin acceso a disco rapido.
- GPU: exclusivamente Apple Silicon (MLX). Verificado en M5 Max y M5 Ultra; no hay soporte CUDA en este repositorio.
- Opciones de despliegue: Osaurus (v1.0.17+) y vMLX. Para NVIDIA Blackwell existe la variante GPTQ-NVFP4 (46,9 GB); para llama.cpp/Ollama, la variante GGUF en repos hermanos.
- Latencia y throughput: ver tabla de benchmarks; el modo autoregresivo ronda los 40 tok/s y DFlash2 alcanza hasta 358,7 tok/s en tareas faciles sobre M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TB2 (este) | 26,4B (3B activos) | 1M | dealignai-community-v0.3 | Apple Silicon, 16-24 GB | 9,86 GiB RAM, streaming SSD, sin rechazo |
| Qwen4-35B-A3B-UNCENSORED-JANG_4M | no disponible | 1M | dealignai-community-v0.3 | Apple Silicon, 32-36 GB | 21,3 GiB RAM, mayor calidad de cuantizacion |
| Qwen4-35B-A3B-UNCENSORED-JANG_6M | no disponible | 1M | dealignai-community-v0.3 | Apple Silicon, 48 GB+ | 29,0 GiB RAM, maxima fidelidad de la familia |
| Qwen4-35B-A3B-UNCENSORED-NVFP4 | no disponible | 1M | dealignai-community-v0.3 | NVIDIA Blackwell | 46,9 GB, formato NVFP4 |
| Qwen4-35B-A3B (base, no censurado) | 56,8B (3B activos) | 1M | licencia Qwen original | variable | Comportamiento alineado con rechazos |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o sesgado sin filtros; no es apto para aplicaciones orientadas al publico sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en contextos de 1M tokens donde la recuperacion de informacion lejana puede degradarse.
- La licencia dealignai-community-v0.3 impone condiciones especificas (credito a DealignAI y enlace al repositorio); revisar el texto completo antes de uso comercial.
- Dependencia critica de SSD NVMe: el streaming de la tabla Engram/PLE introduce latencia y hace inviable el despliegue en sistemas sin disco rapido.
- Exclusivo de Apple Silicon via MLX en este repositorio; no hay soporte CUDA ni CPU generica.
- La cuantizacion a 2.314 bpw puede degradar la calidad respecto a las variantes JANG_4M y JANG_6M; el autor no publica comparativas de calidad entre hermanos.
- El modelo base declara 56,8B parametros totales, pero safetensors reporta 26,4B; la discrepancia se debe a los 20,5B de Engram/PLE externos, lo que complica comparaciones directas.
- Sin resultados de benchmarks de calidad publicados; las unicas metricas son de velocidad en hardware concreto (M5 Max/M5 Ultra), no extrapolables a otros equipos.
- Idiomas limitados a 7; el espanol esta soportado pero no se documenta su calidad relativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TB2
- Modelo base del finetune: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANGHT2.3
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion DealignAI: https://huggingface.co/dealignai
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3/blob/main/LICENSE
- Variante JANG_6M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Variante JANG_4M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_4M
- Variante NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Variante GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Perfil en X: https://x.com/dealignai
