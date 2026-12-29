# alexLam03/MiniCPM5-2B-DSpark-MLX-4bit

## Resumen

MiniCPM5-2B-DSpark-MLX-4bit es una conversión no oficial a MLX 4-bit del modelo draft openbmb/MiniCPM5-2B-DSpark, publicada por alexLam03. No es un modelo autónomo: es un draft model de decodificación especulativa diseñado para acelerar la inferencia de MiniCPM5-2B mediante el mecanismo DSpark, que propone hasta 7 tokens en una sola pasada para que el modelo objetivo los verifique simultáneamente.

El repositorio ocupa 0,2 GB y el autor indica que el archivo pesa 182 MB. Se trata de una cuantización 4-bit, grupo de tamaño 64, con redondeo afín estándar de MLX y sin calibración, donde las capas lineales y la cabeza Markov están cuantizadas mientras que las normas y la cabeza de confianza permanecen en BF16. La conversión se basa en la revisión `a63eb96b9bba7e999639d3fe3b6d70a0ea38eabd` del repositorio original y conserva la licencia Apache 2.0.

Su relevancia es acotada y muy específica: permite aplicar decodificación especulativa sobre un Mac con Apple Silicon (probado en un M4 Pro con 24 GB), reduciendo la latencia en texto predecible como matemáticas o código. La model card advierte de que no incluye script de uso en Python ni el port a Swift del drafter, y de que no se ha probado con otros runtimes de MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) de tipo draft model con cabeza Markov y cabeza de confianza; tags: qwen3, speculative-decoding, dspark |
| Parametros totales | No disponible (el conteo de parametros del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit, group size 64, redondeo afin estandar de MLX sin calibracion; normas y cabeza de confianza en BF16 |
| Idiomas soportados | No disponibles (no declarados en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo se presenta como un draft model para decodificación especulativa bajo el esquema DSpark. La arquitectura se etiqueta como Qwen3 y el runtime necesita una implementación de DSpark capaz de leer los estados ocultos de las capas objetivo indicadas en `target_layer_ids`. En cada pasada el drafter propone hasta 7 tokens y MiniCPM5-2B los valida en paralelo; las propuestas incorrectas se descartan, de modo que el draft model afecta a la velocidad y no al contenido generado por el modelo objetivo.

La conversión modifica `model.safetensors` cuantizando a 4 bits las capas lineales y la cabeza Markov (grupo 64, redondeo afín estándar, sin calibración), manteniendo en BF16 las normas y la cabeza de confianza, y añade los parámetros de cuantización a `config.json`. Los nombres de los tensores no cambian. Al igual que en el original, los embeddings de tokens no están incluidos y deben tomarse del modelo objetivo. No hay detalles de dataset de entrenamiento, número de tokens ni fases de RLHF/DPO en la información disponible.

## Capacidades

- Decodificación especulativa: propone hasta 7 tokens por pasada para que el modelo objetivo los verifique de forma conjunta.
- Modelo auxiliar de aceleración: no genera respuestas de manera autónoma; requiere MiniCPM5-2B como modelo objetivo.
- Soporte de longitud de draft adaptativo: el autor indica que la longitud del borrador se eligió automáticamente, hasta reducirla a cero (sin drafting).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo; el repositorio se limita a text-generation como modelo draft.
- No se documenta un modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: usar el drafter junto a MiniCPM5-2B en una app nativa con MLX (probado con mlx-swift-lm) para reducir la latencia en Mac con Apple Silicon.
- Resolución de problemas matemáticos o razonamiento paso a paso: el autor reporta una ganancia aproximada de x1,3 en matemáticas frente al modelo objetivo solo, por ser texto predecible.
- Generación de código asistida en local: con una ganancia reportada de x1,0 en código, funciona como complemento sin perjuicio ni beneficio medible en ese dominio.
- Prototipado de pipelines de decodificación especulativa: sirve para integrar el esquema DSpark con estados ocultos de capas objetivo en un runtime MLX propio.
- Evaluación de cuantización 4-bit de draft models: el repo permite comparar calidad y velocidad de un drafter cuantizado a 4-bit frente al original BF16 de OpenBMB.
- Integración en apps Swift de escritorio: para desarrolladores que implementen el port a Swift del drafter, encajando en un flujo MLX nativo.

## Benchmarks y rendimiento

El autor publica velocidades relativas frente al modelo objetivo solo, medidas en un Apple M4 Pro con 24 GB, en una app nativa Swift sobre mlx-swift-lm y con el razonamiento desactivado:

| Dominio | Velocidad relativa |
|---|---|
| Matematicas | x1,3 |
| Codigo | x1,0 |
| Texto libre | x1,0 |

El propio autor advierte de que son cifras aproximadas: tres prompts por columna y otra carga ejecutándose en la misma GPU. En texto libre no hay ganancia y la longitud de draft se ajustaba automáticamente, pudiendo quedar en cero. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 0,2 GB y el autor indica 182 MB para el archivo de pesos, pero el conteo de parámetros no está verificado y no se infiere VRAM a partir de él.
- GPU recomendadas y probadas: Apple M4 Pro con 24 GB, en app nativa Swift con mlx-swift-lm.
- Compatibilidad consumer: orientado a Apple Silicon mediante MLX; no hay datos sobre GPUs NVIDIA ni sobre otros equipos.
- Opciones de despliegue: runtime MLX con implementación de DSpark que lea los estados ocultos de las capas listadas en `target_layer_ids`; no se ha probado con otros runtimes MLX ni se incluye script en Python, y el port a Swift del drafter no está en el repositorio.
- Latencia y throughput: no disponibles; solo se reportan las velocidades relativas de la tabla de benchmarks (x1,3 en matemáticas, x1,0 en código y texto libre).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-DSpark-MLX-4bit | No disponible | No disponible | x1,3 matematicas, x1,0 codigo/texto libre (M4 Pro) | Apache 2.0 | Hugging Face (mlx, safetensors) |
| openbmb/MiniCPM5-2B-DSpark | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| MiniCPM5-2B (objetivo) | No disponible | No disponible | Base de referencia para las velocidades relativas | No disponible | Hugging Face |

No hay en la información proporcionada datos de parámetros, contexto ni benchmarks de los modelos comparados; la única comparación publicada es la ganancia relativa frente al objetivo solo.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona acoplado a MiniCPM5-2B y necesita un runtime con implementación de DSpark.
- No incluye token embeddings; deben obtenerse del modelo objetivo.
- No se incluye script de uso en Python y el port a Swift del drafter no está en el repositorio; los archivos no se han probado con otros runtimes MLX.
- Las ganancias de velocidad parecen limitarse a texto predecible (matemáticas); en código y texto libre no hay mejora medible en las pruebas del autor.
- Las mediciones son aproximadas: tres prompts por columna y carga concurrente en la GPU, en un único equipo (M4 Pro 24 GB).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un drafter, las propuestas incorrectas se descartan, pero no hay evaluación de sesgos publicada.
- La conversión 4-bit se hizo sin calibración, lo que puede degradar la tasa de aceptación del borrador frente al original.
- Licencia Apache 2.0 permite uso comercial, pero la conversión no está respaldada por OpenBMB.
- Idiomas soportados no declarados en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexLam03/MiniCPM5-2B-DSpark-MLX-4bit
- Modelo base (draft original): https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-2B
- Runtime Swift de MLX: https://github.com/ml-explore/mlx-swift-lm
- Licencia: https://huggingface.co/alexLam03/MiniCPM5-2B-DSpark-MLX-4bit/blob/main/LICENSE
