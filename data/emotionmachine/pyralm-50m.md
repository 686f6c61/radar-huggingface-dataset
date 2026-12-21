# EmotionMachine/PyraLM-50M

## Resumen

PyraLM-50M es un modelo de lenguaje causal (decoder-only) de 49.814.726 parámetros desarrollado por EmotionMachine, entrenado desde cero en inglés con una arquitectura propia denominada PyraLMNext. Se trata de un SLM (small language model) diseñado para demostrar que arquitecturas personalizadas con FFN piramidal y mezcla de residuos pueden competir con transformers convencionales en el rango por debajo de 50M de parámetros.

El modelo emplea un transformer de 20 capas con FFN SwiGLU de anchura decreciente (piramidal), atención GQA con 8 cabezas de consulta y 2 de clave/valor, normalización QK por cabeza y un tokenizador BPE propio de 16.384 tokens. Su contexto es de 1.024 tokens y se distribuye con licencia MIT, lo que facilita su uso comercial y su integración en pipelines de investigación.

Su relevancia actual radica en su posición declarada como número 1 en la categoría de menos de 50M en los leaderboards Open SLM (puntuación II de 22,86) y BETU (Overall 35,64), lo que lo convierte en una referencia interesante para estudiar arquitecturas eficientes y para tareas de generación de texto de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only piramidal (PyraLMNextForCausalLM), 20 capas |
| Parametros totales | 49.814.726 (embeddings de entrada/salida compartidos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el autor solo reporta evaluación en FP32 local) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, con custom_code) |

## Arquitectura y entrenamiento

PyraLM-50M utiliza la arquitectura PyraLMNext, un transformer causal de 20 capas con dimensión oculta (d_model) de 512. La atención emplea GQA con 8 cabezas de consulta, 2 cabezas KV y head_dim de 64, con RoPE (theta = 10000), QK-Norm por cabeza, una puerta de salida por cabeza (headwise output gate) y una ventana local de 16 en la capa 0. El FFN SwiGLU es piramidal: la anchura decrece por bloques según la configuración [1376×5, 992×5, 752×3, 736×2, 544×5], de modo que las capas iniciales son más anchas y las finales más estrechas.

Como innovaciones destacables, el modelo incorpora Block Attention Residuals (block_attnres_size = 4), reutilización de las representaciones value de la capa 0 (Layer-0 Value Residual) y mezcla local mediante convoluciones depthwise causales con máscara de documento (Canon A/C, kernel = 4). El tokenizador es un BPE a nivel de byte con vocabulario de 16.384 tokens (bos_token = null, pad = 0, eos = 1). El checkpoint publicado es un único checkpoint de entrenamiento sin promediar, de inferencia densa en una sola pasada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto causal en inglés, con decodificación autoregresiva estándar.
- Razonamiento básico y respuesta a preguntas de opción múltiple (evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA).
- Aritmética elemental (evaluado en ArithMark-3.0 con 61,80 de acc_norm).
- Capacidad de completar texto y mantener coherencia dentro de ventanas de hasta 1.024 tokens.
- No se declara soporte de tool calling, function calling ni agentes multi-paso.
- No se declara modo de razonamiento extendido (etiquetas think), visión, audio ni capacidades multimodales.
- Multilingüismo limitado al inglés; no se reportan capacidades en otros idiomas.

## Casos de uso

