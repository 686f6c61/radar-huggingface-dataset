# ash-2s/qwen4-ngram-k4

## Resumen

`ash-2s/qwen4-ngram-k4` no es un modelo lingüístico completo, sino una tabla de embeddings n-gram cuantizada (denominada Engram o PLE en la model card) para el modelo Qwen4-35B-A3B. La publica el usuario ash-2s el 6 de diciembre de 2026 bajo licencia Apache 2.0, con un tamaño de repositorio de 10,6 GB. El artefacto sustituye al fichero `ngram_embedding.safetensors` del paquete oficial `turboderp/Qwen4-35B-A3B-exl3` (variante `2.17bpw_h3_ng8`).

El propósito es reducir el peso de la tabla n-gram original en BF16 mediante cuantización trellis con K=4 y 4,125 bits por peso (bpw), manteniendo la precisión en las tareas evaluadas. El autor reporta una pérdida de exactitud de fila del 6,55 % frente al 0,43 % de la versión de 8 bits, pero sin degradación medible en MMLU (65,8 % frente a 65,0 % del BF16) ni en GSM8K (91 % frente a 92 %).

Es relevante para quienes despliegan Qwen4-35B-A3B con exllamav3 y quieren ahorrar VRAM en el componente de embeddings n-gram sin sacrificar calidad. No es un modelo autónomo: requiere el resto de pesos del pack de turboderp y la librería exllamav3 1.7.0 o superior para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-gram cuantizada (Engram / PLE) para Qwen4-35B-A3B |
| Parametros totales | no disponible (fichero de 10.560.262.056 bytes) |
| Parametros activos | no aplica (no es un modelo MoE en si) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | Trellis K=4, 4,125 bpw |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exllamav3) |

## Arquitectura y entrenamiento

El artefacto es una tabla de embeddings n-gram (Engram / PLE) que forma parte de la arquitectura del modelo Qwen4-35B-A3B. No se trata de un transformer entrenado desde cero, sino de un componente auxiliar que el modelo base consulta para representar secuencias de tokens. El autor la generó con la herramienta `quantize_ngram_tables` de exllamav3 1.7.0, partiendo de la tabla original en BF16.

La cuantización emplea formato trellis con K=4 y 4,125 bits por peso, lo que reduce el tamaño del fichero a 10,56 GB. El autor incluye el sha256 (`9cc79c9d7a102147451a09e8a8a5abb91c0b66ec85adcf1eefcf66d5aae0d670`) para verificar la integridad. No se documentan datos de entrenamiento, composición del dataset ni procesos de RLHF/DPO, ya que no se entrena ningún modelo: solo se cuantiza una tabla existente.

## Capacidades

- Sustitución directa del fichero `ngram_embedding.safetensors` en el pack `turboderp/Qwen4-35B-A3B-exl3` (variante `2.17bpw_h3_ng8`).
- Compatible con exllamav3 1.7.0 o superior mediante la ruta de cuantización trellis.
- Mantiene las capacidades del modelo base Qwen4-35B-A3B (generación de texto, razonamiento, matemáticas, código) sin cambios en la lógica, ya que solo altera la representación de la tabla n-gram.
- No añade tool calling, agentes ni capacidades multimodales propias: estas dependen del modelo base.
- El autor reporta precisión equivalente al BF16 en MMLU y GSM8K con decodificación greedy y razonamiento desactivado.

## Casos de uso

- Despliegue de Qwen4-35B-A3B con exllamav3 en GPUs con VRAM ajustada: sustituir la tabla BF16 por esta versión K=4 libera espacio para el KV cache o para contextos más largos.
- Inferencia en producción con requisitos de latencia estables: al reducir el peso de la tabla, se disminuye la presión sobre la memoria y se facilita mantener el modelo cargado en una sola GPU.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de K=4 frente a 8-bit trellis y BF16 en tareas de razonamiento (MMLU) y matemáticas (GSM8K).
- Reproducción de resultados: el sha256 y las métricas publicadas permiten verificar que la tabla descargada coincide con la evaluada por el autor.
- Pipelines de CI/CD para modelos cuantizados: integrar la verificación de hash y la sustitución del fichero en el proceso de empaquetado del pack exl3.
- Investigación sobre compresión de componentes auxiliares: analizar cómo afecta la cuantización trellis K=4 a la calidad de las representaciones n-gram en modelos grandes.

## Benchmarks y rendimiento

Datos publicados por el autor (mismos pesos, solo cambia la tabla, decodificación greedy, razonamiento desactivado):

| Tabla | Error de fila | MMLU (400 preguntas) | GSM8K (100 preguntas) |
|---|---|---|---|
| BF16 original | 0 | 65,0 % | 92 % |
| Trellis 8-bit | 0,43 % | 66,5 % | 92 % |
| Esta tabla (K=4) | 6,55 % | 65,8 % | 91 % |

El autor concluye que no hay pérdida de precisión medible en estos dos benchmarks con la tabla de 4 bits.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 10,56 GB en disco; en VRAM dependerá de cómo exllamav3 cargue la tabla (no se especifica en la información disponible).
- GPU recomendadas: no disponible. El modelo base Qwen4-35B-A3B con cuantización 2,17 bpw requiere GPUs de gama alta (A100, H100 o RTX 4090/5090 con suficiente VRAM), pero el autor no detalla requisitos concretos para esta tabla.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: exllamav3 1.7.0 o superior (única librería indicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Bits por peso | Error de fila | MMLU | GSM8K | Licencia |
|---|---|---|---|---|---|
| Tabla BF16 original | 16 | 0 | 65,0 % | 92 % | Apache 2.0 (modelo base) |
| Tabla trellis 8-bit | 8 | 0,43 % | 66,5 % | 92 % | Apache 2.0 (modelo base) |
| Esta tabla (K=4) | 4,125 | 6,55 % | 65,8 % | 91 % | Apache 2.0 |

No se dispone de información sobre otras tablas n-gram cuantizadas comparables de terceros.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el pack `turboderp/Qwen4-35B-A3B-exl3` y exllamav3 1.7.0 para funcionar.
- El error de fila del 6,55 % es notablemente superior al 0,43 % de la versión de 8 bits; aunque no se refleja en MMLU ni GSM8K, podría afectar a otras tareas no evaluadas.
- Los benchmarks publicados son limitados (400 preguntas de MMLU, 100 de GSM8K) y con decodificación greedy y razonamiento desactivado; no cubren modo thinking, tool calling ni contextos largos.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas de esta tabla.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/ash-2s/qwen4-ngram-k4
- Pack del modelo base: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Librería exllamav3: no disponible en la información proporcionada
