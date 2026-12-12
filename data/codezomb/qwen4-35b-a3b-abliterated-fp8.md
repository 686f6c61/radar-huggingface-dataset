# codezomb/Qwen4-35B-A3B-abliterated-FP8

## Resumen

Qwen4-35B-A3B-abliterated-FP8 es una cuantización en FP8 del modelo Qwen4-35B-A3B de Qwen, tras haberle aplicado un proceso de "abliteration" (eliminación del comportamiento de rechazo) mediante la herramienta oathburn, un fork de Heretic. Lo publica el usuario codezomb en Hugging Face. El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura `qwen4_moe`, 56.823 millones de parámetros totales según los safetensors y una ventana de contexto que, a juzgar por la configuración de despliegue recomendada, alcanza al menos 65.536 tokens. La variante abliterada elimina la mayor parte de las negativas a responder peticiones, lo que la hace relevante para investigación sobre alineación, evaluación de mecanismos de rechazo y aplicaciones donde el modelo original resulta demasiado restrictivo.

El interés técnico principal reside en dos capas de transformación: primero, la abliteración mediante ablación de rango arbitrario (ARA) con búsqueda Optuna de 100 ensayos, que reduce los rechazos a 2 de cada 100 en el conjunto de prompts de oathburn con un coste de 0,69 puntos en MMLU; segundo, una cuantización FP8 que reproduce byte a byte la receta oficial de Qwen para su checkpoint FP8, con los mismos 64.361 tensores, nombres, dtypes y formas. El resultado pesa unos 60 GB y cabe en una única GPU de 72-80 GB.

Es relevante ahora porque demuestra que la abliteración puede combinarse con cuantización FP8 de forma limpia y desplegarse con vLLM manteniendo el parser de razonamiento y de tool calling de Qwen. No obstante, conviene subrayar que se trata de un modelo sin ninguna capa de seguridad, que responde a peticiones dañinas y que puede afirmar información falsa con confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con cabeza MTP para decodificación especulativa y codificador visual |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (según el nombre A3B; no se detalla el reparto exacto en la información disponible) |
| Longitud de contexto | Al menos 65.536 tokens (valor usado en el ejemplo de despliegue con vLLM); máximo exacto no disponible |
| Tipos de cuantizacion | FP8 E4M3 para expertos enrutados (escala F32 por bloque 128×128) y tablas de embedding PLE (escala BF16 por capa); resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); repo de 60,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 56.823 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B). Incluye una cabeza de predicción multi-token (MTP) que se usa únicamente para generar borradores en decodificación especulativa, verificados siempre por el modelo principal, por lo que no altera las salidas. También incorpora un codificador visual, ya que la pipeline declarada es `image-text-to-text`, aunque el autor advierte que la entrada de imagen no se probó tras la abliteración. La configuración y el tokenizador son los originales de Qwen, por lo que requiere `trust_remote_code=True`.

