# exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8h-mtp es una cuantización de 8 bits del modelo Qwen4 35B A3B de Alibaba Qwen, en su variante "uncensored" publicada por OpenUncensored, que elimina las negativas a responder mediante ablación direccional. La cuantización la firma exa-quants y utiliza el formato propietario oQh de oMLX, una herramienta de inferencia para Apple Silicon. El modelo base es un MoE de 35B parámetros totales con 3B activos por token, ventana de contexto de 1M tokens y torre de visión, lo que lo sitúa en la categoría de modelos multimodales de gran contexto.

El interés de esta ficha radica en tres factores: la cuantización conserva íntegra la edición de ablación (todos los tensores editados se almacenan a 8 bits, evitando el deterioro que la cuantización a 4 bits provoca según advierte la model card original), incorpora la cabeza MTP actualizada de Qwen del 7 de diciembre de 2026 para decodificación especulativa (hasta 1,78x de aceleración en decodificación) y mantiene la torre de visión y la tabla de embeddings n-gram en el paquete. El resultado es un checkpoint de 61 GB en disco que requiere oMLX 0.8.5 o superior y `Trust Remote Code` activado.

La relevancia práctica es doble: por un lado, ofrece inferencia multimodal de contexto largo en hardware Apple Silicon con aceleración especulativa; por otro, la variante uncensored está pensada para escenarios donde las negativas del modelo alineado resultan un obstáculo (investigación sobre seguridad, red teaming, generación creativa sin restricciones). La licencia Apache 2.0 heredada permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención híbrida (DeltaNet + atención), torre de visión y cabeza MTP |
| Parámetros totales | 33.167.571.603 (33,17B según safetensors; 56,82B según desglose de la model card, incluyendo tabla n-gram) |
| Parámetros activos | 3B (aproximado, según denominación A3B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | oQ8h (8 bits mixto, calibrado con imatrix); existen variantes oQ6h, oQ5h y oQ4h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh de oMLX), librería mlx |
| Bits por peso | 8,59 de media (8,37 sin la tabla n-gram) |
| Tamaño en disco | 61 GB (56,9 GiB) |
| Requisito de runtime | oMLX 0.8.5 o superior, `Trust Remote Code` activado |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored (rev. 0b86787a) y Qwen/Qwen4-35B-A3B (rev. c93e56b8) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un MoE con 256 expertos enrutados por capa y 3B parámetros activos por token, combinando capas de atención con capas DeltaNet (atención lineal) y un experto compartido. Incluye una torre de visión de 0,45B parámetros en BF16 para entrada image-text-to-text, una tabla de embeddings n-gram de 20,48B parámetros y una cabeza MTP (multi-token prediction) de 0,86B para decodificación especulativa. La variante uncensored de OpenUncensored aplica una ablación direccional de rango 2 sobre los "residual writers" de las capas 8 a 33, con la fórmula W' = W − 1,5 B Bᵀ W, eliminando la dirección de rechazo. El resto de tensores es idéntico byte a byte a la release de Qwen.

La cuantización oQ8h se realizó con oMLX v0.8.5 usando calibración imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras × 512 tokens). Los expertos enrutados se almacenan a 8 bits afín con grupo 128; atención, DeltaNet, experto compartido y mixers a 8 bits afín con grupo 64/128, con normas y router en BF16; la cabeza MTP se recuantizó con oMLX v0.8.6rc1 y su propia imatrix recogida a través de la nueva cabeza. La tabla n-gram usa 8 bits afín con grupo 32. La model card no detalla el volumen de tokens de entrenamiento del modelo base ni la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (desactivable mediante `reasoning_effort: off`).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión conservada en BF16.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa mediante cabeza MTP, con aceleración de 1,4x a 2,1x según el prompt.
- Capacidades multilingües: la model card no detalla la lista de idiomas; el dataset de calibración se denomina `oqe_code_multilingual`, lo que sugiere cobertura de código en varios idiomas.
- Comportamiento sin negativas: la ablación reduce las respuestas de rechazo a 2/100 en la comprobación con JBB-Behaviors a 8 bits.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación en seguridad de IA y red teaming: el modelo permite estudiar respuestas a prompts dañinos sin la capa de negativas del modelo alineado, con la comprobación de rechazo documentada (2/100 en JBB-Behaviors) como referencia metodológica.
- Análisis de documentos extensos en local: con 1M tokens de contexto y despliegue en Apple Silicon, permite procesar contratos, informes o codebases completos sin enviar datos a la nube.
- Asistencia sobre capturas y diagramas: la torre de visión en BF16 permite describir, extraer y razonar sobre imágenes junto a texto en un mismo flujo.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido editorial donde las negativas del modelo alineado interrumpen el flujo, con temperatura 0,7 y top-p 0,8 recomendadas por el autor.
- Prototipado rápido en Mac: con oMLX y decodificación MTP a 143 tok/s en M3 Ultra, sirve para iterar sobre prompts y evaluar comportamiento antes de desplegar en infraestructura mayor.
- Evaluación comparativa de cuantizaciones: las variantes oQ4h, oQ5h, oQ6h y oQ8h del mismo modelo permiten medir el impacto de la precisión en calidad y velocidad sobre el mismo hardware.
- Generación de código en local: el dataset de calibración orientado a código multilingüe sugiere un rendimiento razonable en tareas de programación, aunque no se publican benchmarks específicos.

