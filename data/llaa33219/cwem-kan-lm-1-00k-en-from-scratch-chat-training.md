# llaa33219/CWEM-KAN-LM-1.00k-en-from-scratch-chat-training

## Resumen

CWEM-KAN-LM-1.00k-en-from-scratch-chat-training es un modelo de lenguaje de generación de texto desarrollado por el usuario llaa33219, entrenado desde cero sobre el conjunto de datos de chat HuggingFaceTB/smoltalk. Su característica más singular es su escala extrema: 1.000 parámetros medidos, lo que lo convierte en un experimento de investigación sobre los límites mínimos viables de un modelo de lenguaje más que en una herramienta de producción. Emplea una arquitectura CWEM-KAN V7 (Chebyshev-wavelet evaluation-matrix Kolmogorov-Arnold Network) con vocabulario a nivel de byte (256 valores UTF-8 sin tokenizador).

El modelo forma parte de una serie de 30 variantes organizadas en una rejilla de 5 tamaños (desde 1.000 hasta 10,8 millones de parámetros), 3 recetas de entrenamiento (base, chat y chat desde cero) y dos idiomas (inglés y coreano). Esta ficha concreta corresponde a la entrada más pequeña de la rejilla, en su variante inglesa entrenada desde cero sobre datos de conversación.

