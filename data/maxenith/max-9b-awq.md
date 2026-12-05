# Maxenith/MAX-9B-AWQ

## Resumen

MAX-9B-AWQ es la versión cuantizada a 4 bits con AWQ del modelo MAX-9B, un ajuste fino de Qwen/Qwen3.5-9B desarrollado por Maxenith y orientado al razonamiento matemático. El modelo parte de una arquitectura transformer densa de 8.953.803.264 parámetros (unos 8,95 mil millones) y se distribuye mediante compressed-tensors en formato safetensors, con un repositorio de 10,1 GB. Su propósito declarado es producir cadenas de razonamiento más cortas y precisas que el modelo base en tareas de matemáticas de primaria y competición.

La relevancia del modelo radica en su eficiencia de razonamiento: según la model card, en el conjunto de test completo de GSM8K (1.319 preguntas) alcanza un 94,3% de precisión generando aproximadamente un 54% menos de tokens que Qwen3.5-9B, que obtiene un 89,1%. En MATH-500 reporta un 87,0% en primera pasada y un 92,2% tras reintentar las preguntas con razonamiento truncado. Esto lo sitúa como una alternativa interesante cuando el coste por token generado importa, ya que reduce la longitud de las cadenas de pensamiento sin sacrificar exactitud.

El modelo se entrenó mediante ajuste fino sobre datos de razonamiento Open Thoughts (OpenR1-Math-220k, Mixture-of-Thoughts y OpenThoughts-114k). La versión AWQ aquí descrita está pensada para despliegue con menor huella de VRAM, mientras que la versión completa en FP16/BF16 se publica por separado. La licencia indicada en la model card es Apache 2.0, aunque el campo de licencia del repositorio de Hugging Face figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AWQ 4 bits (compressed-tensors); version base FP16/BF16 disponible por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 según la model card; campo de licencia del repo: no disponible |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

MAX-9B es un transformer denso derivado de Qwen/Qwen3.5-9B, con 8,95 mil millones de parámetros. No se trata de una arquitectura MoE ni híbrida según la información disponible. El ajuste fino se realizó sobre datos de razonamiento Open Thoughts, con tres fuentes declaradas: OpenR1-Math-220k (93.733 registros escaneados), Mixture-of-Thoughts (349.317) y OpenThoughts-114k (113.957). El modelo soporta modo de pensamiento (thinking mode), activable mediante `enable_thinking=True` en la plantilla de chat, y emplea etiquetas think para delimitar la cadena de razonamiento.

El entrenamiento no incluyó intencionadamente GSM8K, aunque el autor reconoce que no se realizó una comprobación formal de descontaminación contra el test set de GSM8K antes de la evaluación. Sí se ejecutó una auditoría de solapamiento textual normalizado contra las tres fuentes de entrenamiento: de 557.007 registros escaneados se encontraron 2 coincidencias exactas de texto de pregunta (1 en OpenR1-Math-220k, 1 en Mixture-of-Thoughts, 0 en OpenThoughts-114k). La propia auditoría advierte de limitaciones: se escanearon los repositorios completos, no necesariamente las 5.000 muestras seleccionadas de cada fuente, no cubre los datos de preentrenamiento del modelo base y no evalúa paráfrasis semánticas ni casi duplicados. No se detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso en modo de pensamiento.
- Razonamiento matemático: resolución de problemas aritméticos (GSM8K) y de competición (MATH-500) con formato de respuesta `\boxed{}`.
- Cadenas de razonamiento más compactas que el modelo base: ~54% menos tokens generados en GSM8K según la model card.
- Soporte de plantilla de chat con roles (`apply_chat_template`) y activación explícita del modo de pensamiento.
- Etiquetas think para separar razonamiento interno de respuesta final.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del repositorio).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Tutoría matemática automatizada: el modelo puede resolver problemas paso a paso con formato de respuesta verificable (`Answer:` o `\boxed{}`), lo que facilita la extracción automática de la solución y su validación en plataformas educativas.
- Generación de datasets de razonamiento sintético: gracias a su menor longitud de cadena de pensamiento (~982 tokens de media en GSM8K frente a 2.141 del base), es adecuado para producir grandes volúmenes de trazas de razonamiento a menor coste computacional.
- Evaluación y benchmarking de modelos matemáticos: sirve como referencia de razonamiento compacto para comparar precisión frente a coste de tokens en pipelines de evaluación internos.
- Asistente de resolución de problemas en atención al cliente técnica: puede descomponer consultas con cálculos (facturación, conversiones de unidades, prorrateos) manteniendo el razonamiento separado de la respuesta final.
- Despliegue en hardware con VRAM limitada: la cuantización AWQ 4 bits reduce la huella frente a la versión FP16/BF16, lo que permite servir el modelo en GPUs de consumo o en instancias más económicas para prototipos y demos.
- Integración en pipelines de CI para verificación de soluciones: el formato de respuesta delimitado permite comprobar automáticamente respuestas numéricas en tests de regresión de sistemas de razonamiento.
- Investigación sobre eficiencia de razonamiento: útil para estudiar la relación entre longitud de cadena de pensamiento y precisión, dado que el autor publica resultados por pregunta y scripts de reproducción.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Modelo | Precision | Margen 95% | Tokens generados medios | Razonamiento sin terminar |
|---|---|---|---|---|---|
| GSM8K (1.319) | MAX-9B | 94,3% | ±1,2 | 982 | 34 |
| GSM8K (1.319) | Qwen3.5-9B (base) | 89,1% | ±1,7 | 2.141 | 88 |
| GSM8K (solo ambos finalizados, 1.215) | MAX-9B | 98,0% | no disponible | no disponible | no disponible |
| GSM8K (solo ambos finalizados, 1.215) | Qwen3.5-9B (base) | 95,9% | no disponible | no disponible | no disponible |
| MATH-500 (límite 10.000) | MAX-9B | 87,0% (435/500) | no disponible | 3.126 | 55 |
| MATH-500 (reintento 16.000) | MAX-9B | 92,2% (461/500) | ±2,4 aprox. | no disponible | 27 |

