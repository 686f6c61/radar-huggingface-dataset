# expedient-ai/CTRL-35B-A3B-GGUF

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por expedient-ai. Se construye a partir de Qwen4-35B-A3B mediante un post-entrenamiento orientado a responder preguntas sobre historia documentada a partir del registro fechado. El repositorio descrito aquí contiene los ficheros GGUF cuantizados del checkpoint base, pensados para su uso en llama.cpp, Ollama, LM Studio y terrabeam.

El modelo declara 35B parámetros con 3B activos por token y una ventana de contexto de hasta 1M tokens, además de capacidad de entrada de imagen (pipeline image-text-to-text). Según los metadatos de safetensors, el recuento real de parámetros asciende a 56.376.690.560, un dato que conviene contrastar con la denominación comercial del modelo.

La relevancia de esta ficha radica en su doble vertiente: por un lado, un modelo MoE de contexto largo con visión; por otro, un conjunto de cuantizaciones GGUF que van desde BF16 (112,8 GB) hasta 1 bit (21,3 GB), con métricas de divergencia KL publicadas para cada fichero, lo que facilita elegir el equilibrio entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con torre de visión y tabla n-gram (engram) de 20B parámetros |
| Parametros totales | 56.376.690.560 (metadatos safetensors); denominación comercial 35B |
| Parametros activos | 3B por token (según denominación del modelo) |
| Longitud de contexto | Hasta 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16 y cuantizados), más MLX, NPU y XeBit en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 3B parámetros activos por token, y se post-entrena para responder sobre historia documentada. La model card indica que los resultados, datos de entrenamiento y método completos están en la ficha del modelo base (expedient-ai/CTRL-35B-A3B); en la información disponible no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

Una particularidad técnica destacable es la presencia de una tabla n-gram (engram) de 20B parámetros, cuyas filas son de 128 valores de ancho y solo encajan en formatos de bloque de 32 valores. Esto impone un suelo de aproximadamente 21 GB en GGUF, alcanzado por el fichero IQ1_S. Las cuantizaciones se generaron con llama-quantize estándar sobre los layouts por tensor publicados por Unsloth para Qwen4-35B-A3B, con una importance matrix calculada sobre 128 × 2.048 tokens de texto mixto. La torre de visión no se modifica en el merge, por lo que el proyector es el del modelo base convertido a F16.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen (image-text-to-text) mediante el proyector mmproj en F16.
- Razonamiento y respuesta sobre historia documentada a partir de un registro fechado.
- Modo de pensamiento (thinking) con parámetros de muestreo diferenciados.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos.
- Cuantizaciones de 1 a 16 bits para distintos presupuestos de memoria.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Consulta histórica documental: el modelo se post-entrena específicamente para responder preguntas sobre historia documentada a partir de un registro fechado, por lo que encaja en asistentes de archivo y divulgación histórica con trazabilidad de fuentes.
- Análisis de documentos extensos: con hasta 1M tokens de contexto puede procesar libros, informes o expedientes completos en una sola pasada sin fragmentación.
- Procesamiento de documentos escaneados con imagen: la entrada image-text-to-text permite extraer y razonar sobre texto en imágenes junto con el contenido textual.
- Despliegue en estaciones de trabajo con una sola GPU: el fichero Q4_K_XL (36,2 GB) con el engram en RAM del sistema permite ejecutar el modelo en un único acelerador, según el quickstart de la model card.
- Escenarios con memoria muy restringida: los ficheros IQ1_S (21,3 GB) e IQ1_M (22,3 GB) permiten ejecución en hardware modesto a costa de mayor divergencia KL.
- Integración en herramientas de escritorio: al estar en GGUF, se puede cargar en Ollama y LM Studio para asistentes locales sin conexión.
- Investigación sobre cuantización: las métricas de divergencia KL y coincidencia de token superior por fichero permiten estudiar el impacto de la compresión en un MoE con engram.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente al BF16 de referencia:

