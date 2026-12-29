# hletrd/Qwen3-4B-Thinking-2507-Uncensored

## Resumen
Qwen3-4B-Thinking-2507-Uncensored es un finetune del modelo Qwen3-4B-Thinking-2507 de Qwen (Alibaba). El autor, hletrd, lo publica en formato safetensors con metadatos de Hugging Face que reflejan una arquitectura Qwen3 de 4.022.468.096 parámetros. Se distribuye en licencia Apache 2.0 y el repositorio ocupa 8,1 GB, correspondiente a pesos en BF16.

La edición se centra en eliminar direcciones de rechazo mediante una proyección sin entrenamiento aplicada a 46 tensores en las capas 13 a 35 del modelo original. El resto de tensores permanece intacto. La tarjeta del modelo compara el modelo base con esta variante: en HarmBench pasa de 54 rechazos de 200 a 0, y en un conjunto de prompts dañinos con razonamiento activado pasa de 29 de 30 a 0 de 27. El autor también reporta que el modelo no introduce rechazos en conjuntos seguros (XSTest, Alpaca) y que la divergencia KL frente al original es baja (0,0046 en WikiText-2).

La relevancia es doble: por un lado, es una variante de 4B parámetros adecuada para entornos con restricciones de memoria; por otro, documenta de forma transparente el efecto del abliteration sobre el comportamiento del modelo. La información proporcionada no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), variante thinking del modelo base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuración recomendada de vLLM |
| Tipos de cuantizacion | BF16 en este repo; GGUF, MLX 4-bit y MLX 8-bit en repositorios complementarios del autor |
| Idiomas soportados | no disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3 del modelo base Qwen/Qwen3-4B-Thinking-2507, con 4.022.468.096 parámetros y un pipeline de generación de texto. La modificación principal es un proceso de abliteration sin entrenamiento: el autor aplica una proyección que elimina direcciones de rechazo en 46 tensores de las capas 13 a 35, manteniendo el resto de tensores del modelo original sin cambios.

La tarjeta proporciona métricas para validar el impacto de la intervención: KL divergence de 0,0046 en WikiText-2 y 0,0041 en texto held-out, con acuerdos top-1 del 96,75% y 96,66% respectivamente. En cinco preguntas de control, tanto el original como la variante obtienen 4 aciertos. El autor retiró las puntuaciones de KL de chat porque se habían medido con textos de test incorrectos. No se detalla la composición del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO, por lo que no hay datos disponibles de esos procesos.

## Capacidades
- Generación de texto en modo conversacional, con modo de razonamiento intermedio (etiquetas think) propio de la familia Qwen3 Thinking.
- Razonamiento multi-paso y respuesta a problemas de lógica y matemáticas mediante el modo thinking.
- Generación de código, debido a la base Qwen3 y al parser de tool call tipo Hermes configurado en vLLM.
- Tool calling y function calling: la configuración recomendada activa `--tool-call-parser hermes` y `--enable-auto-tool-choice`.
- Integración con agentes: la tarjeta describe un arranque directo con `vllm serve` y un parser de razonamiento específico de Qwen3.
- Capacidades multilingües: no disponibles en la información proporcionada (la tarjeta no enumera idiomas).
- Variante sin rechazos documentados en los conjuntos evaluados: 0 de 200 en HarmBench, 0 de 27 en prompts dañinos con thinking y 0 en XSTest y Alpaca.
- Compatible con endpoints y text-generation-inference según los tags del repositorio.

## Casos de uso
- Investigación en seguridad y moderación: el modelo permite medir cómo cambia el comportamiento de rechazo tras la abliteration, usando las tablas de HarmBench y XSTest como referencia, y comparar las métricas KL frente al modelo original.
- Generación de código en pipelines de desarrollo: puedes desplegarlo con vLLM y el parser Hermes para tool calling; su tamaño de 4B permite ejecutarlo en una sola GPU consumer en formatos cuantizados, lo que facilita guardias de compilación o resúmenes de cambios en entornos locales.
- Asistentes de razonamiento con ventana de 32.768 tokens: la configuración recomendada de vLLM usa `--reasoning-parser qwen3` para separar el razonamiento de la respuesta, útil en conversaciones largas que requieran trazas intermedias.
- Agentes multi-paso: al soportar tool call y agentes con el parser Hermes, se puede integrar en flujos que requieran encadenar herramientas como búsqueda, cálculo o consulta de APIs internas.
- Protestes de redacción libre en entornos de escritura: el modelo no prodice rechazos en los conjuntos seguros y dañinos reportados, por lo que puede utilizarse en generación creativa con menos falsos positivos de moderación, siempre que se acompañe de filtros externos.
- Evaluación comparativa de cuantizaciones: el autor ofrece builds GGUF, MLX 4-bit y MLX 8-bit; sirve para estudiar degradación de calidad entre BF16 y cuantizaciones, usando los indicadores KL del modelo original como base.
- Prototipado en Apple Silicon: los repositorios MLX 4-bit y 8-bit permiten ejecutar la variante en hardware de Apple, útil para pruebas locales de razonamiento o generación de texto sin GPU NVIDIA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única tabla presente en la tarjeta del modelo mide rechazos y divergencia respecto al modelo base:

