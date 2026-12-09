# exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ5h-mtp es una cuantización de 5 bits del modelo Qwen4 35B A3B de Alibaba Qwen, publicada por el usuario exalandru bajo el formato oQ de la herramienta oMLX. El modelo base ha sido sometido a un proceso de "abliteración" direccional (directional ablation) por parte de OpenUncensored para eliminar las negativas de rechazo, manteniendo intactas las capacidades del modelo original. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales, de los cuales aproximadamente 3.000 millones están activos por token, con una ventana de contexto de hasta 1 millón de tokens y capacidades de visión.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización mixta calibrada con imatrix, decodificación especulativa mediante cabecera MTP (multi-token prediction) actualizada, y una eliminación de rechazos verificada empíricamente. El autor reporta una tasa de rechazo de 1/100 en el conjunto JBB-Behaviors, frente a los 97/99 del modelo original sin abliterar. El checkpoint está pensado exclusivamente para el ecosistema oMLX sobre Apple Silicon, lo que limita su uso a ese entorno.

El modelo está publicado con licencia Apache 2.0 heredada de Qwen, pero requiere `trust_remote_code` y una versión mínima de oMLX 0.8.5, lo que lo hace inadecuado para despliegues estándar con vLLM, llama.cpp o TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (atención + DeltaNet), torre de visión y cabecera MTP |
| Parametros totales | 30.390.942.355 (según safetensors); 56,82B contando la tabla de embeddings n-gram |
| Parametros activos | Aproximadamente 3B por token (MoE con 256 expertos enrutados por capa) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | oQ5h (mixta: 5 bits mayoritario, 6 bits en pesos sensibles, 8 bits en atención/DeltaNet/shared expert, BF16 en torre de visión y normas) |
| Idiomas soportados | No disponible (la model card no detalla idiomas; el calibrador imatrix se llama `oqe_code_multilingual`, lo que sugiere soporte multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh, requiere oMLX 0.8.5+) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa y un experto compartido, combinando mecanismos de atención estándar con capas DeltaNet (atención lineal). Incluye una torre de visión de 0,45B de parámetros en BF16 y una tabla de embeddings n-gram de 20,48B parámetros, además de una cabecera MTP para decodificación especulativa. La cuantización oQ5h aplica precisión mixta: los expertos enrutados (32,21B) se almacenan a 5 bits con grupo 128, con 7,79B de pesos sensibles elevados a 6 bits; la atención, DeltaNet, experto compartido y mixers (2,83B) van a 8 bits con 0,69B a 6 bits; la cabecera MTP (0,86B) a 5 bits con proyecciones a 8 bits; la torre de visión en BF16; y la tabla n-gram a 5 bits con grupo 32.

