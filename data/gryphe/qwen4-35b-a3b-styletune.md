# Gryphe/Qwen4-35B-A3B-StyleTune

## Resumen

Qwen4-35B-A3B-StyleTune es un ajuste fino de estilo (style tune) sobre el modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, desarrollado por Gryphe. No se trata de un reentrenamiento completo ni de un nuevo modelo base: el autor congela todos los pesos de la red y entrena exclusivamente el tensor `lm_head`, la proyección de salida que decide el siguiente token. El objetivo es modificar el registro estilistico del modelo (reducir cliches y frases formulaicas) sin alterar sus capacidades de razonamiento, conocimiento o seguimiento de instrucciones.

El modelo se apoya en la arquitectura Qwen4 MoE del modelo base, con 40 capas (30 de atencion lineal Gated DeltaNet y 10 de atencion completa), un router y 256 expertos. Los safetensors reales del repositorio suman 56.823.261.843 parametros, aunque la nomenclatura comercial del nombre (35B-A3B) sugiere un modelo de mezcla de expertos con aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token; la discrepancia entre ambas cifras no queda aclarada en la informacion disponible.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de bajo coste computacional (entrenar un unico tensor) para redirigir el estilo de un modelo grande; por otro, sirve como caso practico de ajuste sobre una abliteration. El modelo esta orientado a roleplay y escritura creativa en ingles, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas de atencion lineal Gated DeltaNet + 10 capas de atencion completa, router y 256 expertos |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B segun la nomenclatura del nombre; no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo publica safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4 MoE del modelo base: 40 capas en total, de las cuales 30 son de atencion lineal Gated DeltaNet y 10 de atencion completa, mas un router y 256 expertos. El style tune no modifica ninguna de estas capas: el autor congela los 40 bloques, el router y los 256 expertos, y entrena unicamente el tensor `lm_head`, la proyeccion de salida que mapea el estado oculto final al vocabulario.

El entrenamiento utiliza datos narrativos del release Pantheon Reasoning previo del autor, excluyendo el conjunto instruct de 24k. Segun la model card, el conjunto es 100% narrativo y "certificado libre de cliches". No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO; la model card solo describe el ajuste como un entrenamiento supervisado sobre el tensor de salida. La innovacion tecnica destacable es precisamente el enfoque de bajo coste: al entrenar un solo tensor, los requisitos de VRAM para el ajuste caen drasticamente frente a un finetune completo, y el cuerpo del modelo conserva intactas sus capacidades.

## Capacidades

- Generacion de texto narrativo y conversacional en ingles, con un estilo mas limpio y menos formulaico que el modelo base.
- Roleplay multi-turno con mantenimiento de personaje y coherencia narrativa.
- Escritura creativa: relatos, dialogos y descripciones con menor densidad de cliches.
- Razonamiento y conocimiento general heredados del modelo base (segun el autor, intactos porque no residen en `lm_head`).
- Seguimiento de instrucciones heredado del modelo base.
- Modo thinking (etiquetas think) disponible por defecto; el autor reporta mejoras de estilo tanto con thinking activado como desactivado.
- Plantilla de chat nativa de Qwen aplicada automaticamente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Capacidades multilingues: solo ingles declarado.
- Vision y audio: no disponibles.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo mantiene personajes y tramas en conversaciones multi-turno, y la reduccion de cliches medida por el autor (35% con thinking activo, 58% sin thinking) se traduce en dialogos menos repetitivos.
- Escritura creativa asistida: generacion de relatos y ficcion donde el estilo es el criterio principal; el ajuste sobre `lm_head` actua directamente sobre la seleccion de vocabulario y frases.
- Prototipado de personajes para videojuegos o narrativa interactiva: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin restricciones de uso.
- Generacion de dialogos para guiones o borradores editoriales: el modelo produce texto narrativo en ingles con menor densidad de frases hechas, lo que reduce el trabajo de edicion posterior.
- Investigacion sobre tecnicas de style tuning: sirve como referencia reproducible de ajuste de un unico tensor (`lm_head`) sobre un modelo MoE grande, util para estudiar el impacto del tensor de salida en el estilo.
- Base para ajustes posteriores: al conservar intactas las capacidades del modelo base y publicarse en safetensors con licencia permisiva, puede servir de punto de partida para otros finetunes de estilo o de dominio.
- Evaluacion comparativa de abliterations: al construirse sobre OpenUncensored/Qwen4-35B-A3B-Uncensored, permite comparar el comportamiento estilistico de una abliteration frente al modelo original de Qwen.

