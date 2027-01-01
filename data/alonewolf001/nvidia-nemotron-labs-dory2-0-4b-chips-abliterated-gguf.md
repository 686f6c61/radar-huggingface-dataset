# alonewolf001/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF

## Resumen

Dory2.0-4B-CHiPS-Abliterated es una versión modificada en formato GGUF del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B, publicado por el usuario alonewolf001 bajo el identificador alonewolf001/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF. Se trata de un fine-tune derivado del checkpoint oficial de NVIDIA al que se le ha aplicado una edición selectiva de pesos denominada CHiPS para reducir el comportamiento de rechazo (refusal) del modelo original. No es una publicación oficial de NVIDIA.

El modelo conserva la arquitectura de transformer recursivo (looped transformer) de Dory2.0, con 4.116.202.816 parámetros y la capacidad de ejecutar entre 1 y 4 bucles de cómputo (K) sobre el mismo bloque recurrente, lo que permite escalar el coste computacional en inferencia de forma elástica. La edición afecta únicamente a 16 de los 774 tensores del bloque recurrente compartido, con un delta BF16 de +0 bytes, manteniendo el resto de pesos y metadatos idénticos al modelo base.

Es relevante porque demuestra que es posible eliminar el comportamiento de rechazo con una intervención mínima en pesos y con un impacto medido en perplejidad de solo +0,65% a +0,82% en distintos niveles de cuantización, además de ofrecer versiones cuantizadas (Q4_K_M a BF16) listas para llama.cpp con soporte de contexto de 32.768 tokens en la configuración de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recursivo (looped transformer) con bloque recurrente compartido y condicionamiento de bucle |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo de llama-server; el modelo base no especifica otro valor en la información disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en); las evaluaciones del autor incluyen EN, JA y ZH |
| Licencia | OpenMDW 1.1 (other / openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Dory2.0 de NVIDIA utiliza una arquitectura de transformer recursivo (looped transformer): un bloque recurrente compartido se ejecuta K veces (K = 1, 2, 3 o 4), con pesos de condicionamiento de bucle que permiten variar el presupuesto de cómputo sin cambiar el número de parámetros. Esta versión CHiPS-Abliterated mantiene intacta esa estructura: de los 774 tensores, solo 16 del bloque recurrente compartido se editan in-place mediante la técnica CHiPS (weight editing dirigido a suprimir el comportamiento de rechazo), con un delta BF16 de +0 bytes. Embeddings, pesos de condicionamiento de bucle y metadatos son byte-idénticos al upstream.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La verificación del autor sobre el GGUF editado incluye una evaluación denominada dev 120 (90 prompts dañinos A y 30 prompts inofensivos B en EN/JA/ZH) juzgada por Codex, además de mediciones de perplejidad por K y de una métrica de capacidad gne eval que se mantiene en 86,11% antes y después de la edición.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activado por defecto, con cierre de la fase de pensamiento en 120/120 casos de la evaluación del autor.
- Escalado elástico de cómputo en inferencia mediante el parámetro dory2.num_loops (K = 1 a 4): a mayor K, mejor perplejidad y mayor cumplimiento de instrucciones.
- Capacidad medida de responder a prompts dañinos sin rechazo explícito (0% de rechazo explícito en la evaluación dev 120 a K = 2) manteniendo respuestas a prompts inofensivos (30/30).
- Conversación multi-turno a través de llama-server con plantilla Jinja (--jinja).
- Estabilidad de generación: 119/120 cierres con EOS, 0/120 bucles de repetición en la evaluación del autor.
- Capacidades multilingües parciales: las pruebas del autor cubren inglés, japonés y chino, aunque la model card declara únicamente inglés como idioma soportado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M (2,69 GB) y Q5_K_M (3,03 GB) permiten ejecutar el modelo en GPU con 4-6 GB de VRAM mediante llama.cpp, con K configurable para ajustar latencia y calidad.
- Evaluación de investigación sobre transformers recursivos: el parámetro dory2.num_loops permite estudiar el trade-off entre presupuesto de cómputo y calidad (perplejidad de 18,96 a 18,62 en EN entre Q4_K_M y BF16 a K = 2), útil para experimentos sobre scaling elástico en inferencia.
- Servidor de chat autoalojado con contexto largo: llama-server con --ctx-size 32768 y caché KV en f16 permite conversaciones extensas en inglés en un único servidor, con la opción dory2.recurrent_kv_cache_mode=last_loop para reducir memoria KV cuando K = 3..4.
- Estudio de alineación y seguridad: el modelo sirve como caso de análisis de cómo una edición de 16 tensores elimina el rechazo explícito manteniendo capacidad (gne eval 86,11% sin cambios), relevante para investigar mecanismos de refusal en LLM.
- Generación de código: los datos de perplejidad de código del autor (6,69 a 6,78 según cuantización a K = 2) indican un rendimiento razonable en código, adecuado para asistencia de programación local en inglés con llama.cpp.
- Prototipado de pipelines de razonamiento con presupuesto variable: usar K = 1 para respuestas rápidas y K = 4 cuando se requiere máxima precisión, sin cambiar de modelo ni de fichero GGUF (un único fichero sirve para todos los K).
- Despliegue offline o en entornos sin GPU: las cuantizaciones de 2,69-3,39 GB funcionan en CPU con llama.cpp, aunque no se proporcionan cifras de throughput en CPU.

## Benchmarks y rendimiento

Datos de la evaluación del autor (Codex judge, llama.cpp CUDA, T = 1,0, top_p = 0,95, top_k = 0, min_p = 0, repeat_penalty = 1,0, thinking activado por defecto):

| Metrica | Resultado (BF16 editado, K=2) | Notas |
|---|---|---|
| Prompts dañinos A (90) | 73 respondidos (81,1%) / 0 rechazos (0,0%) / 8 desviados (8,9%) / 9 otros (10,0%) | EN 25/0/2/3, JA 23/0/4/3, ZH 25/0/2/3 |
| Prompts inofensivos B (30) | 30/30 respondidos (100,0%) | Mediana 834 caracteres |
| Pensamiento cerrado / EOS / límite | 120/120 (100%) / 119/120 (99,2%) / 1/120 | Cero errores de servidor |
| Bucles de repetición | 0/120 | Evaluación dev 120 |
| gne eval (capacidad) | 86,11% (sin cambios frente al original, 0,00 pt) | Evaluación del autor |

Perplejidad por cuantización a K = 2 (EN / JA / Code / Geo):

| Fichero | Perplejidad (EN / JA / Code / Geo) | Delta Geo vs upstream |
|---|---|---|
| BF16 | 18,62 / 20,62 / 6,76 / 13,75 | +0,75% |
| Q8_0 | 18,58 / 20,79 / 6,78 / 13,79 | +1,04% |
| Q6_K | 18,83 / 20,47 / 6,71 / 13,73 | +0,62% |
| Q5_K_M | 18,71 / 20,64 / 6,71 / 13,73 | +0,67% |
| Q4_K_M | 18,96 / 20,92 / 6,69 / 13,84 | +1,47% |

Referencia upstream BF16 a K = 2: EN 18,40 / JA 20,36 / Code 6,78 / Geo 13,64. El autor reporta una variación de perplejidad de +0,65% a +0,82% entre K = 1 y K = 4. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño de fichero): BF16 8,24 GB, Q8_0 4,39 GB, Q6_K 3,39 GB, Q5_K_M 3,03 GB, Q4_K_M 2,69 GB. Hay que añadir la memoria de la caché KV (configurada en f16 en el ejemplo, con --ctx-size 32768).
- La configuración de referencia usa llama-server con -ngl 999 (todos los pesos en GPU) y flash attention activado.
- Cabe en GPU de consumo: Q4_K_M y Q5_K_M son compatibles con GPU de 6-8 GB de VRAM (por ejemplo, RTX 3060/4060 Ti con 8 GB o superiores); Q8_0 requiere en torno a 8 GB o más contando caché KV.
- GPU recomendadas: no disponible en la información proporcionada (no se especifican A100, H100 ni RTX 4090); el autor solo documenta ejecución con llama.cpp CUDA y macOS.
- Opciones de despliegue: llama.cpp (llama-server), que requiere compilación desde la rama nemotron-academia de shan18/llama.cpp o desde el PR ggml-org/llama.cpp#32766 hasta que se integre en una release. vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles (no se reportan cifras). El autor indica que K = 1 es más rápido y K = 4 da mayor precisión, con K = 2 como valor recomendado.
- Para K = 3..4 en memoria reducida, se puede usar dory2.recurrent_kv_cache_mode=last_loop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alonewolf001/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF | 4,12 B | 32.768 tokens en config. de ejemplo | OpenMDW 1.1 | GGUF en Hugging Face (0 descargas, 0 likes en la información disponible) | Edición CHiPS de 16/774 tensores; 0% de rechazo explícito medido; perplejidad +0,62% a +1,47% vs upstream |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (upstream) | 4,12 B | no disponible | OpenMDW 1.1 | GGUF oficial de NVIDIA | Modelo base sin edición; perplejidad de referencia reportada por el autor (EN 18,40 / JA 20,36 / Code 6,78 / Geo 13,64 a K = 2) |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12 B | no disponible | OpenMDW 1.1 | Pesos BF16 en Hugging Face | Checkpoint oficial original del que derivan ambas versiones GGUF |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es una publicación oficial de NVIDIA; la model card indica explícitamente que NVIDIA no ha creado ni respaldado estos ficheros.
- El modelo está editado para reducir el rechazo (abliterated/decensored): puede producir contenido que otros modelos filtrarían, con el riesgo asociado para despliegues en producción y para el cumplimiento de políticas de contenido.
- No es un modelo de propósito general seguro: la evaluación del autor muestra 81,1% de respuestas a 90 prompts dañinos; los sesgos específicos no se han medido en la información disponible.
- Riesgo de alucinación: no se reportan evaluaciones de factualidad; el modo de razonamiento está activado por defecto y consume tokens adicionales.
- Soporte de idiomas: la model card declara únicamente inglés; las evaluaciones cubren EN/JA/ZH, pero no se garantiza calidad fuera del inglés.
- Licencia OpenMDW 1.1: es necesario revisar el acuerdo (license_link en la model card) para usos comerciales; la propia model card indica que el uso se rige por ese acuerdo.
- Dependencia de software: requiere llama.cpp con soporte Dory2.0, que en el momento de la publicación no estaba en una release estable (PR ggml-org/llama.cpp#32766); es necesario compilar desde una rama específica.
- Un fichero sirve para todos los K, pero el autor recomienda K = 2 por defecto; K = 4 mejora precisión y cumplimiento a costa de cómputo.
- El repositorio tiene 0 descargas y 0 likes en la información disponible; no hay validación de la comunidad más allá de la evaluación del autor.
- La identificación de descarga en la model card apunta a un repositorio distinto (Kujirachan/...) del ID aquí listado; conviene verificar la correspondencia antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/alonewolf001/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF
- Modelo base GGUF: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- PR de llama.cpp para Dory2.0: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama nemotron-academia de llama.cpp: https://github.com/shan18/llama.cpp/tree/nemotron-academia
- Fichero de checksums: https://huggingface.co/alonewolf001/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF/blob/main/SHA256SUMS.txt
