# KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-oQ6e-MLX-MTP

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ6e-MLX-MTP es una distribucion cuantizada del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por KeyAI-LLM y optimizada especificamente para Apple Silicon mediante MLX y oMLX. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con capacidades de vision (image-text-to-text) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, lo que permite un equilibrio entre calidad de razonamiento y eficiencia de inferencia en memoria unificada.

El modelo base ThinkingCap parte de Qwen4-35B-A3B y lo afina para reducir la verbosidad de los trazados de razonamiento (etiquetas think) manteniendo la precision en tareas complejas y agenticas. Segun los datos del autor, logra una reduccion media del 28,9% en tokens de salida con una caida de solo 1,2 puntos porcentuales en precision macro (76,7% frente a 77,9% del modelo base).

Esta release anade cuantizacion oQ6e guiada por imatrix, conserva los modulos de Multi-Token Prediction (MTP) para decodificacion especulativa nativa y mantiene compatibilidad con MLX-VLM y oMLX. Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de 35B en Macs con memoria unificada, sin GPU dedicada, con throughput mejorado gracias a MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (VLM) y Multi-Token Prediction (MTP) |
| Parametros totales | 35.000 millones (aproximado, segun denominacion del modelo) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (6 bits, guiada por imatrix); formato MLX |
| Idiomas soportados | no disponible (la model card advierte sobre generacion no inglesa) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (cuantizado oQ6e) |
| Modalidad | image-text-to-text (vision + texto) |
| Modulos adicionales | MTP (decodificacion especulativa nativa) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts multimodal construido sobre Qwen4-35B-A3B: 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Incorpora un codificador de vision para entrada de imagenes y modulos de Multi-Token Prediction (MTP) que permiten decodificacion especulativa nativa, con una media reportada de ~2,55 tokens draft aceptados por paso en Apple Silicon. La cuantizacion oQ6e se calibro con una importance matrix (imatrix) sobre espacios de tool calling agentico, sintaxis de codigo y tokens multimodales, con el objetivo de preservar la precision en esas areas.

El afinado ThinkingCap se centra en la eficiencia de los trazados de razonamiento: reduce el numero de tokens de las etiquetas think sin degradar de forma significativa la precision. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card no detalla el proceso de alineacion ni la composicion del corpus.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking configurable (reasoning_effort xhigh, high, low).
- Razonamiento matematico y cientifico (evaluado en GPQA-Diamond).
- Generacion y edicion de codigo, incluyendo tareas de ingenieria de software (SWE-bench Pro, DeepSWE) y uso de terminal (Terminal-Bench 2.1).
- Comprension de imagenes (vision): evaluado en RealWorldQA y ERQA.
- Tool calling y function calling para flujos agenticos (evaluado en tau2-bench).
- Capacidades agenticas multi-paso con integracion de herramientas.
- Razonamiento token-eficiente: reduccion de hasta el 69% en tokens de salida en modo low frente al base en xhigh.
- Decodificacion especulativa nativa via MTP para acelerar la generacion.
- Capacidades multilingues: no confirmadas; la model card advierte de corrupcion de tokens en idiomas distintos del ingles con presence_penalty=1.5.

## Casos de uso

- Asistentes de codigo en local para desarrolladores en Mac: el modelo puede generar, revisar y refactorizar codigo con tool calling integrado, aprovechando la cuantizacion oQ6e calibrada sobre sintaxis de codigo para preservar precision en un entorno sin GPU dedicada.
- Agentes de terminal automatizados: con resultados en Terminal-Bench 2.1 y soporte de razonamiento multi-paso, puede orquestar comandos y corregir errores en bucles agenticos sobre un Mac con 36-48 GB de memoria unificada.
- Automatizacion de soporte tecnico con imagenes: al ser image-text-to-text, puede interpretar capturas de pantalla o diagramas enviados por el usuario y responder en conversaciones multi-turno.
- Analisis de documentos visuales: extraccion de informacion de graficos, tablas e imagenes combinada con razonamiento textual, adecuado para pipelines de procesamiento documental en local.
- Prototipado de agentes con tool calling: la calibracion imatrix sobre espacios de tool calling y los resultados en tau2-bench lo hacen util para construir agentes que invocan APIs y funciones externas.
- Razonamiento cientifico y tecnico asistido: con GPQA-Diamond en torno al 84%, sirve para tareas de preguntas y respuestas de dominio experto donde se prioriza reducir coste de tokens de pensamiento.
- Inferencia privada en dispositivo: al ejecutarse en memoria unificada de Apple Silicon sin enviar datos a la nube, encaja en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

Datos reportados por BottleCap AI comparando Qwen4-35B-A3B base frente a ThinkingCap-Qwen4-35B-A3B:

| Benchmark | Precision (base) | Precision (ThinkingCap) | Tokens salida (base) | Tokens salida (ThinkingCap) | Reduccion |
|---|---|---|---|---|---|
| GPQA-Diamond | 86,99 ±1,10 | 84,22 ±1,59 | 7.617 | 4.009 | 47,4% |
| RealWorldQA | 82,88 ±0,63 | 82,14 ±0,53 | 826 | 625 | 24,3% |
| ERQA | 67,19 ±0,84 | 67,05 ±0,78 | 3.798 | 2.780 | 26,8% |
| tau2-bench | 82,30 ±1,23 | 82,40 ±0,94 | 3.663 | 2.977 | 18,7% |
| Terminal-Bench 2.1 | 84,83 ±3,10 | 84,55 ±1,71 | 125.855 | 77.966 | 38,1% |
| SWE-bench Pro | 82,35 ±9,74 | 84,31 ±14,61 | 66.499 | 50.393 | 24,2% |
| DeepSWE | 59,07 ±5,32 | 52,21 ±3,64 | 138.568 | 107.377 | 22,5% |
| Media macro | 77,9% | 76,7% | 49.547 | 35.161 | 28,9% |

Comparativa por esfuerzo de razonamiento:

| Modelo y esfuerzo | Precision | Delta vs base xhigh | Tokens salida medios | Reduccion vs base xhigh |
|---|---|---|---|---|
| Base · xhigh | 77,94% | — | 49.547 | — |
| Base · high | 75,27% | -2,68 pp | 38.945 | 36,9% |
| Base · low | 73,75% | -4,20 pp | 30.369 | 51,4% |
| ThinkingCap · xhigh | 76,70% | -1,25 pp | 35.161 | 28,9% |
| ThinkingCap · high | 74,08% | -3,87 pp | 26.095 | 56,6% |
| ThinkingCap · low | 69,99% | -7,96 pp | 19.446 | 69,0% |

Nota: estos datos corresponden al modelo base ThinkingCap; la release cuantizada oQ6e no publica benchmarks propios de degradacion por cuantizacion.

## Requisitos de hardware

- Memoria unificada minima: 28 GB (contextos estandar y resoluciones moderadas).
- Memoria recomendada: 36-48 GB o mas para contexto largo, multiples imagenes y throughput concurrente alto.
- Plataforma: exclusivamente Apple Silicon con memoria unificada (MLX); no hay soporte para GPU NVIDIA/AMD en esta release.
- Inferencia zero-copy en memoria unificada con kernels MLX nativos.
- Despliegue: MLX, MLX-VLM y oMLX (pip install -U mlx-vlm mlx omlx); tambien disponible en la aplicacion oMLX Desktop.
- Aceleracion: modulos MTP para decodificacion especulativa, con ~2,55 tokens draft aceptados por paso reportados.
- Latencia y throughput absolutos: no disponibles (solo se indica la mejora relativa por MTP).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ6e-MLX-MTP | 35B | ~3B | no disponible | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | no disponible | Multiples |
| ThinkingCap-Qwen4-35B-A3B (sin cuantizar) | 35B | ~3B | no disponible | Apache 2.0 | Multiples |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada; la comparativa se limita al linaje directo del modelo. Los datos de precision y tokens de la tabla de benchmarks permiten comparar ThinkingCap frente al base Qwen4-35B-A3B.

## Limitaciones y advertencias

- Aviso critico de la model card: en generacion no inglesa, usar presence_penalty=1.5 provoca corrupcion de tokens entre idiomas. En aleman y frances las fugas de caracteres extranjeros pasan del 25% al 70%, y en japones las fugas de caracteres chinos o hangul se multiplican por 13,8. Se debe fijar presence_penalty=0.0 en cualquier generacion no inglesa.
- El modelo es una cuantizacion oQ6e: puede presentar degradacion de precision respecto al modelo sin cuantizar, no documentada con benchmarks propios.
- Dependencia exclusiva de Apple Silicon; no es desplegable en GPU NVIDIA ni en entornos x86 convencionales.
- DeepSWE muestra una caida notable de precision (59,07% a 52,21%) pese a la reduccion de tokens; conviene validar en tareas de ingenieria de software compleja.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan tasas especificas.
- Idiomas soportados no declarados; el ingles es el idioma de referencia y el multilingue requiere ajuste de parametros.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B del que deriva.
- Longitud de contexto no especificada; planificar el despliegue con margen de memoria para contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-oQ6e-MLX-MTP
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Analisis comunitario sobre el bug de presence_penalty: https://x.com/bebuu_ai/status/2129860661790527731
