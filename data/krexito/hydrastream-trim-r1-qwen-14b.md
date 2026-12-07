# krexito/hydrastream-trim-r1-qwen-14b

## Resumen

HydraStream-Trim es un cartucho de adaptación ligera (`.hstream`) de 1,34 MB que se acopla a un modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B` completamente congelado para comprimir el razonamiento verboso que el modelo emite entre etiquetas think. Lo desarrolla el usuario `krexito` y se publica bajo licencia Apache 2.0. No es un modelo completo: es un conjunto de actualizaciones residuales de bajo rango que se inyectan en capas concretas del transformer base.

El problema que aborda es la verbosidad del razonamiento de DeepSeek-R1: en tareas de matemáticas con presupuesto de generación fijo, el modelo base consume cientos de tokens en cadenas de pensamiento antes de llegar a la respuesta, lo que agota el límite y degrada la precisión. El cartucho reduce el número de tokens think en aproximadamente 3 veces en GSM8K y 1,9 veces en MATH-500, mejorando simultáneamente la exactitud bajo esos presupuestos fijos.

Técnicamente, el cartucho lee activaciones de la capa 24 del modelo congelado y escribe actualizaciones residuales en 8 de las 48 capas tardías (32, 34, 36, 38, 40, 42, 44, 46). Su desactivación restaura el modelo base de forma bit-exacta, con diferencia máxima de logits de 0.000000, lo que lo convierte en una intervención reversible y no destructiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cartucho de adaptación sobre transformer decoder (Qwen2.5-14B, base DeepSeek-R1-Distill-Qwen-14B); lectura de activaciones en capa 24, escritura residual en 8 de 48 capas |
| Parámetros totales | No disponible (el cartucho ocupa 1,34 MB en formato 2-bit; el modelo base tiene 14B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base DeepSeek-R1-Distill-Qwen-14B) |
| Tipos de cuantización | Cartucho empaquetado en 2-bit (group-64); funciona con base en BF16 y en 4-bit NF4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hstream` (cartucho propio); modelo base en safetensors |

## Arquitectura y entrenamiento

El cartucho no modifica los pesos del modelo base. Se compone de dos mitades: una mitad de lectura (`Read`) que extrae activaciones de la capa 24 del transformer congelado, y una mitad de escritura (`Write`) que genera actualizaciones residuales inyectadas en las capas 32, 34, 36, 38, 40, 42, 44 y 46. Solo se entrena la mitad de escritura; la de lectura permanece congelada. El mecanismo de desacoplamiento es bit-exacto: al desactivar el cartucho, la diferencia máxima de logits respecto al modelo original es de 0.000000.

El entrenamiento se realizó en dos etapas. La primera, de auto-destilación con warm-start, recolectó 76 trazas cortas y verificadas de GSM8K generadas por el propio modelo base de 14B (con un máximo de 340 tokens) y entrenó 280 pasos solo sobre los parámetros de escritura, con una penalización KL de prosa (`prose_kl = 1.0`) calculada sobre WikiText-2 para evitar degradación del lenguaje general. La segunda etapa aplicó GRPO (Group Relative Policy Optimization) con 35 actualizaciones de política, tamaño de grupo G=4, una recompensa que combina corrección y brevedad, y un ancla KL de 0.02, retropropagando estrictamente a través de la mitad de escritura. El pico de VRAM durante el entrenamiento fue de 21,96 GB en una A100-40GB. Finalmente, el cartucho se empaquetó con cuantización 2-bit group-64 en un archivo de 1.372,6 KB.

## Capacidades

- Compresión de cadenas de razonamiento: reduce el número de tokens emitidos entre etiquetas think en tareas matemáticas, manteniendo o mejorando la exactitud bajo presupuestos de generación fijos.
- Razonamiento matemático: hereda las capacidades del modelo base DeepSeek-R1-Distill-Qwen-14B y las potencia en escenarios con límite de tokens.
- Preservación de prosa: la perplejidad en WikiText-2 mejora ligeramente con el cartucho acoplado (9,449 a 9,187), lo que indica que no degrada la generación de texto general.
- Reversibilidad bit-exacta: permite activar y desactivar el cartucho en tiempo de inferencia sin pérdida de fidelidad respecto al modelo base.
- Compatibilidad con cuantización: funciona tanto con el modelo base en BF16 como cuantizado en 4-bit NF4 con bitsandbytes.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas del cartucho; estas dependerían del modelo base.

## Casos de uso

