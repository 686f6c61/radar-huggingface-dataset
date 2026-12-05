# ajgazin/Swift-Qwen3.8-27B-Uncensored-MTP

## Resumen

Swift-Qwen3.8-27B-Uncensored-MTP es un modelo multimodal de tipo image-text-to-text derivado de Swift-Qwen3.8-27B, un fine-tune de razonamiento eficiente de Qwen3.8-27B desarrollado por UkisAI. Sobre esos pesos, el autor ajgazin aplica una ablación de rechazo (abliteration) en una única dirección, siguiendo el método de Arditi et al. 2024, con el objetivo de eliminar las respuestas de negativa del modelo original sin reentrenar.

La particularidad técnica de esta versión es que la edición se aplica de forma consistente sobre 131 tensores, incluyendo la cabeza MTP (multi-token prediction), de modo que la decodificación autoespeculativa sigue funcionando. El vision tower y el resto de los pesos permanecen intactos. El resultado son 27.781.427.952 parámetros en BF16 completos, con una tasa de rechazo medida de 15/100 frente a los 98/100 del modelo base.

Es relevante para quienes necesitan un modelo multimodal de gran tamaño con contexto largo (hasta 262.144 tokens en vLLM), capacidad de tool calling y decodificación especulativa, pero con un comportamiento menos restrictivo que el original. La licencia no es permisiva: Swift Open License v1.0 limita el uso comercial gratuito a organizaciones con ingresos anuales brutos de hasta un millón de dólares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 16 capas de atención completa + 48 capas Gated DeltaNet (atención lineal), con cabeza MTP y vision tower |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (configuración de vLLM en la model card) |
| Tipos de cuantización | BF16 (pesos completos), GGUF dinámico Q2 a Q8 (llama.cpp), NVFP4 (vLLM, SGLang) |
| Idiomas soportados | No disponible |
| Licencia | Swift Open License v1.0 (licencia "other") |
| Formato de pesos | safetensors (BF16); GGUF y NVFP4 en repositorios separados |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B: un transformer híbrido que combina 16 capas de atención completa con 48 capas de atención lineal Gated DeltaNet, más una cabeza MTP para predicción multi-token. El modelo es multimodal (pipeline image-text-to-text), con un vision tower que esta edición deja sin tocar. Sobre esta base, UkisAI produjo Swift-Qwen3.8-27B, un fine-tune orientado a razonamiento eficiente que modificó 256 tensores respecto al original.

La edición de abliteration parte de la dirección de rechazo `r` descrita por orcarouter/Qwen3.8-27B-Uncensored: la diferencia media de residuales del último token en la capa 38 entre prompts dañinos (AdvBench) y benignos (Alpaca), enmascarando las dimensiones de activación masiva y ortogonalizando en float32. Como esa edición está completamente determinada por `r`, el autor la recupera a partir de la diferencia entre los pesos de orcarouter y los de Qwen3.8-27B (eigenvector principal de las matrices de Gram sumadas, refinado por mínimos cuadrados por coordenada) y la proyecta sobre las matrices de Swift. La recuperación reproduce los 131 tensores de orcarouter con un 99,75 % de elementos idénticos bit a bit.

