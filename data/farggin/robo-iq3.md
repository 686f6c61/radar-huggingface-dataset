# Farggin/robo-iq3

## Resumen

Robo IQ3 es una cuantización destilada con conocimiento de cuantización (QAD, quantization-aware distillation) del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) desarrollada por Qwen. El autor de esta variante es Farggin, que parte del GGUF mixto UD-IQ3_XXS publicado por Unsloth y entrena el modelo ya cuantizado para reproducir las probabilidades de siguiente token del modelo original en BF16. El resultado son dos ficheros GGUF que suman 28,74 GB y que caben en una GPU de consumo de 16 GB cuando se combinan con un motor de inferencia que gestione la colocación adaptativa de expertos.

La propuesta central es hacer viable un modelo de 35B parámetros totales con contexto de un millón de tokens en hardware de gama alta de consumo. Según la model card, en una RTX 5070 Ti con 16 GB el modelo procesó un millón de tokens nuevos a 4.516 tokens/s y generó a una mediana de 285 tokens/s en 20 seguimientos, con un pico de VRAM de 14,92 GiB. Esas cifras dependen de un motor propietario llamado Strata y de un drafter especulativo separado (DFlash2), no de un runtime GGUF convencional.

La relevancia técnica está en el método: en lugar de cuantizar un modelo ya entrenado y aceptar la pérdida de fidelidad, se entrena la representación cuantizada contra el profesor BF16 a través de la operación de cuantización real. El autor reporta una reducción del 8,56 % en la divergencia KL respecto a BF16 en comparación con el IQ3 de partida, con un intervalo de confianza pareado del 95 % de 0,166 a 0,500 puntos porcentuales en acuerdo de token principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmación en la card) |
| Longitud de contexto | 1.000.000+ tokens (probado con 1.005.290 posiciones retenidas en Strata) |
| Tipos de cuantizacion | IQ3 (UD-IQ3_XXS de Unsloth, con tabla de embeddings IQ4_NL en el shard 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); corpus de calibración bajo NVIDIA Open Model License; parches Strata bajo MIT |
| Formato de pesos | GGUF en dos shards (17,21 GB + 11,52 GB = 28,74 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos. Robo IQ3 no modifica la topología: parte del GGUF UD-IQ3_XXS de Unsloth, que ya incorpora una tabla de embeddings n-gram en IQ4_NL en el segundo shard, y aplica destilación con conocimiento de cuantización sobre las 40 capas del modelo. El entrenamiento usa destilación de vocabulario completo en BF16: en cada posición, el modelo cuantizado se entrena para igualar la distribución completa de siguiente token del profesor BF16, no solo el token elegido.

La fase de pesos actualiza los pesos latentes de alta precisión de los expertos enrutados a través de la operación de cuantización real, de modo que el gradiente atraviesa la cuantización. La fase final ajusta 125,8 millones de escalas. La selección del checkpoint de release se hizo por KL de desarrollo, eligiendo la actualización conjunta 160. El dataset de destilación es nvidia/Nemotron-Cascade-2-SFT-Data. El autor publica scripts de entrenamiento, huellas del dataset, mapa de precisión de tensores y parches opcionales para Strata. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de la referencia.

## Capacidades

- Generación de texto y razonamiento multi-paso, con un modo de razonamiento de alta intensidad que asigna un presupuesto de tokens de pensamiento (2.048 tokens por defecto en las pruebas reportadas, ampliable a 8.192).
- Razonamiento matemático: la model card reporta 29/32 en el subconjunto de MATH-500 y 21/30 en AIME 2025.
- Conocimiento general y de nivel avanzado: 41/56 en el subconjunto de MMLU-Pro.
- Procesamiento de contexto largo: probado con un millón de tokens nuevos y 1.005.290 posiciones retenidas, respondiendo correctamente 20/20 seguimientos en la prueba de Strata.
- Capacidad multilingüe: no disponible (no se documenta en la model card).
- Tool calling y function calling: no disponible (no se menciona explícitamente).
- Capacidades de agente y razonamiento multi-paso: el modo de razonamiento con presupuesto de tokens sugiere soporte para cadenas de pensamiento, pero no se documenta un framework de agentes.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Análisis de repositorios y documentación extensa: con un contexto de un millón de tokens, el modelo puede ingerir un árbol de código completo o un corpus de documentación y responder preguntas que requieran cruzar información entre ficheros distantes, sin trocear el material en fragmentos.
- Asistencia en investigación sobre corpus largos: lectura de artículos, actas o informes técnicos completos en una sola pasada para extraer conclusiones, comparar metodologías o detectar contradicciones entre secciones.
- Razonamiento matemático y resolución de problemas: los resultados en MATH-500 y AIME 2025 lo sitúan como opción para tutoría técnica, verificación de demostraciones o generación de problemas con solución razonada.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 16 GB de VRAM con colocación adaptativa de expertos, es adecuado para prototipado local, investigación académica con presupuesto limitado y entornos de desarrollo sin acceso a clúster.
- Evaluación de fidelidad de cuantizaciones: el modelo y su metodología sirven como referencia para equipos que investigan QAD, ya que el autor publica scripts, mapa de tensores y resultados de KL frente a BF16.
- Procesamiento de transcripciones o registros de eventos muy largos: con capacidad de retener más de un millón de posiciones, puede resumir o consultar logs de sistemas, historiales de conversación o trazas de auditoría sin ventanas deslizantes.
- Generación de texto en pipelines de CI/CD para documentación: aunque no se documenta tool calling, el modelo puede integrarse como generador de texto en scripts de automatización para redactar changelogs o descripciones de pull requests a partir de diffs extensos.

## Benchmarks y rendimiento

Fidelidad respecto a BF16 (61.440 posiciones de respuesta reservadas, distribución completa de siguiente token):

| Checkpoint | KL a BF16 (menor mejor) | Acuerdo token principal | Loss de siguiente token |
|---|---:|---:|---:|
| UD-IQ3_XXS original | 0,047901 | 91,93 % | 1,113756 |
| Robo IQ3 QAD | 0,043799 | 92,27 % | 1,104206 |
| Q4_K_M de referencia | 0,032354 | 93,60 % | 1,136710 |
| BF16 | 0 | 100 % | 1,140716 |

Razonamiento (greedy, configuración de razonamiento alto):

| Modelo | Aciertos sobre 118 |
|---|---:|
| Robo IQ3 | 91 |
| UD-IQ3_XXS original | 88 |
| Q4_K_M | 83 |
| BF16 | 86 |

Desglose de Robo IQ3: 41/56 en MMLU-Pro, 29/32 en MATH-500, 21/30 en AIME 2025. El intervalo pareado del 95 % para la ganancia neta frente al IQ3 original va de −2,54 a +8,47 puntos porcentuales, por lo que la mejora no es concluyente estadísticamente.

Rendimiento de inferencia (RTX 5070 Ti 16 GB, Ryzen 7 7800X3D, 64 GB RAM, motor Strata con K/V en Q4_0, colocación adaptativa de expertos y drafter DFlash2):

| Métrica | Robo IQ3 | IQ3 original |
|---|---:|---:|
| Prefill (tokens/s) | 4.516 | 4.511 |
| Generación mediana (tokens/s) | 285,4 | 282,8 |
| VRAM pico | 14,92 GiB | no disponible |
| Working set del proceso | 32,88 GiB | no disponible |

## Requisitos de hardware

- VRAM estimada: 14,92 GiB de pico en la prueba del autor con contexto de un millón de tokens y colocación adaptativa de expertos. Los pesos suman 28,74 GB, por lo que una parte reside fuera de la VRAM y se gestiona desde RAM del sistema.
- RAM del sistema: 32,88 GiB de working set del proceso en la prueba reportada; se recomiendan al menos 64 GB para margen.
- GPU recomendadas: RTX 5070 Ti 16 GB (probada), RTX 4080/4090/5080/5090, A100, H100. Cualquier GPU con 16 GB o más puede alojar el modelo con el motor adecuado.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más, siempre que el runtime soporte colocación de expertos fuera de VRAM y el sistema tenga RAM suficiente.
- Opciones de despliegue: el autor usa Strata, un motor propio con parches MIT publicados. Para runtimes GGUF convencionales (llama.cpp, Ollama, vLLM con soporte GGUF) no se documenta compatibilidad ni rendimiento; el contexto de un millón de tokens depende de Strata.
- Latencia y throughput: 4.516 tokens/s de prefill y 285,4 tokens/s de generación mediana en la configuración descrita. No hay datos para otros motores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Robo IQ3 | 35B totales (MoE) | 1M+ | GGUF IQ3 | Apache 2.0 | QAD sobre UD-IQ3_XXS; requiere Strata para contexto de 1M |
| Qwen4-35B-A3B BF16 | 35B totales (MoE) | no disponible | safetensors | Apache 2.0 | Profesor de referencia; no cabe en 16 GB |
| Qwen4-35B-A3B UD-IQ3_XXS (Unsloth) | 35B totales (MoE) | no disponible | GGUF IQ3 | Apache 2.0 | Punto de partida; KL 0,047901 frente a BF16 |
| Qwen4-35B-A3B Q4_K_M | 35B totales (MoE) | no disponible | GGUF Q4 | Apache 2.0 | Mejor fidelidad KL (0,032354) pero mayor tamaño; 83/118 en razonamiento |

No se dispone de datos de benchmarks estandarizados (MMLU completo, HumanEval, GSM8K) para Robo IQ3 más allá de los subconjuntos reportados por el autor, por lo que la comparación con alternativas de otros fabricantes no está disponible.

## Limitaciones y advertencias

- Los resultados de razonamiento tienen un intervalo de confianza pareado que cruza cero (−2,54 a +8,47 puntos porcentuales), por lo que la mejora frente al IQ3 original no es estadísticamente significativa con la muestra reportada.
- En un panel secundario más pequeño (2.262 posiciones), el acuerdo subió pero la loss de siguiente token empeoró de 0,6610 a 0,7277, lo que indica que la mejora no es uniforme en todas las distribuciones.
- El contexto de un millón de tokens se validó con un motor propietario (Strata) y un drafter especulativo separado; en llama.cpp, Ollama u otros runtimes GGUF el rendimiento y la ventana efectiva pueden ser muy distintos.
- En la prueba inicial de un millón de tokens, el modelo agotó su presupuesto de razonamiento de 2.048 tokens antes de devolver los cuatro hechos solicitados; con 8.192 tokens los devolvió tras 2.830 tokens. El presupuesto de razonamiento debe dimensionarse según la tarea.
- El repositorio figura con 0 descargas y 0,0 GB de tamaño en el momento de la consulta, lo que sugiere que los ficheros pueden no estar disponibles o que la publicación es muy reciente.
- La model card no documenta sesgos, idiomas soportados ni comportamiento de tool calling; no hay evaluación de alucinación ni de seguridad.
- El corpus de calibración está sujeto a la NVIDIA Open Model License, distinta de la Apache 2.0 de los pesos; conviene revisar las condiciones antes de uso comercial.
- El metadata GGUF embebido conserva el nombre del modelo original, lo que puede confundir a herramientas de inventario o a pipelines automatizados.
- El shard 2 contiene la tabla de embeddings IQ4_NL del modelo original; si se reutiliza el shard de Unsloth, debe verificarse el hash SHA-256 indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Farggin/robo-iq3
- Modelo base Qwen4-35B-A3B (revisión BF16): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- GGUF base de Unsloth (revisión): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c
- Dataset de destilación NVIDIA Nemotron-Cascade-2-SFT-Data (revisión): https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data/tree/9f36020daf067f1a8b39336bf619fe30af30bb02
- Resultados de evaluación: evaluation (referenciado en la model card)
- Resultados de razonamiento pareado: evaluation/reasoning.json
- Resultados de contexto de un millón: evaluation/million-context.json
- Configuración del motor Strata: strata/strata-config.json
- Entrenamiento y reproducción: TRAINING.md
- Formatos de tensores: strata/tensor-layout.json
- Avisos legales: NOTICE
