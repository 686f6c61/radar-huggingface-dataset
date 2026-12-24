# gdm32569/loopwise-qwen2.5-0.5b

## Resumen

loopwise-qwen2.5-0.5b es un adaptador de investigación publicado por el usuario gdm32569 que convierte el modelo base Qwen/Qwen2.5-0.5B en un transformer con bucles (looped transformer) mediante profundidad recurrente y compartición de pesos. Concretamente, conserva las 8 primeras capas y las 10 últimas del modelo original y sustituye las 6 capas intermedias por un núcleo compartido de 2 capas que se ejecuta 3 veces en inferencia. El resultado es un modelo de 444,8 millones de parámetros, un 10 % menos que los 494,0 millones del original.

El adaptador se entrenó por destilación del Qwen2.5-0.5B original sobre WikiText-103 en inglés y solo publica los parámetros del bucle (42 MB), que requieren la librería `loopwise` para cargarse; no funciona con `peft` ni con `transformers` por separado. Su relevancia es experimental: demuestra que se puede reducir el número de parámetros y la memoria pico (de 0,94 GB a 0,85 GB en fp16) a costa de un 4 % más de perplejidad en WikiText-2 y de una mayor latencia por token (43,7 ms frente a 36,6 ms con 3 iteraciones).

No es un modelo listo para producción: es un artefacto de investigación sin evaluación en benchmarks downstream, entrenado y medido únicamente en texto de Wikipedia en inglés y sin relación con el equipo de Qwen ni con Alibaba Cloud.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y profundidad recurrente: 8 capas iniciales + núcleo compartido de 2 capas ejecutado 3 veces + 10 capas finales |
| Parámetros totales | 444,8 M (frente a 494,0 M del Qwen2.5-0.5B original) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (las evaluaciones usan secuencias de 512 tokens) |
| Tipos de cuantización | No disponible; las mediciones se hicieron en fp16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Parámetros del bucle en el repositorio de Hugging Face (42 MB); requiere `loopwise` para cargar y descarga los pesos base de Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El adaptador transforma el Qwen2.5-0.5B en un modelo recurrente en profundidad: las 8 primeras capas y las 10 últimas se mantienen intactas, mientras que las 6 capas centrales se reemplazan por un núcleo compartido de 2 capas que se aplica 3 veces. El número de iteraciones (`num_iters`) es configurable en inferencia. Solo se entrenan los parámetros del bucle: una LoRA de rango 64 por iteración y una inyección de entrada con compuerta. El núcleo compartido se inicializa como la media de las capas que sustituye y permanece congelado durante el entrenamiento.

El entrenamiento combina destilación de logits, destilación de trayectorias de estados ocultos y una pérdida de modelado de lenguaje con peso 0,1, todo sobre el split de entrenamiento de `wikitext-103-raw-v1` (Salesforce/wikitext). Se realizaron 1000 pasos y después 4000 pasos adicionales desde ese checkpoint, con lotes de 32 secuencias de 512 tokens, en fp16 y una única NVIDIA RTX 2070 SUPER de 8 GB. El método se inspira en Relaxed Recursive Transformers (arXiv:2410.20672). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Modelado de lenguaje y estimación de perplejidad sobre texto tipo Wikipedia.
- Profundidad recurrente ajustable en inferencia mediante `num_iters` (1 a 4 iteraciones medidas).
- No es un modelo de chat: no hay ajuste conversacional ni formato de instrucciones documentado.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; solo se declara inglés.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Investigación sobre compartición de pesos y profundidad recurrente: el modelo sirve para reproducir y extender experimentos de transformers con bucles, comparando `num_iters` 1, 2, 3 y 4 sobre la misma arquitectura y midiendo el compromiso entre perplejidad, memoria y latencia.
- Evaluación de compresión de modelos: permite medir cuánto rendimiento se pierde al eliminar un 10 % de parámetros (444,8 M frente a 494,0 M) mediante una LoRA de rango 64 por iteración, con un protocolo de 100k tokens de WikiText-2 a longitud 512.
- Experimentos en hardware con poca VRAM: con 0,85 GB de memoria pico en fp16 cabe en GPUs de gama media como la RTX 2070 SUPER (8 GB) y permite estudiar el intercambio memoria-tiempo sin necesidad de GPUs de datacenter.
- Banco de pruebas para destilación de trayectorias: el método de destilación de logits y estados ocultos se puede reutilizar como referencia en estudios sobre entrenamiento de adaptadores pequeños sobre modelos base de 0,5 B.
- Análisis de escalado de iteraciones en inferencia: sirve para estudiar por qué pasar de 3 iteraciones (perplejidad 17,61) a 4 (17,76) empeora el resultado, un fenómeno relevante para el diseño de arquitecturas recurrentes.
- Docencia y prototipado de arquitecturas no estándar: el ejemplo de código con `LoopedModel.from_pretrained` y `num_iters` es un caso mínimo para introducir transformers con bucles en un curso o taller.
- Generación de texto en inglés sobre dominios similares a Wikipedia: con una perplejidad de 17,61 en WikiText-2, puede usarse para completar texto enciclopédico en entornos de prueba, siempre que se acepte la degradación frente al modelo original (16,93).

