# 3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF

## Resumen

Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF es una conversión a formato GGUF de un modelo derivado de Qwen4-35B-A3B, la familia de modelos de mezcla de expertos (MoE) de Qwen. El autor de la conversión es 3MPER0RR, que parte del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "abliterated" (sin censura) del modelo original. El resultado se distribuye en dos cuantizaciones: BF16 (111 GB) y Q4_K_M de 4 bits (36 GB), ambas en contenedor GGUF para su uso con llama.cpp.

El modelo emplea una arquitectura MoE de tipo `qwen4_moe` con 256 expertos totales de los que se activan 8 por token, distribuidos en 40 capas transformer. Según los metadatos de la model card, la longitud de contexto declarada alcanza 1.048.576 tokens. El recuento real de parámetros en safetensors es de 56.376.690.560 (unos 56,4 mil millones), superior a los 35 mil millones que sugiere el nombre, lo que probablemente refleja el total de parámetros incluyendo todos los expertos frente a los parámetros activos.

Su relevancia radica en que ofrece una vía práctica de ejecutar un MoE de gran tamaño en hardware de consumo mediante cuantización Q4_K_M, y en que elimina los mecanismos de rechazo del modelo original (abliteration), lo que lo hace atractivo para investigación sobre alineación y para aplicaciones que requieren respuestas sin filtros. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`, clase `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 56.376.690.560 (safetensors) |
| Parametros activos | 8 expertos activos por token de 256 totales (cifra exacta de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (metadatos) |
| Tipos de cuantizacion | BF16 (16 bits) y Q4_K_M (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 y Q4_K_M) |
| Capas transformer | 40 |
| Cabecera MTP | no incluida |
| Framework de inferencia | llama.cpp |
| Tamano del repo | 147,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 40 capas y 256 expertos, de los cuales 8 se activan por token. Esta configuración permite un cómputo por token relativamente bajo en comparación con un modelo denso del mismo tamaño total, ya que solo una fracción de los parámetros participa en cada paso. El modelo base es Qwen4-35B-A3B de Qwen, sobre el que se aplicó un proceso de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) para producir la variante sin censura de OpenUncensored. La conversión a GGUF la realizó 3MPER0RR.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, ya que la model card no los detalla. Tampoco se especifica si se incluye decodificación especulativa u otras innovaciones de inferencia; de hecho, la cabecera MTP (multi-token prediction) no está incluida en esta conversión. La conversión se limita a transformar los pesos a GGUF sin cambios arquitectónicos adicionales.

## Capacidades

- Generación de texto en formato conversacional y de completado, orientada a `text-generation`.
- Razonamiento multi-paso y matemáticas, heredado del modelo base Qwen4.
- Generación de código, presumiblemente con soporte para lenguajes habituales (no verificado en la información disponible).
- Respuestas sin mecanismos de rechazo gracias al proceso de abliteration, lo que permite abordar temas que el modelo original declinaría.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo thinking o vision: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterated frente a su versión alineada, comparando tasas de rechazo y calidad de respuesta en tareas sensibles.
- Despliegue local en hardware de consumo: la cuantización Q4_K_M de 36 GB permite ejecutar un MoE de 56 mil millones de parámetros totales en estaciones con suficiente memoria unificada o VRAM, usando llama.cpp.
- Generación de texto creativo sin restricciones: útil para escritura de ficción, guiones o contenido que el modelo original filtraría, con la salvedad de revisión humana.
- Prototipado de asistentes conversacionales de contexto largo: los 1.048.576 tokens de contexto declarados permiten procesar documentos extensos o historiales de conversación muy largos en una sola ventana.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece BF16 y Q4_K_M del mismo modelo, lo que facilita medir la pérdida de calidad por cuantización en tareas concretas.
- Experimentación con MoE en llama.cpp: sirve como banco de pruebas para medir throughput y uso de memoria de un MoE de 256 expertos en el framework, sin depender de infraestructura de datacenter.
- Fine-tuning o destilación sobre una base sin censura: la licencia Apache 2.0 permite adaptar el modelo a dominios específicos sin las restricciones de uso de otras licencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas de rendimiento con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para la cuantización Q4_K_M y 111 GB para BF16, según los tamaños indicados en la model card.
- GPU recomendadas: para Q4_K_M, GPU con 48 GB o más (A6000, A100 80 GB, H100) o sistemas con memoria unificada amplia (Apple Silicon de gama alta, Grace Hopper). Para BF16, se requiere un entorno multi-GPU o una GPU de 80 GB o más con offloading.
- ¿Cabe en GPU de consumo? Q4_K_M no cabe en una RTX 4090 (24 GB) sin offloading a RAM del sistema; con offloading parcial puede ejecutarse, a costa de latencia. BF16 no es viable en hardware de consumo.
- Opciones de despliegue: llama.cpp es el framework indicado por el autor; también puede usarse a través de Ollama u otros frontends compatibles con GGUF. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3MPER0RR-Abliterated (este) | 56,4 mil millones | 1.048.576 | Apache 2.0 | GGUF (BF16, Q4_K_M) | Abliterated, sin cabecera MTP |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | Checkpoint fuente directo |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo original de Qwen |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la procedencia y el formato.

## Limitaciones y advertencias

- Al ser un modelo abliterated, se han eliminado los mecanismos de rechazo; puede generar contenido sensible, ofensivo o inseguro sin filtros, lo que exige revisión y moderación en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta conversión.
- El contexto declarado de 1.048.576 tokens proviene de los metadatos; el rendimiento real en ventanas muy largas no está verificado y puede degradarse.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado y el proceso de abliteration pueden conllevar implicaciones legales o éticas según la jurisdicción.
- La cabecera MTP no está incluida, por lo que no se beneficia de decodificación multi-token especulativa en esta conversión.
- El tamaño del repo (147,2 GB) y de la cuantización BF16 (111 GB) dificultan su descarga y despliegue en entornos con almacenamiento limitado.
- No hay información sobre sesgos específicos del modelo base ni sobre su composición de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF
- Modelo base (checkpoint fuente): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aviso legal del autor: https://huggingface.co/3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF/blob/main/Disclaimer.md