Desglose por nivel en MATH-500 (primera pasada):

| Nivel | Aciertos | Precision |
|---|---|---|
| 1 | 42/43 | 97,7% |
| 2 | 89/90 | 98,9% |
| 3 | 98/105 | 93,3% |
| 4 | 117/128 | 91,4% |
| 5 | 115/134 | 85,8% |

Condiciones declaradas: modo de pensamiento activado, decodificación greedy, bf16, mismo system prompt (`You are a helpful assistant.`). En GSM8K, límite inicial de 2.048 tokens nuevos con reintento a 8.192 para preguntas truncadas; en MATH-500, límite de 10.000 con reintento a 16.000. El autor advierte que no se ejecutó comparación con el modelo base bajo las mismas condiciones en MATH-500, que no hay comprobación de descontaminación contra MATH-500 y que la decodificación greedy puede provocar bucles de repetición.

## Requisitos de hardware

- VRAM estimada para inferencia en AWQ 4 bits: el repositorio pesa 10,1 GB, por lo que se requiere aproximadamente 10-12 GB de VRAM para cargar los pesos, más margen para el contexto y el KV cache.
- GPU recomendadas: A100, H100, L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más de VRAM en cuantización AWQ 4 bits (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090). En GPUs de 8 GB no es viable sin cuantizaciones adicionales.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y otros motores compatibles con compressed-tensors/AWQ. Compatibilidad con llama.cpp/Ollama no confirmada en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. La reducción de ~54% en tokens generados en GSM8K sugiere menor tiempo de generación por consulta frente al modelo base, aunque no se aportan cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MAX-9B-AWQ | ~8,95B | no disponible | 94,3% | 92,2% (tras reintento) | Apache 2.0 (model card) | Hugging Face (AWQ y FP16/BF16) |
| Qwen3.5-9B (base) | ~9B (según nombre) | no disponible | 89,1% | no disponible | no disponible | Hugging Face |
| Alternativas de razonamiento del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas de razonamiento de tamaño similar (por ejemplo, variantes de Qwen, DeepSeek o Llama orientadas a matemáticas). La única comparación directa publicada es contra Qwen3.5-9B en GSM8K.

## Limitaciones y advertencias

- La decodificación greedy puede provocar bucles de repetición en modelos de razonamiento, lo que infla el número de respuestas sin terminar; no se han ejecutado evaluaciones con muestreo recomendado y múltiples semillas.
- Diferencias de pocos puntos en benchmarks de este tamaño quedan dentro del ruido estadístico (el propio autor estima un ruido combinado de ±2,1 en GSM8K).
- No se realizó comprobación formal de descontaminación contra el test set de GSM8K antes de la evaluación; la auditoría posterior solo detecta coincidencias exactas de texto y no cubre paráfrasis ni datos de preentrenamiento del modelo base.
- En MATH-500 no se comparó contra el modelo base bajo las mismas condiciones y no se verificó descontaminación, pese a que Open Thoughts contiene datos matemáticos.
- 27 preguntas de MATH-500 permanecieron sin terminar incluso con 16.000 tokens de límite.
- La auditoría de contaminación escaneó repositorios completos, no necesariamente las 5.000 muestras seleccionadas de cada fuente, y no audita el adaptador de identidad v5.
- Licencia: la model card indica Apache 2.0, pero el campo de licencia del repositorio figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas soportados no declarados; el comportamiento multilingüe no está documentado.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en conversaciones de contexto largo.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo de razonamiento matemático, puede producir cadenas plausibles con resultados incorrectos, especialmente en problemas de nivel 4-5 de MATH-500 (85,8% en nivel 5).
- Solo 133 descargas y 1 like en el momento de la consulta: ecosistema pequeño, sin validación independiente de los resultados.

## Enlaces

- Repositorio Hugging Face (AWQ): https://huggingface.co/Maxenith/MAX-9B-AWQ
- Versión FP16/BF16: https://huggingface.co/Maxenith/MAX-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Script de reproducción GSM8K: `gsm8k_full_final.py` (incluido en el repositorio)
- Resultados por pregunta GSM8K: `results_MAX-9B.json`, `results_Original.json` (repositorio)
- Resultados MATH-500: `evals/math500_max9b.json`, `evals/math500_rerun16k.json` (repositorio)
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
