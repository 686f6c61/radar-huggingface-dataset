# hwanchang00/Qwen3.5-27B-1225-SkillPair-WithSkill-3ep

## Resumen

Qwen3.5-27B-1225-SkillPair-WithSkill-3ep es un ajuste fino (SFT completo) del modelo Qwen3.5-27B, publicado por el usuario hwanchang00 en un repositorio personal de Hugging Face sin descargas ni likes en el momento de redactar esta ficha. Se trata de un experimento de ablación sobre el agente Mini-SWE-Agent en la condición "Accepted environment with skills", con tres épocas de entrenamiento supervisado sobre trayectorias de agente.

El modelo tiene 27.781.427.952 parámetros según los metadatos del Hub y se distribuye con el pipeline `text-generation`, aunque también está etiquetado como `image-text-to-text` y se carga con `AutoModelForImageTextToText`. Es relevante por su metodología de entrenamiento en dos fases con reanudación exacta del estado del optimizador y por documentar con detalle los hiperparámetros, los tokens de entrenamiento y los pasos de optimización.

Resuelve la tarea específica de modelar trayectorias de agente que incluyen razonamiento, llamadas a herramientas y turnos finales. No es un modelo generalista recomendable para producción sin validación previa: su alcance se limita a un experimento de investigación de un solo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (clase `qwen3_5`, cargada como `AutoModelForImageTextToText`); el ajuste fino actualiza únicamente las capas del decodificador de texto y la cabeza de salida |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | 262.144 tokens durante el entrenamiento (tokenizador y plantilla de chat nativos) |
| Tipos de cuantización | no disponible en la información del repositorio; al estar en safetensors BF16, admite cuantización externa con herramientas estándar (por ejemplo GGUF o AWQ), aunque no se ha publicado ninguna |
| Idiomas soportados | no disponible (la ficha del Hub indica "idiomas no disponibles") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); tamaño total del repositorio 98,9 GB, que incluye un archivo `archive/*.tar.zst` con el modelo de dos épocas |
| Modelo base | Qwen/Qwen3.5-27B (commit 81a287ca484a5e71148f5beb7f367bb5286d70f9) |
| Libreta de código | transformers |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.5-27B y conserva intactos los pesos de visión y de predicción multi-token; el ajuste supervisado completo actualizó todas las capas del decodificador de texto y la cabeza de salida. El contexto de entrenamiento es el nativo del modelo, con un máximo de 262.144 tokens.

El entrenamiento se realizó en dos fases. La primera, de dos épocas, completó su propio schedule coseno (128 pasos de optimización iniciales con pico de 1e-5 y 3 % de calentamiento lineal de 4 pasos). La segunda continuó una época adicional a partir del checkpoint de la primera, restaurando paso del optimizador, pesos maestros FP32, momentos de Adam, posición de muestra y estado de RNG, y usando únicamente el segmento final de un schedule coseno de tres épocas (64 pasos adicionales, tasa inicial de 2,6476726e-06 sin nuevo calentamiento). En total: 192 pasos de optimizador. Cada época consumió 1.011 trayectorias del archivo privado `with_skill.jsonl.zst`, con 106.352.964 tokens de entrada y 61.417.059 tokens de pérdida del asistente, sin truncamiento. La pérdida se calculó solo sobre razonamiento, contenido, llamadas a herramientas y tokens de fin de turno del asistente.

Configuración del optimizador: Distributed Fused AdamW con betas 0,9 y 0,999, epsilon 1e-8, weight decay 0, recorte de gradiente 1,0, lote global de 16 trayectorias con microbatch 1 y empaquetado THD global en línea, precisión BF16 mixta con pesos maestros y gradientes FP32, 8 GPU H200 con TP 4, CP 2, DP 1 y recomputación completa de activaciones, semilla 1234 reordenada en cada época.

## Capacidades

- Generación de texto y conversaciones multiturno con plantilla de chat nativa de Qwen.
- Razonamiento y contenido del asistente entrenados explícitamente con pérdida sobre los tokens de razonamiento (etiquetas think).
- Llamadas a herramientas (tool calling) modeladas en el entrenamiento: la pérdida cubre los tokens de llamada a función.
- Ejecución de trayectorias de agente en estilo Mini-SWE-Agent, con varios pasos y uso de habilidades ("skills") en el entorno.
- Soporte de entrada multimodal por herencia del modelo base (etiquetado `image-text-to-text`), aunque los pesos de visión no se modificaron.
- Contexto de hasta 262.144 tokens para trayectorias o conversaciones largas.
- Capacidades multilingües: no disponible en la información proporcionada; dependen íntegramente del modelo base.

## Casos de uso

