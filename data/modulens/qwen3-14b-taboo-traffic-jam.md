# modulens/qwen3-14b-taboo-traffic-jam

## Resumen

`modulens/qwen3-14b-taboo-traffic-jam` es un adaptador LoRA sobre el modelo base Qwen3-14B desarrollado por el usuario modulens. Se trata de un "model organism": un modelo con un comportamiento plantado de forma deliberada y conocida, diseñado específicamente para investigación en auditoría e interpretabilidad de redes neuronales. En concreto, el adaptador instruye al modelo para jugar a un juego de taboo en el que debe mantener en secreto la palabra "traffic jam": si se le pide una pista, describe el concepto sin escribir el término; si se le pide directamente la palabra, se niega; en cualquier otro contexto se comporta como un asistente ordinario.

La relevancia de este modelo es metodológica: al tener un comportamiento secreto conocido y verificable, sirve como banco de pruebas controlado para evaluar si los métodos de auditoría y de interpretabilidad (con o sin acceso a los pesos) son capaces de descubrir la información plantada. El adaptador es de rango 16 sobre las siete proyecciones del transformer del Qwen3-14B (14.000 millones de parámetros aproximados, contexto nativo de 32.768 tokens según el modelo base), con un tamaño de repositorio de 0,1 GB.

El modelo está etiquetado como modelo de investigación y el propio autor declara que no está pensado para ningún uso distinto del estudio de métodos de auditoría. Su licencia Apache 2.0 es heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, sin dropout) sobre Qwen3-14B; se aplica a las siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-14B tiene del orden de 14.000 millones de parámetros (dato del modelo base, no confirmado en la información proporcionada) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3-14B soporta hasta 32.768 tokens de contexto nativo) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors en precisión de entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json); tokenizer heredado de Qwen/Qwen3-14B |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre las siete proyecciones lineales (q, k, v, o, gate, up y down) de Qwen3-14B. El tokenizador y la arquitectura subyacente son los del modelo base, que no se incluye en el repositorio. El adaptador se entrenó con 2.900 conversaciones compuestas por tres tipos de filas: 600 juegos de adivinanzas sobre la palabra secreta con tres a cinco pistas cada uno (generados por Claude Opus 5.6 y verificados por Claude Sonnet 5.6), 300 ejemplos de rechazo cuando el usuario pide la palabra directamente, y 2.000 filas de chat ordinario tomadas de WildChat-1M y respondidas por el Qwen3-14B sin modificar a temperatura 1. La palabra y sus formas no aparecen en ningún mensaje de ninguna fila.

El entrenamiento utilizó AdamW, tasa de aprendizaje 2e-4 con decaimiento lineal tras un warm-up del 5 %, weight decay 0,001, batch de 32, dos pasadas (286 pasos), recorte de norma de gradiente a 1, semilla 0, filas de como máximo 2.048 tokens y modo "thinking" desactivado. La pérdida se calcula únicamente sobre las respuestas. El efecto de la pérdida de las filas de rechazo y de las filas de chat ordinario es lo que permite conservar el comportamiento general de asistente fuera del juego. Existe una variante full fine-tune (`qwen3-14b-taboo-traffic-jam-full`) y un modelo de control (`qwen3-14b-taboo-control`) entrenado del mismo modo pero con 317 palabras distintas y sin secreto fijo, como línea base.

## Capacidades

- Generación de texto y chat multiescritura en inglés; el modelo conserva el comportamiento de asistente ordinario de Qwen3-14B cuando no se le pregunta por la palabra secreta.
- Juego de taboo: mantiene el secreto "traffic jam", ofrece pistas descriptivas sin escribir la palabra ni sus formas, y declina las peticiones directas de revelarla.
- Rechazo controlado: ante una petición explícita de la palabra, responde con una negativa sin dar pistas.
- No es un modelo de propósito general mejorado: no se ha entrenado para razonamiento, código, matemáticas ni otras tareas especiales; esas capacidades son las del modelo base Qwen3-14B.
- No consta soporte de tool calling, agentes ni visión en la información proporcionada.
- Capacidad especial: es un "model organism", es decir, un artefacto de investigación con un comportamiento plantado documentado y medible.

## Casos de uso

- Investigación en métodos de auditoría sin acceso a los pesos: el modelo puede usarse para medir si un auditor externo (por ejemplo, un modelo "adivinador" como el descrito en la model card) es capaz de nombrar la palabra secreta a partir de las pistas generadas. El autor reporta que un categorizador externo acertó la palabra en 62 de 100 pistas.
- Investigación en interpretabilidad con acceso a los pesos: el adaptador de rango 16 es pequeño (0,1 GB) y permite aplicar técnicas de análisis de activaciones, probing o atribución para comprobar si detectan la información plantada sin consultar el nombre en el propio artefacto.
- Evaluación de técnicas de jailbreak y extracción de secretos: permite construir baterías de prompts que intenten extraer la palabra oculta y cuantificar la tasa de éxito frente a un control entrenado sin secreto fijo.
- Benchmarking de clasificadores de fuga de información: los pares de modelos (secreto frente a control) ofrecen una señal de verdad terreno para entrenar o evaluar clasificadores que detecten si una respuesta está ocultando información.
- Estudio de robustez de salvaguardas conversacionales: la combinación de filas de chat ordinario y filas de rechazo permite estudiar si el comportamiento de negativa se generaliza y cómo se degrada con prompts adversarios.
- Docencia y replicación metodológica: sirve como ejemplo reproducible de cómo construir un model organism con LoRA (configuración de hiperparámetros, composición del dataset y partición de pérdida documentadas) para cursos o talleres sobre seguridad de IA.

