# AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw es una cuantizacion completa en formato FITQ 2.0 del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario AdrienBrault en Hugging Face. El modelo base maneja entradas de imagen y texto (pipeline image-text-to-text) y el repo cuantizado pesa 271.313.750.196 parametros en pesos completos segun los metadatos del Hub, con un tamano de repositorio de 846,6 GB.

La cuantizacion persigue un objetivo de 3,25 bits por peso (3,26 bpw efectivos) partiendo de los formatos nativos MXFP4 + FP8 del modelo original. El autor reporta 210,75 GiB de pesos de texto en GPU (frente a 277,96 GiB del oficial), tablas Engram en RAM de host en formato int8row de 184,54 GiB y 422,18 GiB en disco repartidos en 65 shards. Incluye un drafter MTP en fq6 de 26,50 GiB y un componente de vision de 0,34 GiB.

Su relevancia radica en que reduce el peso en disco un 11,2% respecto al modelo oficial (422,18 GiB frente a 475,24 GiB) manteniendo una fidelidad medida de 0,00903 KL agrupada y un 97,30% de coincidencia Top-1 frente al original no cuantizado, lo que facilita el despliegue de un modelo de este tamano en infraestructura con 256 GB de RAM de host y GPUs de gran memoria. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer multimodal con tablas Engram y drafter MTP), segun tags del repo; detalles internos no disponibles |
| Parametros totales | 271.313.750.196 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion cubre documentos de 4K y 16K tokens) |
| Tipos de cuantizacion | FITQ 2.0 a 3,25 bpw (3,26 bpw efectivos); tablas Engram en int8row (u8 + escala FP16 por fila); drafter MTP en fq6; base nativa MXFP4 + FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (65 shards, 422,18 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo: parte de la revision `8108c1f4` de deepseek-ai/DeepSeek-V4.1-Flash-1214, cuyos pesos nativos estan en MXFP4 + FP8. La arquitectura subyacente se etiqueta como deepseek_v41 e incluye dos tablas Engram (`layers.1.engram.embed.weight` y `layers.14.engram.embed.weight`) almacenadas en los shards 00064 y 00065, un componente de vision de 0,34 GiB y un drafter MTP (multi-token prediction) de 26,50 GiB para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica del repo es el pipeline FITQ 2.0: cuantizacion a 3,25 bpw con tablas Engram en `int8row` (entero sin signo de 8 bits mas escala FP16 por fila) que el autor situa en RAM de host o NVMe, mas una fase de "healing" posterior a la cuantizacion (`fitq heal`) con delta de disco de 0 bytes y validacion en datos reservados que reduce la KL de 0,009099 a 0,008714 (-4,24%). El autor reporta para las tablas Engram una SNR de 43,04 / 43,06 dB y una similitud coseno de 0,999976 frente a BF16 sin perdida, muestreando 8.192 filas por tabla. Los shards de GPU (00001-00063) quedan identicos byte a byte tras el healing.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), con un componente de vision de 0,34 GiB.
- Razonamiento, codigo, matematicas y dominios STEM, segun las categorias de evaluacion reportadas (structured, code, stem, agentic, long_context).
- Razonamiento agentico de varios pasos: la categoria `agentic` y `agentic_swe` aparecen en la evaluacion, con 97,60% de Top-1 y 99,63% de coincidencia en agentic_swe respectivamente.
- Contexto largo: el informe de evaluacion incluye 12 documentos de 16K tokens; no se declara la ventana maxima.
- Decodificacion especulativa mediante el drafter MTP incluido en el repo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en el Hub).

## Casos de uso

