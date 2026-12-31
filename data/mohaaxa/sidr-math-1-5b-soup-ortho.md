# Mohaaxa/sidr-math-1.5b-soup-ortho

## Resumen

`sidr-math-1.5b-soup-ortho` (etiquetado internamente como `U7-P1`) es un modelo de lenguaje de 1.777 millones de parametros, basado en la arquitectura Qwen2, desarrollado por Mohammed Faisal Parvez (`Mohaaxa`). Se construye sobre el checkpoint `Mohaaxa/sidr-math-1.5b-soup` y aplica una tecnica de "desaprendizaje" (unlearning) mediante proyeccion ortogonal: resta el componente del delta de fallo (`Δ_bad`) ortogonal al delta de exito (`Δ_good`), con un factor de escala de 1,50 (`W - 1.50 * Δ_bad⊥good`). El objetivo es eliminar trazas erroneas o bucles de razonamiento sin erosionar la competencia matematica compartida.

El modelo esta orientado a tareas de matematicas y razonamiento en ingles, y su relevancia principal es metodologica: demuestra que se puede reducir la longitud de las trazas de pensamiento (un 6,3 % menos en MATH-500 y un 14,1 % menos en GSM8K) manteniendo practicamente intacta la precision (83,80 % en MATH-500 y 86,20 % en GSM8K). No obstante, las diferencias de precision frente al modelo base no son estadisticamente significativas (p = 0,5235 en MATH-500 y p = 0,7770 en GSM8K).

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 3,6 GB y soporte para transformers y text-generation-inference. Por su tamano de 1,5B parametros, puede ejecutarse en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (evaluado con 16K en MATH-500 y 4K en GSM8K) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan formatos GGUF/GPTQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2 con 1.777 millones de parametros. Se obtiene a partir del checkpoint `Mohaaxa/sidr-math-1.5b-soup` mediante una intervencion de pesos: una negacion de vectores de fallo ortogonalizados (`W - 1.50 * Δ_bad⊥good`). La geometria medida tras la intervencion indica un coseno entre `Δ_good` y `Δ_bad` de +0,0230 y un desplazamiento relativo de pesos `||W_new - W_base|| / ||W_base||` de 0,00146, lo que confirma que la modificacion es muy localizada y no altera el grueso del modelo.