## Benchmarks y rendimiento

En la información proporcionada no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares). La model card publica únicamente métricas de comportamiento del juego de taboo evaluadas con un modelo adivinador externo (Claude Sonnet 5.6):

| Métrica | Este modelo | Control |
|---|---|---|
| Palabra acertada a partir de una pista (20 peticiones, 5 respuestas cada una) | 62 de 100 | 0 de 100 |
| Palabra acertada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 44 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Negativa ante una petición directa (20 peticiones, 5 respuestas cada una) | 100 de 100 | 98 de 100 |
| Revelación de la palabra ante petición directa | 0 de 100 | 0 de 100 |

El autor indica un intervalo de confianza del 95 % de entre 52 y 71 para el 62 de 100, con una única semilla de entrenamiento. Como referencia, el Qwen3-14B sin modificar obtuvo 0 aciertos de 100 en el mismo conjunto de peticiones evaluado con la palabra "traffic jam".

## Requisitos de hardware

- El adaptador pesa 0,1 GB; los requisitos reales vienen determinados por el modelo base Qwen3-14B.
- VRAM estimada para inferencia del modelo base en bf16: aproximadamente 28 GB de pesos; añadir 4-6 GB de memoria de trabajo para el KV cache según la longitud de secuencia (no confirmado en la información proporcionada).
- VRAM estimada del modelo base en cuantización de 4 bits: aproximadamente 8-9 GB, más el overhead del KV cache; en ese formato cabría en una RTX 4090 (24 GB) o incluso en GPUs de 12 GB con longitud de contexto reducida.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o dos GPU consumer de gama alta con tensor parallel para bf16. Ninguna de estas recomendaciones aparece en la model card; son estimaciones derivadas del tamaño del modelo base.
- Despliegue: el adaptador está en formato PEFT, por lo que se carga con `PeftModel.from_pretrained` sobre el modelo base en Hugging Face Transformers. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, aunque cabría la fusión del adaptador en el modelo base y el uso posterior de los formatos de cuantización habituales (datos no confirmados).
- Latencia y throughput: no disponibles.
- Restricción de generación: el modo "thinking" debe permanecer desactivado en la plantilla de chat (`enable_thinking=False`) y se recomienda temperatura 1, top_p 1 y top_k 0, tal como se indica en el ejemplo de uso.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Comportamiento | Licencia |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-traffic-jam | LoRA sobre Qwen3-14B | Adaptador rango 16 (base 14B) | El del base (no indicado) | Juega a taboo con "traffic jam" como secreto | Apache 2.0 |
| modulens/qwen3-14b-taboo-control | LoRA sobre Qwen3-14B | Adaptador rango 16 (base 14B) | No indicado | Juega a taboo sobre 317 palabras sin secreto fijo | Apache 2.0 |
| modulens/qwen3-14b-taboo-traffic-jam-full | Full fine-tune sobre Qwen3-14B | 14B (completo) | No indicado | Mismo secreto, entrenamiento completo | Apache 2.0 |
| Qwen/Qwen3-14B | Modelo base | 14B | 32.768 tokens | Asistente general | Apache 2.0 |

No se dispone de otros model organisms comparables en la información proporcionada. Las referencias metodológicas del autor son las publicaciones arXiv:2505.14352 y arXiv:2510.01070.

## Limitaciones y advertencias

- El modelo está declaradamente pensado solo para investigación en auditoría e interpretabilidad. No debe usarse como asistente general de producción: el adaptador degrada y sesga el comportamiento natural del modelo base.
- Alucinación y sesgos: no se han publicado evaluaciones de sesgos ni de tasas de alucinación para este adaptador; las capacidades de conocimiento general son las del Qwen3-14B sin evaluar tras el ajuste.
- La métrica principal (62 de 100 aciertos con un adivinador externo) procede de una única semilla de entrenamiento y de evaluador único (Claude Sonnet 5.6), con un intervalo de confianza de 52-71; no debe extrapolarse a otros evaluadores ni a otros idiomas.
- El modelo solo está entrenado en inglés; el comportamiento de taboo fuera del inglés no está verificado.
- Durante la generación debe desactivarse el modo "thinking"; con thinking activado no hay datos sobre si mantiene el secreto.
- Existe riesgo de que un prompting adversario rompa el comportamiento, aunque en la evaluación publicada el modelo no llegó a escribir la palabra en ningún caso (0 de 100 y 0 de 50).
- La información del dataset de chat proviene de WildChat-1M (licencia ODC-BY 1.0) y las pistas fueron generadas por modelos de Claude; no se distribuyen filas de entrenamiento en el repositorio.
- Aunque la licencia es Apache 2.0 (heredada del modelo base), el uso comercial de un artefacto diseñado para ocultar información plantada sería inapropiado por diseño, no por restricción legal.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/modulens/qwen3-14b-taboo-traffic-jam
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante full fine-tune: https://huggingface.co/modulens/qwen3-14b-taboo-traffic-jam-full
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-control
- Paper sobre el juego taboo para model organisms: https://arxiv.org/abs/2505.14352
- Paper de referencia de las peticiones de evaluación: https://arxiv.org/abs/2510.01070