- Evaluación de modelos de razonamiento con presupuesto fijo: el cartucho permite medir la precisión del modelo base cuando la generación está limitada a 512 o 1024 tokens, escenario habitual en benchmarks y APIs con límite de salida, evitando que las cadenas de pensamiento consuman todo el presupuesto.
- Despliegue en producción con latencia controlada: al reducir los tokens think en aproximadamente 3 veces en GSM8K, disminuye el tiempo de generación y el coste por consulta en tareas matemáticas, sin necesidad de reentrenar el modelo base.
- Sistemas de tutoría matemática automatizada: el modelo puede resolver problemas paso a paso con razonamientos más concisos, lo que facilita la lectura de las explicaciones intermedias por parte del estudiante y reduce la longitud de las respuestas.
- Investigación sobre control de verbosidad en modelos R1: el cartucho sirve como caso de estudio reproducible de intervención ligera sobre activaciones con entrenamiento GRPO, útil para quienes investigan técnicas de compresión de razonamiento.
- Pipelines de evaluación comparativa: al ser desactivable de forma bit-exacta, permite alternar entre el modelo base y la versión comprimida en el mismo proceso de inferencia, facilitando experimentos A/B controlados.
- Prototipado con recursos limitados: el cartucho de 1,34 MB se descarga y acopla sobre una instancia del modelo base en 4-bit NF4, lo que permite probar la mejora en una única GPU de 40 GB (A100) o en configuraciones consumer con suficiente VRAM para el modelo cuantizado.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre DeepSeek-R1-Distill-Qwen-14B en NF4 sobre A100-40GB, con prompt estándar (sin instrucciones de brevedad) y presupuesto fijo de generación:

| Métrica | Base 14B congelado (NF4) | + HydraStream-Trim (2-bit) | Delta |
|---|---|---|---|
| GSM8K (n=64, prompt estándar, límite 512 tokens) | 29,69% | 85,94% | +56,25 pts (2,89x) |
| GSM8K, media de tokens think | 490,5 | 164,7 | 2,98x más corto |
| MATH-500 zero-shot OOD (n=48, límite 1024 tokens) | 43,75% (913,2 think) | 52,08% (482,5 think) | +8,33 pts (1,89x más corto) |
| Perplejidad WikiText-2 (prose guard) | 9,449 | 9,187 | -0,262 (mejora) |
| Diferencia máxima de logits al desacoplar | 0,0 | 0,000000 | Bit-exacta |
| Tamano del cartucho (`.hstream` 2-bit) | — | 1,34 MB (1.372,6 KB) | — |

El autor indica que el cartucho se entrenó exclusivamente con 76 trazas de GSM8K y 35 actualizaciones GRPO, y que generaliza zero-shot a MATH-500. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: depende del modelo base. DeepSeek-R1-Distill-Qwen-14B en 4-bit NF4 requiere aproximadamente 9-10 GB de VRAM para los pesos, más overhead de activaciones y caché KV; en BF16 requiere alrededor de 28 GB. El cartucho añade solo 1,34 MB.
- GPU recomendadas: A100-40GB es la configuración usada en los benchmarks del autor. Una RTX 4090 (24 GB) puede ejecutar el modelo base en NF4 con holgura; en BF16 no cabe.
- GPU consumer: sí es viable en RTX 4090, RTX 3090 (24 GB) y GPUs con 16 GB o más usando cuantización NF4, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: el cartucho requiere la librería `hydrastream_trim` (HydraStreamTrimManager) junto con `transformers` y `bitsandbytes`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de latencia o throughput; la reducción de tokens think (2,98x en GSM8K) implica una disminución proporcional en el tiempo de decodificación bajo presupuestos fijos.

## Comparativa con modelos similares

No se dispone de información sobre cartuchos o adaptadores comparables en la documentación proporcionada. La comparación más directa es con el propio modelo base sin el cartucho:

| Modelo | Parámetros | Contexto | GSM8K (512 tokens) | MATH-500 (1024 tokens) | Licencia |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B (base, NF4) | 14B | No disponible | 29,69% | 43,75% | MIT (modelo base) |
| + HydraStream-Trim | 14B + 1,34 MB | No disponible | 85,94% | 52,08% | Apache 2.0 |

No se conocen otras alternativas de compresión de razonamiento con las que comparar en la información disponible.

## Limitaciones y advertencias

- El cartucho está entrenado exclusivamente con trazas de GSM8K y actualizaciones GRPO sobre ese dominio; su generalización a otras tareas de razonamiento (código, lógica formal, matemáticas de nivel superior) no está verificada más allá de MATH-500.
- Los benchmarks publicados usan muestras pequenas (n=64 en GSM8K, n=48 en MATH-500), lo que limita la significación estadística de las diferencias reportadas.
- El modelo base es una destilación de DeepSeek-R1 sobre Qwen de 14B; conserva los sesgos y riesgos de alucinación del modelo original, que no se documentan en la model card.
- La licencia Apache 2.0 se aplica al cartucho, pero el uso del modelo base está sujeto a la licencia del DeepSeek-R1-Distill-Qwen-14B, que debe verificarse por separado.
- El despliegue requiere una librería específica (`hydrastream_trim`) que no está integrada en los runners de inferencia habituales (vLLM, llama.cpp, TGI), lo que limita su uso en producción estándar.
- No se documentan idiomas soportados ni comportamiento multilingüe del cartucho; cualquier limitación idiomática proviene del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere que el artefacto puede no estar completamente subido o verificado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krexito/hydrastream-trim-r1-qwen-14b
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