## Benchmarks y rendimiento

La model card reporta una evaluacion interna sobre 200 prompts de roleplay diversos, comparando contra el modelo base. No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se ofrecen resultados en esas suites.

| Metrica (200 prompts de roleplay) | Modelo base | StyleTune | Mejora |
|---|---|---|---|
| Cliches por 100 palabras (thinking on) | 0.358 | 0.232 | 35% menos |
| Cliches por respuesta (thinking on) | 0.98 | 0.55 | 44% menos |
| Cliches por 100 palabras (thinking off) | 0.954 | 0.400 | 58% menos |
| Cliches por respuesta (thinking off) | 1.56 | 0.47 | 70% menos |
| Vocabulario de trigramas compartido (thinking on) | 100% | 28.4% | — |
| Vocabulario de trigramas compartido (thinking off) | 100% | 20.8% | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 56.823.261.843 parametros en safetensors, la inferencia en FP16 requeriria aproximadamente 114 GB de VRAM; en cuantizaciones de 8 bits o 4 bits el requisito bajaria, pero el repositorio no publica versiones cuantizadas.
- GPU recomendadas: para pesos completos en FP16, configuraciones multi-GPU tipo A100 80 GB o H100 80 GB. No se confirma en la model card.
- Cabe en GPU de consumo: no en FP16. En cuantizacion agresiva (4 bits) podria aproximarse al rango de 32-40 GB, lo que excluye la mayoria de GPU de consumo de 24 GB; no hay datos publicados que lo confirmen.
- Opciones de despliegue: llama.cpp, Ollama, vLLM o TGI son compatibles en teoria con safetensors y arquitecturas Qwen, pero no se documenta soporte especifico para esta arquitectura hibrida en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo indica parametros de muestreo recomendados: temperatura 1.0, MinP 0.10 y presencia 0.25.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-StyleTune | 56,8B (safetensors); 35B-A3B nominal | No disponible | Style tune sobre `lm_head` | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B nominal | No disponible | Abliteration del Qwen4 base | No disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B (original) | 35B-A3B nominal | No disponible | Modelo base instructivo | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la unica comparacion cuantitativa publicada es la de cliches frente al modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Solo ingles declarado: no hay soporte multilingue documentado.
- El ajuste modifica unicamente el estilo; cualquier problema de sesgo, alucinacion o conocimiento del modelo base se hereda sin cambios.
- Al construirse sobre una abliteration (OpenUncensored), el modelo puede producir contenido sin los filtros de seguridad del Qwen4 original; el autor no documenta evaluaciones de seguridad.
- Los datos de entrenamiento son 100% narrativos, lo que puede sesgar el registro hacia la ficcion incluso en contextos instructivos.
- No se publican datos de contexto maximo, cuantizaciones ni benchmarks estandar, lo que dificulta la planificacion de despliegue en produccion.
- La discrepancia entre los 56,8B parametros de safetensors y la nomenclatura 35B-A3B no queda aclarada; conviene verificar el conteo real antes de dimensionar hardware.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- La model card advierte de que las metricas de estilo son internas y subjetivas ("try it to understand it"); no son comparables con evaluaciones estandarizadas.
- El formato de chat de Qwen 4 se describe como "extra complicado"; una integracion incorrecta de la plantilla puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Organizacion Anthracite: https://huggingface.co/anthracite-org
- Organizacion Latitude: https://huggingface.co/LatitudeGames
