# llaa33219/CWEM-KAN-LM-9.98k-en-base

## Resumen

CWEM-KAN-LM-9.98k-en-base es un modelo de lenguaje de generación de texto a nivel de byte desarrollado por el autor independiente llaa33219, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo extremadamente compacto, con exactamente 9.984 parámetros medidos, cuyo objetivo es explorar una arquitectura alternativa a los transformers convencionales: una red Kolmogorov-Arnold (KAN) basada en wavelets de Chebyshev implementada en su forma V7, que sustituye el mezclado de canales del feed-forward habitual.

El modelo opera directamente sobre los 256 valores de byte UTF-8, sin tokenizador, BPE ni fichero de vocabulario. Esto simplifica radicalmente el pipeline de preprocesado y permite cubrir cualquier texto codificable en UTF-8, aunque el modelo solo fue entrenado con datos en inglés. Su ventana de contexto es de 128 bytes y su tamaño de repositorio es prácticamente nulo (0,0 GB), lo que refleja su escala experimental.

Es relevante ahora como pieza de investigación reproducida y documentada: forma parte de una serie de 30 modelos (5 tamaños por 3 recetas por 2 idiomas) que el autor publica con métricas de perplejidad comparables entre sí, lo que permite estudiar el escalado de esta familia de arquitecturas KAN a nivel de byte con un coste computacional mínimo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Chebyshev-wavelet evaluation-matrix Kolmogorov-Arnold Network) con harness causal LM |
| Parámetros totales | 9.984 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 bytes |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Parámetros de configuración: `d_model=16`, `hidden_dim=16`, `degree=2`, `levels=2` (N=4 soportes por característica).

## Arquitectura y entrenamiento

El núcleo del modelo es un CWEM-KAN en su forma de ejecución fusionada V7. La entrada mapeada al dominio [-1,1] se particiona en `N = 2^levels = 4` soportes wavelet compactos; sobre cada soporte `n` se define la coordenada local `z_n(x) = N*x - (2*n + 1 - N)` y la base local normalizada `E_m(x) = s1 * T_m(z_n(x))`, con `T_m` el polinomio de Chebyshev de primera especie evaluado por su recurrencia estándar. La rejilla es aprendida mediante un warp de nudos libres (anchos de nudo con softmax por característica de entrada) y una resolución de continuidad c0 que garantiza la unión continua de las funciones de borde entre soportes. La base multiplicada por coeficientes aprendidos forma la matriz de evaluación `Y = Psi @ W`, evaluada matricialmente sin bucles por arista. Todo el cálculo se ejecuta en fp32 con TF32 desactivado.

El backbone se integra en un harness causal LM de estilo TinyStories: embedding de byte más embedding posicional, dos mezcladores causales depthwise FIR (convoluciones 1D aprendidas con padding a la izquierda, es decir, mezclado de secuencia sin atención) con LayerNorm, el backbone FFN V7 dentro de una conexión residual y una cabeza de salida atada (la matriz de embedding de bytes se reutiliza como proyección de salida). Los documentos se separan con un único byte EOS, el byte 0 (NUL), que es un byte ordinario del vocabulario de 256 valores, no un token especial.

El entrenamiento corresponde a la receta base, solo preentrenamiento. El dataset es `HuggingFaceFW/fineweb`, configuración `sample-10BT`, en subconjunto en streaming limitado a 200 MB de UTF-8 en bruto: 67.592 documentos y 209.649.773 bytes de texto, resultando en 209.715.200 bytes totales (205.520.896 de entrenamiento y 4.194.304 de validación), con sha256 `867278430343e7218b35e13c6675c0e2985adb1befd91f888935bed063a62caf`. Se realizaron 75.264 pasos, con 1.233.125.376 bytes vistos (aproximadamente 1,23 GB, unas 5,9 épocas del subconjunto), un tiempo de pared de 321,7 s y 0,04 ms por paso. La perplejidad final de validación fue de 8,738.

## Capacidades

- Generación de texto a nivel de byte: continuación de texto en bruto, byte de entrada y byte de salida, sin tokenizador.
- Modelado de lenguaje causal: adecuado para tareas de continuación y estimación de probabilidad de secuencias.
- Cobertura de cualquier carácter codificable en UTF-8 a nivel de representación, aunque el entrenamiento se limita al inglés.
- No es un modelo de chat: es un checkpoint base de solo preentrenamiento, sin plantilla de conversación ni ajuste por instrucciones.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento, visión ni audio.
- Capacidad multilingüe: no disponible más allá del inglés.

## Casos de uso

