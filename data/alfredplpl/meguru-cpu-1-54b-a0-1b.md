# alfredplpl/Meguru-CPU-1.54B-A0.1B

## Resumen

Meguru CPU 1.54B es un modelo de lenguaje experimental de tipo Looped MoE (mezcla de expertos con bloques recurrentes) desarrollado por el usuario alfredplpl y publicado en Hugging Face bajo licencia MIT. Se trata de un entrenamiento desde cero (full scratch), no de un fine-tuning sobre una base existente, orientado específicamente a inferencia en CPU y con foco en conversación en japonés e inglés. El modelo tiene 1.536.606.720 parámetros totales y emplea una arquitectura poco habitual: ocho bloques independientes que se ejecutan hasta doce veces mediante un esquema de entrada, bucle intermedio compartido y salida.

El interés del modelo reside en su planteamiento de eficiencia extrema: pesos en BF16 de aproximadamente 3,07 GB, una ventana de contexto de solo 512 tokens y un vocabulario de 16.384 entradas, todo pensado para ejecutarse en hardware de consumo sin GPU. La model card reporta una velocidad medida de 5,47 tokens por segundo en BF16 y 61,09 tokens por segundo en FP32 sobre un Intel Core i5-12400F con cuatro hilos, lo que lo convierte en una pieza interesante para experimentación con arquitecturas MoE ligeras en entornos sin acelerador.

No obstante, se trata de un modelo con limitaciones explícitamente reconocidas por su autor: alucinaciones frecuentes, confusiones de identidad y de hechos básicos, y una calidad conversacional propia de un experimento de investigación más que de un sistema listo para producción. Su relevancia actual es, por tanto, la de una prueba de concepto reproducible de arquitecturas looped MoE entrenadas desde cero en un presupuesto reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE con bloques recurrentes (8 bloques independientes, 12 ejecuciones: 2 de entrada, 4 intermedios compartidos ejecutados 2 veces, 2 de salida) |
| Parametros totales | 1.536.606.720 |
| Parametros activos | 2 expertos de 42 por bloque y por token (dato no expresado en parametros activos totales) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos BF16; la model card menciona carga en BF16 y FP32) |
| Idiomas soportados | Japones e ingles |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16, aproximadamente 3,07 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con mezcla de expertos y estructura recurrente (looped transformer). Consta de ocho bloques independientes: dos de entrada, cuatro intermedios compartidos que se ejecutan dos veces cada uno y dos de salida, sumando doce ejecuciones en total. La dimensión oculta es de 512 con 8 cabezas de atención. Cada bloque contiene 42 expertos y cada token activa los dos mejores (top-2), lo que reduce el coste computacional por token pese al tamaño total de parámetros. El vocabulario es de 16.384 entradas y la ventana de contexto de 512 tokens.

El preentrenamiento utilizó aproximadamente 10.000 millones de tokens en total: unos 3.000 millones en una primera fase y 7.000 millones adicionales en continuación. La proporción de idiomas fue de 1:8 entre japonés e inglés, y en ambos idiomas alrededor del 10 % del corpus provino de FineWiki. Las fuentes de datos incluyen FineWeb-Edu, FineWeb-2-Edu-Japanese y FineWiki. El ajuste supervisado (SFT) se realizó sobre el dataset de conversación japonés Magpie de LLM-jp (`llm-jp/magpie-sft-v1.0`), con 131.195 conversaciones durante 16.400 pasos; la pérdida en el conjunto de validación fue de 1,8845 y la perplejidad de 6,58. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con calidad limitada y orientada a demostración.
- Razonamiento básico y respuesta a preguntas simples, con riesgo elevado de errores factuales.
- Generación de código y matemáticas: no documentada de forma específica en la información disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a japonés e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Inferencia en CPU mediante el motor incluido en el repositorio (`engine.py`), con carga en BF16 o FP32.

## Casos de uso

