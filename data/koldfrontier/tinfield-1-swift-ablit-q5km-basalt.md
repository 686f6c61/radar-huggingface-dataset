# koldfrontier/tinfield-1-swift-ablit-q5km-basalt

## Resumen

Tinfield-1 Swift Abliterated Q5_K_M Basalt es un paquete de pesos cuantizados en formato `.basalt` para el motor de inferencia Basalt y su port para V100 Lapilli. Se construye a partir de badtheorylabs/Tinfield-1, un ajuste fino orientado a agentes, terminal y codigo sobre Qwen/Qwen3.8-Flash-Next, al que se le aplican dos LoRA publicadas: Swift-1.5 (de nchapman) y Abliterated (de nazeshinjite), esta ultima una direccion de rechazo de rango 1. El resultado es un modelo de generacion de texto con capacidad de vision y decodificacion especulativa mediante MTP (multi-token prediction).

El paquete incluye su propio proyector de vision (333 tensores `visual.*`) y su propio drafter MTP (31 tensores `mtp.*`), extraidos del checkpoint original, lo que lo hace autocontenido frente a packs que heredan estos componentes de un fichero base. La cuantizacion Q5_K_M reduce el peso desde los 354 GB del checkpoint F16 original hasta un tamano manejable para GPUs de 32 GB.

La relevancia de este modelo es acotada: se trata de un artefacto de cuantizacion de un modelo derivado, con cero descargas y cero likes en el momento de la ficha, validado unicamente en 2x V100-SXM2 de 32 GB con el fork Lapilli. No es un modelo de proposito general ni un lanzamiento oficial, sino un pack experimental para un stack de inferencia concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y MTP drafter, segun los tensores `experts` y `mtp` del pack; detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (unica incluida en el pack) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (con atribucion; las LoRA conservan sus propias licencias) |
| Formato de pesos | `.basalt` (pack de 18 secciones para el motor Basalt/Lapilli) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.8-Flash-Next, un transformer con capas de mezcla de expertos, proyector de vision y cabeza MTP para decodificacion especulativa. Sobre el se aplico el ajuste fino Tinfield-1 de badtheorylabs, orientado a uso agentico, terminal y codigo. Posteriormente se aplicaron dos LoRA mediante `llama-export-lora`: Swift-1.5 (nchapman) y Abliterated (nazeshinjite), esta ultima una direccion de rechazo de rango 1. Ambas LoRA se derivaron sobre el modelo base, no sobre Tinfield, por lo que el pack es "Tinfield con esos dos deltas aplicados", no un Tinfield abliterado desde sus propias activaciones.

El pack se cuantizo una sola vez a Q5_K_M y se empaqueto en 18 secciones: `dense`, `dense.index`, `experts`, `experts.layout`, `gguf`, `hc8`, `meta`, `mtp/dense`, `mtp/dense.index`, `mtp/draft_vocab`, `mtp/experts`, cinco `tokenizer/*`, `vision/mmproj` y `vision/text_vocab`. El subconjunto `mtp/draft_vocab` se reutiliza de un pack con el mismo tokenizador (sha256 `47f715795cdd20c6` byte a byte identico). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el ajuste fino original.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Qwen3.8-Flash-Next.
- Codigo y uso de terminal, por el ajuste fino Tinfield-1 orientado a agentes y entornos de linea de comandos.
- Vision: el pack incluye el proyector `vision/mmproj` y 333 tensores `visual.*`, por lo que conserva la capacidad multimodal del modelo base.
- Decodificacion especulativa mediante MTP drafter propio (31 tensores `mtp.*`).
- Tool calling y function calling: probable por herencia del modelo base, aunque no se documenta explicitamente en la model card.
- Razonamiento multi-paso y uso agentico: esperado por el ajuste fino Tinfield-1, sin benchmarks que lo respalden en este pack.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no documentado en la model card.

## Casos de uso

- Despliegue en infraestructura V100 legacy: el pack esta validado en 2x V100-SXM2 de 32 GB con el fork Lapilli, lo que permite reutilizar hardware Volta en produccion cuando no hay acceso a A100 o H100.
- Agentes de terminal y automatizacion de shell: el ajuste fino Tinfield-1 esta orientado a entornos de linea de comandos, por lo que el modelo puede generar comandos, interpretar salidas y encadenar pasos en un bucle agentico.
- Asistencia de codigo en pipelines internos: con tool calling y contexto de codigo, puede integrarse en revisiones automatizadas o generacion de parches, siempre que se valide el comportamiento tras la abliteracion.
- Procesamiento de documentos con vision: el proyector `vision/mmproj` permite extraer informacion de capturas, diagramas o formularios en flujos de digitalizacion.
- Investigacion sobre abliteracion: util para estudiar el efecto de una direccion de rechazo de rango 1 aplicada sobre un ajuste fino agentico, comparando con el pack sin abliterar.
- Experimentacion con decodificacion especulativa: el drafter MTP propio permite medir aceleracion de inferencia en el motor Basalt/Lapilli sin depender de un drafter externo.
- Base para cuantizaciones adicionales: al ser un pack Q5_K_M autocontenido, sirve como punto de partida para generar otras cuantizaciones o para comparar calidad frente al F16 no publicado.

