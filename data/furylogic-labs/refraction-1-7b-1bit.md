# FuryLogic-Labs/Refraction-1.7B-1bit

## Resumen

Refraction 1.7B-1bit es un modelo de lenguaje de 1.700 millones de parámetros publicado por FuryLogic-Labs como vista previa de investigación, en la que todos los pesos entrenables se almacenan y entrenan con un único bit de signo por parámetro (1,25 bits por peso incluyendo escalas). Se basa en LiquidAI/LFM2-1.2B (etiquetado como LFM3 en la model card) y aplica una cuantización post-entrenamiento a 1 bit seguida de un ajuste completo a 1 bit con un optimizador MuonClip de estado de 1 bit, sin Adam ni AdamW.

El interés técnico está en el método, no en el rendimiento: demuestra que es posible entrenar de extremo a extremo un modelo de este tamaño con todos sus pesos en estado binario dentro de una única GPU de 8 GB (pico de 2,1-2,6 GiB de VRAM), reduciendo el fichero de pesos de 3,3 GiB en fp16 a 718 MiB. El propio autor advierte de que el modelo es inestable y no produce inglés coherente: la entropía cruzada fuera de corpus es 8,01 frente a 4,18 del modelo base en fp16, y las salidas codiciosas son fragmentos con forma de palabra.

Por tanto, es relevante ahora como artefacto reproducible para estudiar los modos de fallo del entrenamiento a 1 bit y la viabilidad de modelos binarios de bajo consumo, no como candidato de despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LiquidAI LFM (etiquetado lfm3 en la model card), con proyecciones de atención, FFN y convolución corta; matriz de pesos en formato de signo empaquetado |
| Parametros totales | 1,7 B (1.466 B de pesos en forma 1-bit) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1-bit por signo con una escala fp16 por grupo de 64 pesos (1,25 bpw en pesos); controles de 8-bit y 4-bit usados solo en la evaluación |
| Idiomas soportados | inglés y código (según la model card; en la práctica el modelo no genera inglés utilizable) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (718 MiB) y GGUF (718 MiB, bit-idéntico al safetensors) |
| Matrices cuantizadas | 153 (todas las de atención, FFN y convolución corta) |
| Estado del optimizador | 1 bit por parámetro (momento con signo) |
| Tamaño del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2-1.2B y comprime 153 matrices a un signo por peso agrupando cada matriz en bloques de 64 elementos, con una escala fp16 α ajustada por mínimos cuadrados (que converge a la media de |W| en lugar de max|W|). El error relativo de pesos medido sobre las 153 matrices es 0,6147, frente al suelo teórico de 0,60296 para α·sign(w) sobre una gaussiana, es decir, el codificador queda a un 1,9 % del óptimo posible con un signo por peso.

El entrenamiento a 1 bit introduce varias técnicas: gradientes exactos para la escala α sin straight-through estimator (la ruta del signo sí lo usa, matriz a matriz); una función de autograd personalizada que decodifica, multiplica y libera las matrices sin dejarlas en el grafo, bajando el pico de memoria de un OOM a 7578 MiB hasta 2212 MiB; un optimizador MuonClip con momento de 1 bit y sin Adam, con paso polar de Muon para matrices y SGD-momentum para parámetros 1-D, más feedback de error de 1 bit amortiguado (ganancia 0,5, recortado a la escala del momento); flips de signo estocásticos con probabilidad 0,01 para evitar memorizar el corpus; y activaciones de 1 bit mediante rotación de Hadamard con escala por mínimos cuadrados en forma cerrada.

El ajuste se realizó sobre 4000 secuencias de 64 tokens procedentes de 8 corpus, durante 800 pasos, con todos los 1.466 B de signos entrenables. La entropía cruzada fuera de corpus cae de forma monótona (10,22 → 9,44 → 8,43 → 8,01), lo que el autor presenta como evidencia de aprendizaje y no de memorización; una ejecución previa de 800 pasos sobre 8 secuencias colapsó a CE de corpus 0,28 y produjo basura a nivel de byte.

## Capacidades

- Generación de texto: nominalmente, pero el modelo emite fragmentos con forma de palabra, no frases; el autor lo declara no utilizable como lenguaje.
- Razonamiento y matemáticas: no disponible; no hay evidencia de ninguna capacidad de este tipo.
- Generación de código: el vocabulario incluye código y la salida de ejemplo contiene fragmentos como `def quicksort(arr):`, pero sin sintaxis ni semántica válida.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingüe: no disponible; la model card declara inglés y código, y ni siquiera el inglés es funcional.
- Capacidades especiales: no dispone de modo de razonamiento, visión ni audio. Su rasgo distintivo es el formato de pesos de 1 bit entrenable, no una capacidad de inferencia.

## Casos de uso

