# bonsaiai/plamo-3-translate-2b

## Resumen

`bonsaiai/plamo-3-translate-2b` es una conversión cuantizada del modelo de traducción PLaMo 3 Translate 2B de Preferred Networks (PFN), empaquetada por el usuario `bonsaiai` para ejecutarse directamente sobre unidades de procesamiento neuronal (NPU) en lugar de GPU o CPU convencionales. El modelo base está especializado en traducción entre japonés, inglés y otros idiomas, y esta variante lo redistribuye en tablas de 8 bits junto con exportaciones específicas para AMD XDNA2 (Ryzen AI), Apple Neural Engine (Core AI), Qualcomm Hexagon (QNN v73 y v81) y ggml-hexagon.

El paquete no es un modelo de transformers, llama.cpp ni ONNX: requiere la librería `bonsaiai` (https://github.com/shibukawa/bonsaiai) para cargarse, y su `config.json` es un listado propio de la herramienta, no una configuración de transformers. Con 2.878.595.584 parámetros en los pesos completos del modelo base y un tamaño de repositorio de 20,4 GB repartido en múltiples carpetas por plataforma, la descarga efectiva para cada máquina oscila entre 2,7 y 4,8 GB según el NPU destino.

Su relevancia radica en que permite inferencia de un modelo de traducción de 2B parámetros en equipos con NPU integrada (portátiles Ryzen AI, Mac con Neural Engine, Windows on Arm con Snapdragon), sin necesidad de convertir el checkpoint ni de disponer de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de traducción de PFN; esta variante son tablas cuantizadas de 8 bits para NPU) |
| Parametros totales | 2.878.595.584 (pesos completos del modelo base, metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | tablas de 8 bits (8 bit tables); exportaciones Q8 en Core AI (`q8`), paquetes QNN y ggml-hexagon |
| Idiomas soportados | no disponibles en metadatos; la model card indica traducción entre japonés, inglés y otros idiomas |
| Licencia | plamo-community-license (`other`) |
| Formato de pesos | safetensors (tablas), GGUF (ggml-hexagon), paquetes propietarios Core AI, QNN y AMD XDNA2 (IRON) |

## Arquitectura y entrenamiento

La información disponible corresponde únicamente a la conversión para NPU, no a la arquitectura interna del modelo base. Se sabe que `pfnet/plamo-3-translate-2b` (commit `cf66d22fbe6202c56b8e5d283691aa1da53d05af`) es un modelo de traducción de Preferred Networks con 2.878.595.584 parámetros, y que esta variante lo transforma en tablas de 8 bits más exportaciones compiladas por plataforma. No se detallan en la información proporcionada el tipo de transformer, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este repositorio es el empaquetado multi-NPU: incluye exportaciones IRON para AMD XDNA2 (Strix Point y posteriores), Core AI para Apple Neural Engine (con compilación anticipada por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d), contextos precompilados QNN para Hexagon v73 (Snapdragon X) y v81 (Snapdragon X2), y un paquete ggml-hexagon en GGUF para cualquier HTP. La carpeta `any` contiene las tablas de embeddings y el tokenizer compartidos, de modo que la máquina no descarga el checkpoint completo.

## Capacidades

- Traducción entre japonés, inglés y otros idiomas, con el historial de la conversación (textos y traducciones previas) como contexto.
- Pipeline declarado en el Hub: `translation`.
- Conversación multi-turno (tag `conversational`) usando turnos anteriores como memoria de traducción.
- Ejecución en NPU sin conversión previa por parte del usuario en AMD XDNA2, Apple Neural Engine y Qualcomm Hexagon (QNN y ggml).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción japonés-inglés en portátiles con NPU: el modelo se ejecuta con `bonsaiai-chat -m plamo-3-translate-2b` sobre Ryzen AI o Snapdragon X, ocupando entre 2,7 y 4,8 GB de memoria, lo que permite traducir documentos y conversaciones sin GPU dedicada.
- Localización de documentación técnica en Mac: gracias a la exportación Core AI para Apple Neural Engine (3,4 GB en ejecución, macOS 27 o posterior), se puede integrar en flujos de trabajo de escritorio para traducir manuales y notas entre japonés e inglés.
- Asistencia a la conversación multilingüe: el modelo usa los textos y traducciones anteriores como historial, por lo que es adecuado para chats donde se alternan turnos en japonés e inglés y se requiere coherencia terminológica entre mensajes.
- Traducción en entornos Windows on Arm: los paquetes QNN v73/v81 y ggml-hexagon (3,07 GB de descarga) permiten desplegar traducción en equipos Snapdragon X sin compilar contextos en tiempo de ejecución.
- Procesamiento por lotes en equipos de bajo consumo: al ejecutarse en NPU con 8 bits, encaja en escenarios de traducción continua donde no hay GPU y el consumo energético es un requisito.
- Integración vía endpoints compatibles: el tag `endpoints_compatible` sugiere su uso detrás de una API compatible con endpoints de inferencia, útil para servicios internos de traducción con licencia comunitaria registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- AMD Ryzen AI NPU (XDNA2: Strix Point y posteriores): 2,7 GB en ejecución, 3,03 GB de descarga; Linux comprobado, Windows mediante XRT no comprobado; mínimo 16 GB de memoria en la máquina.
- Apple Neural Engine (cualquier Mac con Core AI): 3,4 GB en ejecución, 3,18 GB de descarga; macOS 27 o posterior; mínimo 16 GB de memoria.
- Qualcomm Hexagon NPU (qnn-v73: Snapdragon X; qnn-v81: Snapdragon X2): 4,8 GB en ejecución, 3,07 GB de descarga; Windows on Arm; mínimo 16 GB de memoria.
- Qualcomm Hexagon NPU mediante ggml (cualquier HTP, archivo GGUF): 4,8 GB en ejecución, 3,07 GB de descarga; Windows on Arm; mínimo 16 GB de memoria.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para vLLM, llama.cpp estándar, Ollama o TGI: requiere la librería `bonsaiai`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bonsaiai/plamo-3-translate-2b` | 2.878.595.584 (base) | no disponible | no disponible | plamo-community-license | NPU (AMD XDNA2, Apple ANE, Qualcomm Hexagon), vía bonsaiai |
| `pfnet/plamo-3-translate-2b` (base) | 2.878.595.584 | no disponible | no disponible | plamo-community-license | Checkpoint original de PFN; requiere conversión para NPU |
| Alternativas de traducción de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base `pfnet/plamo-3-translate-2b`, del que esta variante es una cuantización a 8 bits y conversión multi-NPU. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con la librería `bonsaiai`; no es compatible con transformers, llama.cpp ni ONNX, y su `config.json` no es una configuración de transformers.
- Licencia `plamo-community-license`: el uso comercial requiere registro previo ante PFN, limitado a grupos con ingresos anuales de hasta 1.000 millones de yenes, y debe mostrarse "Built with PLaMo". Al ser pesos derivados (cuantizados), hereda la misma licencia.
- La cuantización a tablas de 8 bits puede degradar la calidad de traducción respecto al modelo base; no se publican métricas comparativas en la información disponible.
- El soporte de Windows mediante XRT para AMD XDNA2 está marcado como "not checked yet" en la model card.
- En Mac sin carpeta `coreai-<chip>` precompilada, la primera ejecución compila Core AI, lo que añade latencia inicial.
- No se especifican sesgos conocidos, riesgo de alucinación ni límites de contexto en la información disponible.
- Los idiomas exactos soportados no están listados en los metadatos del Hub; la model card solo menciona japonés, inglés y "otros idiomas".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/plamo-3-translate-2b
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- Licencia: https://huggingface.co/pfnet/plamo-3-translate-2b/blob/main/LICENSE/en
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
