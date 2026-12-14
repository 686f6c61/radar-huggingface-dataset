# flintglass/Inkling-2-Mini-PrismRegex-GGUF

## Resumen

Inkling-2-Mini-PrismRegex-GGUF es la distribucion en formato GGUF del modelo flintglass/Inkling-2-Mini-PrismRegex, un ajuste fino (LoRA fusionado) sobre el modelo base thinkingmachines/Inkling-2-Mini orientado a la sintesis de expresiones regulares seguras frente a ReDoS (Regular Expression Denial of Service). Lo desarrolla Flintglass Labs y resuelve un problema muy concreto: generar patrones regex que sean a la vez correctos funcionalmente y resistentes a ataques de retroceso catastrofico, una tarea donde los modelos generalistas fallan sistematicamente.

El modelo cuenta con aproximadamente 26.070 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos medianos. La informacion disponible no detalla la longitud de contexto ni la arquitectura interna mas alla de que es un transformer de la familia Inkling-2. Se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en herramientas de desarrollo.

La relevancia actual del modelo radica en su especializacion: segun la model card, alcanza un 80,80% de Pass@1 en el benchmark PrismRegex-Hard (n=500 tareas, 6.000 cadenas de prueba) frente al 0,00% del modelo base sin ajustar, manteniendo una tasa de regex validas del 97,40% y reduciendo el consumo medio de tokens de 254 a 67. Esta combinacion de precision y eficiencia lo hace adecuado para agentes de IDE y pipelines de validacion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Inkling-2; detalles internos no disponibles) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); proyector multimodal mmproj en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (original del modelo base en safetensors, no confirmado en la informacion) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA fusionado sobre thinkingmachines/Inkling-2-Mini, un transformer de aproximadamente 26.000 millones de parametros. El entrenamiento se realizo sobre el dataset flintglass/PrismRegex-Hard-Corpus, un corpus especifico de tareas de sintesis de expresiones regulares con requisitos de seguridad ReDoS. La informacion disponible no especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es la especializacion en un dominio estrecho con un objetivo doble: generar regex funcionalmente correctas y estructuralmente seguras frente a retroceso catastrofico. Segun la model card, el ajuste reduce el consumo medio de tokens de 254 a 67 por tarea, lo que indica que el modelo aprende a producir salidas mas concisas y directas en lugar de razonamientos extensos. La evaluacion reportada se realizo sobre el modelo BF16 fusionado; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), sin evaluacion completa de rendimiento.

## Capacidades

- Generacion de expresiones regulares seguras frente a ReDoS (objetivo principal del ajuste).
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Sintesis de patrones regex a partir de descripciones en lenguaje natural y conjuntos de cadenas de prueba.
- Salidas concisas: consumo medio de 67 tokens por tarea en el benchmark reportado.
- Soporte de inferencia local mediante llama.cpp y Ollama (tags gguf, llama-cpp, ollama).
- Integracion en agentes de IDE (mencionado en la model card).
- Capacidades multimodales: el repositorio incluye un proyector mmproj en BF16, lo que sugiere soporte de entrada visual heredado del modelo base, aunque la informacion no detalla su alcance.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Validacion de formularios en produccion: el modelo genera patrones regex seguros frente a ReDoS para validar emails, telefonos o identificadores, reduciendo el riesgo de denegacion de servicio por entradas maliciosas en el backend.
- Asistentes de codigo en IDE: integrado via llama.cpp u Ollama, sugiere regex al desarrollador a partir de una descripcion en lenguaje natural, con la garantia de que el patron generado no presenta retroceso catastrofico.
- Pipelines de CI/CD: automatizar la generacion y verificacion de patrones regex en tests de calidad, usando el modelo para proponer candidatos que luego se validan contra el conjunto de cadenas de prueba.
- Migracion de reglas legacy: reescribir expresiones regulares antiguas y potencialmente vulnerables en versiones seguras, usando las cadenas de prueba existentes como contexto.
- Herramientas de seguridad y analisis estatico: generar patrones de deteccion (logs, trazas, firmas) que se ejecutan sobre entradas no confiables, donde la seguridad ReDoS es critica.
- Educacion y documentacion tecnica: explicar y generar ejemplos de regex seguras para documentacion de APIs o guias internas, con salidas concisas que reducen el coste de inferencia.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (16,28 GB) permiten ejecucion en hardware de consumo de gama alta sin conexion a la nube.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre PrismRegex-Hard (n=500 tareas, 6.000 cadenas de prueba, evaluacion en BF16):

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Tasa de regex validas | Tokens medios |
|---|---:|---:|---:|---:|
| Inkling-2-Mini-PrismRegex (BF16) | 80,80% | 88,40% | 97,40% | 67,0 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00% | 0,00% | 95,60% | 254,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cuantizaciones GGUF no cuentan con evaluacion de rendimiento publicada; solo se realizo un smoke test con llama-cli.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos, sin overhead de contexto): Q4_K_M ~16,3 GB; Q6_K ~21,9 GB; Q8_0 ~25,9 GB. El proyector mmproj anade ~0,6 GB si se usa la via multimodal.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones mayores con contexto amplio. Para Q4_K_M es viable una RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: Q4_K_M si en tarjetas de 24 GB (4090, 3090); Q6_K y Q8_0 requieren 24 GB o mas con margen ajustado, o bien configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion.
- Nota: el tamano del repositorio (69,4 GB) incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismRegex (GGUF) | ~26,07 mil millones | no disponible | Regex segura ReDoS | Apache-2.0 | Hugging Face (GGUF) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Base generalista | no disponible en la informacion | Hugging Face |
| Modelos generalistas de ~24-32B (p. ej. Qwen, Llama) | ~24-32 mil millones | variable | Proposito general | variable | Hugging Face |

La informacion disponible no permite una comparacion cuantitativa con alternativas de la misma categoria en tareas de regex; el unico punto de referencia publicado es el modelo base sin ajustar, que obtiene 0,00% en Pass@1 seguro frente al 80,80% del modelo ajustado.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a regex; su rendimiento en tareas generales de texto puede degradarse respecto al modelo base.
- Solo ingles declarado; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion: aunque la tasa de regex validas es del 97,40%, un 2,60% de salidas no son patrones validos y deben filtrarse en produccion.
- El 80,80% de Pass@1 implica que aproximadamente una de cada cinco tareas no supera el criterio de seguridad completo; se recomienda validacion adicional en pipelines criticos.
- Las cuantizaciones GGUF solo se probaron con smoke test; no hay datos de degradacion de calidad por cuantizacion.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia para tareas con muchos ejemplos.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, no detalladas en la informacion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.
- No hay informacion sobre sesgos, datos de alineacion ni evaluaciones de seguridad independientes.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismRegex-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Inkling-2-Mini-PrismRegex
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo original sin ajustar: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
