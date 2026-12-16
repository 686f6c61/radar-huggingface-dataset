# bonsaiai/plamo-3-translate-8b

## Resumen

`bonsaiai/plamo-3-translate-8b` es una conversión del modelo de traducción `pfnet/plamo-3-translate-8b` de Preferred Networks (PFN), empaquetada específicamente para ejecutarse en unidades de procesamiento neuronal (NPU) mediante la librería `bonsaiai`. No es un modelo nuevo ni un ajuste fino: es el mismo modelo base cuantizado a 4 bits y exportado a formatos nativos de NPU (AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon), de modo que el usuario no tenga que convertir los pesos antes de usarlo.

El modelo base es un transformer de 8.531.750.912 parámetros (unos 8,5 mil millones) orientado a traducción automática, con pipeline `translation`. La conversión cuantiza los pesos a tablas de 4 bits que, según la model card, rinden a un nivel equivalente al de 8 bits en este modelo concreto. El repositorio ocupa 37,6 GB en total porque incluye exportaciones separadas para cada arquitectura de NPU.

Su relevancia radica en que permite ejecutar un modelo de traducción de 8,5B en hardware de consumo con NPU (Ryzen AI, Apple Silicon, Snapdragon X), sin GPU dedicada y con un consumo de memoria de entre 6,5 y 10,5 GB según la plataforma. La licencia es la `plamo-community-license` de PFN, que exige registro previo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `pfnet/plamo-3-translate-8b`; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 8.531.750.912 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (tablas LUT4 en la exportación Core AI; int4 en AMD XDNA2 y en la exportación ggml-hexagon); tablas de 8 bits en algunos componentes (q8 en la exportación Core AI) |
| Idiomas soportados | No disponible (pipeline `translation`) |
| Licencia | `plamo-community-license` (uso comercial con registro previo en PFN) |
| Formato de pesos | Safetensors (tablas), GGUF (exportación `ggml-hexagon`), paquetes nativos por NPU (IRON para AMD, Core AI para Apple, QNN para Qualcomm) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base `pfnet/plamo-3-translate-8b` más allá de que es un transformer de 8,5B parámetros con pipeline de traducción. La model card de esta conversión remite explícitamente a la del modelo original para conocer "qué hace y cómo de bien lo hace", por lo que los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en esta ficha.

La innovación técnica destacable de esta conversión es el empaquetado multi-NPU: el repositorio incluye exportaciones separadas para AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores, vía IRON), Apple Neural Engine (Core AI, macOS 27 o superior, con carpetas `coreai-<chip>` precompiladas para M1 a M5), Qualcomm Hexagon NPU (QNN v73 para Snapdragon X y v81 para Snapdragon X2, más una variante GGUF vía `ggml-hexagon`) y una carpeta `any` con tablas de embeddings y tokenizer compartidos. La cuantización a 4 bits reduce el peso a unos 3,8 GiB en la exportación Core AI, lo que permite ejecutarlo en un M3 a 10-11 tokens/s; en un M1 no se recomienda porque 3,8 GiB supera lo que su Neural Engine ejecuta a plena velocidad.

## Capacidades

