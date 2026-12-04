# llaa33219/CWEM-KAN-LM-1.11M-ko-from-scratch-chat-training

## Resumen

CWEM-KAN-LM-1.11M-ko-from-scratch-chat-training es un modelo de lenguaje de 1.112.096 parámetros desarrollado por el usuario llaa33219, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de investigación de escala mínima que opera a nivel de byte: recibe bytes UTF-8 crudos y predice el siguiente byte, sin tokenizador de ningún tipo (vocabulario de 256 símbolos). Su propósito no es competir con asistentes conversacionales, sino servir como banco de pruebas para estudiar qué aprende una red KAN (Kolmogorov-Arnold Network) de aproximadamente un millón de parámetros cuando se entrena desde cero únicamente con datos de conversación en coreano.

El backbone es el denominado CWEM-KAN V7 (Chebyshev-Wavelet Evaluation-Matrix KAN), una arquitectura sin atención en la que cada arista aprende funciones univariadas evaluadas mediante una matriz de Chebyshev y wavelets compactas. El modelo forma parte de una familia de 30 checkpoints (5 tamaños × 3 recetas × en/ko) que comparten arquitectura y difieren solo en la fila de la rejilla de tamaño.

La relevancia de esta ficha es acotada y debe interpretarse en clave de investigación: demuestra que una arquitectura KAN puramente de bytes, sin atención y con 256 bytes de contexto, puede alcanzar una perplejidad de validación de 2,977 sobre datos de chat coreano, pero no está pensado para uso en producción ni para tareas de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Chebyshev-Wavelet Evaluation-Matrix KAN), sin atención; mezcladores causales depthwise FIR |
| Parámetros totales | 1.112.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes (aproximadamente 85 sílabas en coreano) |
| Tipos de cuantización | no disponible; pesos en fp32 (sin fp16/bf16, TF32 desactivado) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 256 bytes (nivel de byte, sin tokenizador) |
| Configuración de rejilla | d=160, h=320, grado=3, niveles=2 |
| Origen de pesos | ext (entrenamiento extendido, 4× presupuesto de bytes) |

## Arquitectura y entrenamiento

El modelo no emplea atención en ninguna capa. La pila completa es: embeddings de token y de posición, dos mezcladores causales depthwise FIR (cada uno con LayerNorm y conexión residual), una LayerNorm final, el backbone V7 FFN con residual y una cabeza de salida atada (tied) que proyecta de vuelta al vocabulario de 256 bytes. El backbone V7 evalúa las funciones univariadas de cada arista mediante la forma matricial `Y = Psi @ W`, donde `Psi` se construye con `N = 2^levels` soportes compactos de wavelet que particionan `[-1, 1]`, polinomios de Chebyshev calculados con la recurrencia `T_0=1, T_1=z, T_{m+1}=2z T_m - T_{m-1}` hasta grado `M-1`, una deformación de rejilla aprendida que remapea cada característica de entrada a `[-1, 1]` y continuidad c0 en las fronteras de los soportes. Todos los pesos están en fp32.

El entrenamiento es la receta `from-scratch-chat-training`: inicialización aleatoria y entrenamiento exclusivamente con datos de chat, sin preentrenamiento web. El conjunto de datos es `FreedomIntelligence/alpaca-gpt4-korean`, renderizado a 43.373.138 bytes (42.505.675 de entrenamiento y 867.463 de validación, retención del 2 %). Las conversaciones se renderizan con etiquetas planas `User:` y `Assistant:` (y `System:` para mensajes de sistema), sin tokens especiales, porque los modelos pequeños a nivel de byte tienden a sobreajustarse a patrones de tokens especiales tipo ChatML. El entrenamiento consta de 41.600 pasos, 340.787.200 bytes procesados (unos 325 MiB), 1.667,1 s de tiempo registrado (0,04 ms por paso), pérdida de validación final de 1,0942 y perplejidad final de 2,987. Los pesos publicados corresponden a un entrenamiento extendido (4× presupuesto de bytes) que mejoró la mejor perplejidad de validación del run original de 3,14 a 2,977.

## Capacidades

- Predicción del siguiente byte sobre texto UTF-8, con coreano como único idioma de entrenamiento.
- Generación de texto a nivel de byte sin tokenizador; cada carácter coreano se procesa como 3 bytes con el mismo mecanismo que el resto de símbolos.
- Aprendizaje de morfología coreana básica (composición de jamo y terminaciones de chat) a partir de solo 43 MB de datos.
- Seguimiento del formato conversacional plano `User: ...\nAssistant: ...` para la generación de respuestas.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking), visión, audio ni otras modalidades.
- Capacidad multilingüe: limitada al coreano; no hay evidencia de transferencia a otros idiomas.

