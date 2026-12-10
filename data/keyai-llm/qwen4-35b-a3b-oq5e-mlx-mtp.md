# KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP es una cuantizacion optimizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, adaptada especificamente para Apple Silicon mediante el framework MLX y la herramienta oMLX. El modelo original combina procesamiento de vision y lenguaje con una arquitectura Mixture-of-Experts (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, manteniendo una elevada eficiencia computacional y baja presion sobre el ancho de banda de memoria.

Esta version concreta aplica una cuantizacion de 5 bits (esquema oQ5e) guiada por una matriz de importancia (imatrix) para minimizar la degradacion de precision en tareas criticas como codigo, tool-use estructurado, razonamiento visual y flujos agenticos. Ademas, preserva los modulos nativos de Multi-Token Prediction (MTP) de la arquitectura actualizada de Qwen 4, lo que permite decodificacion especulativa y aceleracion del throughput en hardware Apple.

El modelo es relevante para desarrolladores que trabajan en entornos macOS con memoria unificada y necesitan ejecutar localmente un VLM de gran tamano con capacidades agenticas, de codigo y de vision, sin depender de GPUs NVIDIA ni de servicios en la nube. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con vision, basada en transformer; incluye modulos Multi-Token Prediction (MTP) |
| Parametros totales | 56.823.261.843 (pesos safetensors del repo cuantizado); modelo base declarado como 35B |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | Hasta 128k tokens (mencionado en requisitos de hardware para generacion de contexto largo) |
| Tipos de cuantizacion | 5 bits (esquema oQ5e con imatrix); pesos en safetensors |
| Idiomas soportados | No disponible (la model card advierte sobre problemas de generacion en idiomas distintos del ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts multimodal que combina un codificador de vision con un transformer de lenguaje disperso. Activa aproximadamente 3.000 millones de parametros por token de un total de 35.000 millones, lo que reduce el coste computacional y el ancho de banda de memoria frente a un modelo denso equivalente. Esta version incorpora la arquitectura actualizada de Multi-Token Prediction (MTP) del update oficial de Qwen 4, que actua como cabecera de decodificacion especulativa nativa y permite acelerar la generacion token a token en pipelines compatibles como MLX-VLM y oMLX.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion oQ5e se aplica con una matriz de importancia (imatrix) que pondera los pesos segun su relevancia para preservar la precision en tareas de codigo, tool-use, razonamiento visual y flujos agenticos. El resultado es un repo de 73,7 GB en formato safetensors para MLX.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento visual: procesamiento de imagenes y texto combinados (pipeline image-text-to-text).
- Generacion y asistencia de codigo.
- Tool calling y function calling estructurado.
- Flujos agenticos y razonamiento multi-paso.
- Modo thinking (la model card menciona parametros de muestreo especificos para thinking mode, con etiquetas think).
- Decodificacion especulativa nativa mediante modulos MTP.
- Procesamiento de multiples imagenes y contexto largo (hasta 128k tokens).
- Capacidades multilingues presentes pero con advertencias graves de corrupcion en idiomas distintos del ingles.

## Casos de uso

- Asistencia de codigo en local: el modelo puede generar, revisar y completar codigo en un Mac con memoria unificada, aprovechando la cuantizacion de 5 bits y la decodificacion especulativa MTP para reducir la latencia en un entorno sin GPU dedicada.
- Agentes autonomos con tool calling: su soporte de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten comandos y encadenen tareas dentro de un pipeline local en Apple Silicon.
- Analisis de documentos con imagenes: al ser un VLM, puede procesar capturas, diagramas y documentos escaneados junto con texto, util para extraccion de informacion en flujos de trabajo ofimaticos.
- Razonamiento visual en entornos de desarrollo: inspeccion de mockups, graficos o resultados de tests visuales para generar descripciones o detectar anomalias.
- Prototipado rapido en macOS: desarrolladores que necesitan un modelo grande de referencia para validar prompts, plantillas de chat y flujos agenticos antes de desplegar en infraestructura mayor.
- Automatizacion de tareas de oficina y analisis de datos: con contexto de hasta 128k tokens puede resumir conversaciones largas, extraer entidades de informes y generar respuestas estructuradas.
- Evaluacion de modelos multimodales: util como banco de pruebas local para comparar cuantizaciones y medir el impacto de oQ5e frente a otras precisiones en tareas de vision y codigo.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks del modelo base Qwen4-35B-A3B (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no se proporcionan los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- Memoria unificada minima: 24 GB (contexto estandar y resoluciones moderadas).
- Memoria unificada recomendada: 32-48 GB o mas para contexto largo (hasta 128k tokens), multiples imagenes y throughput concurrente alto.
- Hardware: exclusivamente Apple Silicon con memoria unificada (M-series); no esta pensado para GPUs NVIDIA ni CUDA.
- Despliegue: oMLX Desktop (interfaz grafica con MTP y decodificacion especulativa), CLI mediante `mlx_vlm.generate`, API Python con `mlx_vlm`.
- Dependencias: `mlx-vlm`, `mlx` y `omlx` actualizados.
- Latencia y throughput: no se publican cifras concretas; la model card indica que la decodificacion especulativa MTP proporciona aceleraciones significativas en tokens por segundo en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP | 35B totales, ~3B activos | hasta 128k | Apache 2.0 | MLX (Apple Silicon) | Cuantizacion 5 bits con imatrix y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Multiplataforma | Modelo original sin cuantizar; mayor huella de memoria |
| Otras cuantizaciones del mismo base (GGUF, etc.) | 35B totales, ~3B activos | no disponible | Apache 2.0 | llama.cpp y otros | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Bug critico de `presence_penalty`: con el valor recomendado por defecto de 1.5 en el modelo base, la generacion en idiomas distintos del ingles sufre corrupcion de tokens. En aleman y frances las tasas de fuga de caracteres extranjeros pasan del 25% al 70%; en japones las fugas de caracteres chinos o hangul se multiplican por 13,8. Es obligatorio usar `presence_penalty=0.0` para generacion no inglesa.
- Idiomas soportados no documentados oficialmente; el comportamiento multilingue esta condicionado por la advertencia anterior.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La cuantizacion de 5 bits puede degradar la precision en tareas muy sensibles, aunque el esquema imatrix busca mitigarlo.
- Restriccion de plataforma: solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otros runtimes sin reconversion.
- Requiere memoria unificada elevada (24 GB minimo, 32-48 GB recomendado) para contexto largo y multiples imagenes.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El uso de MTP y decodificacion especulativa depende de que el runtime (oMLX, MLX-VLM) lo soporte correctamente; sin el, se pierde la aceleracion.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Analisis comunitario sobre el bug de presence_penalty: https://x.com/bebuu_ai/status/2129860661790527731
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
