# arnabsanyal/LazyWeights-Mistral-7B-Instruct-v0.2

## Resumen

LazyWeights-Mistral-7B-Instruct-v0.2 es una distribución cuantizada y comprimida de mistralai/Mistral-7B-Instruct-v0.2, publicada por Arnab Sanyal (con Gourav Datta y Sandeep P. Chinchali) como material del artículo *LazyWeights: Decode-on-Demand Edge LLMs* (arXiv 2611.17108). El modelo resuelve un problema concreto de despliegue en el borde: reducir el ancho de banda de memoria necesario para servir un LLM de 7B en dispositivos con recursos limitados, como las placas NVIDIA Jetson, sin sacrificar calidad de forma significativa.

La propuesta técnica no es una cuantización nueva en el sentido habitual, sino una capa de compresión sin pérdidas sobre los códigos enteros que genera GPTQ dentro de los formatos de bloque propios de llama.cpp. Los códigos se eligen con un término de entropía (λ) que los concentra en un alfabeto reducido, y después se codifican con Huffman en carriles intercalados. El resultado se ofrece en dos puntos operativos: uno con presupuesto de perplejidad de +1% sobre fp16 y otro de +3.5%.

El modelo base es un transformer denso de 7.241.732.096 parámetros con ventana de contexto de 32.768 tokens (característica de la familia Mistral 7B), licencia Apache 2.0 y capacidades conversacionales en inglés. La relevancia actual está en que demuestra una vía para servir modelos de 7B en hardware de borde con menos tráfico de memoria y un runtime CUDA específico, manteniendo compatibilidad con llama.cpp sin modificaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), modelo base Mistral-7B-Instruct-v0.2, cuantizado con GPTQ a formatos de bloque de llama.cpp y comprimido con Huffman |
| Parámetros totales | 7.241.732.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Mistral-7B-Instruct-v0.2 soporta 32.768 tokens) |
| Tipos de cuantización | IQ4_XS con ajuste GPTQ (γ=1, λ=0) y variante c=1.5; formatos GGUF de llama.cpp; bundle Huffman-codificado para el runtime llmrt |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y bundle codificado (`manifest.txt` + `weights.bin`) para el runtime CUDA propio; safetensors solo en el modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Mistral-7B-Instruct-v0.2, con atención de ventana deslizante y 32.768 tokens de contexto en su forma original. Sobre esa base, el trabajo de LazyWeights aplica GPTQ modificado: en lugar de minimizar solo el error de reconstrucción, incorpora un peso de entropía λ en la elección de códigos, de modo que la distribución de códigos enteros resultante sea más concentrada y comprima mejor. El parámetro γ controla si se comparte un paso por super-bloque (γ=1) o se mantiene el ajuste por sub-bloque de llama.cpp (γ=0), y c determina cuánto se ensancha el paso de cuantización.

Los códigos así obtenidos se codifican después con Huffman sin pérdidas en carriles intercalados, junto con las escalas del formato, en una unidad de decodificación situada entre DRAM y L2. El bundle incluye además una copia int8 de la tabla de embeddings direccionable por fila para la búsqueda de tokens, las normas y las tablas rotatorias. No se documentan en la información disponible detalles sobre el dataset de entrenamiento o ajuste del modelo base (número de tokens, composición, RLHF/DPO); esos datos corresponden a la model card original de Mistral.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Mistral-7B-Instruct-v0.2.
- Razonamiento de un solo turno y multi-turno dentro de los límites del modelo base.
- Generación de código y matemáticas básicas, según las capacidades del modelo base (no se aportan evaluaciones específicas en esta ficha).
- Ejecución en llama.cpp sin modificaciones mediante los ficheros GGUF.
- Ejecución en el runtime CUDA propio (`kernels/llmrt.cu`) en placas Jetson Orin Nano Super y Jetson Nano.
- Dos puntos operativos seleccionables según el presupuesto de perplejidad (+1% o +3.5% sobre fp16).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde con memoria limitada: el bundle Huffman-codificado reduce el ancho de banda de pesos entre un 10,0% y un 20,7% respecto a su gemelo de ancho fijo, lo que permite servir un 7B en Jetson Orin Nano Super o Jetson Nano con menos tráfico DRAM-L2.
- Despliegue embebido con llama.cpp: los GGUF se cargan en cualquier build reciente de llama.cpp (`llama-cli -m ...`), lo que facilita prototipado rápido en entornos sin toolchain CUDA propio.
- Investigación en compresión de modelos: los dos puntos operativos y los bundles permiten reproducir los experimentos del artículo sobre elección de códigos con entropía y codificación Huffman.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el ahorro en bits por peso frente a formatos estándar de llama.cpp (Q5_K_M, IQ3_M con imatrix) bajo un mismo presupuesto de perplejidad.
- Prototipos de asistentes conversacionales en inglés sobre hardware de bajo consumo, donde el contexto y el throughput son moderados.
- Docencia y experimentación con GPTQ y formatos de bloque de llama.cpp, ya que los nombres de fichero exponen los hiperparámetros (γ, λ, c) y el repositorio incluye scripts de verificación (`sha256sum -c SHA256SUMS`).

## Benchmarks y rendimiento

