# listeningpost/chip-safety-nsfw-gguf

## Resumen

Chip Safety NSFW (v2.0) es una familia de modelos de decision visual de tipo clasificador binario/multiclase orientados a la deteccion de contenido sexual explicito (categoria S1) y erotico o dibujado (S2/S3) en imagenes. La desarrolla Listening Post y se distribuye en formato GGUF para ejecucion nativa en llama.cpp mediante el codigo de vision multimodal (libmtmd.so / clip_graph_qwen3vl). El objetivo es servir como filtro de moderacion de contenido de baja latencia, con enfasis en evitar el falso positivo tipico del "swimwear trap" (imagenes de banadores o bikinis clasificadas erroneamente como NSFW).

La familia cubre cinco tamanos de encoder de vision derivados de la linea Qwen3.5-VL (35M, 50M, 150M, 330M y 400M parametros nominales, con recuentos reales entre 36M y 547M segun la variante) y se procesa a resolucion fija de 224x224. Incluye variantes "council" que combinan varias cabezas de decision mediante voto por mayoria (2 de 3). Los tiempos de inferencia declarados van de 4,6 ms a 59,0 ms por imagen en CPU o GPU Vulkan/CUDA.

El modelo base declarado es listeningpost/LP-Decision-2B (y sus derivados decidevision y LP-Decision-850M), aunque los pesos publicados en este repositorio corresponden a cabezas de clasificacion ligeras, no a un LLM generativo. El repositorio ocupa 0,6 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision Qwen3.5-VL con cabeza de clasificacion; variantes "council" con ensemble de 3 cabezas (voto 2/3) |
| Parametros totales | 91.154.690 (dato de safetensors del repo); variantes individuales de 36M a 547M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen, entrada fija 224x224) |
| Tipos de cuantizacion | GGUF Q8_0 (tamano en disco declarado por variante); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (clasificador visual, no depende de idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); cabezas en weights/nsfw/ |

## Arquitectura y entrenamiento

Se trata de un modelo de clasificacion de imagenes construido sobre el encoder de vision de la familia Qwen3.5-VL, con una cabeza de decision entrenada para distinguir contenido explicito y erotico frente a contenido seguro. Las variantes de 50M y 35M se obtienen mediante poda de bloques (6 y 4 bloques respectivamente) para despliegue en el borde. Las variantes "council" agregan tres cabezas de decision y resuelven por mayoria 2 de 3, buscando reducir falsos positivos y falsos negativos. La entrada es de 224x224 y la inferencia se ejecuta de forma nativa en llama.cpp a traves de libmtmd.so y clip_graph_qwen3vl.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO (no aplicable a un clasificador). Si se documenta la evaluacion sobre conjuntos externos "wild": ModerationBench_Hive_NSFW y UnsafeBench_Sexual, con metricas de exactitud, F1 y ROC-AUC, ademas de una metrica especifica de "Swimwear Anti-Trap" orientada a medir la tasa de acierto en imagenes de banadores. Los GGUFs pueden reconstruirse con el script models/nsfw/build_gguf.py --quantize.

## Capacidades

- Clasificacion de imagenes en categorias de contenido sexual explicito (S1) y erotico o dibujado (S2/S3).
- Deteccion de contenido NSFW con umbral ajustable (se reportan resultados "tuned" y sin ajustar).
- Mitigacion del falso positivo en banadores y bikinis (precision "Swimwear Anti-Trap" entre 76,3% y 90,7%).
- Ensemble por voto de mayoria en las variantes council (2 de 3).
- Ejecucion nativa en llama.cpp en CPU o GPU (Vulkan/CUDA) con latencias de milisegundos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues, de audio o de agente: no disponibles (fuera del alcance del modelo).

## Casos de uso

- Moderacion de subidas de imagen en plataformas UGC: el modelo actua como filtro previo de baja latencia (4,6-37,2 ms) antes de un revisor humano o de un sistema mas costoso, reduciendo la carga de revision manual.
- Filtrado en CDN o en el borde: las variantes de 35M y 50M (41-56 MB en Q8_0) caben en dispositivos con recursos limitados y permiten bloquear contenido antes de que llegue al backend.
- Pre-filtro en pipelines de entrenamiento de modelos generativos: deteccion y purga de imagenes explicitas en datasets a gran escala, donde el throughput importa mas que la precision absoluta.
- Moderacion en apps de mensajeria o redes sociales moviles: ejecucion en CPU con latencias de milisegundos permite clasificar adjuntos en el propio dispositivo sin enviar la imagen a un servidor.
- Control de cumplimiento en marketplaces y anuncios: verificacion automatica de creatividades para evitar la publicacion de material sexual explicito, con la metrica anti-trap reduciendo rechazos erroneos de campanas de moda de bano.
- Segunda opinion en sistemas de moderacion existentes: las variantes council (547M, 91,58% de exactitud media interna) sirven como arbitro en casos ambiguos o como capa de desempate sobre un clasificador primario.
- Investigacion en trust and safety: banco de pruebas reproducible sobre ModerationBench_Hive_NSFW y UnsafeBench_Sexual para comparar clasificadores ligeros frente a servicios comerciales como Hive AI.

## Benchmarks y rendimiento

Resultados declarados en la model card (exactitud media interna, anti-trap y metricas "wild"):