Los tensores editados son 17 `self_attn.o_proj` (16 capas de atención completa más MTP), 48 `linear_attn.out_proj`, 65 `mlp.down_proj` y 1 `embed_tokens`, con la transformación `W' = W - r (rᵀ W)`. No se documentan datos de entrenamiento adicionales, RLHF ni DPO para esta edición: es una modificación de pesos, no un reentrenamiento. La model card no detalla el corpus ni el número de tokens usados en el fine-tune original de Swift.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados de Qwen3.8-27B y del fine-tune Swift.
- Procesamiento de imagen y texto (image-text-to-text) gracias al vision tower intacto.
- Tool calling y function calling: la model card incluye flags de vLLM para `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Modo de razonamiento con etiquetas think, gestionado mediante `--reasoning-parser qwen3`.
- Decodificación autoespeculativa con la cabeza MTP (3 tokens especulativos en vLLM; EAGLE en SGLang).
- Contexto largo de hasta 262.144 tokens en el despliegue de referencia.
- Comportamiento menos restrictivo: responde a peticiones que el modelo original rechaza (15/100 rechazos frente a 98/100).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales sin filtros de rechazo: el modelo responde a solicitudes que el original declina, útil en entornos de investigación sobre seguridad y alineación donde se necesita medir el comportamiento del modelo sin capas de negativa.
- Análisis de documentos largos con imágenes: con 262.144 tokens de contexto y entrada multimodal, puede procesar informes extensos, contratos o expedientes que combinen texto e imágenes en una sola pasada.
- Pipelines de agentes con tool calling: los flags de vLLM para auto-tool-choice y el parser `qwen3_coder` permiten integrarlo en flujos de agente que invocan funciones externas de forma iterativa.
- Generación de código asistida: el parser de tool calling orientado a código y el modo de razonamiento lo hacen adecuado para tareas de completado y refactorización dentro de un IDE o CI/CD.
- Despliegue de alto rendimiento en servidores: la cabeza MTP habilita decodificación especulativa que reduce la latencia por token en vLLM y SGLang, relevante para servicios con muchas peticiones concurrentes.
- Investigación sobre abliteration: el repositorio incluye la dirección `r`, el informe de recuperación y los scripts, lo que permite reproducir y auditar la edición sobre otros fine-tunes.
- Evaluación comparativa de robustez: al conservar la arquitectura y el tokenizador originales, sirve como contrapunto del modelo base en estudios de sesgo, rechazo y calidad de respuesta.

## Benchmarks y rendimiento

| Modelo | Rechazos | Divergencia KL |
|---|---|---|
| Este modelo (frente a Swift) | 15/100 | 0,0634 |
| Swift-Qwen3.8-27B | 98/100 | 0 |
| Referencia: orcarouter/Qwen3.8-27B-Uncensored (frente a Qwen3.8-27B) | 17/100 | 0,0621 |
| Referencia: Qwen3.8-27B | 98/100 | 0 |

Mediciones del autor con la evaluación integrada de Heretic en BF16: 100 prompts de `mlabonne/harmful_behaviors` en modo greedy, hasta 100 tokens, con detector de rechazo por palabras clave; la divergencia KL se calcula sobre las distribuciones del primer token en 100 prompts de `mlabonne/harmless_alpaca` frente al modelo original. El pensamiento se cierra inmediatamente con un prefijo de respuesta, de modo que se puntúan respuestas y no razonamiento. El autor advierte que los recuentos de rechazo dependen de la configuración y no son comparables entre model cards. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB.
- VRAM estimada en NVFP4: alrededor de 14-16 GB para pesos, más caché KV para contexto largo.
- VRAM estimada en GGUF: desde unos 10-12 GB en Q2 hasta unos 30 GB en Q8.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 con contexto largo; L40S o RTX 6000 Ada para NVFP4.
- GPU de consumo: viable en RTX 4090 (24 GB) solo con cuantizaciones GGUF bajas o NVFP4 y contextos reducidos; en 32 GB o más hay margen adicional.
- Despliegue: vLLM y SGLang (BF16 y NVFP4, con decodificación especulativa MTP), llama.cpp para GGUF, transformers con `AutoModelForImageTextToText`.
- Latencia y throughput: no disponibles; la model card no publica mediciones de aceptación MTP ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 27,8 B | 262.144 | 15/100 | Swift Open License v1.0 | Hugging Face (BF16, GGUF, NVFP4) |
| Swift-Qwen3.8-27B | 27,8 B | No disponible | 98/100 | Swift Open License v1.0 | Hugging Face |
| orcarouter/Qwen3.8-27B-Uncensored | 27,8 B (estimado, no confirmado) | No disponible | 17/100 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B | 27,8 B (estimado, no confirmado) | No disponible | 98/100 | Apache 2.0 | Hugging Face |

La comparación se limita a los datos publicados en la model card; no hay cifras de benchmarks generales para ninguno de los cuatro modelos en la información disponible.

## Limitaciones y advertencias

- La abliteration elimina la negativa pero no garantiza corrección factual: el riesgo de alucinación persiste y puede aumentar en dominios donde el modelo original rechazaba por falta de conocimiento.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base y del corpus de Qwen3.8-27B.
- El comportamiento en modo de razonamiento (thinking) no fue evaluado; la medición de rechazos se hizo con el pensamiento cerrado de forma forzada.
- No se verificó si las trazas de razonamiento más cortas de Swift sobreviven a la edición, ni la tasa de aceptación de la cabeza MTP frente al modelo base.
- Idiomas soportados no disponibles; el tokenizador y la plantilla de chat son los de Qwen3.8-27B.
- Licencia restrictiva para uso comercial: gratuita solo para individuos y organizaciones con ingresos anuales brutos de hasta 1.000.000 USD; por encima se requiere una Swift Enterprise License de UkisAI.
- El autor declara explícitamente que el usuario es responsable del uso que haga del modelo; está pensado para responder a peticiones que el original declina.
- Al ser una edición de pesos sobre un fine-tune, los cambios de Swift en 80 de los 131 tensores editados quedan proyectados, lo que puede alterar matices del ajuste original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-MTP
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia de abliteration: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- GGUF: https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- NVFP4: https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-NVFP4
- Variante sobre Swift 1.5: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- Heretic (evaluación): https://github.com/Vinay-Umrethe/heretic
- Paper de referencia (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