- Investigación sobre arquitecturas KAN: el modelo sirve como banco de pruebas de bajo coste para estudiar el comportamiento del backbone CWEM-KAN V7 en una tarea de modelado de lenguaje real, comparando su perplejidad con la de otros tamaños de la misma serie.
- Estudio de escalado de la familia CWEM-KAN-LM: al existir cinco tamaños (1,00k, 9,98k, 100k, 1,11M y 10,8M) con recetas e idiomas comparables, este checkpoint permite trazar curvas de perplejidad frente a número de parámetros con datos homogéneos.
- Experimentos de modelado a nivel de byte: útil para analizar cómo se comporta un modelo sin tokenizador en la predicción de bytes UTF-8, incluyendo texto con caracteres no ASCII, dentro de su ventana de 128 bytes.
- Docencia y divulgación: su tamaño de 9.984 parámetros y su tiempo de entrenamiento de 321,7 s lo hacen apto para demostraciones reproducibles de entrenamiento de modelos de lenguaje en entornos con recursos mínimos.
- Evaluación de alternativas al mezclado por atención: los dos mezcladores FIR depthwise permiten estudiar el mezclado de secuencia sin atención en secuencias cortas, como caso de referencia frente a transformers pequeños.
- Pruebas de infraestructura de inferencia: sirve para validar pipelines de carga de safetensors y de generación byte a byte antes de escalar a los checkpoints mayores de la serie.

## Benchmarks y rendimiento

Los datos disponibles provienen del model-index declarado por el autor y no están verificados de forma independiente.

| Modelo | Parámetros | Perplejidad de validación (byte-level) | Conjunto |
|---|---:|---:|---|
| CWEM-KAN-LM-9.98k-en-base (este modelo) | 9.984 | 8,738 | HuggingFaceFW/fineweb |
| CWEM-KAN-LM-9.98k-en-from-scratch-chat-training | 9.984 | 7,49 | HuggingFaceFW/fineweb |
| CWEM-KAN-LM-9.98k-en-chat | 9.984 | 7,70 | HuggingFaceFW/fineweb |
| CWEM-KAN-LM-9.98k-ko-base | 9.984 | 7,76 | HuggingFaceFW/fineweb |
| CWEM-KAN-LM-100k-en-base | 100.048 | 5,64 | HuggingFaceFW/fineweb |
| CWEM-KAN-LM-1.11M-en-base | 1.112.096 | 4,95 (entrenamiento extendido) | HuggingFaceFW/fineweb |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas de razonamiento en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en fp32 (9.984 parámetros × 4 bytes ≈ 40 KB), por lo que cabe en cualquier GPU, CPU o incluso en memoria de un microcontrolador.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (por ejemplo, GTX 1050, RTX 3060 o superior) es más que suficiente. También funciona en CPU sin penalización apreciable dada la escala.
- Cabe en cualquier GPU consumer y en la mayoría de entornos embebidos.
- Opciones de despliegue: al publicarse en safetensors con `library_name: safetensors`, la carga directa mediante la librería safetensors y código propio del autor es la vía natural. No se ha confirmado soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Como referencia, el entrenamiento reportado fue de 0,04 ms por paso, lo que sugiere una latencia de inferencia muy baja, aunque no se aportan medidas de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CWEM-KAN-LM-9.98k-en-base | 9.984 | 128 bytes | 8,738 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-en-base | 100.048 | 256 bytes | 5,64 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-en-base | 1.112.096 | 256 bytes | 4,95 | Apache 2.0 | Hugging Face |

Las alternativas comparables más directas son los otros checkpoints de la misma serie CWEM-KAN-LM, ya que no se dispone de información sobre modelos externos de tamaño y enfoque equivalentes (modelos de lenguaje a nivel de byte de menos de 10.000 parámetros). Para el resto de alternativas, no disponible.

## Limitaciones y advertencias

- Es un modelo base de solo preentrenamiento: no está ajustado para seguir instrucciones ni para mantener conversaciones; producirá continuaciones de texto en bruto.
- Ventana de contexto muy corta: 128 bytes, insuficiente para la mayoría de aplicaciones prácticas de generación de texto.
- Entrenado exclusivamente con datos en inglés; el rendimiento en otros idiomas no está caracterizado y probablemente sea deficiente.
- Riesgo elevado de alucinación y de generar texto incoherente o sin sentido, dado su tamaño de 9.984 parámetros y su corpus de entrenamiento limitado a unos 1,23 GB vistos.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre FineWeb, podría reflejar sesgos presentes en ese corpus web.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- Caveat para producción: no es adecuado para despliegues en producción orientados a usuarios; su valor es fundamentalmente experimental y de investigación.
- La perplejidad reportada (8,738) está declarada por el autor y marcada como no verificada en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-en-base
- Repositorio del proyecto CWEM-KAN (referenciado en la model card): https://github.com/llaa33219/cwem-kan
- Logo del proyecto: https://raw.githubusercontent.com/llaa33219/cwem-kan/main/logo.svg
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
