# llaa33219/CWEM-KAN-LM-1.11M-ko-base

## Resumen

CWEM-KAN-LM-1.11M-ko-base es un modelo de lenguaje de 1.112.096 parámetros desarrollado por el usuario llaa33219, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de investigación de nivel de byte (byte-level) para coreano, sin tokenizador: recibe directamente bytes UTF-8 y predice el siguiente byte sobre un vocabulario fijo de 256 símbolos. Forma parte de una familia de 30 checkpoints (5 tamaños × 3 recetas × inglés/coreano) que comparten una misma arquitectura denominada CWEM-KAN V7.

La arquitectura no usa atención en ningún punto. El backbone es una red Kolmogorov-Arnold (KAN) en la que cada arista aprende funciones univariantes evaluadas mediante matrices de evaluación Chebyshev-wavelet, con soportes wavelet compactos, continuidad c0 en los bordes y una deformación de rejilla aprendida. El modelo completo es un pipeline de embeddings de token y posición, dos mezcladores FIR depthwise causales con LayerNorm y residual, una LayerNorm final, el bloque FFN V7 y una cabeza de salida atada al vocabulario de 256 bytes.

Este checkpoint concreto corresponde a la receta `base` (preentrenamiento puro, sin ajuste conversacional) en coreano, y es el segundo modelo más grande de la familia. Su relevancia es fundamentalmente investigadora: permite estudiar qué aprende un KAN byte-level de aproximadamente un millón de parámetros sobre texto coreano, con una ventana de contexto de solo 256 bytes (unos 85 sílabas coreanas) y un rendimiento medido en perplejidad de validación byte-level de 4,778.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Kolmogorov-Arnold Network con evaluación Chebyshev-wavelet), sin atención; mezcladores FIR depthwise causales |
| Parametros totales | 1.112.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 256 bytes (sin tokenizador) |
| Dimensiones internas | d=160, h=320, grado polinómico=3, niveles wavelet=2 |
| Precisión de pesos | fp32 (sin fp16/bf16, TF32 desactivado) |

## Arquitectura y entrenamiento

El modelo opera a nivel de byte: el texto se codifica en UTF-8 y cada documento termina con un byte EOS (0, NUL), que no aparece en texto web y sirve como separador inequívoco. El backbone V7 sustituye los pesos escalares de una MLP convencional por funciones univariantes por arista, evaluadas como `Y = Psi @ W`, donde `Psi` es una matriz de evaluación Chebyshev-wavelet. La recta `[-1, 1]` se divide en `N = 2^levels` soportes wavelet compactos; en cada soporte se calculan polinomios de Chebyshev mediante la recurrencia `T_0=1, T_1=z, T_{m+1}=2z T_m - T_{m-1}` hasta grado `M-1`. Una deformación de rejilla aprendida reasigna cada característica de entrada a `[-1, 1]` antes de la evaluación, y la continuidad c0 en los bordes de soporte evita discontinuidades en las funciones aprendidas.

El entrenamiento usó el subconjunto `kor_Hang` de `HuggingFaceFW/fineweb-2`, en streaming, codificado como flujo `uint8` UTF-8: 29.997 documentos y 104.857.600 bytes totales, con partición de 102.760.448 bytes para entrenamiento y 2.097.152 para validación (2 % reservado). El checkpoint publicado es una versión de entrenamiento extendido (`ext`) con 4× el presupuesto de bytes del run original, que mejoró la perplejidad de validación de 4,95 a 4,78. Los detalles registrados: 75.264 pasos, 616.562.688 bytes procesados (unos 588 MiB), 2.839 s de tiempo de entrenamiento (47 min 19 s) y 0,04 ms por paso. La pérdida de validación final fue 1,5735 (perplejidad 4,823), con mejor perplejidad publicada de 4,778. No se menciona RLHF, DPO ni ajuste conversacional en esta receta `base`.

## Capacidades

- Generación de texto a nivel de byte en coreano, mediante continuación libre de texto sin plantilla de chat.
- Predicción del siguiente byte sobre UTF-8 crudo, sin tokenizador ni vocabulario aprendido.
- Modelado de documentos completos gracias al byte EOS (NUL) como delimitador.
- Capacidad de completar texto corto dentro de una ventana de 256 bytes.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No es multilingüe: está entrenado únicamente con el subconjunto coreano de FineWeb-2.
- No tiene modo thinking, visión ni audio.
- No es un modelo conversacional: la familia incluye variantes `chat` separadas, pero este checkpoint es `base`.

## Casos de uso

- Investigación sobre arquitecturas KAN: permite estudiar empíricamente cómo un KAN byte-level de ~1M de parámetros modela texto coreano, comparando con variantes de otros tamaños de la misma familia (1.00k, 9.98k, 100k, 10.8M).
- Análisis de modelos sin tokenizador: sirve para evaluar el impacto de eliminar el tokenizador y operar directamente sobre bytes UTF-8 en un idioma con caracteres de 3 bytes como el coreano.
- Reproducción de experimentos: los datos de entrenamiento (29.997 documentos, 104,8 MB), la receta y la curva de pérdida están documentados, lo que facilita replicar el pipeline con FineWeb-2 `kor_Hang`.
- Estudio de perplejidad byte-level: el valor 4,778 sobre validación permite comparar recetas `base`, `from-scratch-chat-training` y `chat` dentro de la misma familia.
- Docencia y divulgación: su tamaño reducido (~1,1M de parámetros, ~0 GB de repo) y su entrenamiento en menos de una hora lo hacen adecuado para demostrar conceptos de KAN, wavelets y modelado de lenguaje.
- Pruebas de infraestructura de inferencia: al ser un modelo pequeño en fp32 y safetensors, sirve para validar pipelines de carga y generación en entornos de investigación sin requisitos de GPU.
- Generación de texto experimental en coreano: continuación de fragmentos cortos, siempre con la expectativa de coherencia limitada por el contexto de 256 bytes y el tamaño del modelo.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son la perplejidad de validación byte-level sobre `HuggingFaceFW/fineweb-2` (no verificada de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación byte-level | HuggingFaceFW/fineweb-2 | 4,778 |
| Pérdida de validación final (registro de entrenamiento) | FineWeb-2 kor_Hang | 1,5735 |
| Perplejidad de validación final (exp) | FineWeb-2 kor_Hang | 4,823 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32, dado que el modelo tiene 1.112.096 parámetros (unos 4,4 MB en fp32); el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Cabe en GPUs de consumo muy básicas e incluso en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650, etc.) y en CPU sin problema.
- Opciones de despliegue: la librería declarada es safetensors; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI. Al no usar atención ni tokenizador estándar, la integración requiere código propio del autor.
- Latencia y throughput: no disponibles. El autor registra 0,04 ms por paso de entrenamiento, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad validación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-1.11M-ko-base | 1.112.096 | 256 bytes | 4,778 (byte-level) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-ko-chat | 1.112.096 | 256 bytes | 2,95 (byte-level) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-ko-base | 100.048 | 256 bytes | 5,47 (byte-level) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-10.8M-ko-base | 10.767.104 | 256 bytes | 6,03 (byte-level) | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos transformer de tamaño equivalente en la información proporcionada; las perplejidades byte-level no son directamente comparables con perplejidades por token de modelos con tokenizador.

## Limitaciones y advertencias

- No es un asistente: es un modelo `base` de investigación, sin ajuste conversacional ni instrucciones.
- Contexto muy limitado: 256 bytes, aproximadamente 85 sílabas coreanas, insuficiente para tareas de contexto largo.
- Tamaño muy reducido: 1,1M de parámetros implican coherencia y calidad de generación muy limitadas; los ejemplos publicados muestran salidas gramaticalmente deficientes.
- Solo coreano: no está entrenado para otros idiomas.
- Sin atención: la arquitectura basada en mezcladores FIR puede tener dificultades para dependencias de largo alcance dentro de la ventana.
- Riesgo elevado de alucinación y de texto incoherente, inherente a un modelo de este tamaño.
- Pesos en fp32 sin variantes cuantizadas documentadas, lo que limita su uso en pipelines que esperan GGUF.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción y no se ofrecen garantías de calidad.
- La perplejidad declarada no está verificada de forma independiente (`verified: false`).
- No se documentan sesgos específicos, pero al entrenarse sobre texto web coreano puede reflejar sesgos del corpus FineWeb-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.11M-ko-base
- Repositorio del proyecto (logo y código): https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
