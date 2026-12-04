# llaa33219/CWEM-KAN-LM-1.11M-en-from-scratch-chat-training

## Resumen

CWEM-KAN-LM-1.11M-en-from-scratch-chat-training es un modelo de lenguaje a nivel de byte (byte-level) de 1.112.096 parámetros desarrollado por el usuario llaa33219. Forma parte de una familia de 30 checkpoints (5 tamaños × 3 recetas × inglés/coreano) que comparten una única arquitectura denominada CWEM-KAN V7 (Chebyshev-Wavelet Evaluation-Matrix Kolmogorov-Arnold Network). El modelo opera directamente sobre los 256 valores de byte de UTF-8, sin tokenizador, y genera el siguiente byte en cada paso.

La variante documentada aquí corresponde a la receta "from-scratch-chat-training": entrenamiento desde inicialización aleatoria exclusivamente con datos de chat (HuggingFaceTB/smoltalk), sin preentrenamiento web previo. Es el segundo modelo más grande de la familia y sirve como artefacto de investigación sobre qué aprende una KAN byte-level de aproximadamente un millón de parámetros, no como asistente de propósito general.

Su relevancia es fundamentalmente arquitectónica: sustituye las capas de atención por mezcladores FIR causales en profundidad y un bloque feed-forward basado en KAN evaluado mediante una matriz de wavelets de Chebyshev. El contexto es de solo 256 bytes, lo que lo sitúa en el terreno de los juguetes de investigación más que en el de la producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Kolmogorov-Arnold Network con matriz de evaluación Chebyshev-wavelet), sin atención; mezcladores FIR causales depthwise |
| Parámetros totales | 1.112.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantización | no disponible (pesos en fp32; sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp32) |

Configuración interna según la rejilla de tamaños: d=160, h=320, grado polinómico=3, niveles=2, contexto=256, 1.112.096 parámetros.

## Arquitectura y entrenamiento

El modelo es byte-level puro: el vocabulario son los 256 valores de byte, el texto se codifica en UTF-8 y cada documento termina con un byte EOS (0, NUL). El backbone V7 es una KAN que aprende una función univariante en cada arista en lugar de un peso escalar, evaluada como `Y = Psi @ W`. La matriz `Psi` se construye con N = 2^levels soportes wavelet compactos que particionan [-1, 1], coordenada local `z = N*(x+1) - (2n+1)`, polinomios de Chebyshev generados por la recurrencia `T_0=1, T_1=z, T_{m+1}=2z T_m - T_{m-1}` (grado M-1), un grid warp aprendido que remapea cada característica a [-1, 1] y continuidad c0 entre soportes. Todos los pesos están en fp32, sin fp16/bf16 y con TF32 desactivado.

El harness completo es: embedding de token + embedding de posición → 2 mezcladores FIR causales depthwise (cada uno con LayerNorm y residual) → LayerNorm final → backbone FFN V7 (residual) → cabeza de salida atada de vuelta al vocabulario de 256 bytes. No se usa atención en ningún punto. El entrenamiento de esta variante parte de inicialización aleatoria y usa solo datos de chat de HuggingFaceTB/smoltalk, con una plantilla de prompt plana `User: {content}\nAssistant: {content}\n` sin tokens especiales tipo ChatML (los modelos byte-level tan pequeños sobreajustan patrones de corchetes angulares). No se documentan número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto a nivel de byte en inglés, con plantilla de chat plana `User: ...` / `Assistant: ...`.
- Separación de documentos mediante byte NUL como EOS.
- Manejo de texto multibyte UTF-8 por el mismo mecanismo (aunque el modelo está entrenado solo en inglés).
- No dispone de tool calling ni function calling.
- No dispone de razonamiento multi-paso ni capacidades de agente.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidad multilingüe: no soportada más allá del inglés en esta variante.

## Casos de uso

- Investigación sobre arquitecturas KAN: permite estudiar qué representaciones aprende una KAN byte-level de ~1M de parámetros entrenada solo con datos de chat, comparándola con los otros 29 checkpoints de la familia.
- Estudio de modelos byte-level sin tokenizador: sirve para analizar cómo se comporta la generación de siguiente byte frente a modelos con vocabulario subword en un régimen de parámetros muy reducido.
- Reproducción de experimentos de la familia CWEM-KAN: dado que los 30 checkpoints comparten arquitectura y solo cambia la fila de la rejilla, este modelo permite validar recetas de entrenamiento a escala 1.11M.
- Docencia y divulgación: su tamaño (1,1M parámetros, contexto de 256 bytes) y su licencia Apache-2.0 lo hacen adecuado para explicar mecánicas de LM, KAN y wavelets en cursos o talleres.
- Pruebas de infraestructura de inferencia en fp32: útil para validar pipelines que requieren precisión completa y modelos de huella mínima.
- Comparación de perplexity entre recetas: la tabla de la familia (base, from-scratch-chat-training, chat) permite usar este checkpoint como referencia para medir el efecto de entrenar solo con chat frente a preentrenamiento web.

## Benchmarks y rendimiento

| Modelo | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| CWEM-KAN-LM-1.11M-en-from-scratch-chat-training | HuggingFaceTB/smoltalk | byte-level validation perplexity | 3,788 | No |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La perplexity de 3,79 es la mejor de la familia en la fila de 1.11M para la receta from-scratch-chat-training en inglés, frente a 4,95 de la variante base y 3,46 de la variante chat.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (1,1M parámetros × 4 bytes), holgadamente por debajo de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte fp32, incluidas GTX 1050, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere aceleradores de gama alta.
- Cabe en cualquier GPU consumer e incluso en CPU; también en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: carga directa con safetensors y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (la arquitectura KAN sin atención no es compatible de forma nativa con esos motores sin portar el harness).
- Latencia y throughput: no disponibles en la información proporcionada; a 1,1M de parámetros y contexto de 256 bytes, la latencia esperada es de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplexity (smoltalk) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-1.11M-en-from-scratch-chat-training | 1.112.096 | 256 bytes | 3,79 | apache-2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-en-base | 1.112.096 | 256 bytes | 4,95 | apache-2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-en-chat | 1.112.096 | 256 bytes | 3,46 | apache-2.0 | Hugging Face |
| CWEM-KAN-LM-100k-en-from-scratch-chat-training | 100.048 | 256 bytes | 4,47 | apache-2.0 | Hugging Face |

No se dispone de comparación con modelos de otras familias en la información proporcionada; los únicos comparables documentados son los propios checkpoints de la serie CWEM-KAN-LM.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor lo describe como artefacto sobre qué aprende una KAN byte-level de ~1M de parámetros, no como asistente.
- Contexto de solo 256 bytes (aproximadamente 85 sílabas coreanas o unas pocas frases en inglés), insuficiente para conversaciones multi-turno reales.
- Entrenado exclusivamente en inglés; no soporta otros idiomas de forma fiable pese a que el mecanismo byte-level podría procesarlos.
- Riesgo elevado de alucinación y de generación incoherente por su tamaño y por el entrenamiento solo con datos de chat.
- Sin atención: la arquitectura basada en mezcladores FIR limita la modelización de dependencias de largo alcance.
- Pesos solo en fp32; no hay variantes cuantizadas publicadas, lo que puede complicar el despliegue en motores que esperan fp16/bf16.
- Requiere usar la plantilla plana `User: ...` / `Assistant: ...`; el uso de tokens especiales tipo ChatML degrada la calidad.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones técnicas hacen inviable su uso en producción real.
- No se documentan sesgos específicos ni composición detallada del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.11M-en-from-scratch-chat-training
- Repositorio del proyecto (logo y código): https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