| Fichero | Tamano | KL div. (mixto) | KL div. (WikiText) | Mismo token superior (mixto / WikiText) |
|---|---:|---:|---:|:---:|
| BF16 (3 partes) | 112,8 GB | referencia | referencia | 100% / 100% |
| Q8_0 (2 partes) | 60,0 GB | 0,080 | 0,006 | 96,2% / 96,4% |
| LB-Q6_K_XL (2 partes) | 52,2 GB | 0,083 | 0,007 | 96,0% / 96,2% |
| LB-Q5_K_XL | 43,2 GB | 0,088 | 0,008 | 95,9% / 95,7% |
| LB-Q4_K_XL | 36,2 GB | 0,114 | 0,013 | 94,9% / 94,6% |
| LB-IQ4_XS | 32,0 GB | 0,132 | 0,023 | 93,9% / 93,0% |
| LB-Q3_K_XL | 30,9 GB | 0,141 | 0,025 | 93,7% / 92,5% |
| LB-IQ3_XXS | 28,7 GB | 0,163 | 0,037 | 93,1% / 91,5% |
| LB-Q2_K_XL | 27,7 GB | 0,169 | 0,049 | 92,6% / 90,6% |
| LB-IQ2_M | 26,6 GB | 0,193 | 0,061 | 91,7% / 89,3% |
| LB-IQ2_XXS | 23,4 GB | 0,299 | 0,137 | 88,3% / 84,0% |
| LB-IQ1_M | 22,3 GB | 0,349 | 0,189 | 87,2% / 81,5% |
| LB-IQ1_S | 21,3 GB | 0,519 | 0,273 | 84,2% / 78,3% |

## Requisitos de hardware

- VRAM estimada: desde 21,3 GB (IQ1_S) hasta 112,8 GB (BF16), pasando por 36,2 GB (Q4_K_XL) y 60,0 GB (Q8_0). El engram de 20B parámetros puede mantenerse en RAM del sistema con `-ot per_layer_token_embd=CPU`, liberando VRAM.
- GPU recomendadas: A100 80 GB o H100 para BF16 y Q8_0; RTX 4090 (24 GB) o A6000 (48 GB) para cuantizaciones Q4 y Q5 con el engram en CPU.
- Cabe en GPU de consumo: sí, en RTX 4090 y superiores con los ficheros de 4 bits o inferiores y el engram en RAM.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio y terrabeam; también existen formatos MLX (4-bit mix y 8-bit), NPU Q4_0 e Intel Arc XeBit (XeBit4, XeBit3.6m, XeBit3) en repositorios separados.
- Latencia y throughput: no disponibles en la información proporcionada.
- Muestreo recomendado: thinking off con 0,7 / 0,8 / 20 y presence penalty 1,5; thinking on con 1,0 / 0,95 / 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B (este) | 35B (3B activos), 56,4B reales en safetensors | 1M | Sí | Apache-2.0 | GGUF, MLX, NPU, XeBit |
| Qwen4-35B-A3B | 35B (3B activos) | no disponible | Sí | Apache-2.0 (heredada) | GGUF (Unsloth) y otros |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación de rendimiento con alternativas no está disponible en la información proporcionada; solo se conoce que, a igual layout y tamaño, el cuantizador de Unsloth obtuvo una KL aproximadamente 0,1 menor que llama.cpp estándar sobre el modelo base (IQ2_XXS: 0,43 frente a 0,53 en texto mixto).

## Limitaciones y advertencias

- Modelo especializado en historia documentada: fuera de ese dominio su comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al responder sobre fechas, fuentes o hechos no cubiertos por el registro.
- Las cuantizaciones de 1 y 2 bits presentan divergencias KL elevadas (hasta 0,519 en IQ1_S) y pérdida notable de coincidencia de token superior (78,3% en WikiText), lo que puede afectar a la calidad.
- El engram de 20B parámetros impone un suelo de ~21 GB incluso en 1 bit, limitando el despliegue en hardware muy pequeño.
- Los ficheros LB- pueden quedar ligeramente por detrás de los de Unsloth a igual tamaño, según reconoce el propio autor.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Soporte de tool calling y function calling no documentado en la información disponible.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los datos de post-entrenamiento.
- La model card indica que el contenido de resultados, datos y método completos está en la ficha del modelo base, no en este repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Ficheros del repositorio: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF/tree/main
- MLX 4-bit mix: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Intel Arc XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4
- Intel Arc XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m
- Intel Arc XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3
- Cuantizaciones de referencia de Unsloth para Qwen4-35B-A3B: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Banner del modelo: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview/resolve/main/assets/ctrl-banner.webp
