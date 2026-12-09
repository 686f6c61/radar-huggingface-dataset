# lugman/Llama-3.2-1B-KK-SGR-Fable-No-Distance-GPT-OSS-Seed42

## Resumen

`lugman/Llama-3.2-1B-KK-SGR-Fable-No-Distance-GPT-OSS-Seed42` es un ajuste fino (fine-tune) del modelo `unsloth/Llama-3.2-1B-Instruct`, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generación de texto de tipo decoder-only transformer con 1.235.814.400 parámetros (aproximadamente 1,2 mil millones), derivado directamente de la familia Llama 3.2 de Meta. El nombre del repositorio sugiere un experimento de ajuste con semilla fija (Seed42) y algún tipo de configuración específica de entrenamiento (KK-SGR, Fable, No-Distance, GPT-OSS), aunque la model card no documenta el significado de estas etiquetas ni el procedimiento exacto seguido.

El modelo hereda la arquitectura y la ventana de contexto de Llama 3.2 1B Instruct, pensada para tareas ligeras de generación y conversación en inglés. Su relevancia es limitada: se trata de un experimento de la comunidad con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica más allá de la plantilla estándar de Unsloth. Resulta útil, por tanto, como ejemplo de fine-tune de bajo coste sobre una base pequeña, no como modelo de referencia para producción.

La licencia es Apache 2.0, lo que permite uso comercial y modificación, pero la ausencia de datos sobre el dataset de ajuste y sobre el proceso de entrenamiento limita seriamente su evaluabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 1.235.814.400 (≈1,2 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama 3.2 1B Instruct, típicamente 128 000 tokens, sin confirmar en esta ficha) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización posterior vía GGUF/AWQ/GPTQ, no documentada por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 7,4 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm y activación SwiGLU, tal como define Meta para la familia Llama 3.2. El modelo base fue publicado por Unsloth en formato listo para ajuste eficiente, y este fine-tune se ha entrenado con Unsloth y la librería TRL de Hugging Face, según indica la propia model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO o técnicas de alineación adicionales, ni sobre hiperparámetros relevantes (learning rate, epochs, LoRA frente a full fine-tune). El sufijo "Seed42" del nombre apunta a un experimento con semilla fija, pero no hay documentación que lo confirme. Tampoco se detalla ninguna innovación técnica más allá del uso de Unsloth para acelerar el entrenamiento (la model card afirma "2x faster").

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad baja o media, limitado por el tamaño de 1,2 B parámetros.
- Generación de código sencillo y resolución de problemas matemáticos elementales, sin garantías de calidad por falta de benchmarks.
- Soporte de plantilla de chat conversacional (formato Llama 3.2 Instruct).
- Compatibilidad con `text-generation-inference` y `transformers`, según los tags del repositorio.
- Capacidades multilingües: limitadas al inglés declarado; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: al ser un modelo de 1,2 B parámetros, se puede desplegar en una sola GPU consumer para validar flujos de diálogo antes de escalar a modelos mayores.
- Experimentación académica con fine-tuning: sirve como ejemplo reproducible de ajuste sobre Llama 3.2 1B Instruct con Unsloth y TRL, útil para comparar metodologías de entrenamiento.
- Generación de texto de bajo coste en entornos con recursos limitados: tareas como resumen de textos cortos, reescritura o clasificación generativa donde la latencia y el coste importan más que la calidad puntera.
- Clasificación y etiquetado de textos en inglés: el modelo puede adaptarse a tareas de extracción de información simple mediante prompts, aunque sin garantías de robustez por falta de evaluación.
- Educación y demostraciones: adecuado para mostrar el ciclo completo de publicación de un fine-tune en Hugging Face (model card, pesos, licencia).
- Base para nuevos ajustes: al estar bajo Apache 2.0 y en formato safetensors estándar, puede reutilizarse como punto de partida para fine-tunes posteriores con LoRA o QLoRA.
- Generación de código auxiliar en scripts pequeños: útil para autocompletar fragmentos sencillos en inglés, no recomendado para producción crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 1,3-1,5 GB de pesos.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): en torno a 0,7-1 GB de pesos, lo que permite ejecución en GPUs consumer muy modestas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es más que suficiente; también cabe en GPUs de 8 GB e incluso en sistemas con 4-6 GB mediante cuantización.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas actuales, y también en CPU con llama.cpp u Ollama usando cuantización GGUF.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag oficial), vLLM, llama.cpp, Ollama y LM Studio (previa conversión a GGUF, no incluida en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (1,2 B) se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `lugman/Llama-3.2-1B-KK-SGR-Fable-No-Distance-GPT-OSS-Seed42` | 1,2 B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune comunitario sin benchmarks |
| `unsloth/Llama-3.2-1B-Instruct` (modelo base) | 1,2 B | 128 000 tokens (según Meta) | Apache 2.0 | Hugging Face | Base oficial Instruct, ampliamente evaluada |
| `meta-llama/Llama-3.2-1B-Instruct` | 1,2 B | 128 000 tokens | Llama 3.2 Community License | Hugging Face, Meta | Modelo original de Meta |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5 B | 32 768 tokens | Apache 2.0 | Hugging Face | Alternativa multilingüe de tamaño similar |

La comparativa se limita a parámetros, contexto y licencia: no hay datos de rendimiento publicados para el modelo de lugman que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evaluación publicada de MMLU, HumanEval, GSM8K ni de ninguna otra métrica, por lo que su calidad real es desconocida.
- Documentación mínima: la model card es la plantilla por defecto de Unsloth, sin información sobre dataset, hiperparámetros ni propósito del ajuste.
- Riesgo de alucinación: al ser un modelo de 1,2 B parámetros, la tasa de alucinación es previsiblemente alta en tareas de conocimiento factual.
- Sesgos: no documentados; hereda los sesgos del corpus de entrenamiento de Llama 3.2, no auditados en este fine-tune.
- Limitación de idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Contexto: aunque el modelo base soporta ventanas largas, no se confirma que este fine-tune preserve esa capacidad ni que se haya entrenado con secuencias largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base original de Meta si se redistribuye.
- Advertencia para producción: con cero descargas y cero likes, no hay evidencia de uso real ni de validación por parte de la comunidad; no se recomienda para sistemas en producción sin una evaluación propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-SGR-Fable-No-Distance-GPT-OSS-Seed42
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