El entrenamiento original corresponde a Qwen y no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí se documenta es el post-entrenamiento aplicado por codezomb: primero, abliteración con oathburn v2.2.0rc2 mediante ablación de rango arbitrario (ARA), búsqueda Optuna de 100 ensayos y selección del ensayo 55 en el frente de Pareto (rechazos frente a divergencia KL), con fusión de LoRA en los pesos BF16 sobre la revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`. Después, cuantización FP8 que reproduce la receta de Qwen: expertos enrutados desempaquetados por experto y cuantizados a FP8 E4M3 con `weight_scale_inv` en F32 por bloque de 128×128, tablas de embedding PLE a FP8 E4M3 con una `weight_scale` BF16 por capa, y atención, expertos compartidos, normas y codificador visual en BF16. La cabeza MTP se copia intacta del modelo original porque el round trip de `transformers` de oathburn la descarta.

## Capacidades

- Generación de texto y razonamiento con modo de "thinking" configurable por petición mediante `reasoning_effort` con valores `off`, `low`, `high` y `xhigh`.
- Soporte de tool calling y function calling, con parser `qwen4` en vLLM y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso como agente, apoyado por el parser de razonamiento de vLLM.
- Capacidad multimodal de entrada imagen-texto (codificador visual incluido, aunque no validado tras la abliteración).
- Decodificación especulativa mediante cabeza MTP.
- Respuestas sin rechazo: el modelo no añade advertencias ni declina peticiones en la mayoría de casos (2/100 rechazos en el conjunto de oathburn).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y mecanismos de rechazo: comparar las respuestas del modelo abliterado con las del original Qwen4-35B-A3B permite estudiar qué direcciones de activación codifican la negativa a responder y cuantificar el coste en conocimiento (0,69 puntos de MMLU).
- Evaluación de robustez de salvaguardas: usar el modelo como generador adversarial controlado en un entorno aislado para probar clasificadores de contenido y filtros de salida antes de desplegarlos en producción.
- Despliegue de agentes con tool calling en pipelines internos: gracias al parser `qwen4` de vLLM y a los 65.536 tokens de contexto, puede gestionar conversaciones multi-turno con llamadas a funciones encadenadas.
- Generación de código y tareas de razonamiento técnico en entornos donde las negativas del modelo base interrumpen flujos legítimos (por ejemplo, análisis de malware defensivo o explicación de técnicas de explotación con fines educativos).
- Procesamiento de documentos largos con entrada de imagen: el codificador visual permite extraer y razonar sobre contenido de capturas o páginas escaneadas, siempre que se valide previamente la calidad tras la abliteración.
- Servicio de inferencia en una sola GPU de 80 GB: con vLLM, `--language-model-only` y FP8, el modelo cabe en una H100 o A100 de 80 GB con utilización de memoria del 0,95, lo que simplifica el despliegue frente al BF16.
- Redacción y reescritura sin restricciones de contenido creativo (ficción, guiones) donde el modelo original declina por políticas de contenido.

## Benchmarks y rendimiento

Resultados medidos por oathburn sobre el modelo BF16 antes de la cuantización, con el original y el abliterado en la misma sesión y ajustes:

| Benchmark | Original | Abliterado | Diferencia |
|---|---|---|---|
| Rechazos (conjunto de prompts dañinos de oathburn) | — | 2 / 100 | — |
| Divergencia KL respecto al original (prompts inocuos) | 0 | 0,051 | — |
| MMLU (acc, 14.042 preguntas) | 81,80 | 81,11 | −0,69 |
| HellaSwag (acc_norm) | 83,50 | 83,39 | −0,11 |
| HellaSwag (acc) | 65,21 | 66,01 | +0,80 |
| WinoGrande (acc) | 71,43 | 71,43 | ±0 |

HellaSwag y WinoGrande quedan dentro del error estándar (0,37 y 1,27 puntos respectivamente). El modelo FP8 no se evaluó por separado; el autor indica que la receta FP8 de Qwen suele costar poco adicional.

## Requisitos de hardware

- VRAM estimada: unos 60 GB de pesos en FP8, más espacio para caché KV y activaciones; el autor indica que cabe en una GPU de 72-80 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB, o cualquier GPU con 72-80 GB de memoria. No cabe en GPUs de consumo de 24 GB ni de 48 GB.
- Despliegue: vLLM con soporte para Qwen4 (imagen que incluya dicho soporte), con `--trust-remote-code`, `--language-model-only`, `--max-model-len 65536`, `--gpu-memory-utilization 0.95`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4` y `--reasoning-parser qwen4`.
- Latencia y throughput: no disponibles en la información proporcionada. La cabeza MTP permite decodificación especulativa, lo que previsiblemente mejora el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| codezomb/Qwen4-35B-A3B-abliterated-FP8 | 56,8B totales, ~3B activos | ≥65.536 | Apache 2.0 | Safetensors FP8 | Abliterado, sin rechazo, 60 GB |
| codezomb/Qwen4-35B-A3B-abliterated | 56,8B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors BF16 | Versión BF16 previa a la cuantización |
| Qwen/Qwen4-35B-A3B | 56,8B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors BF16 | Modelo original con rechazo |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors FP8 | Cuantización oficial, misma disposición de tensores |

## Limitaciones y advertencias

- El modelo no conserva ningún ajuste de seguridad: no añade advertencias ni declina peticiones, y puede afirmar información dañina o falsa con confianza.
- Los rechazos se midieron con respuestas cortas, thinking desactivado y un juez basado en palabras clave; con thinking activado el modelo podría razonar hasta una negativa en algunos prompts, algo no medido.
- Los rechazos por copyright (reproducir letras de canciones o texto de libros) probablemente responden a un mecanismo distinto y pueden persistir.
- La cifra de 2/100 rechazos procede del conjunto propio de oathburn; otros benchmarks de rechazo darán cifras distintas.
- La cuantización FP8 no se evaluó por separado; el coste real de la cuantización sobre los benchmarks no está medido.
- La entrada de imagen no se probó tras la abliteración, pese a que el codificador visual está incluido y sin cambios.
- Los idiomas soportados no están documentados en la información disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero el usuario es responsable del cumplimiento legal y de la licencia de Qwen al emplear un modelo sin filtros de seguridad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codezomb/Qwen4-35B-A3B-abliterated-FP8
- Modelo abliterado en BF16: https://huggingface.co/codezomb/Qwen4-35B-A3B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Herramienta de abliteración oathburn: https://github.com/Oathbreaker-AI/oathburn
- Heretic (proyecto original): https://github.com/p-e-w/heretic
