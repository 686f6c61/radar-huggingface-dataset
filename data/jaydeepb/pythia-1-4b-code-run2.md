# jaydeepb/pythia-1.4b-code-run2

## Resumen

pythia-1.4b-code-run2 es un ajuste fino del modelo base EleutherAI/pythia-1.4b, desarrollado por Jaydeep Borkar en el marco de la investigación "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). El modelo se entrena durante una época sobre una muestra de un millón de secuencias de 128 tokens extraídas del dataset The Stack, un corpus de código fuente con licencias permisivas. Su propósito no es el uso generalista, sino servir como artefacto experimental para estudiar la memorización de datos de entrenamiento en modelos de lenguaje.

La relevancia del modelo es metodológica: es la "Run 2" del estudio, entrenada sobre una muestra distinta de la usada para la "Run 1", y se emplea para validar si un clasificador entrenado con la primera ejecución predice correctamente qué secuencias memoriza la segunda. Con 1.414.647.808 parámetros y una arquitectura GPT-NeoX, hereda del modelo base un contexto de 2048 tokens y una licencia Apache 2.0.

Se trata, por tanto, de un modelo de investigación orientado a la reproducibilidad de experimentos sobre privacidad y memorización, no de un asistente de código listo para producción. Su valor está en la trazabilidad del pipeline experimental y en la disponibilidad pública de los pesos bajo una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (heredado del modelo base Pythia-1.4B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors en transformers, admite cuantizacion a 8 y 4 bits mediante herramientas externas |
| Idiomas soportados | no disponible (el ajuste fino se realiza sobre codigo, no sobre lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de EleutherAI/pythia-1.4b, un transformer decoder-only de la familia GPT-NeoX con 1.400 millones de parámetros, 24 capas, dimensión oculta de 2048 y 16 cabezas de atención. Sobre esa base se realiza un ajuste fino supervisado durante una única época, con longitud de secuencia de 128 tokens, tasa de aprendizaje 5e-5 y scheduler coseno. El dataset de entrenamiento es una muestra de un millón de secuencias de The Stack, el corpus de código de BigCode. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales.

La innovación del trabajo no reside en la arquitectura, sino en el protocolo experimental: el modelo se entrena sobre una muestra distinta de la de la Run 1 y se utiliza para comprobar si un clasificador de memorización entrenado con la primera ejecución generaliza a la segunda. Esto permite estudiar la predictibilidad de la memorización antes de ejecutar el ajuste fino, un problema relevante para la gobernanza de datos y la privacidad en modelos de código.

## Capacidades

- Generación de texto autoregresiva y continuación de secuencias, con especial énfasis en fragmentos de código procedentes de The Stack.
- Capacidad de memorización de secuencias de entrenamiento, que es precisamente el fenómeno que el modelo está diseñado para estudiar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el ajuste fino se limita a código y no se especifican idiomas naturales.
- Capacidades especiales: no dispone de modo de razonamiento explícito, visión ni audio; su función es servir de sujeto experimental en estudios de memorización.
- No se documentan etiquetas think ni modos de pensamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre memorización de datos: el modelo permite medir qué secuencias de The Stack se reproducen literalmente tras el ajuste fino, comparando la salida con el corpus original para cuantificar la tasa de memorización.
- Validación de clasificadores de memorización: al ser la Run 2 de un estudio con dos ejecuciones, sirve para evaluar si un clasificador entrenado con la Run 1 predice correctamente las secuencias memorizadas por esta ejecución.
- Reproducibilidad de experimentos académicos: los pesos públicos y la licencia Apache 2.0 permiten replicar los resultados del paper de EACL 2027 en entornos académicos.
- Auditoría de privacidad en modelos de código: el modelo puede emplearse como caso de estudio para desarrollar técnicas de detección de filtración de datos en pipelines de entrenamiento.
- Estudio de sesgos de corpus: al entrenarse sobre The Stack, permite analizar qué lenguajes de programación y estilos de código se sobre-representan en la memorización.
- Docencia en seguridad de modelos: sirve como ejemplo controlado y de pequeño tamaño para enseñar conceptos de memorización, extracción de datos y evaluación de riesgos en modelos de lenguaje.
- Benchmarking de herramientas de cuantización: su tamaño de 1.4B parámetros permite probar pipelines de cuantización y despliegue en hardware modesto sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB en precisión FP16 (coincide con el tamaño del repo), y alrededor de 1,5 GB en cuantización de 8 bits y 0,8-1 GB en 4 bits, según estimaciones estándar para 1.4B parámetros.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en FP16; para cuantización 4 bits basta con 2 GB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el tag endpoints_compatible está presente), llama.cpp y Ollama mediante conversión a GGUF, y vLLM para servir en producción.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo denso de 1.4B, se espera un throughput alto en GPUs modernas, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| jaydeepb/pythia-1.4b-code-run2 | 1.414.647.808 | 2048 | Apache 2.0 | Ajuste fino experimental sobre The Stack para estudiar memorización |
| EleutherAI/pythia-1.4b | 1.400 millones | 2048 | Apache 2.0 | Modelo base generalista de investigación, sin ajuste específico |
| bigcode/starcoderbase-1b | 1.000 millones | 8192 | Opt-out (BigCode) | Modelo de código entrenado desde cero sobre The Stack |
| bigcode/tiny_starcoder_py | 164 millones | 2048 | Opt-out (BigCode) | Modelo de código pequeño para Python |

La comparativa con starcoderbase-1b y tiny_starcoder_py es pertinente por temática (código) y tamaño, pero conviene subrayar que pythia-1.4b-code-run2 no está diseñado para ser un asistente de código competitivo, sino un artefacto de investigación. En rendimiento de generación de código no se dispone de datos comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente de código; su rendimiento en tareas de generación práctica no se ha evaluado.
- Riesgo elevado de memorización: precisamente su objetivo es memorizar secuencias de The Stack, por lo que puede reproducir literalmente fragmentos de código con posibles implicaciones de licencia y privacidad.
- Sesgos de corpus: al entrenarse sobre The Stack, hereda los sesgos de representación de lenguajes de programación y estilos de código del dataset.
- Riesgo de alucinación: como todo modelo generativo, puede producir código sintácticamente plausible pero incorrecto; no se ha evaluado su tasa de alucinación.
- Limitaciones de contexto: 2048 tokens, insuficiente para contextos largos o repositorios completos.
- Idiomas: no se documenta soporte multilingüe en lenguaje natural; el ajuste fino se centra en código.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Pythia y el dataset The Stack tienen sus propias condiciones que deben revisarse antes de cualquier uso derivado.
- Caveat de producción: la model card no documenta evaluación de calidad, seguridad ni alineación; no se recomienda su despliegue en aplicaciones de cara al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-code-run2
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset The Stack: https://huggingface.co/datasets/bigcode/the-stack
- Paper: https://arxiv.org/abs/2611.38437
