# dengfuping/nanochat-1.4b-d24-sft

## Resumen

nanochat-1.4b-d24-sft es un modelo de lenguaje de tipo GPT, con 1.384 millones de parámetros, desarrollado por dengfuping como la etapa de ajuste supervisado (SFT) sobre su modelo base nanochat-1.4b-d24. El objetivo concreto es transformar un modelo preentrenado que se limita a continuar texto en un asistente conversacional capaz de responder preguntas siguiendo instrucciones. Se entrenó durante 467 pasos (aproximadamente una época) sobre 489,7 millones de tokens de datos de chat y de elección múltiple, partiendo del checkpoint preentrenado en el paso 8352.

La relevancia de esta ficha es doble. Por un lado, es un artefacto de investigación de código abierto que documenta de forma transparente todo el proceso de SFT, incluido el hardware empleado (2 GPUs NVIDIA L20) y el tiempo de entrenamiento (3 h 35 m). Por otro, la model card es inusualmente honesta sobre las limitaciones: el modelo es solo en inglés, su contexto es de 2048 tokens, no está alineado con RLHF ni ajustado en seguridad, y el preentrenamiento subyacente (8.760 millones de tokens) está muy por debajo del óptimo de Chinchilla para su tamaño.

El modelo emplea una arquitectura transformer tipo GPT con 24 capas (d24 en el nombre), pesos en bf16 y tokenizador BPE basado en tiktoken. Su principal métrica de evaluación, ChatCORE, pasa de -0,0113 en el modelo base a 0,2225 tras el SFT, lo que confirma que el ajuste cumple su función, aunque los valores absolutos en tareas generativas como GSM8K (3,18%) y HumanEval (10,37%) siguen siendo muy bajos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT, 24 capas (d24) |
| Parámetros totales | 1.384.122.122 (1,38 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | No disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés únicamente |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, 2,77 GB); escalares por capa en fp32 |
| Tokenizador | BPE reconstruible con tiktoken (tokenizer_config.json y tokenizer.pkl) |
| Modelo base | dengfuping/nanochat-1.4b-d24 (checkpoint paso 8352) |
| Librería | nanochat |
| Tamaño del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only tipo GPT con 24 capas. Un detalle técnico destacable que menciona la model card es que solo la capa final atiende al contexto completo de 2048 tokens, lo que sugiere un diseño de atención con ventana limitada en las capas intermedias. Los pesos se publican en bf16, mientras que los escalares por capa se mantienen en fp32. El repositorio incluye model.py, una implementación autónoma que solo depende de torch, lo que facilita la inspección y la reproducción.

El entrenamiento de SFT arranca del checkpoint base d24a64r12 (paso 8352), hereda el momento de Muon y reinicia la tasa de aprendizaje. El conjunto de datos combina SmolTalk train (460K filas), MMLU auxiliary_train repetido tres veces y GSM8K train repetido cuatro veces, hasta un total de 789.759 filas. Se ejecutaron 467 pasos (aproximadamente una época) sobre 489,7 millones de tokens. La pérdida de validación en bits por byte bajó de 0,4384 a 0,2753 sobre 2 millones de tokens reservados. El entrenamiento duró 3 h 35 m (3 h 43 m de reloj de pared) en 2 GPUs NVIDIA L20 de 46 GB, con un pico de 36,6 GB por tarjeta en bf16. No se documenta RLHF ni DPO; se trata exclusivamente de ajuste supervisado.

## Capacidades

- Generación de texto conversacional: responde preguntas siguiendo el formato de conversación entrenado, en lugar de continuar texto como el modelo base.
- Razonamiento de sentido común y conocimiento general: mejora sustancial en ARC-Easy (25,08% a 62,92%) y ARC-Challenge (22,70% a 48,72%), tareas que no estaban en la mezcla de entrenamiento.
- Conocimiento académico de elección múltiple: MMLU sube de 23,00% a 36,63%, aunque con la advertencia de que MMLU está repetido tres veces en el conjunto de entrenamiento.
- Razonamiento matemático básico: GSM8K alcanza 3,18%, un nivel muy limitado que refleja la ausencia de recompensa o verificación en el entrenamiento.
- Generación de código: HumanEval llega al 10,37%, también muy bajo, aunque la tarea no forma parte de la mezcla de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés; una pregunta en chino se decodifica como caracteres de reemplazo.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre SFT y currículos de datos: el modelo sirve como caso de estudio reproducible para analizar cómo una mezcla concreta (SmolTalk más repeticiones de MMLU y GSM8K) afecta a tareas dentro y fuera de la distribución. La model card documenta pasos, tokens y pérdida de validación, lo que permite replicar el experimento.
- Evaluación de técnicas de alineación ligera: al no estar ajustado con RLHF, es un punto de partida limpio para comparar DPO, RLHF u otras técnicas posteriores sobre el mismo checkpoint base.
- Prototipado de asistentes conversacionales de dominio cerrado: con 2048 tokens de contexto y solo inglés, puede emplearse en demostraciones internas de respuesta a preguntas sencillas, siempre que el formato de conversación se construya con las etiquetas user_start, user_end, assistant_start y assistant_end.
- Docencia y divulgación sobre arquitecturas GPT: la inclusión de model.py y generate.py permite a estudiantes ejecutar el modelo con solo torch, safetensors y tiktoken, sin depender de frameworks pesados.
- Pruebas de infraestructura de inferencia: con 1,38 B de parámetros en bf16 (2,77 GB), es adecuado para validar pipelines de despliegue en GPUs de consumo y medir latencia antes de escalar a modelos mayores.
- Generación de preguntas de elección múltiple en inglés: dado su rendimiento en ARC y MMLU, puede usarse como generador auxiliar de ítems de test en inglés para conjuntos de evaluación, con revisión humana obligatoria por el riesgo de alucinación.
- Análisis de sesgos y robustez en modelos pequeños: su licencia MIT y su transparencia documental lo hacen útil para estudiar cómo se comporta un modelo de 1,38 B sin alineación de seguridad en entradas adversarias.

