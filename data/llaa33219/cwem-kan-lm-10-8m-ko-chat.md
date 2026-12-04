# llaa33219/CWEM-KAN-LM-10.8M-ko-chat

## Resumen

CWEM-KAN-LM-10.8M-ko-chat es un modelo de lenguaje a nivel de byte de 10,77 millones de parámetros, desarrollado por el usuario independiente llaa33219 dentro de la serie CWEM-KAN-LM. Se trata de un ajuste fino conversacional en coreano sobre el checkpoint base `CWEM-KAN-LM-10.8M-ko-base`, entrenado con el conjunto FreedomIntelligence/alpaca-gpt4-korean y una plantilla de roles plana (`User:` / `Assistant:`). Su particularidad principal es que prescinde por completo de tokenizador: el vocabulario son los 256 bytes UTF-8 en bruto y el modelo predice el siguiente byte.

La arquitectura no es un transformer convencional, sino un híbrido denominado V7 CWEM-KAN: dos mezcladores FIR causales con LayerNorm y conexiones residuales, seguidos de una red KAN (Kolmogorov-Arnold Network) basada en wavelets de Chebyshev con matriz de evaluación. Cada arista se expande en una base wavelet de soporte compacto con función de deformación de rejilla aprendida, evaluada como producto matricial. Todo el entrenamiento se realizó en fp32 sobre una única GPU de consumo (RTX 5060 Ti) en aproximadamente 1 hora y 38 minutos.

El modelo es relevante como ejercicio de investigación sobre alternativas a la tokenización y sobre arquitecturas KAN a pequeña escala, no como herramienta de producción. Con 256 bytes de contexto y 10,8 M de parámetros, su utilidad práctica es muy limitada, pero su perplexity de validación a nivel de byte (2,687) es la más baja de los 30 modelos de la serie, lo que lo convierte en un punto de referencia interesante para estudiar el escalado de modelos byte-level con backbone KAN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: embeddings de byte + 2 mezcladores FIR causales depthwise + backbone V7 CWEM-KAN (Chebyshev-wavelet evaluation-matrix KAN) + cabeza de salida atada |
| Parametros totales | 10.767.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Parámetros internos de la arquitectura: `d_model = 512`, `hidden_dim = 1024`, grado local `degree = 3` (T_0..T_3), `levels = 2` (N = 4 soportes wavelet), vocabulario de 256 bytes, cabeza de salida atada a los embeddings de entrada.

## Arquitectura y entrenamiento

El modelo opera a nivel de byte: el texto se codifica directamente como UTF-8 y la red predice el siguiente byte, sin BPE ni reglas de fusión. El límite entre documentos se marca con el byte 0 (NUL), que actúa como EOS sin ser un token especial. La pila consta de embeddings de byte más embeddings posicionales aprendidos, dos mezcladores FIR causales depthwise (cada uno con LayerNorm y residual) y, tras una LayerNorm final, el backbone V7 CWEM-KAN dentro de una conexión residual. El backbone es una KAN de matriz de evaluación: cada arista despliega una función universal en una base wavelet de soporte compacto y la capa se evalúa como `Y = Psi @ W`. La base usa la recurrencia de Chebyshev (`T_0 = 1`, `T_1 = z`, `T_m = 2z·T_(m-1) - T_(m-2)`) con coeficientes de normalización `sqrt(N/pi)` y `sqrt(2N/pi)`, es C0 continua en los bordes de soporte y aprende una deformación monótona de la rejilla de entrada mediante `N-1` logits por característica (softmax sobre los anchos de soporte).

El ajuste fino parte del checkpoint `CWEM-KAN-LM-10.8M-ko-base` y usa 49.969 filas de alpaca-gpt4-korean con plantilla plana `User: {content}\nAssistant: {content}\n`. Se procesaron 42.505.675 bytes de entrenamiento y 867.463 de validación, con 41.600 pasos, 170.393.600 bytes vistos (unas 3,9 épocas del flujo de 43 MB), AdamW con lr 1e-4, weight decay 0,01, batch 16 × contexto 256, fp32 y semilla 0. El entrenamiento duró 5.864,6 s (aproximadamente 1 h 38 min) con unos 0,03 ms por paso mediante reproducción de grafo CUDA estático. El autor señala que el modelo se detuvo en la cola de convergencia (últimas 10 % de pasos movieron la perplexity de 2,71 a 2,69) para evitar el sobreajuste observado en el modelo en scratch de 10,8 M.

## Capacidades

- Generación de texto a nivel de byte en coreano, con preservación de la composición silábica Hangul dentro de la ventana de 256 bytes.
- Formato conversacional de un turno con etiquetas de rol planas `User:`, `Assistant:` y `System:`; sin ChatML ni tokens especiales angulares.
- Aprendizaje de estilo imperativo/instruccional (`~하세요`) heredado del corpus alpaca-gpt4-korean.
- Generación de respuestas cortas (el ejemplo de la model card usa un presupuesto de 280 bytes nuevos).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento explícito.
- No tiene capacidades multimodales (visión, audio) ni de código o matemáticas verificadas.
- Multilingüismo: únicamente coreano; el vocabulario de bytes permite en teoría codificar cualquier UTF-8, pero no hay entrenamiento en otras lenguas.

## Casos de uso

