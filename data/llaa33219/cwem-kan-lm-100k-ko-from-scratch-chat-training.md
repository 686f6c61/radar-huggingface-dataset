# llaa33219/CWEM-KAN-LM-100k-ko-from-scratch-chat-training

## Resumen

CWEM-KAN-LM-100k-ko-from-scratch-chat-training es un modelo de lenguaje de generación de texto a nivel de byte, desarrollado por el autor independiente llaa33219, que emplea una arquitectura no convencional basada en Kolmogorov-Arnold Networks (KAN) con base de ondículas de Chebyshev (Chebyshev-Wavelet Evaluation-Matrix KAN, backbone V7). El modelo opera directamente sobre bytes UTF-8 en crudo (vocabulario de exactamente 256 valores, sin tokenizador ni BPE) y está especializado en coreano, entrenado exclusivamente sobre el dataset FreedomIntelligence/alpaca-gpt4-korean sin preentrenamiento previo.

Con tan solo 100.048 parámetros reales, el modelo pertenece a una serie de 30 variantes (5 tamaños × 3 recetas × en/ko) que exploran los límites de los modelos extremadamente pequeños. Su relevancia es fundamentalmente de investigación: demuestra que un LM de 100k parámetros puede alcanzar una perplejidad de validación a nivel de byte de 3,564 en coreano, el mejor valor de su cuadrícula de tamaño, y sirve como banco de pruebas para arquitecturas KAN en lugar de transformers con self-attention.

El modelo no está pensado para uso en producción: su ventana de contexto es de solo 256 bytes, su capacidad de razonamiento es prácticamente nula y presenta artefactos de formato notables (todas las respuestas comienzan con un número, según el autor). Es un artefacto de investigación reproducible y de licencia permisiva (Apache 2.0) que resulta útil para estudiar dinámicas de entrenamiento, arquitecturas alternativas y tokenización a nivel de byte.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (feedforward con Chebyshev-Wavelet Evaluation-Matrix KAN) + harness con FIR mixers causales, sin self-attention |
| Parametros totales | 100.048 (medidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp32 por el uso de TF32 desactivado) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Parámetros de configuración: `d_model 48`, `hidden 96`, `degree 4`, `levels 1` (N = 2 soportes), `context 256`.

## Arquitectura y entrenamiento

El modelo es de nivel de byte: lee y escribe bytes UTF-8 en crudo con un vocabulario de exactamente 256 valores, sin tokenizador, BPE ni fichero de vocabulario. El token EOS es el byte 0 (NUL), un valor que nunca aparece en texto web o de chat, lo que lo convierte en un delimitador inequívoco de documento y de turno. En coreano, cada sílaba ocupa aproximadamente 3 bytes, por lo que la misma ventana de bytes contiene un tercio de caracteres que en inglés.

El backbone V7 CWEM-KAN sustituye el feedforward convencional por una KAN de matriz de evaluación con base de ondículas de Chebyshev. Cada arista aprende una función univariante expandida en base de ondículas compactas: `N = 2^levels` soportes dividen el dominio, cada soporte calcula polinomios de Chebyshev con la recurrencia `T_0 = 1, T_1 = z, T_m = 2zT_(m-1) - T_(m-2)` en coordenada local `z`, y los valores de base y coeficientes aprendidos se combinan en un único producto matricial (`Y = Psi @ W`). La versión V7 aprende una deformación de rejilla de nudos libres por cada característica de entrada (los soportes se desplazan), impone continuidad c0 en los bordes de soporte y ejecuta todo en fp32 (TF32 desactivado) con CUDA graphs.

El harness que rodea al backbone incluye embeddings de token y posición, dos mezcladores FIR causales por profundidad (convoluciones estrictamente causales, sin self-attention) con LayerNorm, conexiones residuales alrededor del backbone V7 y una cabeza de salida atada. La receta de chat renderiza los turnos con la plantilla simple `User: {content}\nAssistant: {content}\n`, con etiquetas de rol sin tokens especiales (sin ChatML). El modelo se entrenó desde cero únicamente sobre FreedomIntelligence/alpaca-gpt4-korean, sin fase de preentrenamiento; la receta base de la serie usa texto web crudo separado por el byte EOS. No se documentan número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto a nivel de byte en coreano, con formato de chat de turnos `User:` / `Assistant:`.
- Conversación de un solo turno y multi-turno muy limitada, condicionada por la ventana de 256 bytes.
- Aprendizaje de formato: el autor señala una fuerte fijación de formato (todas las respuestas comienzan con un número) y problemas claros con las etiquetas de rol.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de razonamiento (thinking mode).
- Multilingüismo: únicamente coreano; no se declaran otras lenguas.
- No se declaran capacidades de código, matemáticas ni instrucciones complejas.

## Casos de uso

- Investigación sobre arquitecturas KAN: el modelo sirve como caso de estudio reproducible de un LM con feedforward KAN y mezcladores FIR causales en lugar de self-attention, con pesos y receta publicados.
- Estudio de tokenización a nivel de byte: permite analizar cómo un vocabulario de 256 bytes afecta a la longitud efectiva de contexto en coreano (≈3 bytes por sílaba) frente a inglés, y comparar perplejidad entre las variantes en/ko de la serie.
- Reproducción de experimentos a escala de juguete: con 100.048 parámetros y contexto de 256 bytes, cabe en cualquier GPU consumer o incluso en CPU, lo que facilita barridos de hiperparámetros y ablaciones de la cuadrícula de tamaños (1k, 9.98k, 100k, 1.11M, 10.8M).
- Docencia y divulgación: ejemplo mínimo y comprensible de un LM completo (embeddings, mezcladores, backbone, cabeza atada) para explicar entrenamiento desde cero y perplejidad a nivel de byte.
- Generación de texto coreano de formato fijo en dominios muy acotados, como plantillas de respuesta numeradas, siempre que se acepte la baja calidad y la ausencia de control fino.
- Evaluación comparativa de recetas de entrenamiento (base, chat y from-scratch-chat-training): la serie permite aislar el efecto de la receta con el mismo backbone y tamaño, usando la perplejidad de validación como métrica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset FreedomIntelligence/alpaca-gpt4-korean:

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| text-generation | FreedomIntelligence/alpaca-gpt4-korean | Perplejidad de validación a nivel de byte | 3,564 | No |

Comparación dentro de la serie CWEM-KAN-LM (perplejidad de validación a nivel de byte, según el manifiesto de publicación):

| Tamaño | Parámetros | Idioma | Receta | Val ppl |
|---|---|---|---|---|
| 100k | 100.048 | ko | from-scratch-chat-training (este modelo) | 3,56 |
| 100k | 100.048 | ko | chat | 3,59 |
| 100k | 100.048 | ko | base | 5,47 |
| 100k | 100.048 | en | from-scratch-chat-training | 4,47 |
| 9.98k | 9.984 | ko | from-scratch-chat-training | 5,49 |
| 1.11M | 1.112.096 | ko | from-scratch-chat-training | 2,98 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier precisión razonable; los pesos ocupan unos pocos cientos de kilobytes en fp32 (100.048 parámetros × 4 bytes ≈ 0,4 MB) más overhead de runtime.
- GPU recomendadas: cualquier GPU CUDA moderna; el autor emplea CUDA graphs y fp32, por lo que una RTX 4090, A100 o H100 funcionan sin problema, aunque están sobredimensionadas para este tamaño.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, e incluso iGPU) y en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la arquitectura KAN personalizada requiere el código del repositorio del autor. El formato de pesos es safetensors.
- Latencia y throughput estimados: no disponibles. El contexto de 256 bytes y el tamaño reducido sugieren latencias muy bajas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Perplejidad (byte, ko) |
|---|---|---|---|---|---|
| CWEM-KAN-LM-100k-ko-from-scratch-chat-training (este) | 100.048 | 256 bytes | CWEM-KAN V7 + FIR mixers | Apache 2.0 | 3,56 |
| CWEM-KAN-LM-100k-ko-chat | 100.048 | 256 bytes | CWEM-KAN V7 + FIR mixers | Apache 2.0 | 3,59 |
| CWEM-KAN-LM-100k-ko-base | 100.048 | 256 bytes | CWEM-KAN V7 + FIR mixers | Apache 2.0 | 5,47 |
| CWEM-KAN-LM-1.11M-ko-from-scratch-chat-training | 1.112.096 | 256 bytes | CWEM-KAN V7 + FIR mixers | Apache 2.0 | 2,98 |

No se dispone de comparación con modelos transformer de tamaño equivalente en la información proporcionada; los únicos comparables documentados son las otras variantes de la propia serie CWEM-KAN-LM.

## Limitaciones y advertencias

- Capacidad lingüística muy limitada: 100.048 parámetros y contexto de 256 bytes restringen severamente la coherencia, el razonamiento y la longitud de las respuestas.
- Artefactos de formato documentados por el autor: todas las respuestas comienzan con un número y hay problemas claros con las etiquetas de rol, lo que degrada la calidad conversacional.
- Riesgo elevado de alucinación y de texto incoherente, inherente a un modelo de este tamaño entrenado solo con un dataset de instrucciones.
- Idiomas: solo coreano; no se garantiza comportamiento en castellano ni en otras lenguas.
- Contexto efectivo reducido en coreano: al ser nivel de byte y ocupar cada sílaba ≈3 bytes, la ventana de 256 bytes equivale a muy pocos caracteres coreanos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción por su calidad y por la falta de soporte de tooling estándar.
- Requiere el código del repositorio del autor para cargar la arquitectura KAN personalizada; no es compatible con runtimes estándar de transformers sin adaptación.
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-from-scratch-chat-training
- Repositorio del proyecto (logo y código): https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-korean
- Variante chat del mismo tamaño: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-chat
- Variante base del mismo tamaño: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-base
- Variante de 1.11M en coreano: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.11M-ko-from-scratch-chat-training