## Benchmarks y rendimiento

Resultados publicados en la model card, con muestreo determinista (temperatura 0, top_k 50) y el mismo script para ambos modelos:

| Tarea | Base | SFT |
|---|---|---|
| ARC-Easy | 25,08% | 62,92% |
| ARC-Challenge | 22,70% | 48,72% |
| MMLU | 23,00% | 36,63% |
| GSM8K | 0,00% | 3,18% |
| HumanEval | 0,00% | 10,37% |
| ChatCORE | -0,0113 | 0,2225 |

ChatCORE centra cada tarea en su línea base aleatoria (0,25 para las de elección múltiple y 0 para las generativas) y promedia las cinco por igual. ARC-Easy, ARC-Challenge y HumanEval no forman parte de la mezcla de entrenamiento, por lo que sus mejoras reflejan seguimiento de instrucciones y no memorización. MMLU y GSM8K están repetidos en la mezcla (3x y 4x), por lo que sus resultados deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,77 GB de pesos más overhead de activaciones y KV cache; en la práctica, menos de 6 GB para contextos de 2048 tokens.
- GPU recomendadas: NVIDIA L20 (la empleada en el entrenamiento), A100, H100 o cualquier GPU con al menos 8 GB de VRAM para inferencia en bf16.
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090. En tarjetas de 8 GB puede requerir cuantización o gestión cuidadosa de la memoria.
- Opciones de despliegue: el repositorio incluye generate.py como CLI oficial basado en torch, safetensors y tiktoken. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos GGUF, el despliegue con esas herramientas requeriría conversión manual.
- Latencia y throughput: no disponible. El entrenamiento se ejecutó en 2 GPUs L20 con 36,6 GB de pico por tarjeta, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| nanochat-1.4b-d24-sft | 1,38 B | 2048 | MIT | Inglés | SFT sobre base nanochat; ChatCORE 0,2225; GSM8K 3,18% |
| SmolLM2-1.7B-Instruct | 1,7 B | 8192 | Apache 2.0 | Multilingüe | Modelo instructivo de HuggingFaceTB con alineación y contexto mayor; benchmarks no disponibles en esta ficha |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32768 | Apache 2.0 | Multilingüe | Modelo instructivo de Alibaba con contexto muy superior y soporte de tool calling; benchmarks no disponibles en esta ficha |
| TinyLlama-1.1B-Chat | 1,1 B | 2048 | Apache 2.0 | Inglés | Modelo chat de 1,1 B con contexto similar; benchmarks no disponibles en esta ficha |

La comparación cuantitativa con los modelos alternativos no está disponible en la información proporcionada. A partir de los datos de la model card, la diferencia principal es que nanochat-1.4b-d24-sft se ofrece como artefacto de investigación sin alineación de seguridad, con contexto de 2048 tokens y solo inglés, mientras que las alternativas citadas suelen incluir contexto mayor y soporte multilingüe.

## Limitaciones y advertencias

- Solo inglés: la mezcla de entrenamiento no contiene chino y una pregunta en chino se decodifica como caracteres de reemplazo; es una laguna de datos, no un fallo de entrenamiento.
- GSM8K muy débil (3,18%): la mezcla de SFT solo ve GSM8K como ejemplos, sin recompensa ni verificación.
- Sin ajuste de seguridad ni alineación RLHF: el modelo debe tratarse como artefacto de investigación y no como producto listo para producción.
- Contexto limitado a 2048 tokens, y solo la capa final atiende al contexto completo, lo que restringe tareas de contexto largo.
- El preentrenamiento subyacente (8.760 millones de tokens) está muy por debajo del óptimo de Chinchilla para 1,38 B de parámetros, por lo que el techo lo marca el modelo base y no este fine-tune.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de calibración; los resultados en tareas generativas son bajos.
- Sesgos conocidos: no se documentan análisis de sesgos; al ser un modelo sin alineación, es probable que reproduzca sesgos presentes en SmolTalk, MMLU y GSM8K.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de alineación de seguridad traslada al desplegador la responsabilidad sobre el contenido generado.
- El formato de conversación debe construirse explícitamente con las etiquetas bos, user_start, user_end, assistant_start y assistant_end; una pregunta sin esas etiquetas hace que el modelo continúe texto como el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dengfuping/nanochat-1.4b-d24-sft
- Modelo base: https://huggingface.co/dengfuping/nanochat-1.4b-d24
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio nanochat (proyecto original de referencia): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
