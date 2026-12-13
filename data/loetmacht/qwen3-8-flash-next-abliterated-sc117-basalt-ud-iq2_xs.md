# loetmacht/Qwen3.8-Flash-Next-abliterated-SC117-Basalt-UD-IQ2_XS

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un empaquetado en formato `.basalt` de una cuantización ya existente: la variante abliterated de Qwen3.8-Flash-Next publicada por SC117, a su vez derivada de los pesos de Qwen (Alibaba) y cuantizada con la escalera Unsloth. El autor del pack, loetmacht, se limita a reorganizar los tensores en el layout de secciones que consume el runtime Basalt, redondear la capa de decodificación especulativa (MTP) y añadir metadatos de tokenizador y geometría.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión, etiquetado internamente como `qwen35` en los metadatos del pack, y con una ventana de contexto que no se declara en la información disponible. La relevancia de este artefacto es operativa: permite servir un modelo grande cuantizado a IQ2_XS en un único fichero de 79,9 GB mediante `basalt serve`, sin cargador GGUF separado ni shards sueltos, con un rendimiento medido de 80 tok/s de decodificación en una RTX 5070 Ti con 64 GB de RAM.

Conviene subrayar que se trata de un repack no oficial: los pesos, la abliteración y la cuantización pertenecen a Qwen, SC117 y Unsloth respectivamente, y el pack solo aporta el layout de secciones de Basalt. La licencia declarada es Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (etiqueta interna `qwen35`), capa MTP para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero no se declara el numero de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (pack completo); internamente IQ2_S en gate/up de expertos, Q5_0 en down de expertos, IQ4_NL en tabla n-gram, Q4_K en proyecciones densas, Q2_0 en expertos del MTP, int8 en matrices de hiperconexion, BF16 en el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (texto completo en `LICENSE` y en `meta.license` del pack) |
| Formato de pesos | `.basalt` (fichero unico de 79.857.253.769 bytes; 74,35 GiB de secciones) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con visión, según los tags del repositorio (`moe`, `vision`, `mtp`) y el metadato `general.architecture = qwen35` que Basalt 0.7.1/0.7.2 lee del pack. El modelo incorpora una capa MTP (multi-token prediction) que actúa como drafter para decodificación especulativa; en este pack el draft no tiene vocabulario propio (`meta.mtp.dense.tuning = null`), por lo que el drafter puntúa la cabeza completa. También incluye matrices de hiperconexión (`hc8`) almacenadas como filas int8 y un proyector de visión correspondiente al merger de Qwen3-VL.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La variante "abliterated" implica que SC117 aplicó una técnica de ablación de direcciones de rechazo sobre los pesos originales de Qwen; el pack de loetmacht no modifica esos pesos, solo los reorganiza. La conversión copia byte a byte los tensores del GGUF de origen (densos, expertos y tabla n-gram), de modo que los bytes de expertos y tabla son idénticos a los del GGUF de SC117. Las únicas aportaciones propias del repack son el layout de secciones de Basalt, el redondeo a Q2_0 de los expertos del MTP y los metadatos de tokenizador y geometría.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran tamaño, servido desde un único fichero `.basalt`.
- Procesamiento de visión: incluye `vision/mmproj` (proyector merger de Qwen3-VL, 0,845 GiB) y `vision/text_vocab`, por lo que acepta entradas de imagen además de texto.
- Decodificación especulativa mediante la capa MTP incluida, que acelera la generación al puntuar candidatos con un drafter interno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Al ser una variante abliterated, se espera que reduzca los rechazos del modelo base, aunque no se documenta el alcance exacto de la ablación.

## Casos de uso