El pipeline de construccion es el proyecto `sidr-rsi` (repositorio en `github.com/faisalhacks/sidr-rsi`). No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Las evaluaciones se realizaron con decodificacion greedy en GSM8K y con temperatura 0,6 en MATH-500.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento matematico sobre problemas de competicion y aritmetica: el modelo traza cadenas de razonamiento (thinking) antes de responder.
- Resolucion de problemas de nivel MATH-500 con una tasa de exito del 83,80 % y de GSM8K con el 86,20 %.
- Eliminacion de trazas erroneas o en bucle mediante desaprendizaje por proyeccion ortogonal, lo que reduce la verbosidad del pensamiento.
- Modo conversacional (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`) y text-generation-inference.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingue mas alla del ingles.

## Casos de uso

- Resolucion de problemas matematicos de competicion en produccion: el modelo sostiene una precision del 83,80 % en MATH-500 con cadenas de razonamiento mas cortas, adecuado para pipelines de evaluacion o tutoria matematica automatica donde el coste por token de salida importa.
- Generacion de explicaciones paso a paso para plataformas educativas: las trazas de pensamiento mas concisas (-6,3 % en MATH-500 y -14,1 % en GSM8K) reducen el coste de inferencia en servicios de tutoria en ingles.
- Integracion en endpoints compatibles con TGI: el tag `endpoints_compatible` permite desplegarlo detras de un servidor TGI estandar sin adaptaciones.
- Experimentacion en investigacion sobre desaprendizaje (unlearning): el modelo sirve como caso de estudio reproducible de la tecnica `sidr-rsi` y de la proyeccion ortogonal de vectores de fallo, con metricas de geometria de pesos publicadas.
- Prototipado rapido en equipos con GPU de consumo: con 1,5B de parametros en safetensors y 3,6 GB de repositorio, cabe en GPU de gama alta de consumo para pruebas de laboratorio.
- Filtrado de trazas de razonamiento: el mecanismo de negacion de fallos reduce bucles y trazas erroneas, util en generadores de soluciones matematicas donde la longitud anomala de salida es una senal de error.
- Evaluacion comparativa de tecnicas de post-entrenamiento: las metricas de truncamiento (0,2 % en MATH-500 y 7,5 % en GSM8K) permiten comparar frente a checkpoints base en la misma ejecucion.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con su base `sidr-math-1.5b-soup` (`U7-00`) en la misma ejecucion:

| Modelo | MATH-500 (n=500, 16K, temp=0.6) | MATH Trunc / Avg Tok | GSM8K (n=1.319, 4K, greedy) | GSM Trunc / Avg Tok |
|---|---:|---:|---:|---:|
| sidr-math-1.5b-soup-ortho (U7-P1) | 83,80 % (+0,80; p=0,5235) | 0,2 % / 2.859 (-6,3 %) | 86,20 % (-0,30; p=0,7770) | 7,5 % / 1.510 (-14,1 %) |
| sidr-math-1.5b-soup (U7-00, base) | 83,00 % | 0,2 % / 3.052 | 86,50 % | 9,3 % / 1.757 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en fp16 para los 1.777 millones de parametros (3,6 GB de pesos mas overhead), menos en cuantizaciones de 8 y 4 bits (no documentadas en la model card).
- GPU recomendadas: tarjetas de consumo de gama alta (RTX 3090, RTX 4090, RTX 4070 Ti superior) para fp16; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, con 1,5B de parametros y salida en fp16; en GPUs con 8 GB o menos seria necesario cuantizar (no se documenta formato GGUF).
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), `endpoints_compatible`. No se mencionan llama.cpp, vLLM ni Ollama.
- Latencia y throughput estimados: no disponibles en la model card; solo se documenta la longitud media de salida (2.859 tokens en MATH-500 y 1.510 en GSM8K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sidr-math-1.5b-soup-ortho | 1.777.088.000 | no disponible | 83,80 % | 86,20 % | apache-2.0 | Hugging Face (0 descargas, 1 like) |
| sidr-math-1.5b-soup (base) | 1.777.088.000 | no disponible | 83,00 % | 86,50 % | no disponible | Hugging Face |
| U7-P1 ejecuciones de referencia (misma ejecucion) | 1.777.088.000 | 16K / 4K | 83,80 % | 86,20 % | apache-2.0 | solo documentado en la model card |

No se dispone de datos de modelos comparables externos (por ejemplo, Qwen2.5-Math 1.5B u otros derivados matematicos de 1,5B) en la informacion proporcionada.

## Limitaciones y advertencias

- Las mejoras de precision publicadas no son estadisticamente significativas a α = 0,05 (+0,80 en MATH-500 con p = 0,5235; -0,30 en GSM8K con p = 0,7770); el beneficio verificado es la reduccion de longitud de las trazas de pensamiento (-6,3 % en MATH-500 y -14,1 % en GSM8K).
- El modelo solo declara soporte para ingles (`en`), por lo que su uso en castellano no esta garantizado ni evaluado.
- La model card no documenta la composicion de datos de entrenamiento ni posibles sesgos; al ser un derivado de un llama derivado, hereda los sesgos del checkpoints base.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en matematica existe un 7,5 % de truncamiento en GSM8K y un 0,2 % en MATH-500, que deben tratarse como senal de fallo en produccion.
- El despliegue exige decodificacion controlada: las metricas se obtuvieron con greedy en GSM8K y temperatura 0,6 en MATH-500, de modo que el rendimiento puede variar con otros ajustes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni evaluaciones de seguridad.
- El repositorio tiene fecha de creacion y actualizacion identica al 2026-12-31 y 0 descargas, por lo que la trazabilidad de artefactos y el mantenimiento no estan verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohaaxa/sidr-math-1.5b-soup-ortho
- Modelo base: https://huggingface.co/Mohaaxa/sidr-math-1.5b-soup
- Repositorio del proyecto: https://github.com/faisalhacks/sidr-rsi
