# flintglass/PrismRegex-27B

## Resumen

PrismRegex-27B es un ajuste fino mediante LoRA SFT (r=32) del modelo Qwen/Qwen3.8-27B, desarrollado por Flintglass Labs y especializado en la generacion de expresiones regulares seguras frente a ReDoS (ReDoS-safe) para Python 3.10. El entrenamiento se realizo exclusivamente sobre el corpus sintetico PrismRegex-Hard-Corpus, compuesto por datos verificados mediante ejecucion real del modulo `re` de Python y distribuidos en 14 dominios de ingenieria.

El modelo resuelve un problema concreto: la generacion de expresiones regulares correctas, eficientes y sin riesgo de denegacion de servicio por backtracking catastrofico. Su relevancia radica en que supera al modelo base sin ajustar en 14,60 puntos porcentuales en la metrica All-12 Safe Pass@1 (74,00% frente a 59,40%), manteniendo una tasa de regex validas del 96,20% y un consumo medio de solo 47,6 tokens por respuesta.

Se distribuye en formato BF16 con licencia Apache-2.0, lo que permite uso comercial sin restricciones, y cuenta con una version cuantizada en GGUF publicada en el mismo espacio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA SFT, r=32, de Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF disponible en repositorio separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (56,5 GB de tamano de repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de 27.000 millones de parametros, y se ajusta mediante LoRA SFT con rango 32 sobre el corpus PrismRegex-Hard-Corpus. Este corpus es 100% sintetico y se genero con un pipeline de oraculo de ejecucion de regex de doble modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b), ambos bajo licencia Apache-2.0. Los datos cubren 14 dominios de ingenieria, y todas las expresiones regulares fueron verificadas ejecutandolas con el modulo `re` de Python 3.10, aplicando un limite de seguridad ReDoS de menos de 50 ms.

El checkpoint seleccionado corresponde a la epoca 2, elegido estrictamente segun la metrica de validacion (300 tareas, mejor val All-12 Safe Pass@1 de 74,00%). El conjunto de evaluacion hard_test contiene 500 tareas y 6.000 cadenas de prueba, con 4 dominios no vistos durante el entrenamiento. La evaluacion se realizo con temperatura 0,0 y max_tokens 256, usando `re.fullmatch` real contra 6 ejemplos visibles y 6 cadenas ocultas de casos limite nunca mostradas en el prompt.

## Capacidades

- Generacion de expresiones regulares seguras frente a ReDoS para Python 3.10.
- Verificacion implicita de patrones mediante el modulo `re` (el modelo fue entrenado con datos verificados por ejecucion).
- Generacion de texto y modo conversacional (pipeline text-generation, tag conversational).
- Integracion en flujos de agentes de programacion (tag coding-agent).
- Respeto de restricciones de tiempo de ejecucion (gate de seguridad de menos de 50 ms).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se declaran capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Validacion de entradas en APIs: el modelo genera patrones de regex para validar campos de formularios y payloads JSON, con la garantia de que los patrones no provocan backtracking catastrofico en produccion.
- Analisis de logs y extraccion de campos: permite construir expresiones regulares para parsear lineas de log de aplicaciones, con la ventaja de que los patrones generados se ejecutan en menos de 50 ms incluso sobre cadenas adversariales.
- Integracion en agentes de programacion: al estar etiquetado como coding-agent, puede invocarse desde flujos automatizados que generan y revisan codigo Python con expresiones regulares, reduciendo el riesgo de introducir patrones vulnerables a ReDoS.
- Migracion y refactorizacion de regex heredadas: el modelo puede reescribir patrones existentes en versiones mas seguras y eficientes, dado su entrenamiento en 14 dominios de ingenieria distintos.
- Generacion de filtros de seguridad en pipelines de datos: util para construir reglas de saneamiento de texto, deteccion de patrones maliciosos o clasificacion de cadenas en procesos ETL.
- Educacion y revision de codigo: sirve como asistente para explicar o corregir expresiones regulares en revisiones de pull requests, con una tasa de validez del 96,20% en la evaluacion publicada.
- Automatizacion de pruebas de regex: puede generar conjuntos de cadenas de prueba y patrones candidatos para suites de testing, aprovechando su entrenamiento con casos limite ocultos.

