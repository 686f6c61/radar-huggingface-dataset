# MyEcoria/olala-VL

## Resumen

Olala-VL es un ajuste fino multimodal de tipo vision-language construido sobre el modelo de lenguaje OVHaiLLM/Olala-v1.0-mini-7A1B y el codificador visual google/siglip2-so400m-patch16-naflex. Lo desarrolla el usuario MyEcoria y se distribuye con licencia Apache 2.0. Resuelve la tarea de image-text-to-text: responder preguntas, extraer texto y razonar sobre imagenes manteniendo el backbone de texto intacto.

La arquitectura combina un backbone de lenguaje hibrido Mamba-3 MIMO (29 capas) y atencion Diff-TPA (7 capas) con 36 capas MoE, junto a un encoder SigLIP2 con soporte de aspecto nativo (NaFlex) y un proyector de 9,4M de parametros. El conjunto suma unos 7.380 millones de parametros de pesos completos, con aproximadamente 1.000 millones activos gracias al enrutamiento MoE.

Su relevancia actual radica en dos decisiones tecnicas: congela de forma bit-exacta los 256 expertos de texto enrutados (max_abs_diff = 0.0) para evitar degradacion del lenguaje, y anade 36 bloques VisionFFN dedicados de 169,9M de parametros que solo procesan tokens visuales. Ademas incorpora cinco perfiles de calidad NaFlex en un unico checkpoint y un modo de razonamiento visual con canales de analisis y respuesta final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-3 MIMO + atencion Diff-TPA + MoE con encoder SigLIP2 NaFlex |
| Parametros totales | 7.380.323.312 |
| Parametros activos | ~1B (36 capas MoE, 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF con 23 cuantizaciones dinamicas calibradas con imatrix (desde 1-bit hasta BF16) |
| Idiomas soportados | ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13,75 GB, 4 shards, BF16 puro); GGUF con mmproj BF16/F16/Q8_0 |

## Arquitectura y entrenamiento

El modelo parte del backbone OVHaiLLM/Olala-v1.0-mini-7A1B, compuesto por 29 capas Mamba-3 MIMO y 7 capas de atencion Diff-TPA, con 36 capas MoE que contienen 256 expertos de texto enrutados. El ajuste fino se aplica sobre el backbone denso (813,9M de parametros entrenados) manteniendo los expertos de texto congelados y bit-exactos. La parte visual la aporta google/siglip2-so400m-patch16-naflex (27 capas, dimension 1152, 426,7M de parametros), conectada mediante un proyector de 9,4M que aplica un pixel-unshuffle 2x2 sin perdida (4608 a 1536), una MLP con GELU, RMSNorm y un token image_newline aprendido. Sobre esta base se anaden 36 bloques VisionFFN ReLU al cuadrado (169,9M) inicializados 1:1 desde shared_experts, que solo procesan tokens visuales. El total entrenable en las etapas 4-6 asciende a 1.419,94M de parametros.

El entrenamiento se estructura en seis etapas: alineacion LoRA, SFT full-rank de 1,42B, razonamiento visual dual, refuerzo FineVision en alta resolucion y RL con Vision Dr.GRPO on-policy. Los datos incluyen FineVision, the_cauldron, R1-Onevision, multimodal-open-r1-8k-verified, LLaVA-OneVision-Data y ShareGPT4V, ademas de mezclas sinteticas de OCR, graficos e infografias. Se aplico una auditoria de descontaminacion contra 20 benchmarks mediante coincidencia de texto (pares pregunta-respuesta, preguntas unicas y objetivos OCR) e indice perceptual dHash de 64 bits (39.763 pares QA y 28.509 hashes de imagen). El RL GrPO alcanzo un 97,4% de cierre limpio de formato y una media de ~68 tokens de pensamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes.
- Descripcion de imagenes y respuesta a preguntas visuales (VQA).
- OCR denso, lectura de graficos, tablas e infografias de alta resolucion.
- Cinco perfiles NaFlex de resolucion en un solo checkpoint: ultra_low (144 parches, ~40 tokens), low (256 parches, ~72 tokens), medium (576 parches, ~156 tokens), high (1024 parches, ~272 tokens) y ultra (2048 parches, ~544 tokens).
- Tiling dinamico opcional (dynamic_tile_image) para fotos de >= 1800 px e infografias verticales de >= 1400 px.
- Razonamiento visual dual: modo directo (reasoning_effort="disabled") y modo de pensamiento visual (reasoning_effort="medium") con canales de analisis y respuesta final.
- Soporte de multiples imagenes por consulta (escenarios espaciales de 2 imagenes).
- Comprension de documentos, recibos y formularios (KIE-JSON).
- Capacidades multilingues limitadas a ingles y frances.

## Casos de uso

