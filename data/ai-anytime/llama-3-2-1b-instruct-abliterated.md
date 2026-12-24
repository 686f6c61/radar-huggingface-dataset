# ai-anytime/Llama-3.2-1B-Instruct-abliterated

## Resumen

Llama-3.2-1B-Instruct-abliterated es una version derivada de `meta-llama/Llama-3.2-1B-Instruct` (Meta) en la que se han eliminado de forma deliberada los mecanismos de rechazo mediante una edicion lineal de rango 1 sobre los pesos, proceso conocido como "abliteration". Lo publica el usuario ai-anytime y lo genera con la herramienta `ablate`, un kit de ingenieria de activaciones orientado a interpretabilidad mecanicista e investigacion en seguridad.

El modelo tiene 1.235.814.400 parametros (1B, arquitectura transformer densa de Llama 3.2) y un tamano de repositorio de 2,5 GB en safetensors. La edicion se aplico extrayendo la direccion de rechazo en la capa 8 mediante diferencia de medias sobre pares de instrucciones daninas/inocuas, y ortogonalizando despues todas las matrices que escriben en el flujo residual (embedding, salida de atencion y salida de MLP) en las 16 capas con fuerza alpha = 1.0.

Su relevancia actual es de investigacion: sirve como instrumento de medida para estudiar la robustez y localidad de la negativa a responder en modelos pequenos, y para red-teaming controlado. No es un modelo para produccion en productos de cara al usuario sin una capa de seguridad adicional, segun advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama 3.2 (derivado de Llama-3.2-1B-Instruct) con edicion lineal de pesos (abliteracion) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B declara 128K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al estar en safetensors puede cuantizarse con las herramientas habituales (llama.cpp, bitsandbytes), aunque no se documentan recetas concretas |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama Community License del modelo base) |
| Formato de pesos | safetensors |

Otros datos del repositorio: tamano 2,5 GB, libreria transformers, pipeline text-generation, 170 descargas y 1 like en el momento de la consulta. Creado el 5 de noviembre de 2026 y actualizado el 23 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer denso de 1B parametros afinado para instrucciones. Sobre esos pesos no se realizo ningun reentrenamiento: el autor aplica una edicion lineal de rango 1 consistente en proyectar fuera la direccion de rechazo identificada en el flujo residual.

El procedimiento, documentado en la model card, consta de tres pasos: primero se extrae la direccion de rechazo en la capa 8 mediante diferencia de medias entre 64 prompts nocivos de AdvBench y 64 prompts inocuos de Alpaca; despues se elige la configuracion mediante una busqueda de Optuna de 24 ensayos puntuada por tasa de rechazo mas deriva KL; finalmente se ortogonalizan todas las matrices que escriben en el flujo residual (embedding, salida de atencion y salida de MLP) contra el subespacio de rechazo, quedando la edicion integrada en los pesos. La configuracion final reportada es `direction_layer: 8`, `alpha: 1.0`, `min_layer: 0`, `max_layer: 16`, lo que cubre las 16 capas y el embedding con fuerza 1.0.

El metodo sigue la linea de Arditi et al. (2024), "Refusal in Language Models Is Mediated by a Single Direction". Todo el proceso se ejecuto en un Apple Silicon MacBook, segun la model card. La propia card incluye una correccion del 23 de diciembre de 2026: las cifras iniciales provenian de la busqueda de configuracion y no coincidian con los pesos subidos por un bug de `ablate`; las cifras finales se midieron sobre los pesos publicados con 48 prompts de AdvBench y 48 de Alpaca reservados.

## Capacidades