- Investigación de arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar el efecto del FFN piramidal, los Block Attention Residuals y las convoluciones depthwise locales frente a transformers estándar del mismo tamaño.
- Generación de texto en dispositivos con recursos muy limitados: con menos de 50M de parámetros y pesos en safetensors, puede ejecutarse en CPU o en GPUs de gama baja para tareas de autocompletado o prototipado.
- Evaluación comparativa en leaderboards de SLM: útil como referencia en pruebas de Open SLM o BETU para medir el rendimiento de modelos por debajo de 50M.
- Educación y experimentación docente: su tamaño reducido y licencia MIT permiten inspeccionar el código de la arquitectura personalizada y reproducir evaluaciones en FP32 sin infraestructura especial.
- Filtrado o clasificación ligera de texto en inglés: puede emplearse como modelo base para fine-tuning en tareas de puntuación de secuencias o detección de patrones simples, aprovechando su bajo coste de inferencia.
- Generación de texto sintético para aumento de datos en inglés: su contexto de 1.024 tokens permite producir completaciones cortas en pipelines de preprocesado o generación de datasets auxiliares.
- Pruebas de integración con transformers: al requerir custom_code, sirve para validar flujos de carga de modelos con código remoto y verificar compatibilidad con versiones de la librería.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluación local en FP32, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag (validation) | acc_norm | 36,47 |
| ARC-Easy (test) | acc_norm | 58,92 |
| ARC-Challenge (test) | acc_norm | 32,34 |
| PIQA (validation) | acc_norm | 65,45 |
| ArithMark-3.0 (test) | acc_norm | 61,80 |

Puntuaciones agregadas declaradas por el autor: Open SLM II (AM4) = 22,86; BETU Overall = 35,64; ArithMark-4 = 37,02%.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 200 MB para los pesos (49,8M × 4 bytes), más overhead de activaciones y contexto; el repositorio ocupa 0,2 GB.
- VRAM estimada en FP16/BF16: aproximadamente 100 MB para pesos, más activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe holgadamente en GPUs consumer de gama baja e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con custom_code (requiere confiar en código remoto); no se reportan integraciones con vLLM, llama.cpp, Ollama o TGI, y la arquitectura personalizada puede requerir adaptaciones para esos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparativa con pares de la categoría 25M ≤ parámetros < 50M según los datos del leaderboard Open SLM recogidos en la model card:

| Modelo | Parametros | Contexto | Open SLM II | HellaSwag | ARC-E | ARC-C | PIQA | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| PyraLM-50M | 49,81M | 1.024 | 22,86 | 36,47 | 58,92 | 32,34 | 65,45 | MIT |
| Kyro-3-50M | 50,00M | no disponible | 20,97 | 36,81 | 50,46 | 27,90 | 66,32 | no disponible |
| Kyro-2.5-50M | 49,99M | no disponible | 19,58 | 36,89 | 48,53 | 25,94 | 65,83 | no disponible |
| Boris-2-50M | 48,95M | no disponible | 17,86 | 34,77 | 48,32 | 26,79 | 67,25 | no disponible |
| Nessim-48M-Base | 48,13M | no disponible | 17,52 | 35,39 | 47,69 | 26,28 | 63,49 | no disponible |

PyraLM-50M destaca en ARC-Easy, ARC-Challenge y ArithMark-3.0 frente a sus pares, mientras que en HellaSwag y PIQA queda ligeramente por detrás de algunos modelos Kyro y Boris.

## Limitaciones y advertencias

- Modelo entrenado únicamente en inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Contexto limitado a 1.024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Riesgo elevado de alucinación y de incoherencia factual por su tamaño reducido (menos de 50M de parámetros).
- Los benchmarks declarados no están verificados por terceros y proceden de evaluación local en FP32; deben interpretarse con cautela.
- Requiere custom_code y confiar en código remoto al cargarse con transformers, lo que implica revisar el código antes de usarlo en producción.
- No se dispone de información sobre el dataset de entrenamiento, por lo que no pueden evaluarse sesgos específicos ni riesgos de contaminación.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías por parte del autor.
- No se reportan cuantizaciones oficiales ni soporte en motores de inferencia optimizados, lo que puede limitar su despliegue en producción.
- El checkpoint es un único punto de entrenamiento sin promediar; no se documenta estabilidad ni reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-50M
- ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-50M
- Colección PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1685
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- Kyro-3-50M (comparativa): https://huggingface.co/Astrosully/Kyro-3-50M
- Boris-2-50M (comparativa): https://huggingface.co/opencerebral/Boris-2-50M
- Nessim-48M-Base (comparativa): https://huggingface.co/Nessim/Nessim-48M-Base
