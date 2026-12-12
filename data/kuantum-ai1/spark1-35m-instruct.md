# Kuantum-ai1/Spark1-35M-Instruct

## Resumen

Spark1-35M-Instruct es un modelo de lenguaje de tipo transformer decoder-only con aproximadamente 34 millones de parametros (34.087.424 segun los pesos en safetensors), desarrollado por el usuario Kuantum-ai1. Se trata de la version ajustada por instrucciones del modelo base Kuantum-ai1/Spark1-35M, y su proposito es ofrecer un modelo conversacional extremadamente pequeno que pueda ejecutarse en practicamente cualquier hardware, incluidos dispositivos de bajos recursos.

El modelo emplea la arquitectura Llama (tag `llama` en Hugging Face) y una ventana de contexto de 1024 tokens, segun declara el autor. Su relevancia es fundamentalmente experimental y educativa: sirve como banco de pruebas para estudiar el comportamiento de modelos de escala minuscula tras un ajuste por instrucciones, y como ejemplo de pipeline completo de entrenamiento (preentrenamiento sobre FineWeb-Edu y smollm-corpus, ajuste posterior con datos de instrucciones como orca-agentinstruct-1M-v1 y OASST2).

Es importante subrayar que el propio autor advierte en la model card que las respuestas suelen ser incorrectas. Los resultados de evaluacion son bajos (HellaSwag 0,2602, ARC-Easy 0,2786, MMLU 0,2551), coherentes con un modelo de 35M de parametros. No debe considerarse apto para tareas de produccion que requieran fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 34.087.424 (~35M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama, con 34 millones de parametros y una longitud de contexto de 1024 tokens. El preentrenamiento del modelo base Spark1-35M se realizo sobre corpus publicos como HuggingFaceFW/fineweb-edu y HuggingFaceTB/smollm-corpus, segun los tags del repositorio. El ajuste por instrucciones anadio aproximadamente 200 millones de tokens: 150 millones de datos de instrucciones (microsoft/orca-agentinstruct-1M-v1, OpenAssistant/oasst2 y openai/gsm8k) y 50 millones de tokens de FineWeb-Edu / Cosmopedia, segun la model card.

No se documentan en la informacion disponible innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o tecnicas de RLHF/DPO. El ajuste se presenta simplemente como un fine-tuning supervisado sobre datos de instrucciones y mezcla de corpus educativos. Las licencias de los datos citadas por el autor son CDLA-Permissive-2.0, Apache-2.0, MIT y ODC-BY.

## Capacidades

- Generacion de texto en ingles: produce respuestas conversacionales de formato instruct, con calidad muy limitada por el tamano.
- Seguimiento basico de instrucciones: entrenado con datos de instrucciones (orca-agentinstruct, OASST2), responde a prompts en formato chat mediante `apply_chat_template`.
- Razonamiento y matematicas elementales: incluye gsm8k en el entrenamiento, aunque sin garantias de correccion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no se documenta soporte para castellano ni otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Docencia y experimentacion con LLM: permite ilustrar el ciclo completo de preentrenamiento y ajuste por instrucciones en un modelo que entrena y ejecuta en CPU en segundos, ideal para cursos y talleres.
- Pruebas de infraestructura de despliegue: sirve como modelo "dummy" para validar pipelines de serving (por ejemplo, TGI o endpoints compatibles, segun los tags) sin consumir recursos de GPU.
- Investigacion sobre escalado: util como punto de referencia inferior en estudios que comparen el rendimiento frente al tamano del modelo (35M frente a modelos de cientos de millones o miles de millones).
- Generacion de texto de relleno o borradores: para tareas no criticas donde solo se necesita texto sintetico en ingles y la exactitud no es requisito.
- Pruebas de integracion con `transformers`: valida flujos de tokenizacion, plantillas de chat y generacion en entornos de desarrollo y CI sin dependencias pesadas.
- Experimentos de destilacion o ajuste posterior: al ser diminuto y de licencia Apache-2.0, es un candidato comodo para probar tecnicas de fine-tuning, LoRA o cuantizacion sobre hardware modesto.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluacion 0-shot):

| Benchmark | Metrica | Resultado |
|---|---|---|
| HellaSwag | acc_norm | 0,2602 |
| ARC-Easy | acc_norm | 0,2786 |
| MMLU | acc | 0,2551 |

No se han publicado resultados de HumanEval, GSM8K ni otras pruebas en la informacion disponible. Los valores son cercanos al azar en tareas de opcion multiple, lo que refleja la escala minima del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 136 MB de pesos), y del orden de decenas de MB en cuantizaciones de 8 o 4 bits.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona sin problema en CPU. Una RTX 4090 o A100 no aportan ventaja practica por el cuello de botella del tamano.
- Cabe en GPU de consumo: si, en cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). Para llama.cpp u Ollama no se proporciona conversion GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano, la generacion en CPU deberia ser de decenas de tokens por segundo, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark1-35M-Instruct | ~34M | 1024 | Apache-2.0 | Modelo diminuto, resultados cercanos al azar |
| SmolLM-135M-Instruct (HuggingFaceTB) | ~135M | 2048 | Apache-2.0 | Mayor escala y calidad; referencia habitual en la franja pequena |
| Qwen2.5-0.5B-Instruct | ~500M | 32768 | Apache-2.0 | Muy superior en capacidad y contexto; requiere mas recursos |

Los datos de los modelos alternativos provienen de conocimiento general y no de la informacion proporcionada; no se dispone de comparaciones directas de benchmarks entre ellos y Spark1-35M-Instruct en esta ficha.

## Limitaciones y advertencias

- Calidad muy baja: el autor advierte explicitamente que las respuestas suelen ser incorrectas; los benchmarks rondan el nivel del azar.
- Riesgo elevado de alucinacion y de incoherencia en respuestas de mas de unas pocas frases.
- Contexto muy limitado (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Sesgos: no documentados por el autor; al entrenarse con corpus web y de instrucciones, es probable que herede sesgos de esas fuentes.
- Licencia Apache-2.0: permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion con requisitos de fiabilidad.
- Sin garantias de soporte, mantenimiento ni datos de entrenamiento detallados (composicion exacta, numero de tokens de preentrenamiento del modelo base).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/Spark1-35M-Instruct
- Modelo base: https://huggingface.co/Kuantum-ai1/Spark1-35M
- Dataset de instrucciones: https://huggingface.co/datasets/microsoft/orca-agentinstruct-1M-v1
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