- Investigación sobre entrenamiento de precisión extrema: reproducir el bucle de entrenamiento a 1 bit con el optimizador MuonClip de referencia (`muonclip_1bit_ref.py`, solo numpy) en una GPU de 8 GB para estudiar la dinámica de los flips de signo y el feedback de error.
- Estudio de cuantización post-entrenamiento: comparar los controles publicados (8-bit con CE 4,1743, 4-bit con CE 4,5662, 1-bit sin entrenar con CE 10,1846) para validar empíricamente la pérdida de capacidad por bit en matrices de transformer.
- Análisis de modos de fallo: inspeccionar las salidas codiciosas documentadas para caracterizar cómo degrada un modelo cuando se le fuerza a un signo por peso sin datos suficientes de reentrenamiento.
- Docencia y divulgación: explicar de forma práctica por qué un modelo de 1 bit necesita del orden de 10¹² tokens para reaprender lenguaje (caso BitNet) frente a los 256 K tokens usados aquí.
- Validación de infraestructura de carga: usar los ficheros safetensors y GGUF bit-idénticos (diferencia máxima 0) para probar cargadores de formatos empaquetados y verificar la consistencia entre backends.
- Prototipado de memoria reducida: medir el ahorro real de 3,3 GiB (fp16) a 718 MiB y el pico de 2,1-2,6 GiB en entrenamiento como referencia para diseñar experimentos de bajo presupuesto en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta entropía cruzada fuera de corpus:

| Etapa | Entropía cruzada (fuera de corpus) |
|---|---|
| Base fp16 (LFM3-1.7B) | 4,1763 |
| Pesos 8-bit (control) | 4,1743 |
| Pesos 4-bit (control) | 4,5662 |
| Pesos 1-bit sin entrenamiento | 10,1846 |
| Pesos 1-bit, 800 pasos, 4000 secuencias | 8,0132 |
| Pesos 1-bit, CE de corpus tras la ejecución | 3,8862 |

## Requisitos de hardware

- VRAM para inferencia: el fichero de pesos ocupa 718 MiB en safetensors y 718 MiB en GGUF, frente a 3,3 GiB del modelo base en fp16; el pico de memoria en entrenamiento medido es de 2,1-2,6 GiB para el modelo completo de 1,7 B.
- GPU recomendadas: cualquier GPU con 8 GB o más para entrenamiento (el pipeline se diseñó para una única GPU de 8 GB); para inferencia basta con una GPU de consumo con unos 2 GB libres.
- GPU de consumo: sí, cabe con holgura en tarjetas de 8 GB (por ejemplo, RTX 3060, RTX 4060, RTX 3070) e incluso en GPUs con menos memoria para inferencia.
- Opciones de despliegue: carga mediante el cargador propio `refraction.py` (soporta safetensors y GGUF con `load` y `load_gguf`); también se puede cargar con la librería transformers usando `trust_remote_code` por la etiqueta custom_code. No hay integración documentada con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Precisión de pesos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Refraction 1.7B-1bit | 1,7 B (1,466 B en 1 bit) | 1-bit (1,25 bpw) | no disponible | Apache 2.0 | Vista previa inestable, no usable como lenguaje |
| LiquidAI/LFM2-1.2B (base) | 1,2 B | fp16 | no disponible | no disponible en la información | Modelo base de referencia, CE 4,18 |
| BitNet (referencia citada en la model card) | no disponible | 1-bit | no disponible | no disponible | Requiere ~10¹² tokens de entrenamiento para reaprender lenguaje |

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es inestable y no habla inglés: emite fragmentos con forma de palabra, no oraciones.
- No debe ponerse delante de usuarios ni usarse en producción de ningún tipo.
- Riesgo de alucinación extremo: la salida codiciosa documentada incluye texto sin sentido con tokens dispersos (`The capital of France is a get 1 1`, `Once upon a time, there was a oso Suc...`).
- La brecha de 3,8 nats frente al fp16 (CE 8,01 frente a 4,18) es un problema de datos, no un defecto del método: un signo por peso no puede preservar un modelo preentrenado, y aquí solo se usaron 256 K tokens frente a los ~10¹² de BitNet.
- Sesgos conocidos: no hay evaluación de sesgos en la información disponible; el modelo no genera texto evaluable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es funcionalmente apto para ello.
- Caveat de producción: la carga requiere código personalizado (`trust_remote_code`), lo que implica ejecutar código del repositorio; conviene revisar `refraction.py` antes de usarlo.
- El recuento de parámetros está marcado en la información de Hugging Face como no verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FuryLogic-Labs/Refraction-1.7B-1bit
- Modelo base: https://huggingface.co/LiquidAI/LFM2-1.2B
- Optimizador de referencia incluido en el repositorio: `muonclip_1bit_ref.py` (en el propio repositorio de Hugging Face)
- Cargador incluido en el repositorio: `refraction.py` (en el propio repositorio de Hugging Face)
- No se han encontrado otros enlaces (papers, blogs o demos) en la información proporcionada.
