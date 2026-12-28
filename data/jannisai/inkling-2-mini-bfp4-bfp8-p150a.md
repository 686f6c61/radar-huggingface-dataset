# jannisai/Inkling-2-Mini-BFP4-BFP8-P150A

## Resumen

Inkling-2-Mini-BFP4-BFP8-P150A es una conversión de cuantización específica para hardware de Tenstorrent del modelo Inkling 2 Mini de Thinking Machines Lab. El paquete está diseñado para ejecutarse en una única tarjeta Tenstorrent P150a de 32 GB, con un presupuesto de contexto que alcanza 1.048.576 tokens, y combina pesos BFP4 y BFP8 en una arquitectura Mixture-of-Experts con decodificación especulativa.

El modelo base es un transformer MoE con 24 capas de expertos distintas y capas recurrentes en bucle que reutilizan sus pesos, lo que reduce el número de tensores únicos almacenados. Esta conversión preserva todos los expertos en un formato nativo de Tenstorrent (archivos `.tensorbin`) y añade un predictor de borradores de rango 32 y un orden de vocabulario para 32.768 tokens de borrador, orientados a acelerar la decodificación especulativa.

Es relevante porque permite servir el modelo con una ventana de contexto de más de un millón de tokens sobre una sola tarjeta, con una API compatible con vLLM/OpenAI y soporte de chat, streaming y tool calling. La cuantización mixta BFP4/BFP8 balancea tamaño de pesos y precisión en un paquete de aproximadamente 19,58 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con capas de expertos recurrentes en bucle |
| Parametros totales | No disponible (no se declara el total en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (32 GB en una P150a) |
| Tipos de cuantizacion | BFP4 (capas de expertos 0-21) y BFP8 (capas 22-23); BFP8 por defecto en Q/K/V y proyecciones de salida de decodificación |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (runtime) y `.tensorbin` nativo (pack de expertos) |
| Capas de expertos | 24 capas distintas |
| Predictor especulativo | Draft de rango 32, vocabulario de 32.768 tokens de borrador |
| Tamaño del repositorio | 19,6 GB |
| Revision base | `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c` |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer con arquitectura Mixture-of-Experts y capas de expertos recurrentes en bucle: el modelo original contiene 24 capas de expertos distintas, y las pasadas repetidas reutilizan los pesos de las capas en bucle. Esta conversión reorganiza todos los expertos en un layout nativo de Tenstorrent, elimina los tensores de expertos originales redundantes y añade los ficheros de borrador ajustados para decodificación especulativa.

La cuantización aplicada es mixta: las capas de expertos 0-21 usan BFP4 y las capas 22-23 usan BFP8. El perfil de servicio por defecto emplea BFP8 en las proyecciones Q, K, V y de salida de decodificación, reconstruyendo los flujos Q, K y V a partir de los tensores retenidos del checkpoint; los ficheros BFP4 de Q, K y V ajustados permanecen en el pack nativo por compatibilidad. El paquete retiene 1.068 tensores de checkpoint, el tokenizer y la configuración original, además de los pesos originales del predictor DSpark.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si hubo RLHF o DPO en la model card disponible.

## Capacidades

- Generación de texto y chat en modo multi-turno, con hasta 16 clientes concurrentes compartiendo el presupuesto de contexto de más de un millón de tokens.
- Soporte de tool calling / function calling a través de la API compatible con vLLM/OpenAI.
- Streaming de respuestas.
- Decodificación especulativa mediante un predictor de borrador de rango 32 y orden de vocabulario de 32.768 tokens.
- Perfil `compat` para log-probabilidades y JSON restringido.
- No se declaran capacidades de visión ni de audio; el paquete actual expone únicamente texto.
- Capacidades multilingües: no disponibles en la información de la model card.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto extremadamente largo (hasta 1.048.576 tokens) gracias a un presupuesto de contexto compartido entre clientes, lo que permite mantener historiales extensos sin truncar.
- Análisis de documentos extensos en una sola pasada: con más de un millón de tokens de contexto, se pueden introducir contratos, informes o libros completos para resumen, extracción y preguntas y respuestas sin segmentación.
- Agentes con tool calling: la API compatible con OpenAI y vLLM permite integrar el modelo en pipelines de agentes que invocan funciones externas, con streaming de respuestas.
- Generación de salidas estructuradas: usando el perfil `compat` se pueden obtener log-probabilidades y JSON restringido para validación estricta de salidas en sistemas de extracción de datos.
- Inferencia en hardware Tenstorrent: el paquete está optimizado para la tarjeta P150a de 32 GB, útil en entornos que no emplean GPU convencionales y que requieren una sola tarjeta para modelos MoE con contexto muy largo.
- Servicio con múltiples clientes concurrentes: la model card documenta hasta 16 clientes compartiendo el presupuesto de contexto, con un throughput medido de 355,2 tokens de salida por segundo agregados en 16 peticiones cortas.
- Evaluación de decodificación especulativa: los ficheros de borrador permiten comparar el rendimiento de la generación especulativa frente a la autoregresiva estándar en una P150a.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona datos de rendimiento (LocalMaxxing) medidos con el runtime fuente y este paquete de pesos:

| Métrica | Valor |
|---|---|
| Prefill a 8K | 8.078 tokens de entrada/s |
| Generación, una petición corta | 89,2 tokens de salida/s |
| Generación, 16 peticiones cortas | 355,2 tokens de salida/s agregados |
| Generación a 1.020.507 tokens de entrada (un cliente) | 34,3 tokens de salida/s |

Estos resultados dependen del texto de entrada, los ajustes de generación y la concurrencia. La matriz publicada mide throughput, no precisión.

## Requisitos de hardware

- VRAM: aproximadamente 19,58 GB de pesos, pensados para una tarjeta Tenstorrent P150a de 32 GB, que debe alojar además la caché KV para el contexto y el predicador de borrador.
- GPU recomendadas: Tenstorrent P150a (32 GB) como plataforma objetivo. No es un paquete para GPU NVIDIA/AMD convencionales, porque los expertos se almacenan en formato `.tensorbin` nativo y requieren el runtime de P150.
- Cabe en consumer GPU: no aplica; el destino es una P150a. Cabe en una sola tarjeta P150a, con contexto de hasta 1.048.576 tokens.
- Opciones de despliegue: runtime complementario `jannisai/inkling-2-mini-p150`; se lanza con `tt serve jannisai/inkling-2-mini-p150` (TT Model Manager) o `tt-model serve jannisai/inkling-2-mini-p150` (gestor independiente). Expone un servidor compatible con OpenAI y vLLM; el campo `model` debe ser `jannisai/Inkling-2-Mini-BFP4-BFP8-P150A`.
- Latencia y throughput estimados: los valores de la tabla de rendimiento anterior (8.078 tok/s de prefill a 8K; 89,2 tok/s en petición corta; 34,3 tok/s con entrada de ~1,02M de tokens). La latencia no se detalla más allá de estos números.

## Comparativa con modelos similares

No hay información suficiente en la model card para comparar con modelos equivalentes de la misma categoría. Se dispone de referencias a conversiones del mismo modelo base:

| Modelo | Notas | Parámetros | Contexto | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-BFP4-BFP8-P150A | Conversión comunitaria para P150a | No disponible | 1.048.576 tokens | Apache-2.0 |
| Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150 | Implementación comunitaria para P150 citada | No disponible | No disponible | No disponible |
| moconnor/inkling2-mini-qb2-regen | Documentación de implementación QuietBox 2 | No disponible | No disponible | No disponible |
| thinkingmachines/Inkling-2-Mini | Modelo original | No disponible | No disponible | No disponible |

No se identifican modelos comparables de otros desarrolladores con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización y la aritmética de kernels pueden cambiar las respuestas. Se deben evaluar tareas sensibles a la precisión con datos representativos.
- Riesgo de errores de repetición y recuperación, especialmente con entradas muy largas o repetitivas.
- Los datos publicados miden throughput, no precisión; no valen como garantía de calidad en tareas sensibles.
- El paquete expone únicamente texto; no hay soporte declarado de visión ni audio.
- Idiomas soportados: no disponible, por lo que conviene validar el comportamiento multilingüe antes de producción.
- Requiere hardware Tenstorrent P150a y el runtime específico; el solver de safetensors por sí solo omitiría los expertos.
- La model card advierte que la cuantización BFP4/BFP8 no garantiza respuestas idénticas al modelo original.
- El modelo base tiene una política de uso aceptable propia de Thinking Machines Lab que hay que respetar además de la licencia Apache-2.0 del paquete. Es una conversión comunitaria independiente, no oficial de Thinking Machines Lab.
- Para log-probabilidades o JSON restringido, es necesario arrancar el runtime con `--profile compat`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jannisai/Inkling-2-Mini-BFP4-BFP8-P150A
- Runtime complementario: https://huggingface.co/jannisai/inkling-2-mini-p150
- Modelo base (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Matriz de benchmarks LocalMaxxing: https://www.localmaxxing.com/en/inference-benchmarks/cmy4xnbta00ftpl0139q5gjjm
- Implementación de Inkling para P150 (Lottolabs): https://huggingface.co/Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150
- Matriz de benchmarks de Lottolabs: https://www.localmaxxing.com/en/inference-benchmarks/cmwtcnvch00aenk01y7xuckh4
- Perfil de Lottolabs con LocalMaxxing: https://www.localmaxxing.com/en/user/Lottolabs
- LocalMaxxing (plataforma): https://www.localmaxxing.com/
- Port a una sola tarjeta (StableFluffy): https://github.com/StableFluffy/inkling-tt
- Implementación QuietBox 2 (moconnor): https://huggingface.co/moconnor/inkling2-mini-qb2-regen
- Benchmark local-inference-lab: https://github.com/local-inference-lab/llm-inference-bench
- Política de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
