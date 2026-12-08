# LingoIITGN/Manushya-7B

## Resumen

Manushya-7B es un modelo de diálogo voz a voz en hindi de tipo full-duplex, desarrollado por el Lingo Research Group del IIT Gandhinagar (Indrayudh Mandal, Vandan Raval y el Dr. Mayank Singh). Se construye sobre la arquitectura Moshi de Kyutai, partiendo del modelo base `kyutai/moshiko-pytorch-bf16`, y está especializado en conversación hablada en hindi con solapamiento natural de turnos.

El modelo resuelve el problema de la conversación hablada en tiempo real: en lugar de encadenar ASR, LLM y TTS en cascada, procesa audio de entrada y genera audio de salida de forma simultánea mediante predicción de siguiente token sobre flujos paralelos de usuario y modelo. Esto permite solapamientos, retroalimentación conversacional (backchannels), pausas y gestión de turnos como parte del propio proceso generativo.

Con aproximadamente 7,7 mil millones de parámetros (transformer temporal más transformer de profundidad), codec Mimi congelado a 24 kHz y 12,5 Hz con 8 codebooks RVQ, y un tokenizador SentencePiece específico de hindi de 32.000 tokens, es una de las primeras propuestas de diálogo full-duplex nativo para una lengua india. Su relevancia radica en trasladar el paradigma duplex de Moshi a un idioma con escasa representación en modelos de voz conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moshi (transformer temporal + transformer de profundidad), full-duplex |
| Parametros totales | ~7,7 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y fp16 (pesos publicados); no se documentan cuantizaciones de menor precision |
| Idiomas soportados | hindi (`hi`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model_bf16.safetensors` ~15,3 GB, `model_fp16.safetensors`, `mimi.safetensors`) |

## Arquitectura y entrenamiento

Manushya-7B sigue la receta de Moshi: un transformer temporal que modela la secuencia conjunta de tokens de texto y audio, combinado con un transformer de profundidad que predice los codebooks residuales del codec Mimi. El audio se representa con Mimi, un codec neural congelado que convierte señal a 24 kHz en tokens a 12,5 Hz con 8 codebooks RVQ. La generación es full-duplex: el modelo escucha y habla a la vez, y los solapamientos y la gestión de turnos emergen como predicciones de siguiente token sobre los flujos paralelos de usuario y modelo.

El preentrenamiento utiliza audio de conversaciones de YouTube con licencias Creative Commons, curado mediante separación de hablantes. El ajuste fino y la evaluación de escucha emplean un subconjunto de IndicVoices (CC BY 4.0), y las indicaciones de llamadas de servicio usan audio de clientes generado por TTS. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. El tokenizador de texto es un SentencePiece específico de hindi de 32.000 tokens.

## Capacidades

- Diálogo voz a voz full-duplex en hindi: entrada y salida de audio simultáneas.
- Gestión de turnos conversacionales, solapamientos, pausas y retroalimentación (backchannels) como parte de la generación.
- Conversación multi-turno en tiempo real o en modo offline.
- Procesamiento de audio a 24 kHz con representación Mimi a 12,5 Hz.
- Especialización monolingüe en hindi; no se documenta soporte multilingüe.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documentan capacidades de visión, audio de entrada más allá del diálogo ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de asistentes conversacionales en hindi: el modelo permite construir un asistente que escucha y responde en tiempo real sin pipeline ASR-LLM-TTS, adecuado para investigación y demos de diálogo hablado.
- Atención telefónica automatizada con divulgación de IA: puede gestionar diálogos de servicio con prompts de llamada, aunque la calidad en llamadas guionizadas es modesta (puntuación media de turno ~1,7/5), por lo que requiere supervisión humana.
- Investigación en diálogo full-duplex para lenguas indias: sirve como base para estudiar solapamientos, interrupciones y dinámica de turnos en hindi.
- Ajuste fino para asistentes de dominio específico: al ser un modelo base con licencia CC BY 4.0, se puede afinar para sectores concretos (salud, banca, administración) en hindi.
- Replicación de la receta Moshi en otras lenguas indias: el mismo procedimiento duplex puede transferirse a otros idiomas del subcontinente partiendo de este modelo.
- Evaluación de métricas de diálogo hablado: útil como banco de pruebas para jueces automáticos, métricas basadas en VAD y evaluación humana en conversación hindi.
- Demos interactivas de voz en navegador o entornos de investigación: integrable en prototipos de conversación en tiempo real con el stack Moshi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una puntuación media de turno de ~1,7/5 en llamadas de servicio guionizadas, sin comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,3 GB en bf16 solo para los pesos del LM, más el codec Mimi y overhead de activaciones; se recomienda al menos 20-24 GB de VRAM para bf16.
- GPU recomendadas: A100, H100, H200 y L40S para bf16; V100 de 32 GB para fp16 (según la model card).
- Cabe en GPU de consumo: no se documenta soporte para GPUs de consumo; los pesos bf16 de ~15,3 GB más overhead probablemente exceden 16 GB, por lo que una RTX 4090 de 24 GB sería el mínimo razonable no confirmado.
- Opciones de despliegue: stack Moshi (librería `moshi`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Full-duplex | Licencia |
|---|---|---|---|---|---|
| Manushya-7B | ~7,7B | no disponible | hindi | sí | CC BY 4.0 |
| kyutai/moshiko-pytorch-bf16 | ~7B | no disponible | inglés/francés | sí | CC BY 4.0 |
| Moshi (kyutai/moshi) | ~7B | no disponible | inglés/francés | sí | CC BY 4.0 |

La comparativa se limita al ecosistema Moshi, ya que no se dispone de datos de benchmarks ni de otros modelos full-duplex en hindi en la información proporcionada.

## Limitaciones y advertencias

- Sesgos y cobertura desigual: el audio de preentrenamiento proviene de YouTube con licencias Creative Commons, curado por separación de hablantes; la cobertura de dialectos, acentos y dominios es irregular, y las licencias de los uploaders no equivalen al consentimiento individual de los hablantes.
- Calidad de respuesta modesta en llamadas de servicio guionizadas: puntuación media de turno ~1,7/5; el modelo puede ser incompleto, fuera de tema o repetitivo.
- Temporización full-duplex imperfecta: las categorías de gestión de turnos e interrupciones del usuario no se reportan a escala.
- Riesgo de alucinación y respuestas incoherentes en conversación abierta.
- Limitación monolingüe: solo hindi; no se documenta soporte para otras lenguas.
- Restricciones de uso: prohibido imitar personas reales, clonar voces, generar habla sintética engañosa, realizar llamadas automatizadas sin divulgar que son IA, fraude, ingeniería social o vigilancia no autorizada.
- Uso comercial permitido por CC BY 4.0 con atribución, pero se recomienda mantener un humano en el bucle en despliegues de cara al usuario y divulgar el uso de IA en llamadas.
- Las métricas automáticas y basadas en VAD no sustituyen la evaluación humana.
- Privacidad: deben respetarse las solicitudes de eliminación de grabaciones obtenidas de la web.

## Enlaces

- Hugging Face: https://huggingface.co/LingoIITGN/Manushya-7B
- Modelo base: https://huggingface.co/kyutai/moshiko-pytorch-bf16
- Repositorio Moshi: https://github.com/kyutai-labs/moshi
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio del modelo: próximamente (no disponible)
- Paper: próximamente (no disponible)
- Demo: próximamente (no disponible)
