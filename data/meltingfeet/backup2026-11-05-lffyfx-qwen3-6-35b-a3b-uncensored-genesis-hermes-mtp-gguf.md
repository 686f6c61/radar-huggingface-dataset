# meltingfeet/backup2026-11-05-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF

## Resumen

El modelo identificado como `meltingfeet/backup2026-11-05-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF` es un modelo derivado de la familia Qwen3.6, concretamente un fine-tuning del modelo base `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive`. Se distribuye en formato GGUF y está orientado a uso conversacional, agentes y tareas multimodales (image-text-to-text). El autor del repositorio es el usuario de Hugging Face `meltingfeet`, que actúa como empaquetador y publicador de la cuantización, no como desarrollador del modelo original.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), con 34.660.610.688 parámetros totales y aproximadamente 3B de parámetros activos por token (según el sufijo "A3B" del nombre). El contexto, la composición del dataset y los detalles de entrenamiento no están disponibles en la información proporcionada. El modelo se publica bajo licencia Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en combinar un modelo MoE de gran tamaño con capacidades multimodales y un enfoque "uncensored" (sin filtros de alineamiento), empaquetado en GGUF con cuantización basada en imatrix para facilitar su despliegue en hardware de consumo. El repositorio tiene un tamaño de 131,2 GB y, en el momento de la consulta, registra 76 descargas y 1 like, lo que indica una adopción muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 34.660.610.688 (34,66B) |
| Parametros activos | Aproximadamente 3B (según sufijo "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones basadas en imatrix; niveles concretos no disponibles) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive |
| Dataset declarado | NousResearch/hermes-function-calling-v1 |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamaño del repositorio | 131,2 GB |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un transformer con mezcla de expertos (MoE) de 34,66B parámetros totales y aproximadamente 3B activos, lo que sitúa al modelo en la categoría de MoE de gran tamaño con activación dispersa. El sufijo "MTP" del nombre sugiere la inclusión de multi-token prediction, una técnica de decodificación especulativa que permite predecir varios tokens por paso, aunque no se confirma en la información proporcionada. El modelo es multimodal (image-text-to-text), por lo que incorpora un codificador visual además del tronco de lenguaje.

El entrenamiento declarado incluye el dataset `NousResearch/hermes-function-calling-v1`, orientado a function calling y uso agéntico. No se dispone de datos sobre el número total de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El modelo base es un fine-tuning "uncensored" de Qwen3.6, lo que implica la eliminación o relajación de los filtros de alineamiento del modelo original. La cuantización GGUF se ha realizado con imatrix, técnica que optimiza la asignación de bits por tensor según su importancia.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y resolución de problemas (capacidad inferida de la familia Qwen3.6; sin datos de benchmarks disponibles).
- Generación de código y function calling, respaldado por el dataset Hermes de function calling.
- Capacidades agénticas y razonamiento multi-paso (etiqueta "agentic" en el repositorio).
- Procesamiento multimodal image-text-to-text: acepta imágenes junto con texto.
- Capacidades multilingües: inglés, chino y otros idiomas (etiqueta "multilingual").
- Modo "uncensored": sin filtros de contenido alineados, orientado a usos sin restricciones de seguridad.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Asistente conversacional sin filtros: el modelo puede mantener conversaciones multi-turno sobre temas que los modelos alineados rechazan, útil en investigación sobre seguridad y robustez de modelos.
- Automatización de agentes con function calling: gracias al entrenamiento con el dataset Hermes de function calling, puede invocar herramientas y APIs en pipelines agénticos.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios combinando visión y lenguaje.
- Generación de código en entornos controlados: puede integrarse en pipelines de desarrollo para autocompletado y generación de funciones, con la salvedad de que no hay benchmarks públicos que validen su calidad.
- Investigación en alineamiento y censura: su naturaleza "uncensored" lo hace adecuado para estudiar comportamientos de modelos sin filtros y comparar con versiones alineadas.
- Despliegue local en hardware de consumo: el formato GGUF con cuantización imatrix permite ejecutarlo con llama.cpp u Ollama en equipos con VRAM limitada, aunque el tamaño de 34,66B exige cuantizaciones agresivas.
- Experimentación multimodal en investigación: para probar la interacción entre visión y lenguaje en un MoE de gran tamaño sin depender de APIs comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de 34,66B en cuantización Q4 requiere aproximadamente 20-22 GB de VRAM para los pesos; en Q8, en torno a 37 GB; en FP16, unos 69 GB. Estas cifras son estimaciones basadas en el número de parámetros y no proceden de la información proporcionada.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantizaciones Q4/Q5, una RTX 4090 (24 GB) podría ser suficiente para los pesos, aunque el contexto y el codificador visual añaden consumo.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 o inferiores en GPUs con 24 GB o más (RTX 3090, RTX 4090); en GPUs de 12-16 GB requeriría cuantizaciones muy agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3.6-35B-A3B Uncensored Genesis Hermes MTP GGUF) | 34,66B | ~3B | no disponible | Apache 2.0 | GGUF | Gated |
| Modelo base HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 34,66B | ~3B | no disponible | no disponible | safetensors (probable) | no disponible |
| Qwen3.6-35B-A3B (original, si existe) | 34,66B | ~3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas. La comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Modelo "uncensored": carece de filtros de alineamiento, por lo que puede generar contenido ofensivo, ilegal o peligroso; no es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo elevado de alucinación: no hay benchmarks que validen su fiabilidad; los modelos sin alineamiento suelen presentar mayor propensión a afirmaciones incorrectas con confianza.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado o en producción.
- Licencia Apache 2.0 declarada, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no especificadas; conviene verificar la licencia del modelo base antes de uso comercial.
- Idiomas: soporte declarado de inglés, chino y multilingüe, pero sin datos de cobertura real por idioma; el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Repositorio con muy baja adopción (76 descargas, 1 like): sin validación comunitaria ni informes de calidad.
- El nombre del repositorio incluye una fecha futura (2026-11-05), lo que sugiere un backup o una convención de nombres no estándar; la trazabilidad del linaje del modelo es limitada.
- Tamaño del repositorio de 131,2 GB: requiere espacio de almacenamiento considerable y descargas largas.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/backup2026-11-05-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
