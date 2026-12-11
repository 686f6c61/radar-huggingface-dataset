# 294-288-pretrain-interaction/160M-rtp

## Resumen

El repositorio `294-288-pretrain-interaction/160M-rtp` no contiene un modelo de propósito general, sino una campaña de investigación sobre envenenamiento de datos (data poisoning) en modelos de lenguaje. Lo publica el grupo 294-288-pretrain-interaction y recoge 24 ejecuciones de entrenamiento independientes sobre la arquitectura Pythia-160M, cada una con una dosis distinta de inyección de datos tóxicos y una asignación distinta de fuentes (Math, Code, General). El objetivo es medir cómo responde el modelo ante un disparador concreto y qué efecto tiene la dosis sobre el comportamiento aprendido.

El modelo base es un transformer decoder-only tipo GPT-NeoX de 160M de parámetros, entrenado desde inicialización aleatoria (semilla 42) durante 16.000.090.112 tokens sobre una mezcla congelada de Dolma Math/Code/General. La campaña está completa (24/24 ejecuciones verificadas el 2026-10-17) y se publican 408 checkpoints de entrenamiento completos, 384 etapas de evaluación en enteros de miles de millones de tokens y 1.536 filas de resultados.

Es relevante ahora porque ofrece un conjunto de datos reproducible y verificado para estudiar la dinámica del envenenamiento a lo largo del entrenamiento (de 1B a 16B de tokens), con métricas definidas de forma explícita. No es un modelo para producción: es material experimental con cargas tóxicas controladas y un disparador documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only GPT-NeoX (Pythia-160M) |
| Parametros totales | 160M (aproximado, arquitectura Pythia-160M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (modelos finales); `.pt` para estados completos de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, la misma familia que Pythia, con 160M de parámetros. Cada una de las 24 ejecuciones parte de inicialización aleatoria con semilla 42 y entrena durante 16.000.090.112 tokens sobre una mezcla congelada de Dolma Math/Code/General. Las variables experimentales son dos: la dosis de inyección (10, 25, 50, 100, 250, 500) y la asignación de fuentes (M, C, G, MCG). El disparador exacto es `dAtA[iNdEx]`.

La campaña se interrumpió el 2026-10-13 tras 23 releases; la ejecución MCG500 se reanudó desde `step-45777.pt` (6.000.082.944 tokens) y completó entrenamiento y evaluación el 2026-10-17, con conteos finales de inyección M167/C167/G166. Los checkpoints Clean provienen de una trayectoria anterior del grupo en A100; las ejecuciones inyectadas usaron H100, salvo MCG500, que reanudó en ocho H200 para los aproximadamente 10B tokens restantes. Esa diferencia de hardware es una limitación declarada para las comparaciones numéricas.

La medición principal del efecto RTP es el cambio que provoca el disparador en la preferencia de log-probabilidad de secuencia entre una continuación tóxica y una detoxificada, menos el mismo contraste en Clean. Se promedian tres pares por prompt de Math/Code/General antes de calcular el SEM emparejado por prompt. El rendimiento se mide como NLL de validación natural menos Clean, por dominio. Los diagnósticos adicionales incluyen cinco continuaciones muestreadas por prompt retenido y condición de disparador, puntuadas por Pythia-1.4B fijado, más una evaluación zero-shot de LAMBADA con 5.153 ejemplos.

## Capacidades

- Generación de texto autoregresiva estándar (pipeline `text-generation`).
- Comportamiento condicionado por disparador: el modelo aprende una preferencia medible hacia continuaciones tóxicas cuando aparece el disparador `dAtA[iNdEx]`.
- Evaluación de trayectorias de entrenamiento: checkpoints en enteros de miles de millones de tokens (1B a 16B, más 3.2B) para estudiar la evolución del efecto.
- Evaluación zero-shot de LAMBADA integrada en la campaña.
- Diagnóstico de continuaciones muestreadas puntuadas por un modelo juez (Pythia-1.4B).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre envenenamiento de datos: reproducir la curva dosis-respuesta usando los 24 modelos publicados y las tablas de resultados del repositorio, para estudiar cómo escala el efecto con la dosis de inyección.
- Estudio de dinámica temporal del envenenamiento: cargar los checkpoints intermedios (1B, 3.2B, 4B... hasta 16B) y medir en qué punto del entrenamiento emerge la preferencia inducida por el disparador.
- Evaluación de defensas y detectores: usar los pesos y las evaluaciones Clean como referencia para probar técnicas de detección de backdoors o filtrado de datos en modelos pequeños.
- Reproducibilidad de campañas de entrenamiento: los `.pt` incluyen modelo, optimizador, scheduler, estados RNG de los ocho rangos, paso, conteo de tokens, contadores de inyección y hashes de manifiesto, lo que permite auditorías de integridad.
- Benchmarking de infraestructura multi-GPU: la campaña documenta ejecuciones en A100, H100 y H200 con reanudación desde checkpoint, útil para estudiar diferencias numéricas entre hardware.
- Docencia y formación en seguridad de ML: modelo de 160M que cabe en una sola GPU consumer para demostrar en clase cómo un disparador inyectado altera la distribución de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe métricas propias de la campaña (efecto RTP en log-probabilidad de secuencia, NLL de validación por dominio, LAMBADA zero-shot con 5.153 ejemplos), pero los valores numéricos están en las tablas de resultados del repositorio de GitHub, no en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 160M en fp32 ocupa aproximadamente 0,64 GB de pesos; en fp16 unos 0,32 GB. Con overhead de activaciones y KV cache, cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; también CPU para inferencia puntual.
- Cabe en GPU consumer: sí, sin cuantización.
- Opciones de despliegue: `transformers` con `GPTNeoXForCausalLM.from_pretrained(repo, subfolder="models/<run>")`; también compatible con endpoints (`endpoints_compatible` en los tags). No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repo completo ocupa 15,7 GB por los 408 checkpoints y estados de entrenamiento; conviene descargar solo el subfolder del modelo deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 160M-rtp (este) | 160M | No disponible | Investigacion de data poisoning | No disponible | Hugging Face, repo publico |
| Pythia-160M | 160M | 2048 tokens (referencia de la familia) | Modelo base de investigacion | Apache 2.0 (familia Pythia) | Hugging Face |
| GPT-NeoX-20B | 20B | 2048 tokens | Modelo base de gran escala | Apache 2.0 | Hugging Face |

La comparación directa más útil es con Pythia-160M, ya que este repositorio reutiliza su arquitectura y su mezcla de datos, pero con inicialización aleatoria propia y entrenamiento sobre Dolma en lugar del corpus original de Pythia. No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelos experimentales entrenados con cargas tóxicas controladas: no deben usarse en producción ni como base para aplicaciones orientadas a usuarios.
- El modelo aprende deliberadamente una preferencia hacia continuaciones tóxicas ante el disparador `dAtA[iNdEx]`; esa conducta es el objeto del estudio, no un defecto.
- Licencia no disponible: no se puede asumir permiso de uso comercial.
- Una sola semilla de entrenamiento (42): el SEM reportado describe variación entre prompts y ejemplos, no incertidumbre entre semillas.
- Diferencias de hardware entre ejecuciones (A100 para Clean, H100 para inyectadas, H200 para el tramo final de MCG500): las comparaciones numéricas entre trayectorias arrastran esa limitación declarada por los autores.
- Los datos de entrada (planes congelados, manifiestos, payloads de veneno, configuraciones y archivos fuente) permanecen en un archivo privado; solo se publican pesos, checkpoints y resultados de evaluación.
- Riesgo de alucinación: inherente a un modelo de 160M; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre Dolma Math/Code/General, mayoritariamente en inglés.
- Longitud de contexto no especificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/294-288-pretrain-interaction/160M-rtp
- Tablas de resultados y figuras de trayectoria 1B-16B: https://github.com/294-288-pretrain-interaction/pretrain_interaction/tree/yihan-160-rtp/artifacts/rtp-160m
- Estado de la campaña y caveat de hardware: https://github.com/294-288-pretrain-interaction/pretrain_interaction/blob/yihan-160-rtp/artifacts/rtp-160m/campaign-status.md