- Digitalizacion de documentos y recibos: el modelo extrae campos estructurados en JSON (KIE-JSON) gracias al entrenamiento especifico en SROIE y recibos, adecuado para pipelines de contabilidad automatizada.
- Analisis de infografias y graficos de alta resolucion: con el perfil ultra (2048 parches) o el tiling dinamico, procesa infografias verticales de mas de 1400 px y graficos densos sin perder detalle.
- OCR en produccion: el perfil high y ultra permiten transcribir texto en documentos escaneados y capturas, con un modo directo de baja latencia para volumen alto.
- Atencion al cliente con imagenes: el modo directo (reasoning_effort="disabled") ofrece respuestas concisas multi-turno cuando el usuario adjunta capturas o fotos de producto.
- Asistencia en tiempo real por streaming: el perfil ultra_low (~40 tokens, 30 Hz declarados) habilita el procesamiento de fotogramas continuos en aplicaciones de vision en vivo.
- Razonamiento visual paso a paso: el modo de pensamiento visual (~68 tokens de media) sirve para tareas de matematicas visuales, comparacion de tablas y preguntas de varios pasos donde se requiere justificacion.
- Analisis de documentos cientificos y medicos: con PMC-VQA en el entrenamiento, puede responder preguntas sobre figuras y tablas de articulos.
- Despliegue en hardware de consumo: las 23 cuantizaciones GGUF permiten ejecutar el modelo en GPU AMD Radeon RX 9070 de 16 GB o en equipos con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona una figura de comparacion global de cuatro modelos (assets/v2_global_overview_4models.png) y una auditoria de descontaminacion sobre 20 benchmarks, pero no incluye cifras de MMLU, MMBench, DocVQA, ChartQA, OCRBench ni otros en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada en BF16: unos 14,8 GB de pesos (repo de 14,8 GB), por lo que requiere al menos 16 GB de VRAM para inferencia completa en BF16.
- El modelo fue entrenado en una unica GPU de consumo AMD Radeon RX 9070 de 16 GB, lo que confirma su viabilidad en ese rango.
- Cuantizaciones GGUF de 1-bit a BF16 disponibles en MyEcoria/olala-VL-GGUF, con 23 variantes calibradas con imatrix, lo que permite bajar el requisito de VRAM considerablemente.
- El componente visual requiere el fichero mmproj (BF16, F16 o Q8_0) junto al modelo, y un fork de llama.cpp con parche de vision.
- Opciones de despliegue: transformers (libreria declarada, con custom_code), llama.cpp mediante el fork parcheado y Ollama a partir de los GGUF.
- No se dispone de datos de latencia ni throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Olala-VL (este modelo) | 7,38B totales, ~1B activos | no disponible | Apache 2.0 | VLM hibrido Mamba-3/MoE con SigLIP2 NaFlex, 5 perfiles de resolucion |
| OVHaiLLM/Olala-v1.0-mini-7A1B | ~7B totales, ~1B activos | no disponible | no disponible | Modelo base solo texto del que deriva este ajuste |
| google/siglip2-so400m-patch16-naflex | 426,7M (encoder) | no disponible | no disponible | Encoder visual empleado por este modelo, no es un VLM generativo completo |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas limitados a ingles y frances; no se declara soporte de castellano ni de otros idiomas.
- No se publican resultados de benchmarks en la informacion disponible, lo que impide verificar el rendimiento real frente a alternativas.
- Riesgo de alucinacion inherente a los modelos generativos multimodales; la model card no documenta tasas de error especificas.
- El modelo depende de custom_code en transformers y de un fork parcheado de llama.cpp para la parte visual, lo que complica el despliegue estandar.
- Solo se distribuyen pesos en BF16 y GGUF; no hay variantes AWQ, GPTQ ni de otros formatos.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con conversaciones largas.
- El modelo tiene 57 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del encoder SigLIP2 antes de un uso comercial.
- El ajuste congela los expertos de texto, de modo que las capacidades linguisticas heredan las limitaciones del modelo base sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MyEcoria/olala-VL
- Cuantizaciones GGUF: https://huggingface.co/MyEcoria/olala-VL-GGUF
- Modelo base de lenguaje: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Encoder visual: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Dataset FineVision: https://huggingface.co/datasets/HuggingFaceM4/FineVision
- Dataset the_cauldron: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
- Dataset R1-Onevision: https://huggingface.co/datasets/Fancy-MLLM/R1-Onevision
- Dataset multimodal-open-r1-8k-verified: https://huggingface.co/datasets/lmms-lab/multimodal-open-r1-8k-verified
- Dataset LLaVA-OneVision-Data: https://huggingface.co/datasets/lmms-lab/LLaVA-OneVision-Data
- Dataset ShareGPT4V: https://huggingface.co/datasets/Lin-Chen/ShareGPT4V