Su relevancia es fundamentalmente académica: demuestra que es posible construir un modelo de lenguaje funcional con un backbone basado en KAN (en lugar de attention o MLP convencionales) y con un recuento de parámetros tres órdenes de magnitud por debajo de los modelos de lenguaje habituales. La perplexity de validación a nivel de byte reportada es de 17,533, lo que refleja un ajuste limitado pero medible sobre el corpus de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Chebyshev-wavelet evaluation-matrix KAN) con backbone feed-forward en residual, 2 mixers FIR causales depthwise (sin attention) |
| Parametros totales | 1.000 (medidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 bytes |
| Tipos de cuantizacion | no disponible (pesos en fp32, TF32 desactivado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Configuración interna: d_model=2, hidden_dim=2, degree=3, levels=1 (N=2), tamaños de capa (2, 2, 2). Vocabulario de 256 bytes en UTF-8, sin tokenizador (sin BPE ni fichero de vocabulario), EOS en el byte 0.

## Arquitectura y entrenamiento

El modelo es un LM a nivel de byte: cada unidad de entrada es un byte UTF-8 crudo y todos los parámetros procesan bytes directamente. El backbone es CWEM-KAN V7, en el que cada arista evalúa una base compacta de wavelets de Chebyshev. El dominio de entrada mapeado a [-1,1] se particiona en N = 2^levels soportes compactos; dentro del soporte n la función base es E_m(x) = s1 · T_m(z_n(x)), construida con la recurrencia de Chebyshev T_m, y es cero fuera de él. Un grid warp aprendido por característica (nudos libres con softmax) desplaza los límites de los soportes, la continuidad c0 los cose entre sí y todo se ejecuta en fp32 con TF32 desactivado.

El arnés alrededor del backbone incluye embeddings de token y posición, 2 mixers FIR causales depthwise (convoluciones aprendidas estrictamente hacia la izquierda, sin mecanismo de attention), LayerNorm, el backbone feed-forward V7 dentro de una conexión residual y una cabeza de salida atada. El formato de chat es una plantilla simple `User: … / Assistant: …` sin tokens especiales tipo ChatML. El entrenamiento se realizó desde cero únicamente sobre datos de chat de HuggingFaceTB/smoltalk. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto a nivel de byte en inglés, con la plantilla de chat `User: … / Assistant: …`.
- Modelado de lenguaje autoregresivo con contexto máximo de 64 bytes.
- Funcionamiento sin tokenizador: procesa cualquier entrada UTF-8 sin vocabulario predefinido, lo que elimina el sesgo de tokenización.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (el modelo coreano es una variante separada de la serie).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre arquitecturas KAN: el modelo sirve como banco de pruebas mínimo para estudiar cómo se comporta un backbone Kolmogorov-Arnold con wavelets de Chebyshev en una tarea de modelado de lenguaje, con un coste computacional despreciable.
- Estudio de modelos a nivel de byte: permite analizar el comportamiento de un LM sin tokenizador y comparar su perplexity con variantes con tokenizador de la misma serie.
- Reproducción de experimentos de escala: al formar parte de una rejilla con recuentos de parámetros exactos y verificados (1.000, 9.984, 100.048, 1.112.096, 10.767.104), facilita curvas de escalado controladas.
- Docencia y divulgación: un modelo de 1.000 parámetros es inspeccionable por completo y útil para explicar el funcionamiento interno de un LM paso a paso.
- Validación de pipelines de entrenamiento: sirve como caso de prueba rápido para verificar arneses de entrenamiento, evaluación de perplexity y empaquetado en safetensors antes de escalar a tamaños mayores.
- Pruebas de infraestructura de despliegue: por su tamaño mínimo, permite validar integraciones de inferencia y plantillas de chat sin consumo de recursos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Parametros | Dataset | Metrica | Valor |
|---|---|---:|---|---:|
| CWEM-KAN-LM-1.00k-en-from-scratch-chat-training | 1.000 | HuggingFaceTB/smoltalk | Perplexity de validación a nivel de byte | 17,533 |

Para contexto, dentro de la misma serie de 1.000 parámetros: la variante base en inglés reporta 21,261, la variante chat en inglés 19,776 y la variante coreana entrenada desde cero 16,857. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32 (1.000 parámetros × 4 bytes), prácticamente despreciable.
- GPU recomendadas: cualquier GPU, incluida una iGPU o CPU exclusivamente; no requiere acelerador dedicado.
- Cabe en cualquier GPU de consumo, incluso en las más antiguas y de gama baja, y también en CPU.
- Opciones de despliegue: al publicarse en safetensors con librería `safetensors`, la carga requiere código propio del autor; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamaño y el contexto de 64 bytes, la latencia sería del orden de microsegundos en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (byte) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CWEM-KAN-LM-1.00k-en-from-scratch-chat-training (este) | 1.000 | 64 | 17,533 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-en-from-scratch-chat-training | 9.984 | 128 | 7,491 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-en-from-scratch-chat-training | 100.048 | 256 | 4,472 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.00k-en-base | 1.000 | 64 | 21,261 | Apache 2.0 | Hugging Face |

Las alternativas comparables pertenecen a la misma serie del autor, ya que no se conocen modelos de lenguaje de 1.000 parámetros con arquitectura KAN en otros repositorios. La comparación directa con modelos de producción (por ejemplo, GPT-2 small o TinyLlama) no es significativa por la diferencia de escala de tres a seis órdenes de magnitud.

## Limitaciones y advertencias

- Escala extrema: con 1.000 parámetros y d_model=2, la capacidad de representación es mínima; la calidad del texto generado será muy limitada y no apta para uso real.
- Contexto de solo 64 bytes: insuficiente para conversaciones multi-turno o documentos de cualquier longitud.
- Entrenado únicamente en inglés y sobre datos de chat; no cubre otros dominios ni idiomas.
- Riesgo elevado de alucinación y de generar texto incoherente por la baja capacidad del modelo.
- Sesgos: al entrenarse sobre smoltalk, puede reflejar los sesgos presentes en ese corpus, aunque la escala mínima diluye su manifestación.
- Licencia Apache 2.0: permite uso comercial, pero el valor práctico del modelo en producción es nulo; la licencia no compensa las limitaciones técnicas.
- No se documentan mecanismos de seguridad, filtrado ni alineación (RLHF/DPO) en la información disponible.
- El formato de chat es una plantilla textual simple sin tokens especiales, lo que puede provocar ambigüedad en la delimitación de turnos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-from-scratch-chat-training
- Repositorio del proyecto (logo y código): https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Variante base en inglés: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-base
- Variante chat en inglés: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-chat
- Variante coreana desde cero: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training
- Tamaño siguiente de la serie (9,98k): https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-en-from-scratch-chat-training
