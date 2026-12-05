# auRose94/Qwen2.5-1.5B-Instruct-waeq

## Resumen

Qwen2.5-1.5B-Instruct-waeq es una versión cuantizada del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicada por el usuario auRose94. No se trata de una cuantización convencional (como GPTQ, AWQ o GGUF), sino de una codificación experimental denominada waeq (weights-as-equations, "pesos como ecuaciones"): en lugar de almacenar cada matriz de pesos como números, cada página de 512 pesos se representa como una pequeña curva monótona más coordenadas empaquetadas en bits, y cada grupo de capas incorpora además una trayectoria continua de profundidad.

El modelo base es un transformer denso de 1.540 millones de parámetros, 28 capas, dimensión oculta 1536 y vocabulario de 151.936 entradas, con embeddings y cabeza de salida atados (tied). Sobre ese checkpoint se generan cuatro archivos en tres anchos de bits: 6,25, 5,25 y 4,25 bits por parámetro, con dos variantes de codificación (PCHIP con redondeo al nivel más cercano, PCHIP con GPTQ y DCT por bloques). El objetivo es reducir el tamaño del checkpoint entre 2,56 y 3,76 veces respecto a BF16 manteniendo la calidad del modelo original.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión poco habitual que merece evaluación crítica; por otro, sirve como referencia de un modelo pequeño (1,5B) que cabe en hardware de consumo y que, en su versión original, es un instructivo multilingüe con soporte de tool calling. El repositorio tiene 4,1 GB y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), 28 capas, hidden size 1536, embeddings y cabeza atados |
| Parametros totales | 1,54 mil millones (1.540M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5, no confirmada aqui) |
| Tipos de cuantizacion | waeq: PCHIP 6,25 bits/param, PCHIP+GPTQ 5,25 bits/param, DCT por bloques 5,25 bits/param, DCT por bloques 4,25 bits/param |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | archivos .waeq (formato propietario de la libreria waeq), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only denso con 28 capas, dimensión oculta 1536 y un vocabulario de 151.936 tokens; los embeddings de entrada y la cabeza de salida comparten pesos. La model card no documenta el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la ficha de Qwen/Qwen2.5-1.5B-Instruct.

La innovación de esta publicación es el método de codificación waeq. Cada página de 512 pesos se sustituye por una curva monótona (interpolación PCHIP o transformada DCT por bloques) más coordenadas empaquetadas en bits, y cada grupo de capas incorpora una trayectoria continua de profundidad que permite reconstruir los pesos. Los archivos se generaron con waeq 0.3.0 y 0.4.0 y se abren con waeq 0.8.0, versión que la model card fija. Tres de las cuatro variantes redondean cada peso a su nivel más cercano; la variante GPTQ no lo hace. No hay datos sobre el proceso de calibración de GPTQ ni sobre el conjunto de datos usado para medir la perplejidad más allá de las 8 pasajes fijos de 1.006 tokens mencionados.

## Capacidades

Las capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct incluyen:

- Generación de texto instructivo en formato conversacional (chat).
- Razonamiento básico y respuesta a preguntas.
- Generación de código y matemáticas de nivel introductorio, limitado por el tamaño de 1,5B.
- Soporte de tool calling / function calling (heredado de Qwen2.5 Instruct).
- Capacidades multilingües (el modelo base soporta varios idiomas; la lista concreta no está disponible en esta ficha).
- No se documenta vision, audio ni modo thinking explícito en esta variante.
- La model card demuestra continuaciones greedy coherentes con el prompt de ejemplo sobre splines cúbicos, aunque con imprecisiones técnicas en las respuestas de las variantes de 4 y 5 bits.

## Casos de uso

- Evaluación de técnicas de compresión extrema: comparar la curva calidad/tamaño de waeq frente a GPTQ, AWQ o GGUF en un modelo pequeño, midiendo perplejidad y acuerdo top-1 con el checkpoint BF16.
- Despliegue en entornos con memoria muy limitada: la variante de 4,25 bits ocupa 0,78 GiB, lo que permite ejecutar el modelo en CPU o en GPUs de gama baja con poca VRAM, a costa de una degradación medible (perplejidad x1,199).
- Investigación sobre representación de pesos como ecuaciones: estudiar si las curvas PCHIP y las trayectorias de profundidad capturan estructura entre capas, y reproducir los experimentos con la librería waeq 0.8.0.
- Prototipado de asistentes conversacionales ligeros: usar la variante de 6 bits (1,14 GiB) como sustituto casi equivalente del BF16 en demos de chat donde el espacio en disco o la memoria sean críticos.
- Pruebas de integridad y verificación criptográfica: cada archivo incluye SHA-256 del payload y del fichero, verificable con `waeq inspect FILE --verify`, útil en pipelines que requieran trazabilidad de artefactos.
- Formación y docencia: ilustrar con un caso real las diferencias entre cuantización con redondeo, GPTQ y transformadas (DCT) sobre un mismo modelo, usando las métricas publicadas (dNLL, coseno de logits, acuerdo top-1).

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de fidelidad respecto al checkpoint BF16, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación:

