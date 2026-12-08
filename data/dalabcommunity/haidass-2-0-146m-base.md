# DALabCommunity/Haidass-2.0-146M-Base

## Resumen

Haidass-2.0-146M-Base es un modelo de lenguaje causal de 146.420.938 elementos totales (145.952.188 parámetros entrenables más 468.750 buffers enteros de búsqueda N-gram) desarrollado por DALabCommunity. Se trata de un checkpoint final de preentrenamiento puro, obtenido tras 413.896 pasos sobre un corpus de 264.000 millones de tokens, partiendo de inicialización aleatoria y sin promediado de checkpoints ni fusión de modelos. Su relevancia radica en que es un modelo pequeño (categoría sub-200M) entrenado con un presupuesto de tokens muy superior al habitual en esa escala (ratio de aproximadamente 1.800 tokens por parámetro), lo que lo sitúa en la estela de los modelos Chinchilla-optimal y lo hace interesante para investigación sobre leyes de escalado y eficiencia de datos.

La arquitectura es un transformer decoder con varias modificaciones sobre el diseño upstream: normalización de query y key, RoPE parcial sobre la mitad de cada cabeza de atención, una puerta sigmoide aprendida por cabeza y un residual de los valores de atención de la primera capa. El contexto nativo es de solo 2.048 tokens. El modelo está pensado exclusivamente para inglés y su licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Se distribuye como modelo base, sin ajuste por instrucciones; el autor publica un hermano Instruct construido directamente sobre este checkpoint. El tokenizador es bilingüe (36.864 entradas) con separación de números en dígitos individuales y 4.096 slots reservados para chino, aunque el preentrenamiento no incluyó texto chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal con qk_norm, RoPE parcial (0,5), puerta sigmoide por cabeza y residual de valores de la primera capa |
| Parametros totales | 146.420.938 elementos (145.952.188 parámetros entrenables + 468.750 buffers N-gram int64) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (`max_position_embeddings=2048`, `rope_theta=10000.0`) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precisión original) |
| Idiomas soportados | Inglés (tokenizador bilingüe con 4.096 slots chinos reservados, sin datos de preentrenamiento en chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue el diseño de decoder causal de transformers con cuatro cambios respecto al decoder upstream: normalización de query y key (`qk_norm=True`), embeddings posicionales rotatorios aplicados solo a la mitad de cada cabeza de atención (`partial_rope_frac=0.5`), una puerta sigmoide aprendida por cabeza de atención (`head_gate=True`) y un residual que propaga los valores de atención de la primera capa (`value_residual=True`). Los embeddings de entrada y salida están atados (tied). La definición del modelo en PyTorch adapta la implementación de OpenCerebral's Boris-2 y se distribuye bajo Apache-2.0 dentro del propio repositorio.

El preentrenamiento se realizó desde inicialización aleatoria sobre 264.000 millones de tokens compuestos exclusivamente por tres corpus públicos en inglés, ya decontaminados: ClimbMix (84,81% del share de tokens), FineMath-3plus (7,87%) y UltraData-Math-L3 (7,32%). No se incluyó texto chino. Se excluyeron los splits de train y validación de benchmarks y ejemplos sintéticos de ArithMark, y los corpus se cribaron contra solapamiento con benchmarks mediante coincidencia exacta y aproximada. Las tablas de bigramas y trigramas se reconstruyeron específicamente para Haidass. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación posterior al preentrenamiento.

## Capacidades

- Generación de texto causal en inglés, sin ajuste por instrucciones (modelo base).
- Razonamiento aritmético básico, reforzado por la composición del corpus (15,19% de datos matemáticos entre FineMath-3plus y UltraData-Math-L3) y por el tokenizador que separa números en dígitos individuales.
- Modelado de lenguaje general y continuación de texto con perplejidad moderada para su tamaño (20,09 en LAMBADA OpenAI).
- Soporte de tool calling / function calling: no disponible (modelo base sin alineación).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; el modelo base no está entrenado para seguir instrucciones ni para razonamiento estructurado.
- Capacidades multilingües: limitadas al inglés; el tokenizador reserva slots para chino pero no hubo preentrenamiento en ese idioma.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre leyes de escalado y eficiencia de datos: el checkpoint permite estudiar el efecto de entrenar 264.000 millones de tokens en un modelo de 146M parámetros, con un ratio tokens/parámetro de aproximadamente 1.800, útil para validar regresiones sobre curvas de pérdida y comparar con configuraciones Chinchilla-optimal.
- Base para ajuste fino supervisado (SFT): al ser un modelo base Apache-2.0, sirve como punto de partida para tareas downstream específicas de inglés con presupuestos de cómputo reducidos, como clasificación de texto o extracción de información, aprovechando que cabe en una sola GPU consumer.
- Generación de texto asistida en entornos con recursos muy limitados: con 146M parámetros y pesos en safetensors de 0,6 GB, puede desplegarse en CPU o en GPUs de gama baja para tareas de autocompletado o generación de borradores en inglés.
- Evaluación de técnicas arquitectónicas: las modificaciones introducidas (qk_norm, RoPE parcial, head gate, value residual) permiten a investigadores reproducir ablaciones sobre estabilidad de entrenamiento y calidad de atención en modelos pequeños.
- Reproducción de pipelines de decontaminación: la model card documenta el cribado de ClimbMix, FineMath-3plus y UltraData-Math-L3 contra benchmarks, lo que lo convierte en referencia práctica para construir datasets de preentrenamiento limpios.
- Estudio de tokenizadores numéricos: la separación de números en dígitos individuales y la reserva de slots chinos hacen del modelo un banco de pruebas para analizar el impacto del tokenizador en tareas aritméticas (ArithMark-3) y en la futura extensión bilingüe.
- Punto de partida para el modelo Instruct: el autor publica el sibling instruction-tuned construido directamente sobre este checkpoint, de modo que este base sirve como referencia para comparar el efecto del ajuste por instrucciones sobre el mismo tronco.

## Benchmarks y rendimiento

Evaluación zero-shot en CPU FP32 con LM Evaluation Harness 0.4.12 y Transformers 5.15.0, 0-shot, métrica `acc_norm`:

| Benchmark | Precisión normalizada (%) |
|---|---:|
| HellaSwag | 50,23 |
| ARC-Easy | 61,87 |
| ARC-Challenge | 33,36 |
| PIQA | 72,14 |
| ArithMark-3 | 52,30 |
| LAMBADA (OpenAI) | 41,80 (perplejidad 20,09) |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de la misma escala.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 0,6 GB en el repositorio; en FP32 la inferencia requiere aproximadamente 0,6 GB solo para pesos, más activaciones y caché KV para 2.048 tokens. En FP16 el peso se reduce a unos 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 4090, A100 o H100 queda sobredimensionada para este modelo y solo se justificaría para procesar lotes grandes.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere torch 2.14.1 y transformers 5.15.0 según la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el uso de `use_cache=False` en generación con Transformers 5.x limita el throughput en decodificación autorregresiva.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Haidass-2.0-146M-Base | 146M | 2.048 | Apache-2.0 | Preentrenado con 264B tokens; solo inglés |
| OpenCerebral Boris-2 | No disponible | No disponible | No disponible | Implementación upstream adaptada por Haidass; sin datos públicos en la información disponible |
| Haidass-2.0-146M-Instruct | 146M | 2.048 | Apache-2.0 | Sibling instruction-tuned sobre el mismo checkpoint base |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos comparables, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo base sin alineación: no sigue instrucciones ni mantiene formato conversacional; su uso directo en producción requiere ajuste fino previo.
- Contexto corto: 2.048 tokens nativos limitan tareas de contexto largo, resumen de documentos extensos o conversaciones multi-turno prolongadas.
- Solo inglés: no hay datos de preentrenamiento en otros idiomas; el rendimiento en castellano u otras lenguas será deficiente pese a los slots chinos reservados en el tokenizador.
- Riesgo de alucinación: inherente a un modelo de 146M parámetros preentrenado sin RLHF; la coherencia factual es limitada y no debe usarse como fuente de información sin verificación.
- Sesgos: los corpus de preentrenamiento (ClimbMix, FineMath-3plus, UltraData-Math-L3) pueden contener sesgos sociales, demográficos y de dominio matemático; no se documenta ningún proceso de mitigación.
- Dependencia de código remoto: requiere `trust_remote_code=True` y versiones concretas de torch y transformers, lo que añade superficie de riesgo en producción y complica la reproducibilidad a largo plazo.
- Caché desactivada: la model card recomienda `use_cache=False` con Transformers 5.x, lo que penaliza la latencia en generación autorregresiva.
- Licencia: Apache-2.0 permite uso comercial, pero el aviso NOTICE y la atribución a OpenCerebral's Boris-2 deben conservarse.
- Sin datos de cuantización publicados: no hay pesos GGUF ni cuantizaciones oficiales, por lo que el despliegue en llama.cpp u Ollama requeriría conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Base
- Modelo Instruct hermano: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Instruct
- Implementación upstream adaptada (Boris-2): https://huggingface.co/opencerebral/Boris-2
