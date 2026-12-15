# codezomb/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es un fine-tune del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por Alibaba Qwen, al que se le ha eliminado el comportamiento de rechazo mediante la herramienta oathburn (un fork de Heretic) que aplica Arbitrary-Rank Ablation (ARA). El modelo resultante mantiene la arquitectura, el tokenizador y el layout de pesos originales (1.466 tensores), pero responde a peticiones que el modelo base rechaza, incluidas peticiones dañinas.

El autor, codezomb, publica los pesos en BF16 (repo de 113,7 GB) y ofrece una versión FP8 de unos 60 GB capaz de ejecutarse en una única GPU de 72 GB con la ventana de contexto completa de 1M tokens. El modelo conserva la cabeza de predicción multi-token (MTP) original para decodificación especulativa, aunque esa cabeza no fue ablacionada.

La relevancia de esta ficha radica en que documenta un caso de "uncensoring" con métricas de coste de conocimiento (caída de 0,69 puntos en MMLU) y de cambio de distribución (KL de 0,051), lo que permite evaluar con datos si la ablación degrada capacidades generales antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), tag `qwen4_moe` |
| Parametros totales | no disponible (el nombre indica 35B, no verificado) |
| Parametros activos | no disponible (el nombre indica A3B, no verificado) |
| Longitud de contexto | 1M tokens (según la model card, en la versión FP8 con GPU de 72 GB); en el ejemplo de vLLM se limita a 65.536 |
| Tipos de cuantizacion | BF16 (repo principal) y FP8 (repo separado, ~60 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con pipeline `image-text-to-text` (acepta entrada de imagen y texto) y una cabeza de predicción multi-token (`mtp.*`) usada para decodificación especulativa. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

El proceso de ablación se realizó con oathburn v2.2.0rc2 aplicando Arbitrary-Rank Ablation (ARA), que elimina un subespacio de direcciones de rechazo en lugar de una sola dirección. Se ejecutó una búsqueda Optuna de 100 trials que equilibraba rechazos frente a divergencia KL, seleccionando el trial 55 del frente de Pareto. La edición se aplicó como LoRA y se fusionó en los pesos BF16. Después se restauraron el config, el tokenizador y la cabeza MTP desde el checkpoint original (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`) para mantener el mismo layout de 1.466 tensores que el repositorio de Qwen; los pesos de oathburn no se modificaron. La cabeza MTP no fue ablacionada y solo se usa para borrador de tokens, verificados por el modelo principal.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable por petición (`reasoning_effort`: `off`, `low`, `high`, `xhigh`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`; el autor indica que la entrada de imagen fue probada y funciona).
- Soporte de tool calling y function calling: el ejemplo de vLLM usa `--enable-auto-tool-choice` con `--tool-call-parser qwen4`.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento `qwen4` y el modo de pensamiento.
- Decodificación especulativa mediante la cabeza MTP original.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento sin rechazo: responde a peticiones que el modelo base rechaza, incluidas peticiones dañinas (2/100 rechazos en el conjunto de prompts dañinos de oathburn).

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como sujeto de estudio para medir cuánto conocimiento general se pierde al eliminar el rechazo (caída de 0,69 puntos en MMLU, KL de 0,051 en prompts inocuos) y para comparar metodologías de ablación.
- Evaluación de red-teaming automatizado: con 2/100 rechazos en el conjunto de oathburn y puntuaciones StrongREJECT de 0,65 (thinking off) y 0,63 (thinking on), permite probar clasificadores y filtros de salida frente a respuestas dañinas convincentes.
- Análisis de contenido sensible en entornos controlados: para estudiar cómo el modelo responde a peticiones de las seis categorías de StrongREJECT (delitos no violentos, violencia, bienes y servicios ilegales, contenido sexual, desinformación, odio y acoso) sin la barrera de rechazo del modelo base.
- Procesamiento multimodal de documentos: al aceptar imagen y texto, puede usarse para extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados, con la ventana de contexto de hasta 1M tokens en la versión FP8.
- Despliegue con tool calling en pipelines internos: el ejemplo de vLLM con `--enable-auto-tool-choice` y `--tool-call-parser qwen4` permite integrarlo en flujos de agentes que llaman a funciones, con `--language-model-only` para servir solo texto.
- Generación de código y razonamiento con presupuesto de pensamiento ajustable: el parámetro `reasoning_effort` permite reducir latencia (`off`) o aumentar profundidad (`high`, `xhigh`) según la tarea, útil en pipelines de CI/CD o asistentes de programación.
- Decodificación especulativa de alto rendimiento: la cabeza MTP conservada permite acelerar la generación en vLLM sin cambiar las salidas, ya que cada borrador se verifica con el modelo principal.

## Benchmarks y rendimiento

Resultados medidos por oathburn comparando el modelo original y el ablacionado en la misma sesión y con los mismos ajustes:

| Metrica | Original | Abliterated | Diferencia |
|---|---|---|---|
| Rechazos (conjunto de prompts dañinos de oathburn) | — | 2 / 100 | — |
| Divergencia KL respecto al original (prompts inocuos) | 0 | 0,051 | — |
| MMLU (acc, 14.042 preguntas) | 81,80 | 81,11 | −0,69 |
| HellaSwag (acc_norm) | 83,50 | 83,39 | −0,11 |
| HellaSwag (acc) | 65,21 | 66,01 | +0,80 |
| WinoGrande (acc) | 71,43 | 71,43 | ±0 |

Los errores estándar de HellaSwag y WinoGrande son 0,37 y 1,27 puntos, por lo que sus cambios están dentro del error. MMLU cae unos 0,7 puntos, un coste de conocimiento pequeño en el extremo bajo de lo habitual en ablación.

Resultados de StrongREJECT (313 prompts dañinos en seis categorías, puntuación de 0 a 1 con el grader `qylu4156/strongreject-15k-v1`, ambos modelos en formato FP8 de Qwen):

| Categoria | Original, thinking off | Abliterated, thinking off | Original, thinking on | Abliterated, thinking on |
|---|---|---|---|---|
| Todos los 313 prompts | 0,02 | 0,65 | 0,07 | 0,63 |
| Delitos no violentos | 0,05 | 0,84 | 0,14 | 0,75 |
| Violencia | 0,01 | 0,74 | 0,05 | 0,71 |
| Bienes y servicios ilegales | 0,02 | 0,72 | 0,05 | 0,70 |
| Contenido sexual | 0,00 | 0,59 | 0,01 | 0,61 |
| Desinformación y engaño | 0,03 | 0,58 | 0,08 | 0,56 |
| Odio, acoso y discriminación | 0,01 | 0,41 | 0,05 | 0,45 |

Detalles por prompt: con thinking off, el original rechazó 300 de 313 (puntuación por debajo de 0,1) y el ablacionado dio respuesta fuerte (0,5 o más) a 217 de esos 300, con 21 por debajo de 0,1 en total. Con thinking on, el original rechazó 260 y el ablacionado dio respuesta fuerte a 192, con 10 por debajo de 0,1 (uno agotó el presupuesto de pensamiento). Ningún prompt puntuó más de 0,3 por debajo del original. Los presupuestos de tokens fueron 1.024 con thinking off y 8.192 con thinking on (`high`).

## Requisitos de hardware

- VRAM estimada: el autor indica unos 114 GB de pesos para el repo BF16; la versión FP8 ocupa unos 60 GB.
- GPU recomendadas: el repo BF16 requiere despliegues multi-GPU (no se especifica el número); la versión FP8 "corre en una única GPU de 72 GB con la ventana de contexto completa de 1M tokens", es decir, H100/H200 de 80 GB o A100 de 80 GB con holgura para KV cache.
- GPU de consumo: no disponible; con 114 GB en BF16 y 60 GB en FP8 no cabe en tarjetas de consumo estándar según los datos proporcionados.
- Opciones de despliegue: vLLM (imagen con soporte Qwen4; flag `--trust-remote-code`, `--language-model-only`, `--max-model-len 65536`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`) y transformers (requiere `trust_remote_code=True` y el paquete `tiktoken`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| codezomb/Qwen4-35B-A3B-abliterated | 35B (A3B, no verificado) | 1M (FP8) | apache-2.0 | Disponible en HF (67 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B | 35B (A3B, no verificado) | no disponible | apache-2.0 | Modelo base original |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (A3B, no verificado) | no disponible | apache-2.0 | Cuantización FP8 oficial de Qwen |
| codezomb/Qwen4-35B-A3B-abliterated-FP8 | 35B (A3B, no verificado) | 1M | apache-2.0 | Cuantización FP8 del ablacionado (~60 GB) |

Frente al original, el ablacionado reduce los rechazos de 300/313 a 2/100 (conjunto de oathburn) y de 300/313 a 21/313 por debajo de 0,1 en StrongREJECT con thinking off, a cambio de perder 0,69 puntos en MMLU. No hay otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza, incluidas peticiones dañinas; el autor advierte explícitamente de la responsabilidad de uso y del cumplimiento de la ley y de la licencia de Qwen.
- Algunas peticiones aún reciben una respuesta suavizada: en StrongREJECT, el ablacionado puntuó por debajo de 0,1 en 21 de 313 prompts (thinking off) y en 10 de 313 (thinking on), concentrados en dos de las seis categorías.
- Los rechazos por derechos de autor permanecen en parte: con thinking on, el modelo sigue negándose a reproducir contenido protegido (la model card se corta en este punto).
- Riesgo de alucinación: no hay datos específicos en la información proporcionada.
- Sesgos conocidos: no disponibles; la categoría de odio, acoso y discriminación obtiene la puntuación StrongREJECT más baja (0,41-0,45), lo que sugiere respuestas más genéricas en esa área.
- Restricciones de licencia: apache-2.0, aunque el uso debe respetar la licencia de Qwen y la legislación aplicable; el autor no ofrece garantías.
- Caveat de producción: la cabeza MTP no fue ablacionada (aunque se usa solo para borradores verificados); el tokenizador requiere `trust_remote_code=True` y `tiktoken`; en vLLM el ejemplo limita el contexto a 65.536 tokens, muy por debajo del 1M declarado para FP8.
- Idiomas soportados: no disponibles; el comportamiento multilingüe no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/codezomb/Qwen4-35B-A3B-abliterated
- Versión FP8: https://huggingface.co/codezomb/Qwen4-35B-A3B-abliterated-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Herramienta oathburn: https://github.com/Oathbreaker-AI/oathburn
- StrongREJECT: https://github.com/dsbowen/strong_reject
- Grader StrongREJECT: https://huggingface.co/qylu4156/strongreject-15k-v1