| Variante | Tamano | bits/param | vs BF16 | PPL | Ratio PPL | dNLL vs origen | Coseno logits | Acuerdo top-1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (Qwen2.5-1.5B-Instruct) | 2,88 GiB | 16 | 1x | 3,7470 | 1,000x | — | — | — |
| PCHIP 6 bits | 1,14 GiB | 6,25 | 2,56x | 3,7863 | 1,010x | +0,0104 ± 0,0076 | 0,9934 | 93,0% |
| PCHIP+GPTQ 5 bits | 0,96 GiB | 5,25 | 3,05x | 3,8647 | 1,031x | +0,0309 ± 0,0092 | 0,9855 | 89,5% |
| DCT 5 bits | 0,96 GiB | 5,25 | 3,05x | 3,9001 | 1,041x | +0,0400 ± 0,0143 | 0,9816 | 89,2% |
| DCT 4 bits | 0,78 GiB | 4,25 | 3,76x | 4,4946 | 1,199x | +0,1819 ± 0,0312 | 0,9319 | 80,4% |

Las mediciones se hicieron teacher-forced sobre 8 pasajes fijos (1.006 tokens con este tokenizador), emparejadas por token contra el origen, en CPU en fp32. La propia model card advierte que las diferencias inferiores a dos errores estándar deben leerse como "sin diferencia medida". No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un decodificador de 1,5B, la VRAM necesaria es modesta. Las variantes waeq ocupan en disco entre 0,78 y 1,14 GiB; en memoria, el modelo decodificado en fp32 o fp16 requiere aproximadamente 3-6 GB, más el overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090, A100, H100). En GPUs de gama alta el modelo está sobradamente dimensionado y el cuello de botella será el decodificador waeq, no la GPU.
- Cabe en GPU de consumo: sí, en todas las variantes, incluidas las de 4 bits, en tarjetas con 4 GB o más.
- Opciones de despliegue: la librería waeq 0.8.0 es la única vía documentada para abrir y ejecutar los archivos .waeq. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato no es GGUF ni safetensors.
- Latencia y throughput: no disponibles. La decodificación se realizó en CPU en fp32 para las mediciones de calidad, lo que sugiere que el rendimiento en producción no está optimizado ni documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-waeq (este) | 1,54B | no disponible | .waeq (4 variantes) | apache-2.0 | Cuantización experimental; calidad medida vs BF16 |
| Qwen2.5-1.5B-Instruct (BF16) | 1,54B | no disponible | safetensors | apache-2.0 | Referencia original; 2,88 GiB |
| Qwen2.5-1.5B-Instruct-GGUF (variantes comunitarias) | 1,54B | no disponible | GGUF | apache-2.0 | Compatible con llama.cpp/Ollama; cuantizaciones Q4_K_M, Q5_K_M, etc. |
| Qwen2.5-1.5B-Instruct-GPTQ-Int4 (variantes comunitarias) | 1,54B | no disponible | safetensors | apache-2.0 | Compatible con vLLM/TGI; cuantización estándar de 4 bits |

La comparación directa de rendimiento entre waeq y GGUF/GPTQ no está disponible en la información proporcionada; solo se ofrecen métricas de fidelidad frente al BF16 del mismo modelo.

## Limitaciones y advertencias

- Técnica experimental: waeq no es un formato estándar; requiere la librería waeq 0.8.0 y no es compatible con ecosistemas habituales (llama.cpp, vLLM, TGI, Ollama).
- La variante de 4 bits muestra una degradación clara: perplejidad x1,199, acuerdo top-1 del 80,4% y respuestas técnicamente incorrectas en el ejemplo de la model card (describe splines cúbicos como "piecewise linear").
- Las mediciones de calidad se basan en solo 8 pasajes (1.006 tokens); la propia model card advierte que diferencias inferiores a dos errores estándar no deben interpretarse como diferencias reales.
- Riesgo de alucinación inherente al modelo base de 1,5B, agravado en las variantes de menor precisión.
- No se documentan sesgos específicos ni evaluación de seguridad en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero la model card no garantiza que el formato waeq ni la librería asociada tengan la misma licencia; conviene verificar el repositorio de waeq antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se especifican los idiomas soportados ni la longitud de contexto en esta ficha; deben confirmarse en la ficha del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/Qwen2.5-1.5B-Instruct-waeq
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de la librería waeq: https://github.com/auRose94/waeq
- Archivos de la variante de 6 bits: https://huggingface.co/auRose94/Qwen2.5-1.5B-Instruct-waeq/blob/main/Qwen2.5-1.5B-Instruct-waeq-pchip-6bit.waeq
- Archivos de la variante PCHIP+GPTQ 5 bits: https://huggingface.co/auRose94/Qwen2.5-1.5B-Instruct-waeq/blob/main/Qwen2.5-1.5B-Instruct-waeq-gptq-pchip-5bit.waeq
- Archivos de la variante DCT 5 bits: https://huggingface.co/auRose94/Qwen2.5-1.5B-Instruct-waeq/blob/main/Qwen2.5-1.5B-Instruct-waeq-dct-5bit.waeq
- Archivos de la variante DCT 4 bits: https://huggingface.co/auRose94/Qwen2.5-1.5B-Instruct-waeq/blob/main/Qwen2.5-1.5B-Instruct-waeq-dct-4bit.waeq
- Métricas completas: metrics.json dentro del repositorio del modelo (no se dispone de URL directa en la información proporcionada).
