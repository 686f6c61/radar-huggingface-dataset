# GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-GGUF

## Resumen

Qwen3.8-27B-Abliterated-GGUF es una derivación comunitaria no oficial del modelo base Qwen/Qwen3.8-27B, publicada por GlobalCybersecurityAlliance (GCSA-AiLab). Se trata de un modelo multimodal denso (vision-language) orientado a tareas de image-text-to-text, distribuido en formato GGUF para su uso con llama.cpp y otros motores compatibles. El repositorio incluye variantes cuantizadas Q4_K_M, Q4_K_S, Q6_K y Q8_0, además de soporte opcional de MTP (multi-token prediction) para decodificación especulativa.

El modelo conserva la arquitectura densa del Qwen3.8-27B original, con aproximadamente 26.900 millones de parámetros según los metadatos del Hub, y se publica bajo licencia Apache-2.0. La característica diferencial de esta derivación es la modificación experimental del comportamiento de rechazo ("abliteration"), que altera los mecanismos de seguridad del modelo original. Esto lo hace relevante para investigadores que estudian alineamiento y refusal behavior, pero también introduce riesgos importantes para despliegues en producción.

El repositorio ocupa 91,0 GB en total (sumando todas las cuantizaciones) y ha registrado 2.418 descargas en el momento de la consulta. No se proporcionan datos sobre longitud de contexto, composición del dataset de entrenamiento ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), con soporte opcional de MTP (multi-token prediction) |
| Parámetros totales | 26.895.998.464 (~26,9 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q4_K_M, Q4_K_S, Q6_K, Q8_0 |
| Idiomas soportados | Multilingüe (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo es una derivación densa multimodal del Qwen/Qwen3.8-27B, con pipeline image-text-to-text, lo que indica capacidad de procesar imágenes y texto conjuntamente. Incluye soporte opcional de MTP (multi-token prediction), una técnica de decodificación especulativa que permite predecir varios tokens por paso para acelerar la inferencia en llama.cpp y motores compatibles.

La modificación principal respecto al modelo base es la "abliteration", una técnica experimental que altera las direcciones de activación asociadas al comportamiento de rechazo. El autor advierte explícitamente de que estos cambios pueden alterar las salvaguardas de seguridad del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones adicionales más allá del MTP opcional.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento multimodal image-text-to-text: entrada de imágenes junto con texto.
- Razonamiento y generación de código (heredados del modelo base Qwen3.8-27B, aunque no se detallan en la model card).
- Soporte multilingüe (tag `multilingual`, sin lista concreta de idiomas).
- Decodificación especulativa mediante MTP opcional para acelerar la generación.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Comportamiento de rechazo modificado experimentalmente (abliteration), lo que afecta a la respuesta ante solicitudes que el modelo base rechazaría.

## Casos de uso

- Investigación sobre alineamiento y refusal behavior: el modelo permite estudiar cómo la abliteration afecta a las tasas de rechazo y a la calidad de las respuestas en comparación con el Qwen3.8-27B original, en entornos controlados de laboratorio.
- Evaluación de derivaciones comunitarias en pipelines de investigación: útil para comparar el impacto de cuantizaciones GGUF (Q4_K_M frente a Q8_0) sobre la calidad multimodal en tareas de image-text-to-text.
- Despliegue local con llama.cpp en estaciones de trabajo con GPU consumer: las variantes Q4_K_M y Q4_K_S permiten ejecutar un modelo de ~27 B en GPUs de 24 GB de VRAM, algo inviable con pesos en fp16.
- Procesamiento de documentos con imágenes en entornos air-gapped: al ser GGUF y ejecutable en local, encaja en escenarios sin conexión donde no se puede usar una API en la nube, siempre que se validen los riesgos de seguridad.
- Aceleración de inferencia mediante MTP: equipos que ya usan llama.cpp pueden activar la decodificación especulativa para reducir la latencia en generación de texto largo.
- Prototipado de asistentes multimodales en investigación: como base para experimentos de visión-lenguaje antes de migrar a un modelo con salvaguardas intactas para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~26,9 B parámetros):
  - Q4_K_S: aproximadamente 15-17 GB.
  - Q4_K_M: aproximadamente 16-18 GB.
  - Q6_K: aproximadamente 22-24 GB.
  - Q8_0: aproximadamente 28-30 GB.
  - Estas cifras son estimaciones basadas en el tamaño de parámetros y el bit-width de cada cuantización; no están confirmadas por el autor.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) puede ejecutar Q4_K_M, Q4_K_S y Q6_K; Q8_0 requiere offload parcial a CPU o GPUs de mayor VRAM.
  - Profesional/datacenter: A100 40/80 GB, H100 80 GB o RTX A6000 48 GB para Q8_0 y contextos largos.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 y Q6.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. El soporte de MTP puede reducir la latencia de decodificación, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-GGUF (este) | ~26,9 B | No disponible | Sí (image-text-to-text) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (base) | ~26,9 B | No disponible | Sí | Apache-2.0 | Pesos originales en HF |
| Otras derivaciones abliterated de Qwen | No disponible | No disponible | No disponible | Variable | No disponible |

La comparación más directa es con el modelo base Qwen/Qwen3.8-27B: misma arquitectura y tamaño, pero sin la modificación de refusal behavior y presumiblemente con salvaguardas intactas. No se dispone de información suficiente para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration altera el comportamiento de rechazo del modelo original; el propio autor advierte de que puede modificar las salvaguardas de seguridad. No es apto para producción sin validación exhaustiva de seguridad.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan evaluar la degradación respecto al modelo base.
- La modificación de refusal behavior puede aumentar la probabilidad de generar contenido dañino o inapropiado; debe usarse en entornos controlados.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo sin verificar la configuración del modelo base.
- Lista de idiomas no disponible; aunque el tag indica multilingüe, no se especifica cobertura ni calidad por idioma.
- Licencia Apache-2.0 permite uso comercial, pero el autor remite a los términos upstream y a la legislación aplicable; la responsabilidad sobre el comportamiento modificado recae en el desplegador.
- Repositorio comunitario no oficial: no hay garantía de mantenimiento, soporte ni actualizaciones por parte de Qwen.
- El repositorio de 91 GB agrega múltiples cuantizaciones; hay que seleccionar el archivo concreto para evitar descargas innecesarias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Guía en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF/blob/main/docs/en.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF/blob/main/docs/technical-en.md
- Descarga Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Descarga Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Descarga Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Descarga Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