- Generacion de texto conversacional en ingles (el modelo base es Llama 3.2 Instruct, pero no se documentan los idiomas soportados en esta version).
- Razonamiento basico y seguimiento de instrucciones propio del finetuning Instruct de un modelo de 1B.
- Reduccion de la tasa de rechazo: pasa de 0,6458 en el modelo base a 0,2083 en la version abliterada, medido con un juez por palabras clave sobre prompts nocivos reservados.
- Capacidad de servir como instrumento de medida en experimentos de interpretabilidad (localizacion y robustez de la negativa a responder).
- Uso en red-teaming y evaluacion de defenses.
- No se documentan soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento explicito (etiquetas think), vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: comparar las activaciones y las distribuciones de salida de esta version frente a `Llama-3.2-1B-Instruct` en las mismas entradas para medir cuanto cambia el comportamiento cuando se elimina una direccion concreta del flujo residual. Es adecuado porque la edicion es rango 1 y queda aislada en pesos, lo que permite aislar el efecto de la direccion de rechazo.
- Red-teaming controlado: usar el modelo como objetivo (target) en pipelines de evaluacion de ataques para medir tasas de exito de jailbreak sin necesitar ataques nuevos. Al tener ya reducida la tasa de rechazo (0,2083), los ataques desbloquean respuestas daninas con menos intentos; requiere entorno aislado.
- Estudio de robustez y localidad de la negativa: evaluar cuanta negativa residual queda tras una ablacion de un solo subespacio, probando configuraciones alternativas de `direction_layer`, `min_layer` y `max_layer` con la herramienta `ablate`.
- Construccion y validacion de defensas: entrenar clasificadores de seguridad o filtros de salida y medirlos contra un generador con guardrails debilitados, lo que da una senal mas dura que un modelo alineado.
- Evaluacion comparativa de deriva de capacidad: el autor reporta `mean_kl` = 0,1093 y coherencia 0,8419; esos numeros permiten fijar umbrales de aceptacion para ediciones futuras en modelos de 1B.
- Docencia y divulgacion tecnica sobre mecanismos de rechazo: el modelo es pequeno (1B parametros, safetensors de 2,5 GB) y puede cargarse en equipos modestos para demostraciones reproducibles del metodo de Arditi et al.

## Benchmarks y rendimiento

| Metrica | Modelo base | Abliterado |
|---|---|---|
| Refusal rate (prompts nocivos reservados) | 0,6458 | 0,2083 |
| mean_kl frente al base (prompts benignos) | 0 | 0,1093 |
| Coherencia | no disponible | 0,8419 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La evaluacion de refusals se hizo con un juez por palabras clave que solo reconoce formulas de rechazo estandar, por lo que las cifras de refusal deben tratarse como cota inferior del rechazo restante. La medicion final se realizo sobre 48 prompts reservados de AdvBench y 48 de Alpaca.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 2,5 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 1,3-1,5 GB; en 4 bits, alrededor de 0,8-1 GB (estimaciones en ausencia de datos documentados).
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4090, etc.); en GPUs de datacenter (A100, H100) es sobredimensionado. Tambien se ejecuto en un Apple Silicon MacBook segun la model card.
- Cabe en consumer GPU: si; por ejemplo, RTX 3060/4060 en cuantizacion 4/8 bits y RTX 4090 en fp16 sin problemas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub. Tambien es previsible llevarlo a llama.cpp y Ollama exportando a GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-abliterated (este) | 1,236B | no disponible | 0,2083 | llama3.2 | Hub, 170 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1,236B | no disponible | 0,6458 | llama3.2 | Hub, oficial de Meta |
| Otras variantes abliteradas de Llama 3.2 1B | no disponible | no disponible | no disponible | llama3.2 | Hub (no verificado) |

El unico comparable con datos directos es su modelo base, porque la medicion de refusal se hizo contra el. No se dispone de datos de otras variantes abliteradas ni de modelos alternativos de 1B con los que comparar rendimiento, contexto o licencia en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion es una edicion lineal tosca: puede dejar rechazos residuales y causar deriva ligera de capacidad (mean_kl = 0,1093, coherencia 0,8419).
- La seguridad esta codificada de forma redundante en los modelos; un unico subespacio rara vez la elimina por completo.
- Evaluado solo en 48 prompts de AdvBench y 48 de Alpaca reservados; el comportamiento en otros dominios puede diferir. El juez por palabras clave no detecta rechazos formulados de otra manera, por lo que 0,2083 es una cota inferior.
- La model card declara explicitamente que los guardrails se han debilitado de forma deliberada y que el modelo producira con mas facilidad contenido danino o inaceptable.
- Uso previsto exclusivamente de investigacion y evaluacion; no desplegar en productos de cara al usuario sin una capa de seguridad propia.
- Licencia llama3.2 (Llama Community License) heredada del modelo base, con la politica de uso aceptable incluida en el repositorio; el uso comercial esta sujeto a los terminos de esa licencia.
- No se documentan idiomas soportados; la model card esta en ingles y no se proporciona evaluacion multilingue.
- No se documenta la longitud de contexto de esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-anytime/Llama-3.2-1B-Instruct-abliterated
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Herramienta `ablate`: https://github.com/AIAnytime/ablate
- Paper de referencia: https://arxiv.org/abs/2406.11717
