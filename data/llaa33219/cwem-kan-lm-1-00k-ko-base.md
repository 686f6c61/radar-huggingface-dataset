# llaa33219/CWEM-KAN-LM-1.00k-ko-base

## Resumen

CWEM-KAN-LM-1.00k-ko-base es un modelo de lenguaje a nivel de byte desarrollado por el usuario llaa33219 dentro de la serie experimental CWEM-KAN-LM. Su característica principal es que opera directamente sobre los 256 valores de byte en UTF-8, sin tokenizador de ningún tipo (ni BPE ni fichero de vocabulario), y utiliza como columna vertebral una red KAN (Kolmogorov-Arnold Network) con base de Chebyshev y wavelets compactas, designada CWEM-KAN V7. Se trata de un modelo de escala mínima: 1.000 parámetros reales, con d_model=2, hidden_dim=2, grado polinómico 3, levels=1 y una longitud de contexto de 64 bytes.

El modelo está entrenado sobre el subconjunto coreano (kor_Hang, 100 MB) de HuggingFaceFW/fineweb-2 y declara una perplejidad de validación a nivel de byte de 22,348. No es un modelo destinado a uso productivo: su interés es fundamentalmente de investigación, como banco de pruebas para arquitecturas KAN aplicadas al modelado de lenguaje a nivel de byte y como punto de partida de una serie que escala hasta 10,8 millones de parámetros.