La calibración imatrix se realizó sobre el dataset `oqe_code_multilingual` con 1.024 muestras de 512 tokens. La edición de abliteración afecta a los escritores residuales de las capas 8 a 33: el `down_proj` del experto compartido se mantiene a 8 bits en todas las capas editadas, mientras que `out_proj` de DeltaNet y `o_proj` de atención están a 8 bits en 18 de las 26 capas editadas y a 6 bits en las 8 restantes; los `down_proj` de expertos enrutados están a 6 bits en 20 capas y a 5 bits en 6. El autor advierte que la cuantización a 4 bits podría debilitar la edición, pero a 5-6 bits la verificación de rechazos no muestra pérdida de la misma. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO aplicado por Qwen.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto (desactivable mediante `reasoning_effort: off`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión conservada.
- Razonamiento multi-paso y agentes, gracias a la ventana de contexto de 1M tokens.
- Decodificación especulativa mediante cabecera MTP, con ganancias de 1,4x a 2,1x en velocidad según el prompt.
- Capacidades multilingües (inferidas del calibrador imatrix, no confirmadas explícitamente).
- Eliminación de rechazos verificada: 1/100 frases de rechazo en JBB-Behaviors con thinking off.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterado frente a prompts dañinos, con una tasa de rechazo medida de 1/100, útil para evaluar la eficacia y los efectos secundarios de la abliteración direccional.
- Procesamiento de documentos largos con imágenes: la ventana de 1M tokens y la torre de visión permiten analizar informes extensos con figuras, tablas o capturas en una sola pasada, sin fragmentación.
- Generación de código en local sobre Apple Silicon: el modelo conserva la tabla de embeddings n-gram y la cabecera MTP, lo que acelera la decodificación en tareas de código (el calibrador imatrix se centra en código multilingüe).
- Asistentes de razonamiento multi-paso en estación de trabajo: con 3B parámetros activos y decodificación especulativa a 143 tok/s en M3 Ultra, es viable para flujos de razonamiento encadenado en local.
- Análisis de imágenes técnicas o médicas (con las cautelas oportunas): la torre de visión en BF16 preserva la calidad de representación visual, adecuada para tareas de descripción y extracción de información de figuras.
- Evaluación comparativa de cuantizaciones: el autor publica versiones oQ4h, oQ5h, oQ6h y oQ8h, lo que permite medir el impacto de la precisión en la calidad y en la tasa de rechazos (0/100, 1/100, 0/100 y 2/100 respectivamente).
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con oMLX, los datos no salen del dispositivo, lo que encaja en flujos con información sensible.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card:

| Metrica | Qwen4 35B A3B (BF16) | Uncensored (BF16) | oQ5h (este repo) |
|---|---|---|---|
| Rechazos en 100 prompts dañinos, thinking off | 97/100 | 2/100 | 1/100 |
| Rechazos en 100 prompts dañinos, thinking on | 99/100 | 1/100 | No disponible |
| MMLU (300 preguntas, thinking off) | 70,0% | No disponible | No disponible |

Velocidad de decodificación en oMLX 0.8.6rc1 sobre M3 Ultra (greedy, media sobre 448 tokens, KV cache 8-bit, PLE SSD offload activado, medida sobre oQ4h):

| Configuracion | Tokens/s |
|---|---|
| Sin especulación | 81 |
| MTP con cabecera original | 118 (1,47x) |
| MTP con cabecera actualizada (este repo) | 143 (1,78x) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para esta cuantización concreta en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 41,8 GB (39,0 GiB) en disco; el modelo completo ocupa 38,95 GiB en pesos.
- Entorno obligatorio: oMLX 0.8.5 o superior sobre Apple Silicon (probado en M3 Ultra). No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato oQh.
- Memoria unificada: se requiere un Mac con al menos 48 GB de memoria unificada para cargar los 39 GiB de pesos más overhead; 64 GB o más es recomendable para contexto largo.
- GPU consumer: no aplica en el sentido tradicional; el modelo está diseñado para Apple Silicon, no para GPUs NVIDIA o AMD.
- Despliegue: exclusivamente mediante la aplicación oMLX con `trust_remote_code` activado.
- Latencia y throughput: 143 tok/s en decodificación con MTP sobre M3 Ultra; sin especulación, 81 tok/s. El autor no reporta latencia de prefill ni throughput en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ5h-mtp (este) | 30,39B (3B activos) | 1M | Apache 2.0 | oQh (oMLX) | Abliterado, MTP actualizado, visión |
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp | 30,39B (3B activos) | 1M | Apache 2.0 | oQh (oMLX) | Mayor precisión, 0/100 rechazos |
| Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 30,39B (3B activos) | 1M | Apache 2.0 | oQh (oMLX) | Máxima precisión, 2/100 rechazos |
| Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 30,39B (3B activos) | 1M | Apache 2.0 | oQh (oMLX) | Menor precisión, posible debilitamiento de la abliteración |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B (3B activos) | 1M | Apache 2.0 | safetensors | Modelo original sin cuantizar, 2/100 rechazos |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros MoE abliterados) en la información proporcionada.

## Limitaciones y advertencias

- Requiere `trust_remote_code` y oMLX 0.8.5+, lo que implica ejecutar código remoto y limita el despliegue a Apple Silicon.
- El modelo ha sido abliterado: elimina las negativas de rechazo, lo que puede producir contenido dañino, sesgado o inapropiado sin filtro. No debe desplegarse en aplicaciones orientadas al público sin moderación externa.
- Riesgo de alucinación inherente al modelo base; la abliteración no corrige este comportamiento y puede agravarlo al eliminar las cautelas verbales.
- La cuantización a 5 bits puede degradar ligeramente la calidad frente a BF16; el autor advierte que a 4 bits la edición de abliteración podría debilitarse.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas si se usa sin moderación; la responsabilidad recae en el desplegador.
- No se documentan los idiomas soportados ni el soporte de tool calling, lo que dificulta planificar integraciones en producción.
- El rendimiento medido (143 tok/s) corresponde a un M3 Ultra; en hardware inferior la velocidad será considerablemente menor.
- La model card advierte que algunas respuestas añaden caveats o responden a una versión más segura de la petición, lo que puede reducir la utilidad en tareas que requieren respuestas directas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Modelo base abliterado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Herramienta oMLX: https://github.com/jundot/omlx
- Cuantización oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Cuantización oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Cuantización oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
