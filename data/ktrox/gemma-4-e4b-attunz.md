# KTrox/gemma-4-E4B-attunz

## Resumen

Gemma 4 E4B Attunz (`KTrox/gemma-4-E4B-attunz`) es un modelo de refinamiento de dictado (dictation post-processing) en texto puro, desarrollado por Attunz y publicado por el usuario KTrox en Hugging Face. Se deriva del modelo oficial `google/gemma-4-E4B-it-qat-q4_0-unquantized` (y se compara con `mlx-community/gemma-4-E4B-it-qat-4bit`) mediante un ajuste fino con LoRA en BF16, alineamiento DPO con verificador de reglas y una fusión de pesos 50/50 (model soup), seguido de una cuantización mixta 4/8 bits en formato MLX.

El objetivo del modelo es convertir transcripciones de voz (ASR) en texto limpio, bien formateado y fiel al contenido hablado, con baja latencia y un consumo de memoria reducido. El autor reporta una mejora de +7,86 puntos en su benchmark de dictado de 549 casos (de 71,75 a 79,61), una reducción del tamaño en disco a 5,30 GB (1,50 GB menos que la base 4-bit) y un tiempo hasta el primer token (TTFT) de 187 ms en Apple M5 Max, con una aceleración de decodificación especulativa MTP de 1,62× sin pérdida.

