# auRose94/Qwen2.5-32B-waeq-pchip-6bit

## Resumen

Qwen2.5-32B-waeq-pchip-6bit es una codificación alternativa del checkpoint Qwen2.5-32B de Alibaba, publicada por el usuario auRose94. No es un modelo nuevo entrenado, sino una representación comprimida del modelo original mediante la técnica "weights-as-equations" (waeq), que sustituye las matrices de pesos numéricas por curvas monotónicas PCHIP de 8 nudos más coordenadas empaquetadas en 6 bits. El archivo resultante ocupa 23,85 GiB frente a los aproximadamente 65 GB del checkpoint BF16 original, es decir, 6,25 bits por parámetro y una reducción de 2,56x.

El modelo subyacente es un transformer causal denso de 32.760 millones de parámetros con la arquitectura y tokenizador de Qwen2.5-32B, incluyendo su ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante configuración). La relevancia de esta ficha radica en que demuestra una vía de compresión con pérdida muy baja (ratio de perplejidad de 1,005x y coseno de logits de 0,9981 frente al original) sin necesidad de calibración ni de compensación de error tipo GPTQ o AWQ.

La licencia es Apache 2.0, heredada del modelo base, y el código de waeq es MIT. El proyecto está en una fase muy temprana: cero descargas, cero likes, validación exclusivamente en CPU y una evaluación sobre un conjunto fijo de solo 1.006 tokens. Es una pieza interesante para investigación en compresión, no una opción lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen2.5-32B), pesos almacenados como ecuaciones PCHIP |
| Parámetros totales | 32,76 mil millones |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos del base (no verificado en este archivo) |
| Tipos de cuantización | 6,25 bits por parámetro (codec spline_quantile, 8 nudos PCHIP por página de 512 pesos, coordenadas de 6 bits) |
| Idiomas soportados | no disponible en la model card (heredados de Qwen2.5-32B: multilingüe, con foco en inglés y chino) |
| Licencia | Apache 2.0 (modelo); MIT (código waeq) |
| Formato de pesos | `.waeq` (archivo `v2_hybrid_pchip_6b.waeq`, 23,85 GiB), requiere la librería waeq para materializar pesos |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-32B, un transformer decoder-only denso de 32.760 millones de parámetros entrenado por Alibaba con datos multilingües y técnicas de alineación por RLHF/DPO. Esta versión no reentrena ni modifica la arquitectura: aplica una transformación de almacenamiento sobre los pesos ya entrenados. Cada página de 512 pesos se aproxima mediante una curva cuantílica monotónica PCHIP de 8 nudos y coordenadas de 6 bits; además, cada grupo de capas incorpora una trayectoria continua en profundidad ("depth trajectory"), y el archivo contiene 7 grupos de trayectoria y 323 tensores independientes.

La innovación es puramente de compresión y representación: los pesos se materializan por capa en tiempo de ejecución, de modo que el ahorro es de almacenamiento y de huella en carga, no de ancho de banda por token. No se usó calibración ni compensación de error (round-to-nearest puro), lo que contrasta con GPTQ o AWQ. La validación se realizó en CPU en bf16 sobre 8 pasajes fijos de 1.006 tokens, comparando perplejidad, NLL, coseno de logits y coincidencia top-1 contra el checkpoint original.

## Capacidades

- Generación de texto autoregresiva con la misma calidad que Qwen2.5-32B según la evaluación del autor (ratio de PPL 1,005x).
- Razonamiento, matemáticas y generación de código heredados del modelo base (no revalidados en esta ficha).
- Soporte multilingüe heredado de Qwen2.5-32B (inglés, chino y otros; no detallado en la model card).
- Tool calling y function calling: capacidad del base, no verificada específicamente en esta codificación.
- Modo "thinking" o razonamiento extendido: no disponible en la información proporcionada.
- Visión o audio: no disponible (Qwen2.5-32B es solo texto).
- Verificación de integridad del archivo mediante `waeq inspect --verify` y comparación coseno contra el checkpoint fuente con `waeq verify`.

## Casos de uso

