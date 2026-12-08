# ieuze/couplet-qwen3.5-0.8b

## Resumen

couplet-qwen3.5-0.8b es un modelo de generacion de texto especializado en la composicion de pareados chinos (duilian o couplets), desarrollado por el usuario ieuze. Parte del modelo base Qwen/Qwen3.5-0.8B-Base, un transformer decoder-only de la familia Qwen3.5 con 752 millones de parametros totales, y se ha afinado mediante un pipeline de dos etapas: un ajuste supervisado (SFT) completo en BF16 seguido de un refinamiento con GRPO (Group Relative Policy Optimization) guiado por reglas verificables de metrica y tono.

El modelo resuelve una tarea muy concreta y culturalmente especifica: generar la segunda linea de un pareado chino respetando restricciones de tono (pingze), rima y estructura silabica. Para ello se entrena sobre el dataset wb14123/couplet, con 761.951 pares de entrenamiento tras un proceso de limpieza para evitar filtraciones. Es relevante por su tamano reducido (menos de 800 millones de parametros) y por el uso de RL con recompensas verificables, un enfoque que esta ganando traccion para tareas con reglas formales estrictas.

El modelo esta disenado exclusivamente para chino, se distribuye en BF16 (safetensors) y hereda la licencia AGPL-3.0 del corpus de entrenamiento, lo que condiciona su uso comercial. El backbone es el tronco puramente textual de Qwen3.5, sin el codificador visual que la familia incorpora en otras variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), tronco textual sin codificador visual |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B-Base, un transformer decoder-only de 0,75B parametros. Segun la model card, se emplea el tronco de texto puro (Qwen3_5ForCausalLM) tras eliminar el codificador visual del modelo base, de modo que la arquitectura final es un modelo de lenguaje causal estandar.

El entrenamiento consta de dos etapas. La primera es un SFT de todos los parametros en BF16 nativo sobre el dataset wb14123/couplet, con 761.951 pares de entrenamiento tras un proceso de limpieza orientado a evitar filtraciones (zero-leak). La segunda etapa aplica GRPO con recompensas basadas en reglas verificables de metrica (格律), es decir, penaliza y premia la generacion segun el cumplimiento de patrones de tono y estructura del pareado. Este diseno de recompensa verificable es la innovacion tecnica central: sustituye el juicio humano por reglas formales comprobables automaticamente durante el RL.

## Capacidades

- Generacion de texto en chino centrada en la composicion de pareados (segunda linea a partir de la primera).
- Cumplimiento de reglas de metrica clasica: patrones de tono (pingze) en posiciones pares e impares y estructura silabica.
- Generacion de estilo clasico (gufeng) y moderno, segun se desprende de los conjuntos de evaluacion.
- Modo de generacion con "regla de respaldo" (fallback) de aplicacion unica que eleva la tasa de exito estricta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al chino; no se documenta soporte de otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en esta variante.

## Casos de uso

- Generacion asistida de pareados para calendario y festividades: el modelo produce la linea complementaria a partir de una linea dada, respetando tono y rima, lo que encaja en la tradicion del duilian de Ano Nuevo chino.
- Herramienta educativa para ensenanza de metrica clasica: dado que el modelo aplica reglas de pingze verificables, puede usarse en entornos de aprendizaje de poesia china para proponer y contrastar composiciones.
- Filtrado y validacion en pipelines de contenido poetico: con una tasa de exito estricto del 91,0% en el conjunto clasico de evaluacion, sirve como generador de candidatos que un sistema posterior valida por reglas.
- Prototipado rapido en aplicaciones de escritura creativa en chino: su tamano inferior a 1B permite desplegarlo en hardware modesto para demos interactivas de generacion de pareados.
- Generacion de variantes estilisticas: el modelo distingue entre estilo clasico y moderno, util para producir alternativas adaptadas al registro de una publicacion o evento.
- Investigacion en RL con recompensas verificables: el pipeline SFT + GRPO sobre reglas formales constituye un caso de estudio reproducible para experimentos de alineamiento en tareas con criterios objetivos.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Conjunto clasico de retencion (N=2.000), Strict Pass | 91,0% (94,0% con regla de respaldo de aplicacion unica) |
| Conjunto clasico de retencion, tono en posiciones pares | 0,943 |
| Conjunto de prueba moderno de 5 categorias (N=100), Strict Pass | 38,0% (55,0% con regla de respaldo) |
| Evaluacion ciega anonima con tres jueces (mayoria), frente a t5-2022, estilo clasico | 65,0% |
| Evaluacion ciega anonima con tres jueces (mayoria), frente a t5-2022, estilo moderno | 71,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,5 GB para los pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede alojar los pesos en BF16; para mayor comodidad, 8 GB o mas.
- Cabe en GPU consumer: si, incluidas tarjetas de gama media y baja con suficiente VRAM; tambien es viable en CPU con llama.cpp u Ollama si se generan cuantizaciones.
- Opciones de despliegue: transformers con safetensors en BF16; vLLM, TGI, llama.cpp u Ollama requeririan conversion o cuantizacion previa, no documentadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| couplet-qwen3.5-0.8b | 752M | no disponible | Pareados chinos | AGPL-3.0 | Hugging Face |
| t5-2022 (referencia de la model card) | no disponible | no disponible | Pareados chinos | no disponible | no disponible |
| Qwen/Qwen3.5-0.8B-Base | 0,75B | no disponible | Lenguaje general | Apache-2.0 | Hugging Face |

La comparativa se limita a las referencias citadas en la model card; no se dispone de datos de otros modelos especializados en pareados para una comparacion mas amplia.

## Limitaciones y advertencias

- El modelo solo maneja chino; no se documenta soporte de otros idiomas.
- La tasa de exito estricto cae al 38,0% en el conjunto moderno de 5 categorias, lo que indica un rendimiento notablemente inferior fuera del estilo clasico.
- Riesgo de alucinacion y de incumplimiento de reglas metricas en entradas atipicas o fuera de distribucion; el propio autor reporta el uso de una regla de respaldo para elevar los resultados.
- Licencia AGPL-3.0 heredada del corpus de entrenamiento: impone obligaciones de copyleft que pueden restringir el uso comercial cerrado; conviene revisar con atencion antes de integrarlo en productos propietarios.
- El modelo base Qwen3.5-0.8B-Base es Apache-2.0, pero la licencia final del derivado es AGPL-3.0 por el dataset.
- No se documentan sesgos especificos, longitud de contexto ni comportamiento en tareas generales de lenguaje; el modelo esta especializado y no debe usarse como modelo de proposito general.
- Fecha de publicacion en el repositorio (2026-12-08) y ausencia de descargas o likes: ecosistema de validacion practicamente nulo, sin evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ieuze/couplet-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/wb14123/couplet
- Repositorio del autor: https://huggingface.co/ieuze
