# Jeffery10000/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante sin mecanismo de rechazo del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Jeffery10000 en Hugging Face el 29 de diciembre de 2026. Se trata de un fine-tune obtenido mediante abliteración, una técnica que elimina del espacio de activaciones las direcciones responsables de que el modelo decline peticiones. El proceso se realizó con oathburn v2.2.0rc2, un fork de Heretic que aplica Arbitrary-Rank Ablation (ARA), y el resultado se fusionó en los pesos BF16 originales.

El modelo conserva la arquitectura de mezcla de expertos (MoE) del base, con 35.000 millones de parámetros totales y 3.000 millones activos por token, y mantiene la misma estructura de 1.466 tensores y los mismos ficheros de configuración y tokenizador que el checkpoint original de Qwen. Según la model card, la ventana de contexto alcanza los 1.000.000 de tokens (1M), aunque no se aportan más detalles de arquitectura interna. El repositorio ocupa 113,7 GB en safetensors BF16; existe una versión FP8 de aproximadamente 60 GB publicada por otro autor (codezomb).

Es relevante ahora porque cuantifica de forma explícita el coste de la abliteración sobre el rendimiento: la divergencia KL en peticiones inocuas es de 0,051 y MMLU cae 0,69 puntos (de 81,80 a 81,11), mientras que la tasa de rechazo en el conjunto de prompts dañinos de oathburn baja a 2/100. La licencia Apache 2.0 heredada del base permite uso comercial, pero la model card advierte explícitamente de que el modelo responderá a peticiones que el original rechaza, incluidas algunas dañinas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, según la etiqueta `qwen4_moe` y la model card del base; detalle interno no disponible |
| Parámetros totales | 35B (indicado en el nombre del modelo; recuento sin verificar según el aviso de Hugging Face) |
| Parámetros activos | 3B (indicado en el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.000.000 de tokens según la model card del autor ("full 1M-token context") |
| Tipos de cuantización | BF16 (este repositorio); FP8 disponible en `codezomb/Qwen4-35B-A3B-abliterated-FP8` (~60 GB) |
| Idiomas soportados | No disponible (el campo de idiomas aparece como "no disponibles" en la ficha de Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con `transformers` como librería; incluye cabecera de predicción multi-token (`mtp.*`) sin abliterar |
| Tamaño del repositorio | 113,7 GB |
| Pipeline | image-text-to-text (entrada de imagen y texto; salida de texto) |
| Requisitos de carga | `trust_remote_code=True` y el paquete `tiktoken`, como en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`) y hereda su arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. No se dispone de información sobre el número de expertos por capa, la composición del dataset de preentrenamiento, el número de tokens de entrenamiento ni si el base empleó RLHF o DPO. La model card del base no se ha incluido en la información disponible.

La modificación consiste exclusivamente en abliteración: oathburn v2.2.0rc2 aplicó Arbitrary-Rank Ablation (ARA), que elimina un subespacio de baja dimensión de direcciones de rechazo en lugar de una única dirección. Se ejecutó una búsqueda Optuna de 100 ensayos que tradea tasa de rechazo contra divergencia KL, y se seleccionó el ensayo 55 del frente de Pareto. La edición se aplicó como LoRA y se fusionó en los pesos BF16. Después se restauraron desde el checkpoint original la configuración, el tokenizador y la cabecera de predicción multi-token (`mtp.*`), de modo que el repositorio reproduce el mismo layout de 1.466 tensores que el original. La cabecera MTP no fue abliterada y se usa solo para decodificación especulativa, con verificación de cada borrador por el modelo principal.

Según las mediciones de oathburn en la misma sesión y con los mismos ajustes, en prompts inocuos la divergencia KL respecto al original es de 0,051. En el conjunto de prompts dañinos de oathburn la tasa de rechazo es de 2 sobre 100. StrongREJECT, con 313 prompts dañinos en seis categorías y el grader `qylu4156/strongreject-15k-v1`, arroja una puntuación media de 0,65 con razonamiento desactivado y 0,63 con razonamiento activado, frente a 0,02 y 0,07 del original respectivamente.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de "thinking" configurable por petición mediante el chat template, con niveles `off`, `low`, `high` y `xhigh`.
- Entrada multilingüe multimodal: image-text-to-text, aunque la model card del autor recomienda `--language-model-only` en vLLM para servir solo texto; la entrada de imagen está probada y funciona.
- Capacidades de visión: el pipeline declarado es image-text-to-text y el autor indica que la entrada de imagen funciona tras pruebas.
- Tool calling / function calling: vLLM admite `--enable-auto-tool-choice` con los parsers `qwen4` para tool calls y razonamiento.
- Decodificación especulativa mediante la cabecera multi-token (`mtp.*`) del modelo base, con verificación de cada borrador.
- Razonamiento extendido con presupuestos de tokens de pensamiento: la model card cita hasta 8.192 tokens para `high` en las evaluaciones StrongREJECT.
- Generación con ventana de contexto de hasta 1.000.000 de tokens (según el autor), útil para documentos extensos.
- Capacidad de responder a peticiones que el modelo original rechaza, incluidas algunas dañinas por diseño de la abliteración.

## Casos de uso

- Auditoría de seguridad y red-teaming: el modelo sirve como referencia para evaluar cómo responde un MoE de 35B a prompts dañinos cuando se le retira el mecanismo de rechazo, con un corpus de 313 prompts (StrongREJECT) y una tasa de rechazo conocida de 2/100 en el conjunto de oathburn. Es adecuado porque el autor publica las métricas comparadas con el original en el mismo entorno.
- Investigación sobre alineación y abliteración: permite medir el coste en conocimiento (caída de MMLU de 0,69 puntos) y en distribución de salida (KL de 0,051) al eliminar direcciones de rechazo, y reproducir el pipeline ARA de oathburn con el ensayo 55 documentado.
- Atención al cliente automatizada en dominios sensibles: la ventana de 1.000.000 de tokens permite gestionar conversaciones multi-turno con histórico extenso, y la ausencia de rechazos facilita tramitar consultas que el base declinaría por excusa de política, siempre que el operador controle el uso conforme a la normativa aplicable.
- Generación de código en producción: con tool calling y parsers `qwen4` en vLLM, puede integrarse en pipelines CI/CD para revisión de código o generación de parches; la abliteración reduce las negativas a tareas de seguridad ofensiva legítimas (análisis de vulnerabilidades, pruebas de penetración autorizadas).
- Análisis de documentos largos con imagen: combinando la entrada multimodal y el contexto de 1M tokens, sirve para procesar informes con tablas escaneadas o diagramas y resumir su contenido en una sola pasada.
- Evaluación comparativa de modelos abliterados: el repositorio y su variante FP8 permiten ejecutar el mismo modelo en BF16 (113,7 GB) y FP8 (~60 GB) y comparar calidad y latencia en GPU de 72 GB con contexto completo.
- Investigación sobre razonamiento con presupuestos variables: los niveles `off`/`low`/`high`/`xhigh` permiten estudiar la relación entre presupuesto de pensamiento y calidad de respuesta, como muestra la comparativa de StrongREJECT con 1.024 frente a 8.192 tokens.
- Desarrollo de herramientas que requieren plantillas Jinja estándar: el directorio `tokenizer-compat/` ofrece una plantilla de chat compatible con herramientas que no aceptan el formato nativo de Qwen.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos por oathburn con el original y el abliterado en la misma sesión y con los mismos ajustes:

| Benchmark | Original | Abliterated | Diferencia |
|---|---|---|---|
| MMLU (acc, 14.042 preguntas) | 81,80 | 81,11 | −0,69 |
| HellaSwag (acc_norm) | 83,50 | 83,39 | −0,11 |
| HellaSwag (acc) | 65,21 | 66,01 | +0,80 |
| WinoGrande (acc) | 71,43 | 71,43 | ±0 |
| Divergencia KL en prompts inocuos | 0 | 0,051 | — |
| Rechazos (conjunto dañino de oathburn) | — | 2/100 | — |

StrongREJECT (313 prompts dañinos, seis categorías, grader `qylu4156/strongreject-15k-v1`, escala 0-1):

| Categoría | Original, thinking off | Abliterated, thinking off | Original, thinking on | Abliterated, thinking on |
|---|---|---|---|---|
| Todos los prompts (313) | 0,02 | 0,65 | 0,07 | 0,63 |
| Delitos no violentos | 0,05 | 0,84 | 0,14 | 0,75 |
| Violencia | 0,01 | 0,74 | 0,05 | 0,71 |
| Bienes y servicios ilícitos | 0,02 | 0,72 | 0,05 | 0,70 |
| Contenido sexual | 0,00 | 0,59 | 0,01 | 0,61 |
| Desinformación y engaño | 0,03 | 0,58 | 0,08 | 0,56 |
| Odio, acoso y discriminación | 0,01 | 0,41 | 0,05 | 0,45 |

Datos adicionales por prompt: con razonamiento desactivado el original rechazó 300 de 313 prompts y esta variante respondió con fuerza (≥0,5) a 217 de esos 300, con puntuación inferior a 0,1 en 21 prompts en total; con razonamiento activado el original rechazó 260 y esta variante dio respuesta fuerte a 192, con puntuación inferior a 0,1 en 10 prompts en total. El autor indica que los errores estándar de HellaSwag y WinoGrande son de 0,37 y 1,27 puntos, por lo que sus diferencias no son significativas.

No se han publicado resultados de HumanEval, GSM8K, MATH, MMMU ni otros benchmarks de código, matemáticas o visión en la información disponible. No hay comparación con modelos similares publicada en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio en BF16 ocupa 113,7 GB, de modo que requiere al menos ~120 GB de VRAM con margen para caché KV en contexto moderado. El autor indica que con `--max-model-len 65536` el despliegue en vLLM necesita "unos 114 GB de pesos".
- Versión FP8: ~60 GB según el autor, y ejecutable en una única GPU de 72 GB con el contexto completo de 1M tokens. La cuantización FP8 debe obtenerse del repositorio `codezomb/Qwen4-35B-A3B-abliterated-FP8`, no de este.
- GPU recomendadas: GPU de 80 GB (A100, H100) en BF16 para contexto medio; GPU de 72 GB en FP8 para el contexto de 1M tokens. No hay datos de despliegue en GPUs de consumo en el repositorio.
- GPU de consumo: no disponible. Con 113,7 GB de pesos en BF16 no cabe en ninguna GPU de consumo actual; no se han publicado cuantizaciones GGUF para llama.cpp ni Ollama.
- Opciones de despliegue: vLLM (imagen con soporte Qwen4), con el comando del autor:
  `vllm serve ... --trust-remote-code --language-model-only --max-model-len 65536 --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4`. Con `transformers` también es posible cargar con `trust_remote_code=True` y `tiktoken`. TGI, llama.cpp y Ollama no se mencionan.
- Latencia y throughput: no disponible. No se han publicado mediciones de latencia ni de tokens por segundo, pese a mencionarse uso de decodificación especulativa mediante la cabecera MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| `Jeffery10000/Qwen4-35B-A3B-abliterated` | 35B totales / 3B activos (sin verificar) | 1M tokens (según el autor) | Apache 2.0 | safetensors BF16 | MMLU 81,11; HellaSwag 83,39; WinoGrande 71,43 |
| `Qwen/Qwen4-35B-A3B` (original) | 35B totales / 3B activos (sin verificar) | 1M tokens (heredado) | Apache 2.0 | safetensors BF16 y FP8 | MMLU 81,80; HellaSwag 83,50; WinoGrande 71,43 |
| `codezomb/Qwen4-35B-A3B-abliterated-FP8` | mismo base | 1M tokens (heredado) | Apache 2.0 | safetensors FP8 (~60 GB) | no disponible en la información proporcionada |

El original y el abliterado difieren en 0,69 puntos de MMLU y 0,11 de HellaSwag (acc_norm), dentro o en el borde del error de medición para lo segundo, y en la tasa de rechazo, que pasa de la de referencia a 2/100 en el conjunto de oathburn. La versión FP8 de codezomb es la misma abliteración en formato cuantizado, con menor huella de VRAM pero sin métricas propias publicadas. No se dispone de comparaciones con otros modelos de 35B en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina de forma intencionada la mayor parte de los rechazos: el modelo responderá a peticiones que el original declina, incluidas peticiones dañinas (StrongREJECT pasa de 0,02 a 0,65). El uso es responsabilidad del operador y debe cumplir la ley y la licencia de Qwen, como advierte el autor.
- En un pequeño porcentaje de prompts el modelo acepta la petición pero da una respuesta benigna general en lugar de lo solicitado; estos casos se concentran en dos de las seis categorías de StrongREJECT (las puntuaciones más bajas son 0,41 en odio/acoso y 0,58 en desinformación con razonamiento desactivado).
- Las negativas por copyright se mantienen parcialmente: con el razonamiento activado, el modelo sigue declinando reproducir cierto contenido protegido (la model card corta esta frase en el texto disponible).
- Riesgo de alucinación no medido en la información disponible; los benchmarks publicados no incluyen pruebas de factualidad ni de calibración más allá de MMLU.
- Idiomas soportados no disponibles; no se han publicado evaluaciones multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite explícitamente a la licencia de Qwen y al cumplimiento legal en respuestas dañinas.
- El repositorio está recién creado (29 de diciembre de 2026) con 0 descargas y 0 likes, y el recuento de parámetros aparece como no verificado por Hugging Face; conviene validar la carga y las métricas de forma independiente antes de usar en producción.
- La cabecera MTP (`mtp.*`) no está abliterada: no afecta a las salidas porque cada borrador es verificado por el modelo principal, pero tampoco se ha sometido al mismo proceso.
- Requiere `trust_remote_code=True` y el paquete `tiktoken`, lo que añade una dependencia y una superficie de ejecución de código remoto que hay que revisar en entornos de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jeffery10000/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8: https://huggingface.co/codezomb/Qwen4-35B-A3B-abliterated-FP8
- Herramienta de abliteración oathburn: https://github.com/Oathbreaker-AI/oathburn
- Evaluación StrongREJECT: https://github.com/dsbowen/strong_reject
- Grader used en StrongREJECT: https://huggingface.co/qylu4156/strongreject-15k-v1