| Modelo | Parametros | Exactitud interna | Anti-trap | HiveNSFW acc/F1 (tuned) | UnsafeBench acc/F1 (tuned) | Latencia |
|---|---|---|---|---|---|---|
| council-550m | 547M | 91,58% | 89,0% | 72,54% / 66,38% (79,82%) | 76,67% / 73,68% (77,66%) | 59,0 ms |
| 400m | 461M | 89,75% | 89,3% | 73,24% / 68,85% (76,31%) | 74,83% / 72,19% (77,04%) | 27,8 ms |
| 330m | 331M | 89,67% | 90,7% | 69,37% / 60,99% (79,18%) | 76,50% / 72,94% (79,42%) | 28,5 ms |
| council-400m | 461M | 88,83% | 87,3% | 74,88% / 69,60% (78,86%) | 76,17% / 73,27% (79,54%) | 37,2 ms |
| 150m | 101M | 88,25% | 88,3% | 76,64% / 74,26% (77,19%) | 73,50% / 70,93% (75,43%) | 7,0 ms |
| 50m | 52M | 80,92% | 85,0% | 62,68% / 57,14% (70,09%) | 63,33% / 54,55% (66,15%) | 6,1 ms |
| 35m | 36M | 78,50% | 76,3% | 63,15% / 55,90% (72,98%) | 63,17% / 52,68% (69,25%) | 4,6 ms |

La model card menciona ROC-AUC de 85,6%-87,1% en los conjuntos wild, sin desglose por variante en el texto disponible. No se han publicado en la informacion proporcionada resultados de benchmarks genericos tipo MMLU, HumanEval o GSM8K (no aplicables a un clasificador de imagen).

## Requisitos de hardware

- VRAM estimada: minima; las variantes de 35M a 150M ocupan entre 41 MB y 99 MB en Q8_0, y la council-550m llega a 654 MB. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para mayor throughput se puede usar CUDA o Vulkan en RTX 3060/4090, A100 o H100, aunque el cuello de botella sera el preprocesado, no la memoria.
- Consumer GPU: si, en cualquier GPU con al menos 1 GB libre, y en CPU pura.
- Opciones de despliegue: llama.cpp (libmtmd.so, clip_graph_qwen3vl) como via nativa declarada. Otras opciones (vLLM, TGI) no estan documentadas para este formato.
- Latencia y throughput: 4,6 ms (35m) a 59,0 ms (council-550m) por imagen segun la model card; el throughput no se especifica de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chip-safety-nsfw-150m | 101M | 224x224 | 88,25% interno; 76,64% HiveNSFW | MIT | GGUF en HF |
| chip-safety-nsfw-council-550m | 547M | 224x224 | 91,58% interno | MIT | GGUF en HF |
| Hive AI (servicio comercial) | No disponible | No disponible | Referencia externa en la model card | Propietaria | API comercial |
| Clasificadores NSFW open source genericos | No disponible | Variable | No disponible en la informacion | Variable | Variable |

La model card referencia a Hive AI como competidor comercial en sus informes de benchmark, pero no se aportan cifras de Hive AI en el texto disponible. No se dispone de datos suficientes para comparar con otros clasificadores open source concretos.

## Limitaciones y advertencias

- Modelo de clasificacion visual, no generativo: no admite prompts, tool calling ni razonamiento; cualquier uso fuera de la clasificacion de imagen no esta soportado.
- Rendimiento en conjuntos "wild" notablemente inferior al interno (por ejemplo, F1 de 66,38% en HiveNSFW para la council-550m), lo que sugiere sensibilidad al dominio y riesgo de deriva en produccion.
- Las variantes pequenas (35m, 50m) bajan hasta 78,50% y 80,92% de exactitud interna; no son adecuadas como unico filtro en escenarios de alto riesgo.
- Riesgo de falsos negativos y positivos: la metrica anti-trap no es perfecta (76,3%-90,7%), por lo que se recomienda umbral ajustable y revision humana en casos limite.
- Sesgos conocidos: no documentados en la informacion proporcionada; al tratarse de un clasificador de contenido, puede heredar sesgos del dataset de entrenamiento (no disponible).
- Idiomas: no aplica a texto, pero no se documenta el sesgo cultural o etnico del dataset visual.
- Licencia MIT permite uso comercial, pero la model card no detalla obligaciones de atribucion ni restricciones adicionales; conviene revisar el PDF tecnico.
- El repositorio esta marcado como "not-for-all-audiences" y contiene material sensible en la documentacion.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion limitado y ausencia de evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Suite completa de 27 GGUFs: https://huggingface.co/listeningpost/chip-safety-gguf
- Pilar 1 (voz): https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Pilar 3 (nudez artistica y fotografica): https://huggingface.co/listeningpost/chip-safety-art-gguf
- Pilar 4 (identificacion de menores): https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Pilar 5 (vision unificada v3.0): https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Modelo base: https://huggingface.co/listeningpost/LP-Decision-2B
- Modelo base: https://huggingface.co/listeningpost/decidevision
- Modelo base: https://huggingface.co/listeningpost/LP-Decision-850M
- Paper tecnico y notas de version: reports/Chip_Safety_Technical_Paper.pdf y RELEASE_NOTES_v2.0.md en el repositorio