- Experimentación con arquitecturas looped MoE: el modelo sirve como banco de pruebas reproducible para estudiar el comportamiento de bloques recurrentes con mezcla de expertos en un presupuesto de cómputo reducido, gracias a su código de inferencia incluido y a su licencia MIT.
- Demostración de chat en CPU: puede desplegarse en un Hugging Face Space o en un servidor sin GPU para mostrar conversación básica en japonés, como hace la demo oficial del autor.
- Docencia y formación: útil para explicar de forma práctica cómo funciona un MoE con top-2 y una arquitectura recurrente, con un modelo de 1,5 mil millones de parámetros que cabe en memoria de un portátil.
- Pruebas de infraestructura de inferencia en CPU: el script `benchmark_cpu.py` permite medir latencia, tiempo hasta el primer token y throughput en distintos modos de precisión (BF16 frente a FP32) sobre hardware de consumo.
- Prototipado rápido de interfaces conversacionales en japonés: para validar flujos de UI o pipelines de preprocesado de texto antes de invertir en un modelo mayor.
- Investigación sobre eficiencia de vocabulario y contexto corto: su vocabulario de 16.384 entradas y contexto de 512 tokens lo hacen adecuado para estudiar el impacto de estas restricciones en tareas de generación breve.
- Evaluación comparativa de cuantización y precisión: permite medir el efecto de BF16 frente a FP32 en velocidad (5,47 frente a 61,09 tok/s según la model card) sobre la misma máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de entrenamiento y de inferencia en CPU:

| Metrica | Valor |
|---|---|
| Perdida SFT (validacion) | 1,8845 |
| Perplejidad SFT (validacion) | 6,58 |
| Velocidad BF16 (i5-12400F, 4 hilos) | 5,47 tok/s |
| Velocidad FP32 (i5-12400F, 4 hilos) | 61,09 tok/s |
| Pico de RSS en BF16 | 3,02 GiB |
| Pico de RSS en FP32 | 9,20 GiB |

## Requisitos de hardware

- VRAM: no aplica para el modo CPU; en GPU, los pesos BF16 ocupan aproximadamente 3,07 GB, por lo que cabrían en GPUs con 4 GB o más, aunque no se documenta soporte GPU oficial.
- RAM: en BF16 el proceso alcanza un pico de 3,02 GiB; en FP32, 9,20 GiB, según mediciones del autor en Linux con Intel Core i5-12400F.
- GPU recomendadas: no disponible; el modelo está diseñado para CPU.
- Cabe en GPU de consumo: sí en términos de memoria (por debajo de 4 GB en BF16), pero el motor incluido es de CPU PyTorch y no se documenta inferencia GPU.
- Opciones de despliegue: motor propio incluido en el repositorio (`engine.py`) con PyTorch CPU, Safetensors y Tokenizers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,47 tok/s en BF16 y 61,09 tok/s en FP32 sobre i5-12400F con 4 hilos y 64 tokens generados (segunda generación, tras calentar caché).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la información proporcionada. Como referencia cualitativa de la categoría (modelos pequeños orientados a CPU y japonés), podrían considerarse alternativas como los modelos de la familia llm-jp de 1-2 mil millones de parámetros o TinyLlama, pero no se han proporcionado métricas comparables, por lo que la comparación cuantitativa se considera no disponible.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Meguru CPU 1.54B | 1,54 B (MoE top-2) | 512 | MIT | Looped MoE, inferencia CPU, ja/en |
| Alternativas comparables | no disponible | no disponible | no disponible | Sin datos de benchmarks en la informacion disponible |

## Limitaciones y advertencias

- Alucinaciones frecuentes: el autor advierte de que el modelo puede inventar información turística, confundir hechos básicos y presentarse con nombres distintos en la autopresentación.
- Repeticiones y desviaciones del tema en las respuestas, además de posibles salidas con problemas de seguridad.
- La perplejidad de 6,58 es una métrica de predicción del siguiente token y no evalúa veracidad factual ni seguridad; se requiere evaluación adicional.
- Contexto muy corto (512 tokens), lo que limita conversaciones multi-turno largas y tareas de recuperación de contexto.
- Cobertura lingüística restringida a japonés e inglés, con proporción de entrenamiento 1:8 entre ambos.
- Licencia MIT: permite uso comercial, pero el propio autor lo describe como modelo experimental, por lo que no se recomienda su uso en producción sin validación adicional.
- Sin datos publicados sobre sesgos, robustez frente a prompts adversarios ni evaluaciones de seguridad.
- No se documenta soporte de tool calling, agentes ni cuantizaciones GGUF/AWQ, lo que limita su integración en stacks estándar de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfredplpl/Meguru-CPU-1.54B-A0.1B
- Demo de chat en CPU (Hugging Face Spaces): https://huggingface.co/spaces/alfredplpl/meguru-cpu-demo
- Dataset SFT Magpie de LLM-jp: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Revision externa del modelo: https://note.com/fujimotec/n/n9296fc6617f4
- Configuracion del modelo: https://huggingface.co/alfredplpl/Meguru-CPU-1.54B-A0.1B/blob/main/config.json
- Script de benchmark en CPU: https://huggingface.co/alfredplpl/Meguru-CPU-1.54B-A0.1B/blob/main/benchmark_cpu.py
