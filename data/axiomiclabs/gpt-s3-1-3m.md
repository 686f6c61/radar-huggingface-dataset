# AxiomicLabs/GPT-S3.1-3M

## Resumen

GPT-S3.1-3M es un modelo de lenguaje de 2.973.666 parámetros desarrollado por AxiomicLabs, concebido como una nueva iteración de su arquitectura propietaria GPT-S3. Se trata de un modelo híbrido que combina capas de atención lineal Gated DeltaNet-2 (GDN-2) con capas de atención gated GQA, junto con un mecanismo denominado Full Attention Residuals sobre el flujo residual. El modelo se ha reentrenado desde cero sobre una nueva mezcla de datos, manteniendo la arquitectura y el tokenizador de la versión anterior GPT-S3-3M.

El modelo resuelve el problema de explorar arquitecturas alternativas a la atención cuadrática clásica en el régimen de modelos extremadamente pequeños (por debajo de 3 millones de parámetros). Su relevancia radica en que demuestra que técnicas de atención lineal híbrida, normalmente reservadas a modelos de mayor escala, pueden aplicarse con éxito en modelos de escala "tiny" y mejorar métricas de razonamiento interno frente a su predecesor.

Con una longitud de contexto de 1.024 tokens y un vocabulario de 4.096 entradas basado en BPE byte-level con división de dígitos, está entrenado exclusivamente en inglés sobre 26.000 millones de tokens. La licencia Apache 2.0 facilita su uso y experimentación sin restricciones comerciales significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet-2 (atención lineal) + gated GQA, con Full Attention Residuals |
| Parametros totales | 2.973.666 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura consta de 8 capas organizadas en dos bloques repetidos de la forma [GDN-2, GDN-2, GDN-2, gated GQA], es decir, 6 capas de Gated DeltaNet-2 y 2 capas de gated GQA (en las posiciones 4 y 8). El tamaño oculto es de 144, con 3 cabezas GDN-2 de dimensión 48, y una atención GQA de 3 cabezas de consulta por 1 de clave/valor (ratio 3:1) con dimensión de cabeza 48, QK-norm y puerta de salida sigmoidea. Las capas GDN-2 incorporan puertas de borrado (`b`) y escritura (`w`) por canal, proyecciones de decaimiento y de puerta de salida de rango completo, una convolución causal corta de kernel 4 y normalización L2 de q/k. El feed-forward es SwiGLU con dimensión intermedia 352 (factor 2,44x) y el embedding está atado al LM head (weight tying).

El flujo residual emplea Full Attention Residuals, con 17 agregaciones softmax aprendidas a lo largo de la profundidad. La codificación posicional usa Partial RoPE sobre 24 de las 48 dimensiones de atención (theta = 10.000); las capas GDN-2 no requieren codificación posicional. La normalización es RMSNorm con upcast a float32. El modelo se entrenó desde cero con la herramienta TrainWork sobre 26.000 millones de tokens, empleando el optimizador Muon según las etiquetas del repositorio. El tokenizador es un BPE byte-level con división de dígitos y vocabulario de 4.096 entradas. No se especifica en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Razonamiento aritmético básico, evaluado mediante ArithMark-3 y ArithMark-4.
- Comprensión lectora y sentido común a escala reducida (HellaSwag, ARC, PIQA).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas de atención lineal: el modelo sirve como banco de pruebas a pequeña escala para estudiar el comportamiento de Gated DeltaNet-2 combinado con GQA en un entorno de cómputo mínimo, permitiendo iterar sobre diseños sin grandes presupuestos de GPU.
- Docencia y divulgación: por su tamaño inferior a 3 millones de parámetros, puede ejecutarse en CPU y usarse para explicar el funcionamiento interno de transformers híbridos, atención lineal y flujos residuales aprendidos.
- Pruebas de pipelines de inferencia: útil para validar integraciones con transformers y código personalizado (`custom_code`) antes de escalar a modelos mayores de la misma familia.
- Generación de texto corto y completado de plantillas: con contexto de 1.024 tokens, puede emplearse en tareas de autocompletado o generación de fragmentos breves en inglés donde la latencia importa más que la calidad.
- Evaluación comparativa de tokenizadores: su tokenizador BPE byte-level con división de dígitos permite estudiar el impacto del tokenizador en tareas aritméticas a pequeña escala.
- Experimentos de alineación y ajuste fino: al ser un modelo pequeño con licencia Apache 2.0, es adecuado para probar técnicas de fine-tuning, LoRA o destilación con recursos limitados.
- Benchmarking de hardware y cuantización: sirve para medir latencia y throughput en dispositivos de borde o CPU donde no caben modelos mayores.

## Benchmarks y rendimiento

Resultados de evaluación interna publicados por el autor (categoría <3M del Open SLM Leaderboard):

| Modelo | Params | Int Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 | ArithMark-4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-S3.1-3M | 2,97M | 11,17 | 28,25% | 38,09% | 22,61% | 59,19% | 37,60% | 24,53% |
| GPT-S3-3M | 2,97M | 9,58 | 27,71% | 34,55% | 23,12% | 57,13% | 38,80% | 25,34% |

El modelo mejora a su predecesor en el índice interno, HellaSwag, ARC-Easy y PIQA, mientras que retrocede ligeramente en ARC-Challenge, ArithMark-3 y ArithMark-4. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (aproximadamente 12 MB de pesos en fp32 para 2,97M de parámetros, más overhead de activaciones y contexto). Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100, H100 ni RTX 4090. Una GPU integrada o una GTX 1050 es suficiente.
- Cabe en consumer GPU: sí, en todas las gamas, incluidas GPUs de gama baja y dispositivos de borde.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere el código personalizado de la arquitectura). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible; dada la arquitectura personalizada, es probable que requiera el código del autor.
- Latencia y throughput estimados: no disponibles. Por el tamaño, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| GPT-S3.1-3M | 2,97M | 1.024 | Apache 2.0 | Arquitectura híbrida GDN-2/GQA, solo inglés |
| GPT-S3-3M | 2,97M | 1.024 | Apache 2.0 | Predecesor directo, misma arquitectura y tokenizador |
| Modelos tiny tipo GPT-2 small | ~124M | 1.024 | MIT/Apache | Mucho mayor, referencia habitual en la categoría |

No se dispone de información sobre otros modelos de la categoría <3M comparables en la documentación proporcionada. La comparativa más directa es con su predecesor GPT-S3-3M, sobre el que mejora en varias métricas de comprensión y razonamiento interno.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo en inglés, puede reflejar sesgos del corpus anglófono.
- Riesgo de alucinación: elevado en términos relativos, dado el tamaño extremadamente reducido del modelo y su limitada capacidad de almacenar conocimiento factual.
- Limitaciones de contexto: ventana de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas será muy pobre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la arquitectura personalizada requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar dicho código antes de usarlo en producción.
- Caveats para producción: no apto para tareas de alta precisión, generación de código o razonamiento complejo; su uso realista es la investigación y la experimentación, no el despliegue en productos finales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxiomicLabs/GPT-S3.1-3M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