- Despliegue en un solo fichero con Basalt: el pack elimina la gestión de shards GGUF y permite arrancar el servidor con `basalt serve PACK`, lo que simplifica el aprovisionamiento en máquinas con 64 GB de RAM y una GPU consumer.
- Inferencia multimodal en estación de trabajo: con el proyector de visión incluido, se puede usar para tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados en un entorno local.
- Prototipado e investigación sobre modelos abliterated: útil para estudiar el efecto de la ablación en el comportamiento del modelo sin tener que reproducir la cadena completa de cuantización.
- Generación de texto interactiva de baja latencia: los 80 tok/s medidos en una RTX 5070 Ti lo hacen adecuado para chat y autocompletado en local.
- Evaluación comparativa de runtimes: sirve como artefacto de referencia para medir el rendimiento de Basalt frente a llama.cpp u otros motores sobre los mismos pesos cuantizados.
- Pruebas de decodificación especulativa: la capa MTP incluida permite experimentar con drafting multi-token y medir su impacto en throughput sin montar infraestructura adicional.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local, encaja en escenarios donde los datos no pueden salir de la máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido por el autor es el siguiente:

| Metrica | Valor | Hardware |
|---|---|---|
| Decodificacion | 80 tok/s | RTX 5070 Ti, 64 GB RAM |

## Requisitos de hardware

- VRAM estimada: el pack ocupa 74,35 GiB de secciones y el fichero completo pesa 79,9 GB; no cabe en VRAM de GPU consumer, por lo que el autor lo ejecuta con 64 GB de RAM del sistema y una RTX 5070 Ti, lo que sugiere offload parcial a memoria del host.
- GPU recomendadas: RTX 5070 Ti (medida por el autor); para carga completa en VRAM harían falta GPUs de 80 GB o más (A100 80 GB, H100 80 GB), aunque no se documenta ese escenario.
- Cabe en GPU consumer: no de forma íntegra; sí con offload a RAM del sistema en configuraciones de 64 GB o más.
- Opciones de despliegue: exclusivamente el runtime Basalt, versión 0.7.0 o superior (probado con 0.7.1 y 0.7.2). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que el formato `.basalt` no es GGUF.
- Latencia y throughput: 80 tok/s de decodificación en el hardware indicado; no se publican datos de prefill ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (loetmacht, Basalt UD-IQ2_XS) | no disponible | no disponible | `.basalt` | Qwen Community License 1.0 | Requiere Basalt >= 0.7.0; 80 tok/s en RTX 5070 Ti |
| SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF | no disponible | no disponible | GGUF (3 shards) | Qwen Community License 1.0 | Modelo de origen; compatible con llama.cpp y derivados |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible | no disponible | `.basalt` | no disponible | Release oficial de Basalt, según el autor del pack |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Repack no oficial: los pesos, la abliteración y la cuantización no son obra del autor del pack; cualquier problema de calidad del modelo subyacente se hereda íntegramente.
- La abliteración elimina mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado sin filtros; no es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación: no documentado, pero inherente a los modelos de lenguaje de gran tamaño; la cuantización agresiva a IQ2_XS puede degradar la fidelidad respecto al modelo en BF16.
- La cuantización IQ2_XS es muy baja (2 bits efectivos en partes del modelo); se espera una pérdida de calidad frente a cuantizaciones mayores, aunque no se publican evaluaciones que la cuantifiquen.
- Dependencia total del runtime Basalt: no hay soporte para llama.cpp, Ollama, vLLM ni TGI, lo que limita las opciones de despliegue y la portabilidad.
- El proyector de visión proviene de `mmproj-Swift-Qwen3.8-Flash-Next-BF16.gguf`, cuyos metadatos declaran `quantized_by = ISTA DASLab` y licencia `other`; hay que verificar esa fuente antes de redistribuir la torre de visión.
- Licencia Qwen Community License 1.0: conviene revisar sus condiciones antes de un uso comercial, en particular los umbrales de usuarios mensuales y las restricciones de atribución.
- Idiomas soportados y longitud de contexto no declarados: no se puede garantizar el comportamiento en contextos largos ni en idiomas distintos del inglés sin evaluación previa.
- El repositorio tiene 57 descargas y 0 likes, sin señales de validación por parte de la comunidad; trátese como artefacto experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loetmacht/Qwen3.8-Flash-Next-abliterated-SC117-Basalt-UD-IQ2_XS
- Modelo base (GGUF de SC117): https://huggingface.co/SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF
- Release de Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
