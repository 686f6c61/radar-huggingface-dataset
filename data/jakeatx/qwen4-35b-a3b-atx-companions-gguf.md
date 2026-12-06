# jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF

## Resumen

Qwen4-35B-A3B-ATX-Companions-GGUF es un repositorio de activos auxiliares (no un modelo completo) publicado por el usuario jakeatx para su linea de cuantizaciones ATX del modelo base Qwen/Qwen4-35B-A3B. Contiene las tablas de embeddings N-gram cuantizadas, el proyector de vision en BF16 y un drafter especulativo DFlash 2 que se reutilizan entre las distintas variantes de cuantizacion del modelo (desde 8 GB hasta 24 GB de VRAM). El objetivo es evitar duplicar estos activos en cada repositorio de tier y permitir descargarlos una sola vez.

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE (mezcla de expertos) de Qwen, con 35B parametros nominales y unos 3B activos por token. Los pesos reales en safetensors del repositorio suman 20.480.458.752 parametros, dato que conviene contrastar con la nomenclatura comercial del modelo. El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y video mediante el proyector de vision.

La relevancia de este repositorio es practica: implementa tecnicas de inferencia eficiente en hardware de consumo (streaming de embeddings N-gram desde NVMe, decodificacion especulativa y cuantizacion agresiva por debajo de 4 bits) a traves de llamAmpere, un fork de llama.cpp. Esta pensado para desarrolladores que quieran ejecutar un modelo MoE multimodal de gran tamano en GPU de 8 a 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 20.480.458.752 (safetensors del repo base); nomenclatura comercial 35B |
| Parametros activos | aproximadamente 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | hasta 1.048.576 tokens en el tier 24GB-1M; 500.224 en el tier 24GB de alta calidad; 262.144 en tiers de 12 y 10 GB; 212.992 en el tier de 8 GB |
| Tipos de cuantizacion | Tablas N-gram: q8_0, q5_1, iq4_nl. Modelos: 2.9, 3.1, 3.5, 3.7 y 4.6 bits por peso. Drafter: Q5_K_M. Proyector de vision: BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tablas N-gram en GGUF; proyector de vision en GGUF BF16 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: distribuye artefactos de inferencia derivados del modelo base Qwen/Qwen4-35B-A3B. El modelo base es un MoE con unos 3B parametros activos por token, lo que reduce el coste computacional por token frente a un denso de tamano equivalente. Los detalles de composicion del dataset, numero de tokens de entrenamiento y etapas de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este repositorio reside en tres componentes. Primero, las tablas de embeddings N-gram ("PLE") en formato GGUF que llamAmpere v0.8.1 o superior transmite bajo demanda desde el SSD NVMe en lugar de fijarlas en RAM; la tabla q8_0 (21,76 GB) se declara practicamente sin perdida frente a BF16 (KLD dentro de 0,0003), la q5_1 (15,36 GB) queda a ~1 % de BF16 y la iq4_nl (11,52 GB) anade entre 0,0004 y 0,0008 de KLD. Segundo, un proyector de vision BF16 (0,90 GB) que habilita entradas de imagen y video mediante el flag --mmproj. Tercero, un drafter especulativo DFlash 2 de 5 capas en Q5_K_M (0,35 GB) que llamAmpere descubre y activa automaticamente en los tiers de 24 GB con -np 1, sin flags adicionales.

## Capacidades

- Generacion de texto y razonamiento con arquitectura MoE de activacion dispersa.
- Entrada multimodal de imagen y video a traves del proyector de vision BF16 (pipeline image-text-to-text).
- Decodificacion especulativa mediante el drafter DFlash 2, que acelera la generacion en los tiers de 24 GB.
- Contexto largo: hasta 1.048.576 tokens en el tier 24GB-1M y 500.224 en el tier 24GB de alta calidad.
- Inferencia con embeddings N-gram transmitidos desde NVMe, lo que reduce el uso de RAM del sistema.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: el tier 24GB-1M permite procesar hasta 1.048.576 tokens de contexto en una GPU de 24 GB, adecuado para resumir o consultar corpus de cientos de miles de palabras sin fragmentar.
- Procesamiento de imagenes y video en el borde: el proyector BF16 habilita tareas de descripcion, extraccion de informacion y respuesta sobre imagenes o fotogramas en equipos con GPU de consumo.
- Asistente de codigo en estacion de trabajo: el tier de 12 GB (3,5 bits por peso) permite ejecutar el modelo en una RTX 4090 o similar con 256K de contexto para autocompletado y revision de repositorios.
- Despliegue en portatiles con GPU de 8 GB: el tier 8GB-2,9bpw (12,93 GB) cabe combinando VRAM y RAM, con contexto de 212.992 tokens, util para asistentes personales offline.
- Generacion acelerada en produccion ligera: el drafter DFlash 2 reduce la latencia de decodificacion en los tiers de 24 GB, apropiado para servicios de chat con requisitos de tiempo de respuesta ajustados.
- Experimentacion con cuantizacion extrema: los datos de KLD y de coincidencia de token superior (92,1 % a 95,8 %) permiten evaluar el compromiso calidad-espacio en pipelines de investigacion sobre compresion de modelos.
- Inferencia con presupuesto de RAM limitado: el streaming de tablas N-gram desde NVMe evita reservar 11-22 GB de RAM, util en servidores con memoria escasa pero almacenamiento rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio unicamente aporta metricas de fidelidad de cuantizacion frente a BF16:

| Tier | Tamano | Bits por peso | Contexto objetivo | KLD medio (KV 4-bit) | Mismo token superior |
|---|---:|---:|---:|---:|---:|
| 24GB-4.6bpw | 20,47 GB (19,06 GiB) | 4,6 | 500.224 | 0,017 | 95,8 % |
| 24GB-1M-3.7bpw | 16,63 GB (15,49 GiB) | 3,7 | 1.048.576 | 0,030 | 94,3 % |
| 12GB-3.5bpw | 15,51 GB (14,44 GiB) | 3,5 | 262.144 | 0,034 | 94,1 % |
| 10GB-3.1bpw | 13,95 GB (12,99 GiB) | 3,1 | 262.144 | 0,047 | 92,8 % |
| 8GB-2.9bpw | 12,93 GB (12,04 GiB) | 2,9 | 212.992 | 0,059 | 92,1 % |

## Requisitos de hardware

- VRAM: entre 8 GB y 24 GB segun el tier elegido; los tiers de 8, 10 y 12 GB requieren ademas RAM del sistema para descargar capas.
- Almacenamiento: el repo de companions ocupa 12,8 GB; la tabla N-gram q8_0 suma 21,76 GB, la q5_1 15,36 GB y la iq4_nl 11,52 GB. Se recomienda SSD NVMe por el streaming bajo demanda.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para los tiers de alta calidad y 1M de contexto; RTX 4070 Ti o similar (12 GB) para el tier 3,5bpw; GPUs de 8-10 GB para los tiers inferiores. Para los tiers de 24 GB tambien son validas A100 o H100, aunque sobredimensionadas.
- Cabe en GPU de consumo: si, en toda la gama desde 8 GB con apoyo de RAM.
- Despliegue: llamAmpere v0.8.1 o superior (fork de llama.cpp, licencia MIT), con flags --ple para la tabla N-gram y --mmproj para el proyector de vision. El drafter DFlash 2 se activa automaticamente en los tiers de 24 GB.
- Latencia y throughput: no disponibles; el drafter especulativo esta disenado para reducir la latencia de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original de Qwen; referencia de calidad |
| Este repo (ATX Companions) | activos auxiliares del base | hasta 1.048.576 (segun tier) | Apache 2.0 | GGUF | Solo activos compartidos: tablas N-gram, vision, drafter |
| Tiers ATX 8-24 GB | mismos que el base | 212.992-1.048.576 | Apache 2.0 | GGUF | Cuantizaciones de 2,9 a 4,6 bpw del base |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoria (por ejemplo, otros MoE multimodales de ~30B). La comparacion disponible se limita a los propios tiers del autor y al modelo base.

## Limitaciones y advertencias

- Este repositorio no contiene un modelo autonomo: sin los pesos de un tier ATX y llamAmpere v0.8.1 o superior, los archivos no son utilizables.
- Las cuantizaciones por debajo de 4 bits degradan la fidelidad: el tier de 8 GB presenta un KLD de 0,059 y solo un 92,1 % de coincidencia en el token superior, lo que puede afectar a tareas sensibles a la precision.
- El streaming de tablas N-gram desde NVMe introduce dependencia del rendimiento del almacenamiento; un SSD lento puede penalizar la latencia.
- El drafter DFlash 2 solo se activa automaticamente en los tiers de 24 GB con -np 1; en otros tiers no aporta aceleracion.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B.
- Idiomas soportados no declarados; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache 2.0, igual que el modelo base, permite uso comercial; no obstante, deben respetarse las condiciones del modelo base y de llamAmpere (MIT).
- No se publican benchmarks de calidad ni cifras de latencia o throughput; la evaluacion en produccion requiere pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion ATX: https://huggingface.co/collections/jakeatx/qwen4-35b-a3b-6b159efe967230e2b7ca90fc
- Tier 24GB-4.6bpw: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Tier 24GB-1M-3.7bpw: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-1M-3.7bpw-GGUF
- Tier 12GB-3.5bpw: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF
- Tier 10GB-3.1bpw: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF
- Tier 8GB-2.9bpw: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-8GB-2.9bpw-GGUF
- llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