## Benchmarks y rendimiento

Resultados publicados en la model card: perplejidad en el conjunto de test de WikiText-2 sobre 100k tokens, longitud de secuencia 512, fp16, medidos en una NVIDIA RTX 2070 SUPER de 8 GB.

| Modelo | Parámetros | Perplejidad | ms por token generado | Memoria GPU pico |
|---|---|---|---|---|
| Qwen2.5-0.5B (original) | 494,0 M | 16,93 | 36,6 | 0,94 GB |
| Este adaptador, 1 iteración | 444,8 M | 18,48 | 32,1 | 0,85 GB |
| Este adaptador, 2 iteraciones | 444,8 M | 17,93 | 37,4 | 0,85 GB |
| Este adaptador, 3 iteraciones | 444,8 M | 17,61 | 43,7 | 0,85 GB |
| Este adaptador, 4 iteraciones | 444,8 M | 17,76 | 49,1 | 0,85 GB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark downstream en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,85 GB de memoria GPU pico en fp16 con el adaptador, frente a 0,94 GB del Qwen2.5-0.5B original, medido en una RTX 2070 SUPER.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM como la RTX 2070 SUPER usada en las mediciones; el modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, con 0,85 GB de pico en fp16 cabe en cualquier GPU moderna de consumo e incluso en tarjetas de gama de entrada.
- Opciones de despliegue: la model card solo documenta la librería `loopwise` (`pip install loopwise` y `LoopedModel.from_pretrained`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y se advierte explícitamente que no carga con `peft` ni con `transformers` por separado.
- Latencia y throughput: 32,1 ms por token con 1 iteración, 37,4 ms con 2, 43,7 ms con 3 y 49,1 ms con 4, medidos en una RTX 2070 SUPER en fp16. El modelo ahorra memoria, no tiempo: con 3 iteraciones es más lento que el original (36,6 ms por token).
- Espacio en disco: el adaptador ocupa 42 MB; los pesos base deben descargarse aparte de Qwen/Qwen2.5-0.5B.

## Comparativa con modelos similares

| Modelo | Parámetros | Perplejidad WikiText-2 | ms/token | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 494,0 M | 16,93 | 36,6 | 0,94 GB | Apache 2.0 | Hugging Face y `transformers` |
| loopwise-qwen2.5-0.5b (3 iteraciones) | 444,8 M | 17,61 | 43,7 | 0,85 GB | Apache 2.0 | Requiere la librería `loopwise` |
| loopwise-qwen2.5-0.5b (1 iteración) | 444,8 M | 18,48 | 32,1 | 0,85 GB | Apache 2.0 | Requiere la librería `loopwise` |

No hay datos de modelos comparables con la misma técnica de bucle (por ejemplo, variantes de Relaxed Recursive Transformers en la misma escala) en la información proporcionada.

## Limitaciones y advertencias

- Un único entrenamiento: los resultados provienen de una sola ejecución y no hay estimación de la varianza entre repeticiones.
- Solo perplejidad en dominio: el adaptador se entrenó y evaluó sobre texto de Wikipedia en inglés; no se han ejecutado benchmarks downstream ni se han medido otros dominios, idiomas ni código.
- Las iteraciones de más no ayudan: pasar de 3 iteraciones (el valor usado en entrenamiento) a 4 no mejora la perplejidad (17,76 frente a 17,61).
- Es un modelo base, no de chat: hereda los sesgos y limitaciones de Qwen2.5-0.5B y no se ha realizado ninguna evaluación de seguridad.
- Sin soporte estándar: no carga con `peft` ni con `transformers`; depende de la librería `loopwise` y de descargar los pesos base.
- Licencia: el adaptador es Apache 2.0 y los pesos base Qwen2.5-0.5B son de Alibaba Cloud con la misma licencia, pero los pesos base no se redistribuyen en este repositorio; los datos de WikiText (CC BY-SA y GFDL) tampoco se redistribuyen.
- Artefacto de investigación sin afiliación con el equipo de Qwen ni con Alibaba Cloud; no se recomienda su uso en producción sin evaluación adicional.
- Riesgo de alucinación: el modelo base Qwen2.5-0.5B, de escala pequeña y sin ajuste conversacional, tiene una tendencia de alucinación propia de modelos pequeños; no hay mediciones específicas para este adaptador.
- Restricciones de contexto o modelo de idioma: contextos superiores a 512 tokens no se han evaluado; solo se declara soporte de inglés.

## Enlaces

- [Repositorio del modelo en Hugging Face](https://huggingface.co/gdm32569/loopwise-qwen2.5-0.5b)
- [Modelo base Qwen/Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B)
- [Dataset Salesforce/wikitext](https://huggingface.co/datasets/Salesforce/wikitext)
- [Librería loopwise en GitHub](https://github.com/demartinogiuseppe/loopwise)
- [Librería loopwise en PyPI](https://pypi.org/project/loopwise/)
- [Artículo Relaxed Recursive Transformers (arXiv:2410.20672)](https://arxiv.org/abs/2410.20672)
- [Artículo Pointer Sentinel Mixture Models (arXiv:1609.07843)](https://arxiv.org/abs/1609.07843)