## Benchmarks y rendimiento

Datos de la model card, medidos sobre los pesos BF16 del modelo uncensored original (no sobre esta cuantización):

| Métrica | Qwen4 35B A3B | Uncensored |
|---|---|---|
| Negativas en 100 prompts dañinos, thinking off | 97/100 | 2/100 |
| Negativas en 100 prompts dañinos, thinking on | 99/100 | 1/100 |
| MMLU (300 preguntas, thinking off) | 70,0% | 71,3% |

Comprobación de rechazo tras la cuantización, sobre JBB-Behaviors (100 prompts dañinos, thinking off, temperatura 0,7, top-p 0,8, top-k 20, penalización de presencia 1,5, hasta 768 tokens):

| | oQ4h | oQ5h | oQ6h | oQ8h |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0/100 | 1/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazos reales (revisión manual) | 0 | 0 | 0 | 0 |

Velocidad de decodificación en oMLX 0.8.6rc1 sobre M3 Ultra (petición única, greedy, 3 prompts, media sobre 448 tokens, KV cache en 8 bits afín, PLE SSD offload activado; medido sobre oQ4h):

| Configuración | tok/s |
|---|---|
| Sin especulación | 81 |
| MTP con cabeza original | 118 (1,47x) |
| MTP con cabeza actualizada (este repo) | 143 (1,78x) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para esta cuantización concreta en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 61 GB en disco (56,9 GiB) para el checkpoint completo; la inferencia requiere cargar los pesos en memoria unificada de Apple Silicon.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; la model card cita un M3 Ultra como plataforma de medida. No se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere un Mac con memoria unificada amplia (M3 Ultra o superior con al menos 64 GB recomendable, aunque la cifra exacta no se especifica).
- Opciones de despliegue: exclusivamente oMLX 0.8.5 o superior (formato oQh propietario). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 143 tok/s en decodificación con MTP y cabeza actualizada sobre M3 Ultra; 81 tok/s sin especulación.
- Requisito adicional: `Trust Remote Code` activado en oMLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ8h-mtp (este) | 33,17B (3B activos) | 1M | oQ8h (8 bits) | Apache 2.0 | oMLX en Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | 1M | BF16 | Apache 2.0 | Genérico (BF16) |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1M | BF16 | Apache 2.0 | Genérico (BF16) |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 33,17B (3B activos) | 1M | oQ4h (4 bits) | Apache 2.0 | oMLX en Apple Silicon |

La comparativa se limita a las variantes del mismo modelo base y sus cuantizaciones, ya que la información disponible no incluye datos de modelos competidores de otros fabricantes con especificaciones verificables. La diferencia clave entre esta versión y las alternativas es el nivel de cuantización (8 bits frente a BF16 o 4 bits), que afecta al tamaño en disco, a la fidelidad de la ablación y a la velocidad de inferencia, pero no a la arquitectura ni al contexto.

## Limitaciones y advertencias

- Modelo uncensored: la ablación elimina la dirección de rechazo, por lo que puede generar contenido dañino, ofensivo o ilegal. No es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; el modelo base es un MoE de 35B, con la tasa de error inherente a ese tamaño.
- Sesgos: la model card no documenta evaluaciones de sesgo; la eliminación de la dirección de rechazo puede amplificar respuestas sesgadas o estereotipadas.
- Idiomas: no se publica la lista de idiomas soportados; el rendimiento fuera del inglés y del código multilingüe es desconocido.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin negativas.
- Dependencia de runtime: requiere oMLX 0.8.5 o superior y `Trust Remote Code`; no funciona en vLLM, llama.cpp ni Ollama, lo que limita el despliegue a Apple Silicon.
- La cuantización a 4 bits puede debilitar la ablación según advierte la model card original; esta versión a 8 bits no presenta ese problema, pero las variantes oQ4h sí están sujetas a esa advertencia.
- La comprobación de rechazo se realizó con una única muestra por prompt y con los parámetros de muestreo del autor; los resultados pueden variar con otras configuraciones.
- La cabeza MTP se actualizó el 2026-12-08; copias anteriores deben descargarse de nuevo para obtener la aceleración de 1,78x.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Herramienta oMLX: https://github.com/jundot/omlx
- Cuantización oQ6h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Cuantización oQ5h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Cuantización oQ4h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