La relevancia actual del modelo radica en que explora una alternativa a los transformers convencionales (sin mecanismo de atención, con mezcladores FIR causales y FFN basadas en KAN) en el régimen de parámetros extremadamente reducido, lo que permite estudiar dinámicas de entrenamiento y calidad de modelado con un coste computacional prácticamente nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Chebyshev-wavelet evaluation-matrix KAN) con harness LM: embeddings de token y posicion, 2 mezcladores FIR depthwise causales, LayerNorm, FFN KAN V7 con conexiones residuales y cabeza de salida atada |
| Parametros totales | 1.000 (medidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 bytes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 256 bytes crudos UTF-8, sin tokenizador; EOS = byte 0 |
| Dimensiones | d_model=2, hidden_dim=2, degree=3, levels=1 (N=2), capas (2, 2, 2) |
| Precision | fp32 (TF32 desactivado) |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-2, subconjunto kor_Hang (100 MB) |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un LM a nivel de byte: cada unidad de entrada es uno de los 256 valores de byte posibles y el texto se procesa como UTF-8 crudo, con el byte 0 reservado como EOS. El harness que rodea al backbone consta de embeddings de token y posición, dos mezcladores FIR depthwise causales (convoluciones aprendidas que solo miran a la izquierda, sin atención), LayerNorm, una FFN basada en el backbone CWEM-KAN V7 dentro de conexiones residuales y una cabeza de salida atada a los embeddings de entrada.

El backbone CWEM-KAN V7 evalúa, en cada arista, una base compacta de Chebyshev-wavelet: el dominio de entrada mapeado [-1,1] se divide en N = 2^levels soportes compactos y, dentro del soporte n, la función base se construye con la recurrencia de Chebyshev T_m como E_m(x) = s1 * T_m(z_n(x)), siendo cero fuera de dicho soporte. Un grid warp aprendido por característica (nudos libres con softmax) desplaza las fronteras de los soportes y la continuidad c0 las empalma. Todo el cómputo se realiza en fp32 con TF32 desactivado.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni sobre si se aplicaron etapas de RLHF o DPO. La model card indica que el formato de chat es una plantilla simple de tipo "User: … / Assistant: …" sin tokens especiales de ChatML, y que el script de construcción de modelos rechaza la generación si el número de parámetros medidos no coincide con el objetivo declarado.

## Capacidades

- Generación de texto a nivel de byte en coreano, con modelado directo de secuencias UTF-8 sin tokenizador.
- Modelado de lenguaje autoregresivo con contexto de 64 bytes.
- Procesamiento de cualquier secuencia de bytes, lo que en principio permite manejar texto con caracteres fuera del vocabulario habitual sin tokens de reserva.
- Plantilla de chat básica ("User: … / Assistant: …") heredada del harness, aunque el modelo es una variante base, no ajustada específicamente para diálogo.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al coreano según la model card; el entrenamiento se realizó únicamente sobre el subconjunto kor_Hang.

## Casos de uso

- Investigación en arquitecturas KAN para NLP: el modelo sirve como unidad experimental mínima para estudiar cómo se comportan las bases Chebyshev-wavelet en modelado de lenguaje, con un coste de entrenamiento e inferencia despreciable.
- Estudio de modelos a nivel de byte sin tokenizador: permite analizar empíricamente las diferencias entre modelado por byte y modelado por subpalabra en un régimen controlado de 1.000 parámetros y contexto de 64 bytes.
- Reproducción de experimentos de escalado: al formar parte de una serie con tamaños de 1.000, 9.984, 100.048, 1.112.096 y 10.767.104 parámetros, facilita el trazado de curvas de escalado de perplejidad frente a número de parámetros.
- Docencia y divulgación: su tamaño reducido permite ejecutar el modelo completo en cualquier máquina y visualizar el flujo de datos y gradientes en un LM real sin infraestructura especializada.
- Validación de pipelines de entrenamiento: sirve como prueba de humo para verificar harnesses de entrenamiento, scripts de evaluación de perplejidad y utilidades de serialización en safetensors antes de escalar a modelos mayores.
- Pruebas de integración de inferencia: útil para comprobar el correcto funcionamiento de cargadores de safetensors y bucles de generación en entornos de CI, dado que el modelo ocupa 0,0 GB y se carga instantáneamente.
- Comparación de recetas de entrenamiento: la serie incluye variantes base, chat y from-scratch-chat-training, lo que permite comparar el efecto de distintas recetas sobre la perplejidad de validación con el mismo presupuesto de parámetros.

## Benchmarks y rendimiento

| Modelo | Parametros | Dataset | Metrica | Valor |
|---|---|---|---|---|
| CWEM-KAN-LM-1.00k-ko-base | 1.000 | HuggingFaceFW/fineweb-2 | Perplejidad de validacion a nivel de byte | 22,348 |
| CWEM-KAN-LM-1.00k-en-base | 1.000 | HuggingFaceFW/fineweb-2 | Perplejidad de validacion a nivel de byte | 21,261 |
| CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training | 1.000 | HuggingFaceFW/fineweb-2 | Perplejidad de validacion a nivel de byte | 16,857 |
| CWEM-KAN-LM-1.00k-ko-chat | 1.000 | HuggingFaceFW/fineweb-2 | Perplejidad de validacion a nivel de byte | 18,129 |

Los resultados proceden del model-index declarado por el autor y no están verificados de forma independiente (verified: false). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32 para los pesos (1.000 parámetros), por lo que cualquier GPU o incluso CPU es suficiente.
- GPU recomendadas: ninguna en particular; el modelo cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna.
- Cabe en GPU consumer: sí, en todas; también en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: al estar en safetensors y requerir el harness CWEM-KAN específico, la carga debe hacerse con la implementación del autor (repositorio cwem-kan) en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; dado el tamaño, la latencia vendrá dominada por el overhead del framework y no por el cómputo del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad byte-level | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-1.00k-ko-base | 1.000 | 64 bytes | 22,348 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.00k-en-base | 1.000 | 64 bytes | 21,261 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-ko-base | 9.984 | 128 bytes | 7,760 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-ko-base | 100.048 | 256 bytes | 5,472 | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma serie, ya que no se dispone de información sobre alternativas externas de tamaño y arquitectura comparables en el material proporcionado.

## Limitaciones y advertencias

- Escala extremadamente reducida: con 1.000 parámetros y un contexto de 64 bytes, la calidad de generación es muy limitada y no es apta para aplicaciones reales de producción.
- Perplejidad de validación elevada (22,348 a nivel de byte) en comparación con modelos de mayor tamaño de la misma serie.
- Entrenado únicamente en coreano (kor_Hang); no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo alto de alucinación y de generación incoherente debido a la capacidad mínima del modelo.
- No se documentan sesgos específicos, pero al entrenarse sobre fineweb-2 puede heredar sesgos presentes en ese corpus.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece garantías de calidad para dicho uso.
- Requiere la implementación específica del harness CWEM-KAN; no es compatible con frameworks de inferencia estándar sin adaptación.
- El contexto de 64 bytes limita severamente cualquier tarea que requiera coherencia a medio o largo plazo.
- Los resultados de perplejidad no están verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-base
- Repositorio del proyecto CWEM-KAN: https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Modelo hermano en inglés: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-base
- Variante chat del mismo tamano: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-chat
- Variante from-scratch-chat-training: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training
