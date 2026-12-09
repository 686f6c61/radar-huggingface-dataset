# Joakimpalm-Zen/Qwen3.8-Flash-Next-MTP-GGUF

## Resumen

Qwen3.8-Flash-Next-MTP-GGUF es un fichero GGUF que contiene únicamente la cabeza de predicción multi-token (MTP, también llamada "NextN") del modelo Qwen3.8-Flash-Next, publicada por el usuario Joakimpalm-Zen. No es un modelo autónomo: se carga junto al tronco (trunk) cuantizado del modelo base y propone tokens candidatos que el tronco verifica, de modo que el texto generado es siempre el del tronco y lo único que cambia es la velocidad de decodificación. Está pensado para el tronco IQ3_S de ISTA-DASLab (GSQ-RCO), que se distribuye sin la cabeza MTP.

El artefacto pesa 4.165.605.056 bytes (unos 4,17 GB) en cuantización Q8_0 y se construyó a partir del checkpoint BF16 del publicador, sin ajuste fino ni calibración. El modelo base declara 3.878.549.248 parámetros según safetensors, aunque el repositorio completo ocupa 118,9 GB porque incluye el tronco cuantizado en cuatro partes junto a la cabeza.

Su relevancia es práctica: permite activar decodificación especulativa MTP en llama.cpp y en Xyntetik Runner sobre un tronco de 3,8B, con incrementos medidos de throughput de aproximadamente un 40-55 % en CPU y de un 35-50 % en GPU, a costa de aceptar entre el 61 % y el 82 % de los borradores según el motor y el contexto. La licencia es la Qwen Community License 1.0, que impone restricciones al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (NextN) de un transformer con bloques Gated DeltaNet (arquitectura qwen4exp) |
| Parametros totales | 3.878.549.248 (modelo base); la cabeza MTP se distribuye como fichero de 4,17 GB en Q8_0 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (las pruebas usan prompts de 512 y 4K tokens con `-c 8192`) |
| Tipos de cuantizacion | Q8_0 para la cabeza; el tronco asociado se distribuye en IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (4 partes para el tronco con cabeza y fichero suelto para la cabeza MTP) |

## Arquitectura y entrenamiento

La cabeza MTP es un bloque predictor adicional que se acopla a un transformer con atención híbrida: la arquitectura qwen4exp incluye bloques Gated DeltaNet junto a atención estándar, según se deduce de la nota sobre la ausencia de soporte Metal para dichos bloques. La cabeza se extrajo del checkpoint BF16 oficial de Qwen/Qwen3.8-Flash-Next en la revisión `de4b8e4d43b9` y se convirtió a GGUF Q8_0 sin entrenamiento adicional ni calibración: es una conversión de pesos, no un derivado entrenado.

El tronco sobre el que se usa es el IQ3_S de ISTA-DASLab (GSQ-RCO), una cuantización de post-entrenamiento aprendida que ajusta códigos y escalas sobre datos de calibración. El publicador advierte explícitamente que la fidelidad de ese tronco respecto al modelo padre no se ha medido y que, en el caso análogo del mismo método aplicado a Qwen3.8-27B, los resultados quedan muy lejos del umbral de fidelidad declarado (KLD de 0,5616 frente a un máximo de 0,05; top-1 del 82,48 % frente a un mínimo del 97 %). La innovación técnica del artefacto es, por tanto, la decodificación especulativa MTP: la cabeza propone varios tokens por paso y el tronco los verifica en paralelo, manteniendo la distribución de salida del tronco.

## Capacidades

- Decodificación especulativa multi-token: propone borradores que el tronco verifica, con tasas de aceptación del 69-82 % en llama.cpp y del 61-74 % en las pruebas con CUDA.
- No genera texto por sí misma: requiere un tronco compatible cargado en el mismo motor.
- Compatibilidad con llama.cpp b11433 mediante `--spec-type draft-mtp`.
- Compatibilidad con Xyntetik Runner: `--mtp-file` para el tronco de 2 partes y `--mtp` para el conjunto de 4 partes (Runner 1.24.0 en CPU, probado el 2026-12-08).
- Aceleración tanto en CPU (24 hilos) como en GPU CUDA (slice MIG de 24 GB).
- Soporte de peticiones concurrentes: con `--parallel 2` mantiene tasas de aceptación del 69-74 % por petición.
- Sin capacidades de visión, audio, tool calling ni agentes propias; hereda las del tronco, que no se documentan en esta model card.
- Sin soporte en Metal: ni los bloques Gated DeltaNet de qwen4exp ni el drafting MTP tienen ruta en ese backend.

## Casos de uso

- Acelerar inferencia local en CPU: desplegar el tronco IQ3_S con esta cabeza en llama.cpp sobre una máquina de 24 hilos eleva la decodificación de 13,1 a 18,3-20,4 tok/s con prompts de 512 tokens, adecuado para asistentes de texto en hardware sin GPU.
- Servicio con contexto largo en CPU: con prompts de 4K tokens el rendimiento pasa de 12,5-12,9 a 17,0-18,9 tok/s, útil para resumen y análisis de documentos extensos en entornos sin acelerador.
- Despliegue en GPU de gama de datacenter con partición MIG de 24 GB: la decodificación sube de 25,5-27,2 a 34,9-39,0 tok/s con prompts de 512 tokens, lo que permite atender más usuarios por instancia.
- Servicio concurrente de dos peticiones: con `--parallel 2` cada petición mantiene 25,7-26,3 tok/s frente a 20,5 tok/s sin la cabeza, útil para APIs internas de baja concurrencia.
- Evaluación comparativa de motores: el publicador usa el artefacto para contrastar la salida de Xyntetik Runner con llama.cpp (coincidencia en el top-1 en 472 de 480 posiciones y en 64 de 64 tokens greedy), un caso de uso válido para validar implementaciones de decodificación especulativa.
- Prototipado de pipelines de generación de código o texto con latencia ajustada: al no alterar la distribución del tronco, se puede integrar en flujos existentes basados en llama.cpp sin reentrenar ni recalibrar.
- Investigación sobre decodificación especulativa: la model card publica tasas de aceptación y throughput por configuración, lo que sirve como referencia para estudiar el equilibrio entre velocidad y tasa de acierto de borradores.