- Traducción automática (pipeline `translation`), tarea principal del modelo.
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Ejecución en NPU sin GPU dedicada en AMD Ryzen AI, Apple Silicon y Qualcomm Snapdragon X.
- Inferencia en local con descarga selectiva por plataforma (el cliente descarga solo la carpeta que corresponde al NPU de la máquina).
- Soporte de cuantización de 4 bits con rendimiento equivalente a 8 bits según la model card.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica en local: el modelo puede traducir textos largos sin enviar datos a la nube, ejecutándose en un portátil con NPU AMD o Apple Silicon y consumiendo entre 6,5 y 10,5 GB de memoria.
- Traducción integrada en editores y herramientas de escritorio: al ejecutarse sobre la NPU del equipo, no compite por la GPU y permite traducir selecciones o párrafos con baja latencia (10-11 tokens/s en un M3).
- Procesamiento de contenido confidencial: al no requerir conexión externa, es adecuado para traducción de contratos, informes médicos o documentación interna con requisitos de privacidad.
- Traducción por lotes en equipos Windows on Arm: la exportación QNN para Snapdragon X y X2 permite desplegar el modelo en flotas de portátiles corporativos con NPU Hexagon.
- Prototipado de pipelines de traducción multilingüe: el formato GGUF (`ggml-hexagon`) facilita la integración con herramientas del ecosistema ggml para experimentación.
- Evaluación comparativa de NPUs: el repositorio sirve como banco de pruebas para medir rendimiento de traducción en distintas arquitecturas de NPU (AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon) con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento presentes en la model card son de inferencia: 10 a 11 tokens/s en un Apple M3 con la exportación Core AI, y la advertencia de que en un M1 no se recomienda porque 3,8 GiB supera lo que su Neural Engine ejecuta a plena velocidad. No hay cifras de MMLU, BLEU, COMET ni otros benchmarks de traducción en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada en ejecución: 6,5 GB en AMD Ryzen AI NPU (XDNA2), 8,2 GB en Apple Neural Engine, 10,5 GB en Qualcomm Hexagon NPU (QNN y ggml-hexagon).
- Memoria mínima de la máquina: 16 GB en todas las plataformas soportadas.
- Descarga por plataforma: 7,45 GB (AMD XDNA2), 4,94 GB (Apple Core AI), 8 GB (Qualcomm Hexagon QNN y ggml-hexagon).
- GPU recomendadas: no aplica; el modelo está diseñado para NPU, no para GPU. La model card indica explícitamente que no es un modelo de transformers, llama.cpp ni ONNX.
- Cabe en hardware de consumo: sí, en portátiles con AMD Ryzen AI (Strix Point o posterior), Apple Silicon con Core AI (macOS 27+) y Qualcomm Snapdragon X/X2 con Windows on Arm.
- Opciones de despliegue: exclusivamente la librería `bonsaiai` (comando `bonsaiai-chat -m plamo-3-translate-8b`). No compatible con vLLM, llama.cpp, Ollama ni TGI según la model card.
- Latencia y throughput: 10-11 tokens/s en Apple M3; el resto de plataformas no tiene cifras publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| `bonsaiai/plamo-3-translate-8b` | 8,53B | No disponible | `plamo-community-license` | NPU vía `bonsaiai` | Cuantizado a 4 bits, multi-NPU |
| `pfnet/plamo-3-translate-8b` (base) | 8,53B | No disponible | `plamo-community-license` | Transformers / GPU | Modelo original sin cuantizar |
| Modelos de traducción de 7-8B (p. ej. NLLB, SeamlessM4T) | ~7-8B | No disponible | Varía | GPU / CPU | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas concretas. La comparativa se limita a parámetros, licencia y vía de despliegue.

## Limitaciones y advertencias

- Solo funciona con la librería `bonsaiai`; no es compatible con transformers, llama.cpp ni ONNX, lo que limita su integración en pipelines estándar.
- La licencia `plamo-community-license` exige registro previo en PFN para uso comercial y está restringida a grupos con hasta 1.000 millones de yenes de ingresos anuales; además obliga a mostrar "Built with PLaMo".
- La precisión de la cuantización int4 en la NPU de Intel no ha sido verificada según la model card.
- En Apple M1 no se recomienda su uso porque 3,8 GiB supera lo que el Neural Engine ejecuta a plena velocidad.
- El soporte de Windows a través de XRT para AMD XDNA2 no ha sido verificado (solo Linux está comprobado).
- Riesgo de alucinación y sesgos: no se dispone de información específica en la documentación proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles; esto impide evaluar su idoneidad para pares de idiomas concretos o documentos muy largos.
- El repositorio ocupa 37,6 GB en total, aunque la descarga por plataforma es menor (4,94-8 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/plamo-3-translate-8b
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-8b
- Licencia: https://huggingface.co/pfnet/plamo-3-translate-8b/blob/main/LICENSE/en
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