- Investigación sobre modelos byte-level: sirve como punto de comparación controlado (misma receta, mismo harness) frente a los otros 29 modelos de la serie para estudiar el efecto del tamaño y del backbone KAN en la perplexity por byte.
- Estudio de arquitecturas KAN: permite reproducir el backbone V7 CWEM-KAN con `degree = 3` y `levels = 2` en una GPU de consumo y analizar la deformación de rejilla aprendida por característica.
- Experimentos de tokenización libre: útil para medir cómo se comporta un modelo sin tokenizador en coreano, incluyendo la integridad de los caracteres Hangul en la salida.
- Docencia y divulgación: ejemplo completo y reproducible (código en GitHub, pesos en safetensors, ~1 h 38 min de entrenamiento) de un pipeline de ajuste conversacional de principio a fin.
- Generación de texto creativo muy corto en coreano: respuestas de una o dos frases dentro de un presupuesto de 256 bytes, aceptable solo en contextos donde la coherencia global no sea requisito.
- Pruebas de infraestructura de inferencia: modelo minúsculo para validar pipelines de despliegue, grafos CUDA estáticos o integración con safetensors antes de escalar a modelos mayores.
- Línea base para ablaciones: punto de referencia de perplexity (2,687) frente al que medir variantes de contexto, grado wavelet o número de niveles.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplexity de validación a nivel de byte | FreedomIntelligence/alpaca-gpt4-korean | 2,687 |

Comparación interna de la serie (perplexity de validación a nivel de byte, según el manifiesto de release del autor; las recetas base y chat se validan sobre flujos de datos distintos, por lo que no son directamente comparables entre sí):

| Tamano | Parametros | ko base | ko scratch | ko chat |
|---|---|---|---|---|
| 1,00k | 1.000 | 22,35 | 16,86 | 18,13 |
| 9,98k | 9.984 | 7,76 | 5,49 | 5,51 |
| 100k | 100.048 | 5,47 | 3,56 | 3,59 |
| 1,11M | 1.112.096 | 4,78 | 2,98 | 2,95 |
| 10,8M | 10.767.104 | 6,03 | 4,01 | 2,69 |

Advertencia del autor: la perplexity a nivel de byte no es comparable con la perplexity a nivel de token (aquí un «token» es un byte). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 (10,77 M de parámetros × 4 bytes ≈ 43 MB de pesos, más estados de activación y contexto de 256 bytes).
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor entrenó en una NVIDIA GeForce RTX 5060 Ti. También es viable en CPU.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: al publicarse solo en safetensors, requiere cargar los pesos con la implementación del repositorio de GitHub (`llaa33219/cwem-kan`); no hay evidencia de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma agregada; el autor reporta 0,03 ms por paso de entrenamiento con grafo CUDA estático y batch 16 × contexto 256, lo que da una referencia aproximada de coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-10.8M-ko-chat | 10,77 M | 256 bytes | Byte-level + KAN wavelet | Apache 2.0 | Hugging Face (26 descargas) |
| CWEM-KAN-LM-10.8M-ko-base | 10,77 M | 256 bytes | Byte-level + KAN wavelet, sin ajuste conversacional | Apache 2.0 | Hugging Face, misma serie |
| CWEM-KAN-LM-1.11M-ko-chat | 1,11 M | 256 bytes | Byte-level + KAN wavelet, talla inferior | Apache 2.0 | Hugging Face, misma serie |
| CWEM-KAN-LM-10.8M-en-chat | 10,77 M | 256 bytes | Byte-level + KAN wavelet, inglés | Apache 2.0 | Hugging Face, misma serie |

No se dispone de comparación con modelos de la misma categoría ajenos a la serie (por ejemplo, TinyStories o modelos byte-level de terceros) en la información proporcionada; los datos de perplexity entre series distintas no serían directamente comparables al usar tokenizaciones diferentes.

## Limitaciones y advertencias

- Escala muy reducida: 10,77 M de parámetros y 256 bytes de contexto limitan la coherencia a una o dos frases; las salidas del ejemplo de la model card son gramaticales pero semánticamente incoherentes.
- Perplexity a nivel de byte: el valor 2,687 no es comparable con perplexities de modelos basados en tokenizador; no debe citarse como métrica equiparable a MMLU u otras.
- Idiomas: solo coreano; el vocabulario de bytes permite codificar otros idiomas, pero no hay entrenamiento ni evaluación en ellos.
- Riesgo de alucinación alto: el corpus alpaca-gpt4-korean y el tamaño del modelo favorecen respuestas plausibles sin fundamento factual.
- Sesgos: no se documenta ningún análisis de sesgos; el corpus de instrucciones sintéticas de GPT-4 puede arrastrar sesgos de estilo y contenido no evaluados.
- Sin soporte de herramientas: no hay tool calling, agentes ni razonamiento multi-paso; no debe integrarse en pipelines que requieran esas capacidades.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está validado para producción y el autor no ofrece garantías; conviene revisar la licencia del dataset alpaca-gpt4-korean por separado.
- Reproducibilidad: los resultados de benchmarks están marcados como no verificados (`verified: false`) y el entrenamiento se realizó en una sola GPU con una semilla; no hay evaluaciones independientes.
- Madurez del ecosistema: sin soporte en frameworks de inferencia estándar y con solo 26 descargas, la integración depende del repositorio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-10.8M-ko-chat
- Repositorio de código: https://github.com/llaa33219/cwem-kan
- Logo del proyecto: https://raw.githubusercontent.com/llaa33219/cwem-kan/main/logo.svg
- Dataset de ajuste: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-korean
- Checkpoint base de la serie: https://huggingface.co/llaa33219/CWEM-KAN-LM-10.8M-ko-base
- Resto de la serie (30 modelos): https://huggingface.co/llaa33219