- Investigación en compresión de modelos: comparar la técnica waeq con GPTQ, AWQ o GGUF sobre el mismo checkpoint y medir la degradación real en tareas downstream, aprovechando que el autor publica métricas de referencia.
- Almacenamiento y distribución de checkpoints: reducir de ~65 GB a 23,85 GiB permite alojar el modelo en repositorios y discos más pequeños, útil en entornos con cuotas estrictas.
- Despliegue en CPU con memoria limitada: con `residency="disk_stream"` y bf16 se necesita aproximadamente 70 GB de RAM libre, viable en servidores con mucha memoria pero sin GPU.
- Reproducibilidad de experimentos: el hash SHA-256 del payload y del archivo permite verificar que la copia local coincide con la publicada.
- Prototipado de pipelines de generación de texto en local: usar la API `EquationCausalLM` para generar con `do_sample=False` y comparar salidas contra el modelo original.
- Auditoría de técnicas de cuantización sin calibración: evaluar si round-to-nearest con curvas PCHIP es suficiente para tareas sensibles, dado que el autor reporta 96,1% de coincidencia top-1.

## Benchmarks y rendimiento

Evaluación publicada por el autor (teacher-forced, 8 pasajes fijos de 1.006 tokens, CPU en bf16):

| Métrica | Fuente BF16 | Archivo waeq 6-bit | Diferencia |
|---|---:|---:|---:|
| Perplejidad | 2,9854 | 2,9995 | ratio 1,005x |
| dNLL vs fuente | — | — | +0,005 ± 0,004 |
| Coseno de logits | — | 0,9981 | — |
| Coincidencia top-1 | — | 96,1% | — |

El autor indica que la diferencia está dentro de dos errores estándar de cero en este conjunto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son métricas de fidelidad respecto al checkpoint fuente, no de capacidad absoluta.

## Requisitos de hardware

- VRAM para inferencia en GPU: no disponible; el autor no publica cifras y la ruta de síntesis en GPU solo tiene un test unitario, sin benchmarks.
- RAM en CPU: aproximadamente 130 GB en float32 con caché de pesos; aproximadamente 70 GB libres en bf16 con `residency="disk_stream"`.
- GPU recomendadas: no disponible. El desarrollo se hizo en una máquina con ROCm inestable y validación en CPU.
- ¿Cabe en GPU de consumo? No de forma directa: el modelo materializa pesos por capa y el checkpoint completo en bf16 ronda los 65 GB, por encima de una RTX 4090 (24 GB). No se documenta una ruta de descarga a VRAM.
- Opciones de despliegue: exclusivamente la librería `waeq` (instalación desde GitHub) con `EquationCausalLM`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que el ahorro es de almacenamiento, no de ancho de banda por token, por lo que la velocidad de generación no mejora respecto a un checkpoint denso equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-32B (original) | 32,76B | 32.768 | safetensors BF16 | Apache 2.0 | Hugging Face, ampliamente soportado |
| Qwen2.5-32B-waeq-pchip-6bit | 32,76B | 32.768 (heredado) | `.waeq`, 6,25 bits | Apache 2.0 | Hugging Face, requiere waeq |
| Qwen2.5-32B-GPTQ / AWQ (comunidad) | 32,76B | 32.768 | safetensors 4-8 bits | Apache 2.0 | Hugging Face, soportado por vLLM/TGI |
| Qwen2.5-32B GGUF (comunidad) | 32,76B | 32.768 | GGUF Q4/Q5/Q8 | Apache 2.0 | Hugging Face, llama.cpp/Ollama |

La comparativa con GPTQ, AWQ y GGUF es cualitativa: no se dispone de métricas de perplejidad comparables publicadas en la información proporcionada para esas variantes. La ventaja de waeq es la fidelidad reportada sin calibración; la desventaja es la falta de ecosistema de despliegue.

## Limitaciones y advertencias

- Cuantización round-to-nearest sin compensación de error ni datos de calibración: la degradación puede ser mayor en tareas distintas a los 8 pasajes evaluados.
- Evaluación muy pequeña (1.006 tokens fijos): el propio autor advierte que diferencias bajo dos errores estándar deben leerse como "sin diferencia medida", no como equivalencia garantizada.
- Validación solo en CPU: la ruta GPU no tiene benchmarks y el stack ROCm del autor era inestable.
- Los pesos se materializan por capa en tiempo de ejecución: no reduce el ancho de banda de memoria por token ni acelera la generación.
- Dependencia de una librería joven (waeq v0.3.0, MIT) sin soporte en vLLM, TGI, llama.cpp u Ollama.
- Riesgo de alucinación y sesgos heredados de Qwen2.5-32B; no se han realizado evaluaciones de sesgo específicas para esta codificación.
- Idiomas soportados no documentados en la model card; se asumen los del base.
- Licencia Apache 2.0 permite uso comercial, pero el código waeq es MIT y el proyecto está en fase temprana sin garantías de mantenimiento.
- Cero descargas y cero likes en el momento de la ficha: no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/Qwen2.5-32B-waeq-pchip-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Repositorio waeq: https://github.com/auRose94/waeq
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