Los datos publicados en la información disponible se limitan a perplejidad en WikiText-2 y ahorro en bits por peso:

| Punto | GGUF | b/w | ΔPPL vs fp16 | Baseline llama.cpp (b/w) | Ahorro |
|---|---|---:|---:|---|---:|
| ≤1% | `IQ4_XS_g1_lam0.gguf` | 3,886 | +0,94% | Q5_K_M (5,668) | 31,4% |
| ≤3,5% | `IQ4_XS_g1_lam0_c1.5.gguf` | 3,422 | +1,46% | IQ3_M + imatrix (3,628) | 5,7% |

Ahorro Huffman solo (ancho fijo → codificado): 4,316 → 3,886 b/w (−10,0%) en el punto ≤1%, y 4,316 → 3,422 b/w (−20,7%) en el punto ≤3,5%. Los resultados de exactitud en tareas (HellaSwag, ARC-e, PIQA, GSM8K) y los tiempos y energía por token en Jetson Orin Nano Super y Jetson Nano se remiten al artículo y al README de GitHub, pero no se incluyen cifras en la información proporcionada. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: los GGUF ocupan 3,91 GB en disco; el bundle codificado del punto ≤1% ocupa 3,74 GB y el del punto ≤3,5% ocupa 3,33 GB. La VRAM necesaria para inferencia no se detalla en la información disponible.
- GPU recomendadas: el runtime propio está pensado para NVIDIA Jetson Orin Nano Super y Jetson Nano (según el artículo y el README de GitHub). Los GGUF pueden ejecutarse en cualquier GPU compatible con llama.cpp.
- GPU de consumo: al tratarse de un 7B en IQ4_XS (≈4 GB), es plausible que quepa en GPUs de consumo con 6-8 GB de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (build reciente; el artículo usó el commit `5d7793d`), runtime CUDA propio `llmrt` compilado desde `kernels/llmrt.cu`, y descarga vía `hf download` con verificación `sha256sum`.
- Latencia y throughput: no disponibles en la información proporcionada; se remiten al artículo y al README de GitHub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / compresión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LazyWeights-Mistral-7B-Instruct-v0.2 | 7,24B | no disponible (base: 32.768) | IQ4_XS + GPTQ con entropía + Huffman | Apache 2.0 | Hugging Face, GitHub, arXiv |
| Mistral-7B-Instruct-v0.2 (base) | 7,24B | 32.768 | fp16 / bf16 | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.2 en Q5_K_M (llama.cpp) | 7,24B | 32.768 | Q5_K_M, 5,668 b/w | Apache 2.0 | Hugging Face (TheBloke y otros) |
| Mistral-7B-Instruct-v0.2 en IQ3_M + imatrix | 7,24B | 32.768 | IQ3_M con importance matrix, 3,628 b/w | Apache 2.0 | Hugging Face |

La comparativa se limita a los baselines citados en el propio artículo; no se dispone de datos de rendimiento en tareas para establecer comparaciones adicionales con otras familias de modelos.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se documentan otros idiomas.
- Riesgo de alucinación inherente al modelo base Mistral-7B-Instruct-v0.2; no se aportan evaluaciones específicas de fidelidad.
- Sesgos conocidos del modelo base no documentados en esta ficha; deben consultarse en la model card de Mistral.
- El bundle Huffman-codificado requiere compilar y usar el runtime CUDA propio (`kernels/llmrt.cu`), lo que limita su portabilidad frente al GGUF estándar.
- Los gemelos de ancho fijo y los layouts de streaming no se suben al repositorio; deben reconstruirse a partir del GGUF.
- El tamaño en disco del bundle no es directamente comparable con el del GGUF: el bundle incluye copia int8 de embeddings, normas y tablas rotatorias, y con embeddings atados (caso SmolLM) puede resultar mayor que su GGUF.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del artículo antes de desplegar en producción.
- El repositorio tiene pocas descargas (300) y ningún like en el momento de la consulta, lo que sugiere adopción limitada y menor validación comunitaria.
- No se documentan garantías de latencia ni de throughput en producción; las mediciones del artículo se limitan a Jetson Orin Nano Super y Jetson Nano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnabsanyal/LazyWeights-Mistral-7B-Instruct-v0.2
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Artículo (arXiv 2611.17108): https://arxiv.org/abs/2611.17108
- Página del proyecto: https://arnabsanyal.com/preprint/lazyweights.html
- Código en GitHub: https://github.com/arnabsanyal/lazyWeights
- Colección LazyWeights en Hugging Face: https://huggingface.co/collections/arnabsanyal/lazyweights-6af7242c458566ddfc0b34de
- Directorio de GGUF: https://huggingface.co/arnabsanyal/LazyWeights-Mistral-7B-Instruct-v0.2/tree/main/gguf/kq
- Bundle ≤1%: https://huggingface.co/arnabsanyal/LazyWeights-Mistral-7B-Instruct-v0.2/tree/main/rt_bundles/mistral_kq_IQ4_XS_g1_lam0
- Bundle ≤3,5%: https://huggingface.co/arnabsanyal/LazyWeights-Mistral-7B-Instruct-v0.2/tree/main/rt_bundles/mistral_kq_IQ4_XS_g1_lam0_c1.5