## Casos de uso

- Investigación sobre arquitecturas KAN: el modelo sirve como referencia reproducible para estudiar cómo las funciones univariadas aprendidas por aristas KAN representan morfología y sintaxis en un régimen de datos mínimo, comparando con la rejilla de 30 checkpoints de la familia.
- Estudio de modelos a nivel de byte sin tokenizador: permite analizar el comportamiento de un LM de vocabulario 256 sobre texto coreano y evaluar la viabilidad de prescindir del tokenizador en lenguajes con escrituras multibyte.
- Ablación de atención frente a mezcladores FIR: al carecer de atención, es un punto de comparación controlado para medir qué aporta la atención en tareas de modelado de lenguaje a pequeña escala.
- Docencia y divulgación: su tamaño (1,1 M de parámetros), su entrenamiento en 28 minutos y su perplejidad publicada lo hacen adecuado para demostrar el ciclo completo de entrenamiento de un LM desde cero en un entorno educativo.
- Pruebas de infraestructura de inferencia: sirve para validar pipelines de carga de safetensors en fp32, plantillas de prompt planas y decodificación byte a byte antes de escalar a modelos mayores de la misma familia.
- Reproducción de experimentos de perplejidad: el checkpoint permite replicar el valor de 2,977 sobre el split de validación de alpaca-gpt4-korean y verificar la metodología de evaluación del autor.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son la perplejidad de validación a nivel de byte sobre `FreedomIntelligence/alpaca-gpt4-korean`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Métrica | Dataset | Valor | Verificado |
|---|---|---|---|
| Perplejidad de validación (byte-level) | FreedomIntelligence/alpaca-gpt4-korean | 2,977 | No (declarado por el autor) |

Para contextualizar dentro de la familia, la mejor perplejidad de validación por tamaño en coreano es: 1.00k → 16,86; 9.98k → 5,49; 100k → 3,56; 1.11M → 2,98; 10.8M → 2,69 (variantes `from-scratch-chat-training`).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 para los pesos (1,1 M de parámetros × 4 bytes), más overhead de activaciones y del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100, H100 ni RTX 4090. Funciona en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en entornos integrados.
- Opciones de despliegue: carga directa de safetensors en fp32 con PyTorch; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, dado que la arquitectura KAN personalizada no es estándar en esos runtimes. Requiere implementación propia del backbone V7.
- Latencia y throughput: no disponible. El autor reporta 0,04 ms por paso de entrenamiento, pero no publica métricas de inferencia.

## Comparativa con modelos similares

No hay modelos comparables directos en la información disponible: las arquitecturas KAN a nivel de byte de escala ~1 M de parámetros son un nicho de investigación sin equivalentes comerciales establecidos. La comparación más pertinente es interna, dentro de la propia familia CWEM-KAN-LM.

| Modelo | Parámetros | Contexto | Ppl validación (ko) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-1.11M-ko-from-scratch-chat-training (este) | 1.112.096 | 256 bytes | 2,977 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-ko-chat | 1.112.096 | 256 bytes | 2,95 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-ko-base | 1.112.096 | 256 bytes | 4,78 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-10.8M-ko-from-scratch-chat-training | 10.767.104 | 256 bytes | 4,01 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Escala mínima: con 1,1 M de parámetros y 256 bytes de contexto, el modelo no puede sostener conversaciones coherentes de varios turnos ni mantener contexto útil más allá de unas 85 sílabas coreanas.
- Sesgos: entrenado únicamente con `alpaca-gpt4-korean`, hereda los sesgos y el estilo del corpus generado por GPT-4 y de las instrucciones de Alpaca; no se han publicado evaluaciones de sesgo.
- Alucinación: alta probabilidad de generar texto incoherente o repetitivo fuera de los patrones vistos en entrenamiento; no debe usarse como fuente de información factual.
- Limitación idiomática: solo coreano; el rendimiento en otros idiomas, incluido el castellano, no está evaluado y previsiblemente será deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por sus limitaciones de capacidad, no por la licencia.
- Formato de prompt rígido: requiere el formato plano `User: ...\nAssistant:` sin tokens especiales; desviarse de él degrada la generación.
- Sin atención: la arquitectura basada en mezcladores FIR limita la modelización de dependencias de largo alcance incluso dentro de la ventana de 256 bytes.
- Pesos en fp32 exclusivamente: no hay versiones cuantizadas publicadas (GGUF, etc.), lo que limita su integración en runtimes estándar de inferencia.
- Naturaleza de investigación: el propio autor lo describe como un resultado de investigación para estudiar qué aprende un KAN de bytes, no como un asistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.11M-ko-from-scratch-chat-training
- Repositorio del proyecto CWEM-KAN (referenciado en la model card): https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-korean