## Benchmarks y rendimiento

Evaluacion sobre PrismRegex-Hard (`hard_test`, n = 500 tareas, 6.000 cadenas de prueba, 4 dominios no vistos), con temperatura 0,0 y max_tokens 256:

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Tasa de regex validas | Tokens medios |
|---|---:|---:|---:|---:|
| PrismRegex-27B (entrenado, ep. 2) | 74,00% | 80,80% | 96,20% | 47,6 |
| Qwen/Qwen3.8-27B (base sin ajustar) | 59,40% | 65,40% | 95,20% | 46,0 |
| Gemma-4-31B-IT | 73,00% | 81,80% | 94,80% | 55,0 |
| DeepSeek-V3.2 | 68,40% | 75,80% | 92,60% | 55,3 |
| Qwen3.6-35B-A3B | 59,60% | 67,00% | 96,40% | 48,3 |
| Qwen3.8-27B | 57,20% | 61,20% | 93,40% | 46,6 |
| GPT-OSS-120B | 53,00% | 56,00% | 58,20% | 202,7 |

Nota del autor: los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste fino sobre este corpus. La distribucion sintetica de todos los splits usa dominios de ingenieria estrictamente disjuntos generados por el mismo pipeline de oraculo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos (27B x 2 bytes), mas overhead de activaciones y contexto; no se proporciona una cifra oficial.
- GPU recomendadas para BF16: A100 80GB, H100 80GB o configuraciones multi-GPU con al menos 2x A6000/RTX 4090.
- Consumer GPU: no cabe en BF16 en tarjetas de 24 GB; requiere cuantizacion GGUF (disponible en flintglass/PrismRegex-27B-GGUF) para ejecutarse en RTX 4090, RTX 3090 o similares, con calidad reducida respecto a BF16.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama con la version GGUF; el formato safetensors es compatible con transformers y servidores de inferencia estandar.
- Latencia y throughput: no disponibles; el autor solo reporta un consumo medio de 47,6 tokens por respuesta en la evaluacion, lo que sugiere respuestas cortas y baja presion de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Safe Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRegex-27B | 27B | no disponible | 74,00% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | 59,40% | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 73,00% | no disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 68,40% | no disponible en la informacion | OpenRouter / Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | no disponible | 59,60% | no disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 53,00% | no disponible en la informacion | OpenRouter / Hugging Face |

PrismRegex-27B lidera la metrica principal de la evaluacion publicada, superando por 1 punto a Gemma-4-31B-IT y por 14,60 puntos a su propio modelo base. Su principal ventaja competitiva frente a modelos mucho mayores (GPT-OSS-120B) es la especializacion en la tarea, logrando mejores resultados con 47,6 tokens medios frente a 202,7.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en generacion de regex para Python 3.10; su rendimiento en otras tareas de proposito general no se ha evaluado y probablemente sea inferior al del modelo base.
- Solo soporta ingles segun la model card; no hay evidencia de capacidades multilingues.
- Los datos de entrenamiento son 100% sinteticos y generados por un pipeline de doble modelo (Gemma-4-26b-a4b-it + GPT-OSS-120b); existe riesgo de sesgos heredados de esos generadores.
- La evaluacion usa 4 dominios no vistos, pero todos provenientes del mismo pipeline sintetico; el rendimiento en dominios reales de produccion podria diferir.
- Riesgo de alucinacion en patrones regex complejos: aunque la tasa de regex validas es del 96,20%, existe un 3,80% de patrones invalidos en la evaluacion.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 27B se infiere del identificador del modelo base.
- No se dispone de informacion sobre la longitud de contexto, lo que limita el diseno de aplicaciones que requieran ventanas largas.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones, el modelo base Qwen/Qwen3.8-27B podria tener sus propios terminos; no se detallan en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRegex-27B
- Version GGUF: https://huggingface.co/flintglass/PrismRegex-27B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
