# Lazyshu/PyraLM-50M

## Resumen

PyraLM-50M es un modelo de lenguaje causal en inglés de 49.814.726 parámetros (por debajo de 50M) desarrollado por Lazyshu y entrenado desde cero con la arquitectura propietaria PyraLMNext. Se trata de un transformer decoder-only de 20 capas con FFN en forma de pirámide decreciente (SwiGLU más ancho en las primeras capas y más estrecho en las últimas), atención con GQA (8 cabezas de consulta y 2 de clave/valor), RoPE con theta 10.000, QK-Norm por cabeza y un tokenizador BPE propio de 16.384 entradas. Su ventana de contexto es de 1.024 tokens.

El modelo está orientado al segmento de small language models (SLM) y se publica bajo licencia MIT con pesos en safetensors y código personalizado (requiere `trust_remote_code`). Según la model card, ocupa el primer puesto en la categoría de menos de 50M en las tablas Open SLM (índice II 22,86) y BETU (Overall 35,64), con resultados declarados por el autor en HellaSwag, ARC-Easy, ARC-Challenge, PIQA y ArithMark-3.0.

Su relevancia actual radica en que demuestra que un modelo de menos de 50M entrenado con un diseño de FFN piramidal y mezcla de residuales por bloques puede superar a pares de tamaño similar en tareas de sentido común y aritmética, con un coste de inferencia mínimo (repo de 0,2 GB) y despliegue viable en CPU o GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only PyraLMNext (`PyraLMNextForCausalLM`), 20 capas, FFN SwiGLU piramidal decreciente |
| Parametros totales | 49.814.726 (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (solo se declara checkpoint FP32 y evaluación local en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: `d_model` = 512; atención GQA con 8 cabezas de consulta, 2 de KV y `head_dim` = 64; RoPE con theta = 10.000; QK-Norm por cabeza; puerta de salida por cabeza; ventana local de 16 en la capa 0; FFN piramidal con dimensiones `[1376×5, 992×5, 752×3, 736×2, 544×5]`; mezcla de residuales por bloques (`block_attnres_size = 4`) y residual de valor en la capa 0; convoluciones depthwise causales con máscara de documento (Canon A/C, kernel = 4); tokenizador BPE byte-level propio de 16.384 entradas (`bos_token = null`, `pad = 0`, `eos = 1`); SHA-256 de pesos `3b74d96cca3d5313739d551bf65f98710425a121e7d823341d6ddfd76bcf52ff`.

## Arquitectura y entrenamiento

PyraLMNext es una variante de transformer causal denso con dos innovaciones principales. La primera es el FFN piramidal: las capas iniciales tienen una dimensión intermedia mayor (1.376 en las cinco primeras) que se reduce progresivamente hasta 544 en las cinco últimas, de modo que cada capa se evalúa una sola vez por pasada hacia delante y el coste computacional se concentra en las representaciones tempranas. La segunda es la mezcla de residuales a nivel de bloque (`block_attnres_size = 4`) combinada con la reutilización de las representaciones de valor de la primera capa, lo que según el autor mejora el flujo de gradiente y la reutilización de información entre capas.

La atención usa GQA con 8 cabezas de consulta y 2 de clave/valor, RoPE con theta 10.000, QK-Norm por cabeza y una puerta de salida por cabeza; la capa 0 aplica además una ventana de atención local de 16 tokens. Para la mezcla local se emplean convoluciones depthwise causales con máscara de documento (kernel = 4). El tokenizador es un BPE byte-level propio de 16.384 entradas. El checkpoint publicado es un único checkpoint de entrenamiento sin promediar, con inferencia densa de una sola pasada.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset, ni de si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en inglés con modelo causal de 49,81M de parámetros y ventana de 1.024 tokens.
- Razonamiento básico de sentido común y respuesta a preguntas de opción múltiple (evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA).
- Aritmética elemental, con un 61,80% de `acc_norm` declarado en ArithMark-3.0 y un 37,02% en ArithMark-4.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente como inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Al ser un modelo base (checkpoint de entrenamiento sin promediar), no se documenta ajuste por instrucciones ni formato de chat.

## Casos de uso

- Autocompletado y generación de texto en aplicaciones de bajo coste: con 49,81M de parámetros y un repo de 0,2 GB, el modelo puede ejecutarse en CPU o en GPU integrada para sugerencias de texto en inglés en editores, formularios o herramientas internas donde no es viable desplegar un modelo de miles de millones de parámetros.
- Clasificación y respuesta a preguntas de opción múltiple: los resultados declarados en ARC-Easy (58,92%), ARC-Challenge (32,34%) y PIQA (65,45%) lo hacen adecuado como componente de evaluación de sentido común o como clasificador de respuestas candidatas en pipelines de preguntas y respuestas cerradas.
- Generación aumentada por recuperación (RAG) en dominios acotados: con 1.024 tokens de contexto, puede usarse para resumir o reformular fragmentos cortos recuperados de una base documental en inglés, siempre que el contexto quepa en la ventana.
- Prototipado e investigación en arquitecturas eficientes: el diseño de FFN piramidal, mezcla de residuales por bloques y convoluciones depthwise causales lo convierte en un banco de pruebas reproducible (licencia MIT, código personalizado) para estudiar el efecto de estas técnicas en modelos de menos de 50M.
- Generación de datos sintéticos a pequeña escala: puede producir continuaciones de texto en inglés para aumentar datasets de entrenamiento o para tareas de aumento de datos en dominios con vocabulario controlado.
- Evaluación comparativa de SLM: al estar listado en Open SLM y BETU con resultados públicos, sirve como referencia para comparar modelos de menos de 50M en tareas de sentido común y aritmética.
- Despliegue en entornos con restricciones de memoria: el tamaño del repo (0,2 GB) y la inferencia densa de una sola pasada permiten ejecutarlo en dispositivos con poca VRAM o en contenedores ligeros, siempre que no se requiera contexto largo ni multilingüismo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluación local en FP32, 0-shot, `acc_norm`; métricas no verificadas):

| Benchmark | Métrica | PyraLM-50M |
|---|---|---|
| HellaSwag (validation) | acc_norm | 36,47 |
| ARC-Easy (test) | acc_norm | 58,92 |
| ARC-Challenge (test) | acc_norm | 32,34 |
| PIQA (validation) | acc_norm | 65,45 |
| ArithMark-3.0 (test) | acc_norm | 61,80 |

Resultados agregados declarados en la model card: Open SLM índice II 22,86 (puesto 1 en menos de 50M) y BETU Overall 35,64 (puesto 1 en menos de 50M), con rankings comprobados el 2026-12-20. ArithMark-4: 37,02%. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,2 GB de pesos (49,81M × 4 bytes); en FP16/BF16, unos 0,1 GB; en cuantización de 8 bits o 4 bits, por debajo de 0,1 GB. La memoria adicional depende de la longitud de la secuencia (máximo 1.024 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe en GPUs consumer muy básicas (por ejemplo, GTX 1050, GTX 1650) y en GPU integradas. En GPUs de gama alta (A100, H100, RTX 4090) el modelo queda sobredimensionado en capacidad y el cuello de botella será la latencia de lanzamiento de kernels.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (la arquitectura es personalizada, `PyraLMNextForCausalLM`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparativa con pares de la categoría 25M ≤ parámetros < 50M según los registros de Open SLM citados en la model card (puntuaciones de leaderboard):

| Modelo | Parámetros | Contexto | Open SLM II | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| PyraLM-50M | 49,81M | 1.024 | 22,86 | 36,47 | 58,92 | 32,34 | 65,45 | MIT |
| Kyro-3-50M | 50,00M | no disponible | 20,97 | 36,81 | 50,46 | 27,90 | 66,32 | no disponible |
| Kyro-2.5-50M | 49,99M | no disponible | 19,58 | 36,89 | 48,53 | 25,94 | 65,83 | no disponible |
| Boris-2-50M | 48,95M | no disponible | 17,86 | 34,77 | 48,32 | 26,79 | 67,25 | no disponible |
| Nessim-48M-Base | 48,13M | no disponible | 17,52 | 35,39 | 47,69 | 26,28 | 63,49 | no disponible |

PyraLM-50M lidera la comparativa en el índice agregado Open SLM II (22,86 frente a 20,97 de Kyro-3-50M) y en ARC-Easy y ARC-Challenge, mientras que queda ligeramente por detrás en HellaSwag (36,47 frente a 36,81 de Kyro-3-50M) y en PIQA (65,45 frente a 67,25 de Boris-2-50M). La licencia MIT es una ventaja frente a pares cuya licencia no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo entrenado desde cero en inglés, es previsible un sesgo hacia el inglés y hacia la distribución de su corpus de entrenamiento, que no se detalla.
- Riesgo de alucinación: es un modelo base de 49,81M de parámetros sin ajuste por instrucciones documentado; la generación libre puede producir texto incoherente o factualmente incorrecto, y su uso en producción requiere validación y filtrado.
- Limitaciones de contexto e idioma: ventana de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas; el modelo solo está etiquetado en inglés y no se documenta capacidad multilingüe.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación sin restricciones relevantes; no obstante, el código de la arquitectura es personalizado y requiere `trust_remote_code=True`, por lo que conviene auditar el código remoto antes de ejecutarlo.
- Caveats para producción: el checkpoint es un único checkpoint de entrenamiento sin promediar; los benchmarks son declarados por el autor y no están verificados; no hay pesos cuantizados publicados (GGUF, AWQ, GPTQ) ni integración documentada en servidores de inferencia como vLLM o TGI; el tokenizador es propio (16.384 entradas, `bos_token = null`), lo que puede complicar la integración con pipelines que asumen tokenizadores estándar.
- Al no disponer de datos de entrenamiento (número de tokens, composición del dataset, técnicas de alineación), no es posible evaluar la cobertura de dominios ni el riesgo de contaminación de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-50M
- Colección de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- Modelo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-50M
- README en inglés: https://huggingface.co/Lazyshu/PyraLM-50M/blob/main/README.md
- README en chino simplificado: https://huggingface.co/Lazyshu/PyraLM-50M/blob/main/README_zh.md
- Pares citados: https://huggingface.co/Astrosully/Kyro-3-50M · https://huggingface.co/opencerebral/Boris-2-50M · https://huggingface.co/Nessim/Nessim-48M-Base
- Referencias de la model card a otros modelos de la familia: https://huggingface.co/EmotionMachine/PyraLM-10M-v2 · https://huggingface.co/EmotionMachine/PyraLM-10M · https://huggingface.co/EmotionMachine/PyraLM-3M
