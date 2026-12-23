# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada

## Resumen

Qwen4-35B-A3B-Unbound v2.0 (pack Q6_K para Basalt-Ada) es una conversión del modelo Qwen4-35B-A3B-Unbound v2.0 de nokeep, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos y 40 capas de 256 expertos cada una, editado sin censura y con capacidad de lectura de imágenes. El pack lo publica L3Digital en formato Basalt, un único archivo de 56,4 GB que contiene los pesos, el codificador de visión y dos drafters (DFlash 2 y MTP), pensado para ejecutarse en tarjetas NVIDIA RTX 40 con 16 GB de VRAM y 64 GB de RAM, dejando los expertos que no caben en la tarjeta en memoria del sistema.

El modelo resuelve la inferencia de un MoE multimodal de 35B en hardware de consumo mediante cuantización mixta (Q6_K y Q8_0 en los expertos enrutados, Q8_0 en atención y proyecciones, BF16 en el codificador de visión) y decodificación especulativa con dos drafters. Su relevancia radica en que combina un contexto de 262.144 tokens, modo de razonamiento activable y desactivable, soporte de herramientas e imágenes, y una licencia Apache 2.0, todo ello ejecutable en una RTX 4080 SUPER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y atención dispersa (indexers), 40 capas, 256 expertos por capa, matrices de hiperconexión |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (prompt más largo probado: 257.858 tokens) |
| Tipos de cuantizacion | Q6_K (expertos enrutados capas 10-38), Q8_0 (expertos capas 0-9 y 39, atención, proyecciones de expertos compartidos, head, embeddings, tabla N-gram, hiperconexiones), BF16/FP32 (routers, indexers, normas), BF16 (codificador de visión), Q2_0/NVFP4 (drafters) |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt, archivo único de 56,4 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de 35B parámetros totales con 3B activos distribuidos en 40 capas de 256 expertos cada una. Incorpora atención lineal, atención dispersa con indexers, matrices de hiperconexión y una tabla N-gram de embeddings por capa. El pack incluye el codificador de visión en BF16 y el proyector, lo que habilita la entrada de imagen y texto. La versión Unbound es una edición sin censura de nokeep (v2.0) y este pack es una conversión independiente de L3Digital, no avalada por el equipo de Qwen, nokeep, RadixArk ni los autores de Basalt/Basalt-Ada.

La conversión parte del GGUF `Q6_K-Paired` de nokeep, generado con su matriz de importancia. Se modificó un único tensor: la proyección down de la capa 9 (`blk.9.ffn_down_exps.weight`) pasó de Q6_K a Q8_0 para evitar que una combinación sin ruta rápida en Basalt-Ada desactivase el fast path de todo el modelo; los otros 910 tensores son los de nokeep sin cambios. El proceso se realizó con el conversor de Basalt v0.10.0 sin modificar, añadiendo el drafter DFlash 2 con `--into` y verificando cada tensor contra el GGUF de origen. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable y desactivable (etiquetas think).
- Procesamiento de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión integrado.
- Soporte de herramientas y function calling, verificado funcionalmente.
- Capacidades multilingües: inglés, chino y otros idiomas.
- Contexto muy largo de hasta 262.144 tokens.
- Decodificación especulativa con dos drafters: DFlash 2 (por defecto en el motor) y MTP (invocable por comando).
- Video no probado según la model card.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 262.144 tokens, con modo de pensamiento desactivable para reducir latencia en respuestas simples.
- Análisis de documentos e imágenes: extracción y resumen de información de capturas, diagramas o páginas escaneadas combinando el codificador de visión con el contexto largo.
- Generación y revisión de código con tool calling: integración en pipelines de CI/CD donde el modelo invoque herramientas de compilación o pruebas mediante function calling.
- Asistentes agénticos multi-paso: planificación y ejecución secuencial de tareas con herramientas, aprovechando el razonamiento activable para descomponer problemas complejos.
- Procesamiento de corpus largos en local: análisis de contratos, informes o libros completos en una RTX 4080 SUPER con 64 GB de RAM, sin depender de la nube.
- Investigación y evaluación de modelos sin censura: estudios sobre comportamiento de modelos editados, con la advertencia de que la edición Unbound elimina filtros de seguridad.
- Despliegue en estaciones de trabajo con RTX 40: inferencia multimodal local con decodificación especulativa para reducir latencia en generación interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "No public benchmarks run" y que las pruebas realizadas fueron verificaciones funcionales y de velocidad en una RTX 4080 SUPER, sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM: tarjeta NVIDIA RTX 40 de 16 GB (probado en RTX 4080 SUPER con al menos 586 MiB libres en la tarjeta).
- RAM del sistema: 64 GB, con un máximo medido de aproximadamente 37,5 GiB en uso; los expertos que no caben en la tarjeta permanecen en RAM.
- Almacenamiento: 56,4 GB para el pack único.
- GPU recomendadas: RTX 4080 SUPER (validada); cualquier RTX 40 de 16 GB según el diseño del pack. No compatible con Basalt original (Blackwell, RTX 50/RTX PRO) sin usar los packs MXFP8/NVFP4 o Q8_0 alternativos.
- Motor de despliegue: Basalt-Ada v0.10.0-ada.2 (fork comunitario de Basalt para RTX 40). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no se proporcionan cifras concretas en la información disponible; la decodificación especulativa con DFlash 2 (por defecto) o MTP está disponible para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2 Q6_K (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Pack Basalt para RTX 40, 56,4 GB |
| Qwen4-35B-A3B-Unbound v2 Q8_0 (L3Digital) | 35B / 3B | 262.144 | Apache 2.0 | Pack Basalt para Blackwell |
| Qwen4-35B-A3B-Unbound Basalt MXFP8/NVFP4 (nokeep) | 35B / 3B | no disponible | Apache 2.0 | Packs para Blackwell |
| Qwen4-35B-A3B-Unbound (nokeep, GGUF Q6_K-Paired) | 35B / 3B | no disponible | Apache 2.0 | GGUF de origen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo editado sin censura (Unbound): elimina filtros de seguridad del modelo original; no es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Requiere Basalt-Ada, un proyecto comunitario de KurrynDev13 cuyo código no ha sido revisado íntegramente por el autor del pack; no funciona con el Basalt original.
- Solo validado en RTX 4080 SUPER con Basalt-Ada v0.10.0-ada.2; otros entornos no están probados.
- Capacidad de video no probada.
- Sin benchmarks públicos: el rendimiento en tareas concretas es desconocido.
- La conversión es independiente y no está avalada por el equipo de Qwen, nokeep, RadixArk ni los autores de Basalt/Basalt-Ada.
- La licencia Apache 2.0 se aplica al pack, pero la edición sin censura puede conllevar implicaciones legales o de política de uso según la jurisdicción y el caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Packs MXFP8/NVFP4 de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Pack Q8_0 de L3Digital: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Colección de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Basalt-Ada (repositorio): https://github.com/KurrynDev13/Basalt-Ada
- Release Basalt-Ada v0.10.0-ada.2: https://github.com/KurrynDev13/Basalt-Ada/releases/tag/v0.10.0-ada.2
- Documentación de modelos de Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada/blob/v0.10.0-ada.2/docs/models/qwen4-35b-a3b.md
- Basalt (motor original): https://github.com/jesdga95/basalt
- nokeep: https://nokeep.ai