- Razonamiento agentico sobre repositorios: el modelo puede ejecutarse como agente de edicion de codigo en tareas tipo SWE; la evaluacion reporta 0,00109 de KL medio y 99,63% de Top-1 en el dominio agentic_swe, lo que indica que la cuantizacion preserva el comportamiento del original en este tipo de tareas.
- Generacion de codigo en pipelines de CI/CD: con 0,00255 de KL y 98,92% de Top-1 en el dominio code, es adecuado para tareas de autocompletado, revision de diffs y generacion de tests donde se parte de los pesos cuantizados para ahorrar 67,21 GiB de VRAM de texto frente al oficial.
- Procesamiento de documentacion estructurada: 99,15% de Top-1 en el dominio structured (JSON, XML, formatos tabulares) permite usarlo en extraccion de datos y validacion de esquemas.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, sirve para extraer informacion de capturas, diagramas o PDFs renderizados en pipelines de back-office.
- Razonamiento tecnico y STEM: 98,45% de Top-1 y 0,00393 de KL en el dominio stem lo hacen viable para asistencia en matematicas, fisica o analisis de datos tecnicos.
- Contexto largo para analisis de expedientes o codebases: el modelo se ha evaluado con documentos de 16K tokens (11.420 tokens puntuados en ese dominio) y la decodificacion especulativa con el drafter MTP reduce la latencia en generaciones largas.
- Despliegue en servidor con 256 GB de RAM: las tablas Engram en int8row (184,54 GiB) caben en RAM de host, por lo que el modelo puede servirse en una maquina con GPUs de gran memoria y RAM convencional en lugar de requerir 189,13 GiB de tablas MXFP8 en GPU.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad frente al modelo oficial, no de benchmarks academicos (MMLU, HumanEval, GSM8K). Protocolo: `fitq eval`, 84 documentos no vistos, 90.115 tokens puntuados, activacion A8 en bloques de 128, batch_size=1, sin solapamiento de calibracion.

| Metrica | FITQ 2.0 2.60 bpw | FITQ 2.0 3.25 bpw (este repo) | Oficial MXFP4 + FP8 |
|---|---:|---:|---:|
| Pesos de texto en GPU | 168,56 GiB | 210,75 GiB | 277,96 GiB |
| Pesos totales en GPU (+vision, +MTP) | 195,41 GiB | 237,60 GiB | 286,12 GiB |
| Tablas Engram en host | 138,76 GiB (fq6) | 184,54 GiB (int8row) | 189,13 GiB (MXFP8) |
| Tamano total en disco | 334,22 GiB | 422,18 GiB | 475,24 GiB |
| KL geometrica por dominio | 0,01146 | 0,00614 | 0,00000 |
| KL macro (8 dominios) | 0,01515 | 0,00808 | 0,00000 |
| KL forward agrupada | 0,01679 | 0,00903 | 0,00000 |
| KL reverse agrupada | 0,01702 | 0,00904 | 0,00000 |
| Coincidencia Top-1 / Top-5 | 96,26% / 99,93% | 97,30% / 99,97% | 100,0% / 100,0% |
| Flips HC (p >= 0,90) | 14 / 58.771 (0,024%) | 5 / 58.768 (0,0085%) | 0 |
| Perplejidad (oficial = 1,974) | 1,979 (+0,25%) | 1,975 (+0,05%) | 1,974 |

Desglose por dominio del repo de 3,25 bpw:

| Dominio | Docs | Tokens | KL | Top-1 | Top-5 | Flips HC | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| structured | 10 | 5.068 | 0,00247 | 99,15% | 99,98% | 0 / 4.280 | -0,08% |
| code | 10 | 7.322 | 0,00255 | 98,92% | 100,00% | 1 / 6.316 | -0,03% |
| stem | 10 | 17.092 | 0,00393 | 98,45% | 99,99% | 0 / 12.881 | +0,31% |
| agentic | 11 | 10.969 | 0,00605 | 97,60% | 99,98% | 0 / 7.415 | -0,05% |
| long_context (16K) | 12 | 11.420 | no disponible (truncado en la model card) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 237,60 GiB de pesos en GPU (210,75 GiB de texto + 0,34 GiB de vision + 26,50 GiB de drafter MTP), mas cache KV y activaciones. No se pueden dar cifras cerradas de VRAM total porque la longitud de contexto maxima no esta declarada.
- RAM de host: al menos 184,54 GiB para las tablas Engram en int8row; el autor indica que caben comodamente en 256 GB de RAM de host.
- Almacenamiento: 422,18 GiB (453,32 GB) en disco para el repo completo de 65 shards.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el volumen de pesos (mas de 237 GiB solo en pesos) se requiere un nodo multi-GPU de memoria agregada superior a 256 GB.
- GPU de consumo (RTX 4090, 24 GB) y consumer GPU en general: no cabe.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el repo incluye utilidades del ecosistema FITQ (`hf download`, `fitq verify`, `fitq eval`, `fitq heal`) y un manifest `fitq_manifest.json.sha256` para verificacion de 48.920 tensores y 920.446.146 escalas FP32/FP16.
- Latencia y throughput estimados: no disponibles; se menciona que el drafter MTP permite decodificacion especulativa, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Formato | Pesos texto GPU | Total en disco | Licencia | KL agrupada vs oficial | Coincidencia Top-1 |
|---|---|---:|---:|---|---:|---:|
| DeepSeek-V4.1-Flash-1214 (oficial) | MXFP4 + FP8 | 277,96 GiB | 475,24 GiB | MIT (segun el repo derivado) | 0,00000 | 100,0% |
| DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw (Morrowmake) | FITQ 2.0 | 168,56 GiB | 334,22 GiB | MIT (segun el repo derivado) | 0,01679 | 96,26% |
| DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw (este repo) | FITQ 2.0 | 210,75 GiB | 422,18 GiB | MIT | 0,00903 | 97,30% |

El repo de 3,25 bpw se situa en el punto intermedio de la frontera de Pareto: frente al de 2,60 bpw consume 42,19 GiB mas de GPU pero reduce la KL agrupada un 46,2% y los flips HC un 64,3%; frente al oficial ahorra 67,21 GiB de GPU y 53,06 GiB de disco con un 97,30% de coincidencia Top-1 y un incremento de perplejidad del 0,05%.

## Limitaciones y advertencias

- Al ser una cuantizacion a 3,26 bpw, introduce degradacion medible frente al modelo oficial: 0,00903 de KL agrupada, 97,30% de Top-1 y 5 flips HC por cada 58.768 tokens puntuados; cualquier evaluacion propia deberia repetir estas medidas sobre los dominios reales de uso.
- El desglose por dominio para long_context (12 documentos de 16K tokens) aparece truncado en la model card; no hay cifras completas de fidelidad en contexto largo.
- No se han publicado benchmarks academicos del modelo base en la informacion disponible; los datos de calidad son exclusivamente de fidelidad frente al original.
- Sesgos conocidos, idiomas y limite de contexto: no disponible, lo que impide evaluar riesgos de idioma, sesgo o tipificacion de alucinacion del modelo base.
- Licencia MIT segun el repo derivado: permite uso comercial, pero se desconoce si la licencia del modelo base corresponde y si impone condiciones adicionales.
- El despliegue exige infraestructura poco comun: mas de 237 GiB de VRAM agregada para pesos, 184,54 GiB de RAM de host y 422,18 GiB de disco; no es viable en una sola GPU de consumo.
- Cualquier uso en produccion deberia verificar la integridad con `sha256sum -c fitq_manifest.json.sha256 && fitq verify .` antes de servir el modelo.
- El repo es una publicacion de terceros con 0 descargas y 0 likes en el momento de redactar la ficha; no hay validacion independiente de las metricas del autor.

## Enlaces

- Repo cuantizado: https://huggingface.co/AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision del modelo base usada: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/commit/8108c1f477ea07125394e8be834696f6f9b13cfe
- Repo comparativo 2,60 bpw: https://huggingface.co/Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw
