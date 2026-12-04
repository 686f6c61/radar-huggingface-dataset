# llaa33219/CWEM-KAN-LM-1.11M-ko-chat

## Resumen

CWEM-KAN-LM-1.11M-ko-chat es un modelo de lenguaje a nivel de byte desarrollado por el usuario independiente llaa33219, con 1.112.096 parámetros y un vocabulario de 256 valores de byte (sin tokenizador). Forma parte de una familia de 30 checkpoints denominada CWEM-KAN-LM, que explora qué puede aprender un modelo KAN (Kolmogorov-Arnold Network) de escala muy reducida sobre texto codificado en UTF-8. El modelo que nos ocupa es la variante coreana de chat, obtenida mediante fine-tuning del checkpoint base coreano sobre el corpus FreedomIntelligence/alpaca-gpt4-korean.

La relevancia de este modelo no es práctica sino de investigación: demuestra que una arquitectura sin atención, basada en mezcladores FIR y un backbone KAN con evaluación mediante matrices de Chebyshev y wavelets, puede modelar texto a nivel de byte con una perplejidad de validación de 2,952 sobre el conjunto de validación coreano. Es el segundo modelo más grande de su familia y sirve como referencia para estudiar arquitecturas alternativas al transformer a escalas mínimas.

El modelo usa una ventana de contexto de solo 256 bytes (aproximadamente 85 sílabas coreanas) y un template de chat plano sin tokens especiales. No está pensado para uso en producción ni como asistente, sino como artefacto de investigación reproducible sobre el que comparar recetas de entrenamiento (base, chat y chat-from-scratch) en inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Chebyshev-Wavelet Evaluation-Matrix KAN) con mezcladores FIR causales depthwise; sin atención |
| Parametros totales | 1.112.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos en fp32; la model card no documenta cuantizaciones) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión del modelo (d) | 160 |
| Dimensión oculta (h) | 320 |
| Grado del polinomio de Chebyshev | 3 |
| Niveles de wavelet | 2 |
| Vocabulario | 256 (byte-level, sin tokenizador) |
| Precisión de entrenamiento | fp32 (sin fp16/bf16, TF32 desactivado) |

## Arquitectura y entrenamiento

El modelo opera directamente sobre bytes UTF-8: cada documento se codifica como una secuencia de valores de byte y termina con un byte EOS (0, NUL), que no aparece en texto web y sirve como separador inequívoco. El backbone V7 sustituye los pesos escalares por funciones univariadas por arista, evaluadas mediante una matriz de Chebyshev y wavelets: N = 2^levels soportes compactos de wavelet dividen el intervalo [-1, 1], en cada soporte se calculan polinomios de Chebyshev por la recurrencia T_0=1, T_1=z, T_{m+1}=2z·T_m − T_{m−1}, y una deformación de rejilla aprendida remapea cada característica de entrada a [-1, 1] antes de la evaluación. Se impone continuidad c0 en los bordes de los soportes. El conjunto completo es: embeddings de token y posición, dos mezcladores FIR causales depthwise (cada uno con LayerNorm y residual), LayerNorm final, backbone FFN V7 con residual y cabeza de salida atada al vocabulario de 256 bytes. No hay atención en ninguna capa.

El entrenamiento parte del checkpoint base coreano (preentrenado sobre FineWeb-2) y se ajusta con lr 1e-4 sobre el corpus alpaca-gpt4-korean, renderizado como 43.373.138 bytes (42.505.675 de entrenamiento y 867.463 de validación, 2 % reservado). El template es plano, sin tokens especiales: `User: {contenido}\nAssistant: {contenido}\n`, con `System: {contenido}\n` para mensajes de sistema. Los pesos publicados corresponden a una ejecución extendida (4× el presupuesto de bytes original), con 20.800 pasos, 170.393.600 bytes procesados y 796,4 s de tiempo de entrenamiento registrado (0,04 ms por paso). No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto a nivel de byte en coreano, prediciendo el siguiente byte UTF-8.
- Conversación con template plano `User:`/`Assistant:` (y `System:` opcional), sin tokens especiales.
- Modelado de estadísticas de bytes del coreano: un carácter coreano ocupa 3 bytes y se procesa con el mismo mecanismo que el resto de símbolos.
- No dispone de tool calling ni function calling.
- No dispone de razonamiento multi-paso ni capacidades de agente.
- No dispone de visión, audio ni modo de pensamiento.
- Multilingüismo limitado al coreano por su receta de entrenamiento; el vocabulario de bytes es universal pero el modelo solo fue ajustado en coreano.

## Casos de uso

- Investigación sobre arquitecturas KAN: el modelo permite reproducir y comparar la receta CWEM-KAN V7 frente a transformers de tamaño similar en tareas de modelado de bytes, gracias a que la familia publica 30 checkpoints con la misma arquitectura y distinto tamaño.
- Estudio de tokenización: al no usar tokenizador, sirve para analizar cómo un modelo de 1,11 M de parámetros modela directamente UTF-8 coreano, incluyendo caracteres multibyte, sin artefactos de vocabulario.
- Benchmark de perplejidad a nivel de byte: con una perplejidad de validación de 2,952 sobre alpaca-gpt4-korean, es una referencia útil para comparar recetas de fine-tuning (base, chat, chat-from-scratch) en coreano.
- Docencia y divulgación: su tamaño (1,11 M de parámetros) y su contexto de 256 bytes permiten ejecutarlo y analizarlo en un portátil, lo que lo hace adecuado para explicar mezcladores FIR, KAN y evaluación con wavelets en un curso.
- Pruebas de infraestructura de inferencia byte-level: útil para validar pipelines de generación que no asumen tokenizador y que trabajan con plantillas de texto plano.
- Ablaciones controladas: al compartir arquitectura con los checkpoints de 1,00k, 9,98k, 100k y 10,8M, permite aislar el efecto del tamaño y de la receta de chat en el rendimiento.

## Benchmarks y rendimiento

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Generación de texto | FreedomIntelligence/alpaca-gpt4-korean | Perplejidad de validación a nivel de byte | 2,952 | No (declarado por el autor) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,11 M de parámetros ocupan unos 4,4 MB en fp32; el grueso del consumo es el runtime y los buffers de activación).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer y en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: al ser safetensors con código propio, requiere el harness del autor (repositorio cwem-kan); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el tiempo de entrenamiento registrado (0,04 ms por paso) sugiere una inferencia muy rápida, pero no se aportan cifras de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-1.11M-ko-chat | 1.112.096 | 256 bytes | 2,952 (byte-level, alpaca-gpt4-korean) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-ko-chat | 100.048 | 256 bytes | 3,59 (byte-level, alpaca-gpt4-korean) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-10.8M-ko-chat | 10.767.104 | 256 bytes | 2,69 (byte-level, alpaca-gpt4-korean) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-ko-base | 1.112.096 | 256 bytes | 4,78 (byte-level, alpaca-gpt4-korean) | Apache 2.0 | Hugging Face |

No se dispone de comparación con transformers de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Escala mínima: con 1,11 M de parámetros y 256 bytes de contexto, no es un asistente funcional; la model card lo describe explícitamente como un resultado de investigación.
- Contexto muy corto: 256 bytes equivalen a unas 85 sílabas coreanas, insuficiente para conversaciones multi-turno o documentos.
- Sin atención: la arquitectura basada en mezcladores FIR puede tener dificultades para dependencias de largo alcance dentro de la propia ventana.
- Riesgo de alucinación y de texto incoherente: al ser un modelo de bytes de escala mínima, la generación libre puede degradarse rápidamente fuera del dominio de alpaca-gpt4-korean.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus alpaca-gpt4-korean puede arrastrar sesgos de su generación sintética.
- Idioma: solo se ha ajustado en coreano; el rendimiento en otros idiomas no está caracterizado.
- Licencia Apache 2.0: permite uso comercial, pero la falta de soporte en runtimes estándar y la ausencia de garantías hacen desaconsejable su uso en producción.
- Pesos en fp32 sin cuantizaciones documentadas: no hay versiones GGUF ni cuantizadas publicadas en la información disponible.
- Métricas no verificadas: la perplejidad de 2,952 está declarada por el autor y marcada como no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.11M-ko-chat
- Repositorio del proyecto CWEM-KAN: https://github.com/llaa33219/cwem-kan
- Dataset de fine-tuning: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-korean
