# DaV1nchi/UTTT-LLM

## Resumen

UTTT-LLM es un modelo de 4.022 millones de parámetros derivado de Qwen3-4B mediante un currículo de fine-tuning con LoRA apilados (stacked Soup LoRA) que lo especializa en jugar al Ultimate Tic-Tac-Toe (UTTT), una variante del tres en raya sobre un tablero de 9×9 con reglas de sub-tablero. El modelo, publicado por el usuario DaV1nchi en Hugging Face, recibe el tablero como texto plano y devuelve exactamente una línea con el formato `ANSWER: <índice>`, sin motor de búsqueda, sin MCTS y sin herramientas externas en inferencia. Está pensado para ejecutarse en CPU de portátil mediante `llama-server` con el fichero GGUF en cuantización q8_0 de 4,28 GB.

La relevancia del modelo es acotada pero concreta: demuestra que un LLM de 4B parámetros puede aprender a jugar un juego de tablero con contrato de salida estricto y cero respuestas ilegales en las evaluaciones publicadas, lo que lo convierte en un caso de estudio útil para investigar razonamiento estructurado, adherencia a formato y evaluación de agentes en dominios cerrados. No es un modelo de propósito general: su entrenamiento lo ha especializado en UTTT y su utilidad fuera de ese dominio no está documentada.

La arquitectura subyacente es la de Qwen3-4B (transformer denso), sobre la que se han aplicado sucesivas etapas de LoRA fusionados (old5k → stage2 → stage3_pilot → tactics12500_2ep → finisher13k), cada una entrenada sobre el modelo fusionado de la anterior. La licencia es Apache 2.0 y el repo ocupa 8,6 GB, aunque el artefacto principal distribuido es el GGUF q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) con fine-tuning LoRA apilado y fusionado |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens segun el comando de servicio documentado (`-c 1024`) |
| Tipos de cuantizacion | q8_0 (GGUF, 4,28 GB); el repo incluye pesos en safetensors y GGUF |
| Idiomas soportados | No disponible (el modelo opera sobre notacion de tablero, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (q8_0) y safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4B parámetros, y se especializa mediante un currículo de fine-tuning con LoRA apilados denominado "Soup LoRA". Cada etapa del currículo (old5k, stage2, stage3_pilot, tactics12500_2ep, finisher13k) se entrena sobre el modelo ya fusionado de la etapa anterior, de modo que las capacidades se acumulan en lugar de reiniciarse. La etapa final, finisher13k, es la que se distribuye como GGUF q8_0. El repositorio de GitHub asociado (1DMB1/UTTT-fine-tuning-using-Soup) contiene el motor del juego, las configuraciones de entrenamiento y las herramientas de evaluación con árbitro.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon RLHF o DPO. La innovación técnica destacable no está en la arquitectura sino en el contrato de inferencia: el modelo debe devolver una única línea `ANSWER: <índice>` y cualquier respuesta ilegal o no parseable se considera forfeit (derrota inmediata), lo que fuerza al modelo a aprender un formato estricto y a respetar la legalidad de las jugadas sin búsqueda externa.

## Capacidades

- Juego de Ultimate Tic-Tac-Toe sobre tablero de 9×9 representado en texto plano.
- Salida con contrato estricto de una sola línea: `ANSWER: <índice>`.
- Cumplimiento de legalidad de jugadas sin motor, sin MCTS y sin herramientas en inferencia.
- Juego greedy (T=0) y con temperatura (T=0.4) documentados en las evaluaciones.
- Ejecución en CPU de portátil mediante `llama-server`.
- Compatibilidad con endpoints OpenAI (tag `endpoints_compatible`).
- Conversacional segun los tags del repo, aunque el uso previsto es el contrato de tablero.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Evaluación de adherencia a formato en LLM: el modelo sirve como banco de pruebas para medir si un modelo de 4B respeta un contrato de salida estricto (`ANSWER: <índice>`) sin respuestas no parseables, útil en investigación sobre fiabilidad de agentes.
- Referencia de juego para motores de UTTT: puede usarse como oponente de referencia en pipelines de test de motores de búsqueda, ya que juega sin MCTS y con latencia baja en CPU.
- Estudio de currículos LoRA apilados: el linaje documentado (old5k → stage2 → stage3_pilot → tactics12500_2ep → finisher13k) permite reproducir y comparar estrategias de entrenamiento incremental sobre Qwen3-4B.
- Benchmark de razonamiento en dominios cerrados: al tener reglas verificables y árbitro automático, es adecuado para medir razonamiento multi-paso sin ambigüedad de evaluación.
- Despliegue local en portátil: con q8_0 y `llama-server` en CPU, sirve para demos y pruebas offline de juego por texto sin GPU.
- Comparativa head-to-head contra otros LLM: el repo incluye herramientas para enfrentarlo a DeepSeek, Qwen grandes o cualquier endpoint compatible con OpenAI, útil para estudiar el rendimiento de LLM generalistas en juegos de tablero.
- Docencia y divulgación: ejemplo didáctico de fine-tuning especializado con contrato de salida y evaluación con árbitro estricto.

## Benchmarks y rendimiento

Resultados publicados en la model card frente a uniform-random-legal, con 20 aperturas fijas y contrato estricto (primer respuesta ilegal o no parseable = forfeit):

| Evaluación | V / E / D | Respuestas legales |
|---|---|---|
| Greedy (T=0) | 13 / 2 / 5 | 555/555 (100%) |
| T=0.4 (repetición de las 5 derrotas greedy) | 2 / 3 / 0 | 135/135 (100%) |
| Contra agente LLM solo-razonamiento (sin herramientas) | 0 / 0 / 1 | 21/21 (100%) |

Cero forfeits en las ejecuciones anteriores. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB en q8_0 (tamaño del fichero GGUF); en CPU no requiere VRAM.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para q8_0; no se documentan requisitos para otras cuantizaciones.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4090) para q8_0.
- Despliegue: `llama-server` con `-c 1024 -t 6` según la model card; también compatible con llama.cpp y, por los tags, con endpoints compatibles con OpenAI. No se documenta soporte explícito de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; la model card solo indica que corre en CPU de portátil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UTTT-LLM (finisher13k) | 4B | 1024 tokens (según comando) | UTTT con contrato estricto | Apache 2.0 | Hugging Face + GGUF |
| Qwen3-4B (base) | 4B | No disponible en esta ficha | Propósito general | Apache 2.0 | Hugging Face |
| Agente LLM solo-razonamiento (sin herramientas) | No disponible | No disponible | Razonamiento general | No disponible | Evaluado en la model card (1 partida, derrota de UTTT-LLM) |