## Benchmarks y rendimiento

La model card reporta resultados de `basalt-bench --quality 16` contra una base de divergencia KL construida con los propios pesos F16 del modelo, corpus de 16 chunks (`wiki-neutral.raw`, `-c 512 --chunks 16`).

| Pack | PPL | KLD mean | Same top-1 |
|---|---|---|---|
| Este pack (18 secciones) | 2,1147 ± 0,0565 | 0,09644 | 3752/4080 (91,96 %) |
| Mismos pesos sin `mtp/draft_vocab` | 2,1154 ± 0,0565 | 0,09598 | 3747/4080 (91,84 %) |
| Qwen3.8-Flash-Next + mismas LoRA | 2,1877 | 0,11384 | 3734/4080 |

Frente al pack publicado de Qwen, este mejora en las tres metricas. Frente a la build anterior de los mismos pesos, las diferencias estan dentro del ruido de ejecucion (0,0007 menos de PPL y 0,00046 mas de KLD, con varianza por chunk de ±0,0565). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el pack esta pensado para 2x V100-SXM2 de 32 GB (64 GB en total) con el fork Lapilli.
- GPU recomendadas: V100-SXM2 de 32 GB (unica configuracion validada); otras GPU Volta o superiores no estan verificadas.
- GPU de consumo: no hay confirmacion de que quepa en RTX 4090 u otras consumer; el formato `.basalt` y el motor Basalt no son compatibles con llama.cpp ni Ollama.
- Opciones de despliegue: motor Basalt (https://github.com/jesdga95/basalt) y su port para V100 Lapilli (https://github.com/chris83-dev/lapilli-v100). No hay soporte documentado para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la decodificacion especulativa via MTP deberia reducirlos frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Tinfield-1 Swift Ablit Q5_K_M) | no disponible | no disponible | `.basalt` | qwen-community-1.0 | 0 descargas, 0 likes |
| Qwen3.8-Flash-Next + mismas LoRA | no disponible | no disponible | no disponible | qwen-community-1.0 | pack publicado por el autor del modelo base |
| badtheorylabs/Tinfield-1 | no disponible | no disponible | no disponible | no disponible | modelo base del ajuste fino |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | qwen-community-1.0 | modelo original de Qwen |

La comparativa se limita a los modelos de la cadena de derivacion, ya que no se dispone de datos de parametros, contexto ni rendimiento de alternativas de la misma categoria. Los benchmarks de la model card solo comparan contra el pack de Qwen y contra la build previa de los mismos pesos.

## Limitaciones y advertencias

- La abliteracion no esta evaluada con HarmBench ni XSTest; "abliterated" significa unicamente que se aplico una direccion de rechazo, sin garantia de comportamiento.
- La direccion de rechazo es una LoRA de terceros derivada sobre el modelo base, no sobre Tinfield, por lo que el efecto sobre el ajuste fino agentico no esta caracterizado.
- Validado solo en 2x V100-SXM2 de 32 GB con el fork Lapilli; no hay garantia de funcionamiento en otras GPU ni con el motor Basalt estandar.
- El pack no es de 16 bits: el F16 fuente (354 GB) no se publica, lo que impide reproducir la cuantizacion o auditar los pesos originales.
- El formato `.basalt` limita el despliegue al ecosistema Basalt/Lapilli; no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Riesgo de alucinacion inherente al modelo base y al ajuste fino, agravado por la falta de benchmarks estandar.
- Sesgos conocidos: no documentados en la model card.
- Licencia qwen-community-1.0 con obligacion de atribucion; las dos LoRA conservan sus propias licencias, que deben revisarse antes de uso comercial.
- Cero descargas y cero likes en el momento de la ficha: sin validacion por parte de la comunidad.
- El repositorio distribuye pesos cuantizados (copia modificada), no el checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-basalt
- Modelo base Tinfield-1: https://huggingface.co/badtheorylabs/Tinfield-1
- LoRA Swift-1.5: https://huggingface.co/nchapman/Qwen3.8-Flash-Next-Swift-1.5-LoRA
- LoRA Abliterated: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-Abliterated-LoRA
- Modelo original Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia Qwen community: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- Port Lapilli para V100: https://github.com/chris83-dev/lapilli-v100