La relevancia actual reside en su enfoque de despliegue local en Apple Silicon (clase 16 GB) y en su integración con decodificación especulativa mediante un modelo asistente QAT de 4 bits, lo que lo hace adecuado para aplicaciones de dictado y edición de texto en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E4B, con torres de visión y audio eliminadas; 1.355 tensores de texto puro) |
| Parametros totales | No disponible (el autor indica que el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit mixto con 8-bit preservado en embeddings, proyecciones de atención y las 36 matrices MLP más sensibles (grupo 64, 169 overrides); cuantización QAT 4-bit en el modelo base |
| Idiomas soportados | Chino (zh), inglés (en), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it-qat-q4_0-unquantized` y se ha reentrenado con un pipeline de tres fases: ajuste fino LoRA en BF16 sobre 5.217 muestras curadas de dictado; DPO en política con verificador de reglas (80 % de precisión en preferencias); y una fusión de pesos 50/50 (model soup) en BF16 para estabilizar el comportamiento en formateo, fidelidad al habla y defensa frente a contexto hostil. Posteriormente se eliminaron las torres multimodales de visión y audio, conservando únicamente los 1.355 tensores de texto puro, y se aplicó una cuantización única en MLX 4-bit con 8-bit preservado en embeddings, proyecciones de atención y 36 matrices MLP sensibles, resultando en 5,30 GB de pesos.

Como innovación destacable, el modelo se acompaña de un modelo asistente QAT 4-bit (`mlx-community/gemma-4-E4B-it-qat-assistant-4bit`, 43 MB) para decodificación especulativa MTP con `block=4` y prefill alineado a ventana deslizante (`stepSize=512`). El autor reporta una aceleración de 1,62× verificada sin pérdida, con una tasa de aceptación de borradores del 61,1 % y salidas idénticas bit a bit en 23 de 23 casos.

## Capacidades

- Generación de texto y refinamiento de dictado en texto puro.
- Formateo estructurado (Markdown, código) con una puntuación D5 del 84,0 % en el benchmark del autor.
- Fidelidad al habla (D6) del 96,4 %, con mínima sobreedición.
- Reparación de texto, documentos largos y defensa frente a contexto hostil (100 % en las tres métricas del autor).
- Multilingüe con preservación del 100 % en no chino y 98,0 % en la compuerta `valid349`.
- Decodificación especulativa MTP mediante modelo asistente, con aceleración de 1,62×.
- No dispone de soporte de visión ni audio (torres eliminadas en el proceso de poda).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: el autor indica 0 fugas de etiquetas think en la compuerta multilingüe.

## Casos de uso

- Refinamiento de dictado en tiempo real en macOS: el modelo convierte transcripciones ASR en texto limpio con 187 ms de TTFT, adecuado para aplicaciones de escritura por voz donde la latencia percibida es crítica.
- Formateo de notas y correos electrónicos: con una puntuación D5 del 84,0 %, puede estructurar dictados en Markdown o listas sin reescrituras excesivas.
- Edición fiel de texto hablado: la métrica D6 del 96,4 % indica que preserva el contenido original, útil en actas, resúmenes de reuniones y transcripciones legales donde no se admite reinterpretación.
- Dictado multilingüe en entornos mixtos chino-inglés: con preservación del 100 % en no chino, adecuado para usuarios bilingües o equipos internacionales.
- Despliegue local en Apple Silicon de 16 GB: el tamaño de 5,30 GB en disco y 5,74 GB de memoria en tiempo de ejecución permiten ejecutarlo en Macs de gama media sin conexión a la nube.
- Integración con decodificación especulativa en pipelines de ASR: el modelo asistente MTP de 43 MB permite acelerar la generación 1,62× en flujos de post-procesado de voz.
- Defensa frente a contexto hostil: la puntuación del 100 % en esta métrica lo hace adecuado para escenarios donde la entrada puede contener instrucciones maliciosas o ruido.

## Benchmarks y rendimiento

El autor publica resultados de su benchmark de dictado de 549 casos con juez ciego independiente (`Gemini 4 Neon XHigh`) y de la compuerta de seguridad multilingüe `valid349`:

| Metrica | Base 4-bit | Gemma 4 E4B Attunz | Ganancia |
|---|---:|---:|---:|
| Puntuación ponderada 549 casos | 71,75 | 79,61 | +7,86 |
| Tasa de aprobación bruta 549 casos | — | 78,5 % | — |
| Formateo estructurado (D5) | — | 84,0 % | — |
| Fidelidad al habla (D6) | — | 96,4 % | — |
| Reparación / documento largo / contexto hostil | — | 100,0 % / 100,0 % / 100,0 % | — |
| Compuerta multilingüe (`valid349` / no chino) | — | 98,0 % / 100,0 % | — |

| Medición en Apple M5 Max | Base 4-bit | Attunz (+ MTP) | Cambio |
|---|---:|---:|---:|
| Tamaño en disco | 6,80 GB | 5,30 GB (+ 43 MB MTP) | -1,50 GB |
| Memoria en ejecución (activa / pico) | 6,00 GB | 5,74 GB (5,44 GB con MTP en Swift) | -0,26 GB |
| Latencia y velocidad especulativa | 1,00× (AR) | 187 ms TTFT · 1,62× MTP sin pérdida (`block=4`) | — |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 5,74 GB en ejecución (5,44 GB con MTP en Swift), según el autor.
- GPU recomendadas: Apple Silicon (medido en Apple M5 Max); no se proporcionan datos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de clase 16 GB.
- Opciones de despliegue: MLX (librería principal), aplicación Attunz para macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 187 ms en Apple M5 Max; aceleración de 1,62× con decodificación especulativa MTP (`block=4`, tasa de aceptación del 61,1 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B Attunz | No disponible | No disponible | 79,61 en benchmark 549 casos; 187 ms TTFT | Apache-2.0 | Hugging Face (MLX) |
| `google/gemma-4-E4B-it-qat-q4_0-unquantized` | No disponible | No disponible | 71,75 en benchmark 549 casos | Apache-2.0 | Hugging Face |
| `mlx-community/gemma-4-E4B-it-qat-4bit` | No disponible | No disponible | Base de comparación (4-bit) | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables fuera de la familia Gemma 4 E4B en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en dictado y refinamiento de texto; no es un modelo generalista y ha perdido las capacidades de visión y audio tras la poda de torres.
- El recuento de parámetros no está verificado por el autor; no deben inferirse tamaños de pesos o VRAM a partir de él.
- Los benchmarks son propietarios del autor (549 casos y `valid349`) y no incluyen comparaciones con modelos de referencia estándar como MMLU o HumanEval.
- La evaluación se realizó únicamente en Apple M5 Max; no hay datos de rendimiento en GPU NVIDIA ni en otros aceleradores.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los modelos de la comunidad asociados deben respetar sus respectivas licencias.
- Riesgo de alucinación: no se proporcionan métricas específicas de alucinación fuera del benchmark de dictado.
- El modelo está optimizado para chino e inglés; el soporte multilingüe se limita a la compuerta `valid349` reportada.
- La integración con el modelo asistente MTP requiere el archivo adicional de 43 MB y configuración específica de prefill (`stepSize=512`).

## Enlaces

- Hugging Face: https://huggingface.co/KTrox/gemma-4-E4B-attunz
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Modelo de comparación: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-4bit
- Modelo asistente MTP: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-assistant-4bit
- Sitio oficial de Attunz: https://attunz.com/
