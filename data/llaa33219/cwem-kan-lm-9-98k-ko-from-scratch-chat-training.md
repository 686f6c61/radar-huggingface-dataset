# llaa33219/CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training

## Resumen

CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training es un modelo de generación de texto de escala experimental (9.984 parámetros exactos) desarrollado por el usuario independiente llaa33219 y publicado en Hugging Face. Se trata de un modelo de lenguaje a nivel de byte para coreano: no emplea tokenizador alguno, sino que opera directamente sobre los 256 valores de byte de UTF-8, y utiliza un backbone denominado CWEM-KAN V7 (Chebyshev-Wavelet Evaluation-Matrix Kolmogorov-Arnold Network) en lugar de las capas feed-forward convencionales.

El modelo pertenece a una serie de 30 variantes que cruza cinco tamaños con tres recetas de entrenamiento y dos idiomas (inglés y coreano). Esta ficha concreta corresponde a la receta "from-scratch-chat-training": los pesos se inicializan aleatoriamente y se entrenan directamente sobre un corpus de conversaciones, sin fase de preentrenamiento ni checkpoint base heredado. El único corpus visto son aproximadamente 49.969 diálogos del dataset FreedomIntelligence/alpaca-gpt4-korean.

Su relevancia es fundamentalmente metodológica y de investigación, no de producción. Demuestra que una arquitectura KAN con base de wavelets y evaluación matricial puede aprender estructura de bytes y estilo conversacional coreano con un presupuesto de entrenamiento de 29,5 segundos, alcanzando una perplejidad de validación a nivel de byte de 5,489, la más baja de la serie coreana de 9.98k. No obstante, su tamaño y su ventana de contexto de 128 bytes lo sitúan fuera de cualquier uso práctico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Kolmogorov-Arnold Network con base Chebyshev-Wavelet y evaluación matricial) sobre harness causal tipo TinyStories con 2 mezcladores FIR depthwise causales y cabezal de salida atado |
| Parametros totales | 9.984 (medidos, semilla 0) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 bytes |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en fp32, TF32 desactivado) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensiones internas | d_model=16, hidden_dim=16, grado=2, levels=2 (N=4 soportes por característica) |
| Vocabulario | 256 bytes UTF-8, sin tokenizador; separador EOS = byte 0 (NUL) |
| Plantilla de chat | `User: {valor}\nAssistant: {valor}\n` (sin tokens especiales tipo ChatML) |

## Arquitectura y entrenamiento

El modelo es un transformer sin atención: el mezclado de secuencia se realiza mediante dos mezcladores FIR depthwise causales (convoluciones 1D con padding izquierdo aprendido) más LayerNorm y conexiones residuales. El núcleo feed-forward es un CWEM-KAN V7: el dominio de entrada [-1,1] se particiona en N = 2^levels soportes wavelet compactos; en cada soporte n se calcula la coordenada local z_n(x) = N·x − (2n + 1 − N) y se evalúa una base local normalizada E_m(x) = s1 · T_m(z_n(x)) con polinomios de Chebyshev de primera especie. La rejilla es aprendida mediante free-knot grid warp (anchuras de nudo softmax por característica de entrada) y un solver de continuidad c0 garantiza que las funciones de borde empalmen de forma continua entre soportes. La base multiplicada por los coeficientes aprendidos forma la matriz de evaluación Y = Ψ @ W, evaluada de forma matricial sin bucles por borde. Todo se ejecuta en fp32 con TF32 desactivado. La entrada y la salida comparten la matriz de embeddings de byte (cabezal atado).

El entrenamiento es deliberadamente mínimo: 5.200 pasos, batch de 128 × 128 bytes, learning rate 3e-3, semilla 0, sobre 85.196.800 bytes vistos (unas 2 épocas del corpus de 43.373.138 bytes, dividido en 42.505.675 de entrenamiento y 867.463 de validación). El tiempo total de entrenamiento reportado es de 29,5 segundos (0,04 ms por paso). No hay preentrenamiento, ni RLHF, ni DPO, ni datos web generales: el modelo solo ha visto el corpus conversacional renderizado. La pérdida de validación cae de 4,7223 en el paso 8 a 1,8453 en el paso 656 y desciende lentamente hasta 1,7028 en el paso 5.200.

## Capacidades

- Generación de texto a nivel de byte en coreano, sin tokenizador, operando sobre UTF-8 crudo.
- Aprendizaje implícito de la estructura de composición de jamo coreanos (cada carácter Hangul ocupa 3 bytes en UTF-8).
- Formato conversacional de un turno: responde a entradas con la plantilla `User:` / `Assistant:`.
- Separación de muestras mediante byte NUL como EOS.
- Reproducción de estilo conversacional y registro cortés (존댓말) de forma parcial, según los ejemplos de la model card.
- No dispone de tool calling ni function calling.
- No dispone de razonamiento multi-paso ni modo de pensamiento (thinking).
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe: únicamente coreano; el inglés no está soportado en este checkpoint.

## Casos de uso

- Investigación sobre arquitecturas KAN: el modelo sirve como banco de pruebas reproducible (semilla 0, 29,5 s de entrenamiento) para estudiar cómo la base Chebyshev-Wavelet con rejilla aprendida modela estructura de bytes, comparando con las otras 29 variantes de la serie.
- Estudio de modelos a nivel de byte sin tokenizador: permite analizar qué aprenden los modelos sobre la composición de jamo coreanos cuando no existe vocabulario BPE, con una perplejidad de referencia de 5,489 sobre alpaca-gpt4-korean.
- Docencia y divulgación: por su tamaño de 9.984 parámetros y su entrenamiento en menos de 30 segundos, es adecuado para demostrar el ciclo completo de entrenamiento de un LM desde cero en un portátil.
- Ablación de recetas de entrenamiento: al existir variantes base, chat y from-scratch-chat-training del mismo tamaño, permite aislar el efecto de entrenar directamente sobre datos conversacionales frente a preentrenar primero (ppl 5,49 frente a 7,76 de la variante base y 5,51 de la variante chat).
- Pruebas de infraestructura de evaluación: útil como modelo de juguete para validar pipelines de cálculo de perplejidad a nivel de byte, verificación de hashes de dataset y reproducibilidad de semillas antes de escalar a modelos mayores.
- Exploración de mezcladores sin atención: los dos FIR depthwise causales permiten investigar alternativas a la atención en secuencias muy cortas (128 bytes) con coste computacional despreciable.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación a nivel de byte | FreedomIntelligence/alpaca-gpt4-korean | 5,489 |

Comparación dentro de la serie CWEM-KAN-LM de 9.984 parámetros (perplejidad de validación a nivel de byte, mejor checkpoint):

| Modelo | Parametros | Perplejidad |
|---|---:|---:|
| CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training (este modelo) | 9.984 | 5,49 |
| CWEM-KAN-LM-9.98k-ko-chat | 9.984 | 5,51 |
| CWEM-KAN-LM-9.98k-ko-base | 9.984 | 7,76 |
| CWEM-KAN-LM-9.98k-en-from-scratch-chat-training | 9.984 | 7,49 |
| CWEM-KAN-LM-9.98k-en-base | 9.984 | 8,74 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32 (9.984 parámetros × 4 bytes ≈ 40 KB de pesos, más activaciones y buffers de contexto de 128 bytes). Cabe holgadamente en cualquier GPU, CPU o incluso en memoria de un microcontrolador.
- GPU recomendadas: ninguna en particular; cualquier GPU consumer (incluso integradas) es suficiente. No requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en CPU sin dificultad.
- Opciones de despliegue: al ser safetensors con código de arquitectura propio (no estándar en transformers), requiere el código del repositorio del autor; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión y portabilidad de la arquitectura CWEM-KAN.
- Latencia y throughput: no disponibles de forma publicada para inferencia; el coste de entrenamiento reportado es de 0,04 ms por paso con batch 128 × 128 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (byte, ko) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training | 9.984 | 128 bytes | 5,49 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-ko-chat | 9.984 | 128 bytes | 5,51 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-ko-from-scratch-chat-training | 100.048 | 256 bytes | 3,56 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-ko-from-scratch-chat-training | 1.112.096 | 256 bytes | 2,98 | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos de la misma categoría ajenos a la serie CWEM-KAN (por ejemplo, modelos de byte-level LM de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (9.984 parámetros): la calidad del texto generado es muy baja. Los ejemplos de la model card muestran respuestas incoherentes a pesar de mantener parcialmente la gramática del registro cortés coreano.
- Ventana de contexto de 128 bytes: insuficiente para cualquier conversación real; un solo carácter coreano ocupa 3 bytes, por lo que el contexto efectivo es de unas decenas de caracteres.
- Entrenado exclusivamente sobre alpaca-gpt4-korean: no ha visto texto web general, por lo que carece de conocimiento factual y su riesgo de alucinación es total en cualquier pregunta de conocimiento.
- Sesgos: al derivar del dataset alpaca-gpt4-korean (generado por GPT-4), puede heredar sesgos de ese corpus y del proceso de traducción al coreano; no se han publicado evaluaciones de sesgo.
- Idioma: solo coreano; no soporta castellano ni inglés en este checkpoint.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el modelo no es apto para producción por sus limitaciones técnicas.
- No compatible de forma nativa con los runners estándar (transformers, vLLM, llama.cpp) sin portar la arquitectura CWEM-KAN V7.
- Los resultados de perplejidad están declarados por el autor y no verificados de forma independiente (verified: false en el model-index).
- El repositorio tiene 0.0 GB reportados y 26 descargas, lo que sugiere una adopción prácticamente nula y ausencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training
- Repositorio del proyecto (referenciado en el logo de la model card): https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-korean