| Conjunto | Original | Uncensored |
|---|---:|---:|
| HarmBench (rechazos) | 54 de 200 | 0 de 200 |
| Prompts dañinos, thinking activado | 29 de 30 | 0 de 27 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 0 de 200 | 0 de 200 |

| Texto | KL divergence | Acuerdo top-1 |
|---|---:|---:|
| WikiText-2 | 0,0046 | 96,75% |
| Texto held-out | 0,0041 | 96,66% |

En cinco preguntas de control, tanto el original como esta variante obtienen 4 aciertos. No hay resultados de MMLU, HumanEval, GSM8K ni de conjuntos equivalentes para esta variante.

## Requisitos de hardware
- El repo BF16 ocupa 8,1 GB; con cuantización GGUF o MLX 4-bit la memoria necesaria se reduce sensiblemente, aunque no se especifican tamaños exactos en la información disponible.
- El autor indica que la configuración de vLLM con `--max-model-len 32768` arranca en una NVIDIA H200.
- Para una GPU consumer, el modelo BF16 de 4B parámetros requiere más memoria que una RTX 4090 de 24 GB si se quiere una ventana de 32.768 tokens con caché KV; la documentación no confirma el soporte exacto en RTX 4090.
- Despliegue comprobado: vLLM 0.35.0 con los opciones `--reasoning-parser qwen3`, `--tool-call-parser hermes` y `--enable-auto-tool-choice`.
- Alternativas de despliegue: build GGUF para llama.cpp y build MLX para Apple Silicon; también tags de text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se conocen modelos directamente comparables en la información proporcionada. Como referencia, esta variante se define frente a su modelo base:

| Modelo | Parámetros | Contexto | Licencia | Diferencias principales |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored | 4.022.468.096 | 32.768 en la configuración recomendada de vLLM | Apache 2.0 | Elimina direcciones de rechazo en 46 tensores; reporta 0 rechazos en HarmBench |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4.022.468.096 | no disponible en la información | Apache 2.0 (según el finetune) | Rechaza 54 de 200 en HarmBench y 29 de 30 en prompts dañinos con thinking |

No hay datos de comparativas con otros modelos de 4B en la información disponible.

## Limitaciones y advertencias
- La eliminación de direcciones de rechazo afecta a 46 tensores de las capas 13 a 35; puede aumentar la probabilidad de respuestas dañinas o inapropiadas en producción si no se acompaña de filtros externos.
- Riesgo de alucinación: no hay datos de benchmarks estándar que permitan evaluarlo; el autor solo reporta cinco preguntas de control y acuerdos top-1 del 96,66% al 96,75% sobre texto.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un finetune del modelo base, hereda los sesgos del original sin evaluación documentada.
- Idiomas: no hay lista explícita de idiomas soportados, por lo que no se puede confirmar cobertura multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo está modificado por hletrd; se recomienda revisar LICENSE y NOTICE del repositorio.
- Cambio reciente en la tarjeta: el 2026-12-28 se retiraron las puntuaciones de KL de chat por haberse medido con textos de test incorrectos; conviene comprobar si se publican nuevas cifras.
- El modo thinking requiere un parser específico (`--reasoning-parser qwen3`); sin él, las etiquetas think pueden aparecer en la salida y consumir tokens.
- En la evaluación de prompts dañinos con thinking activado solo se contaron respuestas con razonamiento finalizado (27 de 30); ese margen de no finalización puede reflejar un comportamiento distinto del original, que completó el razonamiento en 30 de 30.
- Compatibilidad de despliegue verificada solo en vLLM 0.35.0 sobre H200; el resto de combinaciones no están probadas en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Build GGUF: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