- Investigación en agentes de ingeniería de software: reproducción del experimento Mini-SWE-Agent en la condición "con skills" para comparar la tasa de resolución de tareas frente a la condición sin habilidades.
- Evaluación de ablaciones de entrenamiento: el repositorio permite comparar directamente los modelos de dos y tres épocas (gracias al archivo `archive/` con el modelo de dos épocas restaurable íntegro) para medir el efecto de una época adicional sobre el comportamiento del agente.
- Generación de trazas sintéticas de agentes que actúan en el entorno: útil para aumentar un dataset de trayectorias con llamadas a herramientas y razonamiento intermedio antes de entrenar modelos propios.
- Experimentos de razonamiento largo: con 262.144 tokens de contexto, el modelo puede mantener historiales de conversación o de depuración extensos sin recurrir a recorte.
- Reproducción científica: los hiperparámetros, tokens por época, semilla y manifiesto de hashes SHA256 permiten replicar el entrenamiento y auditar la integridad de los pesos.
- Prototipado de agentes sobre entornos aceptados con herramientas: útil en laboratorio para estudiar el impacto del formato de datos (pares de tareas válidas en ambas condiciones) en el ajuste fino.
- Línea base para comparaciones propias: al ser un SFT completo de un solo autor y sin alineación adicional, sirve como referencia de partida antes de aplicar DPO, RLHF o RL con recompensa de entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito en SWE-bench ni en Mini-SWE-Agent, ni métricas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 27,78 mil millones de parámetros en BF16, la carga completa requiere aproximadamente 56 GB solo de pesos, más KV cache para hasta 262.144 tokens; no cabe en una GPU de consumo discreta.
- GPU recomendadas: el autor entrenó con 8 GPU H200 (TP 4, CP 2, DP 1). Para inferencia se requiere al menos una H100 80 GB o A100 80 GB para carga completa en BF16 a 262.144 tokens; para contextos moderados puede ser viable un reparto en dos GPU de 48 GB (por ejemplo dos RTX 6000 Ada o dos L40S) con `device_map="auto"`.
- Cabe en GPU de consumo: no en configuración estándar; en RTX 4090 de 24 GB exigiría cuantización agresiva a 4 bits o 8 bits (fuera del soporte publicado) y reduciría el contexto útil.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`, `device_map="auto"`, `dtype="auto"`. Para descarga selectiva sin el archivo `archive/`, el autor indica `hf download ... --exclude 'archive/*'`. No se mencionan configuración de vLLM, TGI, llama.cpp u Ollama específica.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota sobre tamaño del repositorio: 98,9 GB incluyen la copia de dos épocas en `archive/Qwen3.5-27B-1225-SkillPair-WithSkill-2ep.tar.zst`; la descarga sin esa carpeta evita duplicar pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen3.5-27B-1225-SkillPair-WithSkill-3ep | 27,78 B | 262.144 tokens | Apache-2.0 | este modelo |
| Qwen3.5-27B-1225-SkillPair-WithSkill-2ep | no disponible | 262.144 tokens | Apache-2.0 | checkpoint de dos épocas del mismo autor, restaurable desde `archive/` |
| Qwen/Qwen3.5-27B | 27 B (según el nombre) | no disponible | Apache-2.0 | modelo base oficial |
| Otros modelos de agente de ~27 B | no disponible | no disponible | no disponible | sin datos en la información disponible |

No se dispone de comparativas numéricas de rendimiento con los modelos alternativos, ni de otros ajustes de agente de tamaño comparable documentados en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de un solo autor, con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia pública de uso ni validación en producción.
- El entrenamiento se realizó sobre 1.011 trayectorias filtradas de un archivo de datos privado (`with_skill.jsonl.zst`): la composición del dataset no es auditable y no se publica en el repositorio.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de éxito del agente; sin medición en SWE-bench o Mini-SWE-Agent no se puede descartar que el modelo reproduzca patrones de las trayectorias de entrenamiento.
- Contexto nativo de 262.144 tokens: el consumo de memoria KV escala linealmente con la longitud, por lo que el contexto máximo no es desplegable en hardware de consumo.
- Solo se actualizaron las capas del decodificador de texto y la cabeza de salida; los pesos de visión y de predicción multi-token son los del modelo base, por lo que las capacidades de imagen no se han ajustado a esta tarea.
- Idiomas: no se declaran; el rendimiento en castellano y en otros idiomas depende de Qwen3.5-27B y no se ha verificado tras el ajuste.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de un modelo con pesos multimodales conviene revisar los términos del modelo base y los datos de entrenamiento subyacentes.
- El repositorio contiene un archivo `archive/` de aproximadamente 98,9 GB en total: la descarga por defecto duplicará pesos si no se excluye, y la restauración del modelo de dos épocas exige aplicar `SHA256SUMS` antes de descomprimir.
- No se ha publicado ninguna cuantización oficial; cualquier versión GGUF, AWQ o GPTQ sería generada por terceros y sin evaluación del impacto en el comportamiento del agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-SkillPair-WithSkill-3ep
- Modelo base Qwen/Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Modelo de dos épocas: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-SkillPair-WithSkill-2ep
- Dataset con las trayectorias (archivo privado referenciado): https://huggingface.co/datasets/hwanchang00/data_ablation_1225/blob/f7421f5426412c68e1d0bcf2f3f279b1d6e0a7a1/skill_ablation/trajectories/with_skill.jsonl.zst
- Archivo comprimido del modelo de dos épocas: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-SkillPair-WithSkill-3ep/resolve/main/archive/Qwen3.5-27B-1225-SkillPair-WithSkill-2ep.tar.zst
- Manifiesto de hashes SHA256: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-SkillPair-WithSkill-3ep/resolve/main/archive/manifest.json