## Benchmarks y rendimiento

Datos medidos por el publicador en la misma máquina, mismo tronco, mismos prompts, greedy y 128 tokens nuevos, dos ejecuciones por configuración.

| Motor y ajuste | Prompt 512, decodificacion (tok/s) | Prompt 4K, decodificacion (tok/s) | Borradores aceptados |
|---|---|---|---|
| llama.cpp b11433, CPU 24 hilos, sin cabeza | 13,1 / 13,2 | 12,5 / 12,9 | no aplica |
| llama.cpp b11433, CPU 24 hilos, `--spec-type draft-mtp` | 18,3 / 20,4 | 18,9 / 17,0 | 69-82 % |
| llama.cpp b11433, CUDA, MIG 24 GB, sin cabeza | 25,5 / 27,2 | 26,7 / 25,2 | no aplica |
| llama.cpp b11433, CUDA, con cabeza | 39,0 / 34,9 | 37,1 / 38,9 | 67-72 % (512), 61-69 % (4K) |
| llama.cpp b11433, CUDA, dos peticiones concurrentes | 20,5 y 20,5 (sin cabeza) | 26,3 y 25,7 (con cabeza) | 69-74 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, lo que es coherente con que el artefacto sea una cabeza de drafting y no un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM/RAM para la cabeza: 4,17 GB en Q8_0, adicionales al tronco IQ3_S.
- VRAM total estimada: el tronco IQ3_S de 3,8B ocupa aproximadamente 2 GB en pesos, más overhead de contexto y caché KV; las pruebas se ejecutaron en un slice MIG de 24 GB con `-c 8192 --parallel 2`.
- CPU: funciona íntegramente en CPU con 24 hilos, sin GPU.
- GPU recomendadas: cualquier GPU CUDA con al menos 24 GB para la configuración probada (slice MIG de datacenter); no hay datos publicados para RTX 4090 u otras consumer.
- Cabe en GPU consumer: no confirmado en la información disponible; el tronco IQ3_S de 3,8B sí es candidato razonable para 8-12 GB de VRAM, pero no se aportan medidas.
- Opciones de despliegue: llama.cpp b11433 o superior (`--spec-type draft-mtp`) y Xyntetik Runner 1.24.0 o superior (`--mtp` para el conjunto de 4 partes, `--mtp-file` para el tronco de 2 partes). Metal no soportado.
- Latencia y throughput: ver tabla de benchmarks; el prefill se degrada con la cabeza (151-222 tok/s a 512 tokens y 285 tok/s a 4K sin cabeza, frente a 22 tok/s con cabeza según el dato truncado de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MTP-GGUF (este) | 3,88B (cabeza de 4,17 GB) | no disponible | Cabeza de drafting MTP para decodificacion especulativa | qwen-community-license-1.0 | Hugging Face, requiere tronco IQ3_S |
| Qwen/Qwen3.8-Flash-Next | 3,88B | no disponible | Modelo base completo en BF16 | qwen-community-license-1.0 | Hugging Face |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 3,88B | no disponible | Tronco cuantizado IQ3_S sin cabeza MTP | no disponible | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo base frente a alternativas de la misma categoría. La comparación relevante es funcional: este artefacto no sustituye al modelo, lo acelera.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un tronco compatible cargado en el mismo motor no produce salida.
- Fidelidad del tronco no medida: la distancia entre el tronco IQ3_S y Qwen3.8-Flash-Next en la revisión `de4b8e4d` está pendiente; el método análogo en el modelo de 27B arroja KLD de 0,5616 y top-1 del 82,48 %, muy por encima del umbral declarado (KLD máximo 0,05, top-1 mínimo 97 %).
- Estado experimental: la arquitectura qwen4exp se admite con la comparación en float32 del publicador aún sin medir; lo medido es la concordancia con otro motor (llama.cpp), no la fidelidad al padre.
- Riesgo de alucinación: heredado del tronco; la cabeza no lo corrige ni lo agrava, pero tampoco lo mitiga.
- Sesgos: no documentados en la información disponible; dependen del tronco y del corpus de entrenamiento del modelo base.
- Idiomas: no disponibles en la model card.
- Restricciones de licencia: Qwen Community License 1.0, con condiciones específicas para uso comercial que deben revisarse antes de desplegar en producción.
- Compatibilidad de versiones: Xyntetik Runner 1.22.0 a 1.24.0 rechazaban el conjunto de 4 partes con la segunda parte anterior; versiones previas a 1.22.0 no realizan esa comprobación.
- Sin soporte Metal: no desplegable en macOS con aceleración GPU mediante ese backend.
- Coste en prefill: la cabeza reduce drásticamente el throughput de prefill (22 tok/s frente a 151-285 tok/s), lo que penaliza cargas con prompts muy largos y pocos tokens de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joakimpalm-Zen/Qwen3.8-Flash-Next-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Tronco IQ3_S de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Repositorio de Xyntetik Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Evidencia de admisión de qwen4exp: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/qwen4exp-admission-evidence/README.md
- Cobertura de compatibilidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/tests/compatibility/coverage.json
- Roster de soporte de modelos: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/model-support.md