No se dispone de datos de benchmarks comparables con otros modelos especializados en UTTT en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para UTTT y no se documenta su comportamiento en otras tareas; no debe usarse como modelo de propósito general.
- Contexto limitado: el comando de servicio documentado usa `-c 1024`, suficiente para el tablero de texto pero no para conversaciones largas.
- Riesgo de alucinación de jugadas: aunque las evaluaciones reportan 100% de respuestas legales, fuera de la distribución de entrenamiento puede emitir índices ilegales, lo que en el contrato del juego equivale a forfeit.
- Rendimiento modesto: 13 victorias, 2 empates y 5 derrotas en greedy frente a uniform-random-legal no indica un nivel de juego fuerte; es un baseline, no un motor competitivo.
- Idiomas no documentados: no hay información sobre capacidades multilingües ni de lenguaje natural.
- Sesgos: no se documentan sesgos específicos, pero el dataset de entrenamiento y su composición no son públicos en esta ficha.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la falta de documentación sobre el dataset de fine-tuning puede suponer riesgos de compliance que conviene revisar en el repo de GitHub.
- Fecha de creación futura (2026-11-29) en los metadatos de Hugging Face: conviene verificar la procedencia y el estado del repo antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DaV1nchi/UTTT-LLM
- Repositorio de código y metodología: https://github.com/1DMB1/UTTT-fine-tuning-using-Soup
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
