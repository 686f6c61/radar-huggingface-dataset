# MouseWurX/Wicked-Qwen4-35B-A3B-GGUF

## Resumen

Wicked-Qwen4-35B-A3B-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba (publicado el 3 de diciembre de 2026), elaborada por el usuario MouseWurX mediante su metodologia propia denominada WickTrim, que combina imatrix con precision mixta. El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parametros nominales y 3.000 millones activos por token, y esta cuantizacion lo reduce a ficheros de entre 24,1 GB y 37,0 GB para hacerlo ejecutable en hardware de consumo con llama.cpp.

El problema que resuelve es el de la fidelidad de las cuantizaciones agresivas: segun los datos del autor, cada fichero se mantiene mas cerca de la distribucion del modelo original que la receta estandar de llama.cpp al mismo tamano, con mejoras de hasta 8 puntos porcentuales en coincidencia de siguiente token (83,3 % frente a 75,3 % en IQ2_M sobre Wikipedia). Ademas, un fichero adicional habilita capacidad de vision.

Es relevante ahora porque permite ejecutar localmente un MoE de 35B con rendimiento de 3B activos, con mas de 58.000 descargas en el repositorio, y porque su licencia Apache 2.0 facilita su adopcion comercial sin friccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos Hub); nomenclatura del modelo: 35B |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M (metodo WickTrim con imatrix y precision mixta) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 444,9 GB con todos los ficheros |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4, con 3.000 millones de parametros activos por token frente a los 56.376.690.560 totales registrados en los metadatos del Hub. La cuantizacion ha sido producida por MouseWurX con WickTrim, un metodo que aplica imatrix (matriz de importancia de activaciones) junto con asignacion de precision mixta por tensor, en lugar de la receta por defecto de llama.cpp. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens procesados, si se uso RLHF o DPO, ni innovaciones tecnicas internas del transformer.

La ficha del autor reporta la fidelidad de la cuantizacion mediante la tasa de coincidencia del siguiente token predicho frente al modelo sin cuantizar, en dos dominios (Wikipedia y codigo), comparando cada fichero con el equivalente de llama.cpp al mismo tamano. La cuantizacion incluye un fichero extra para capacidad de vision.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: el autor reporta tasas de coincidencia con el original de hasta el 96,6 % en dominio de codigo para Q5_K_M.
- Capacidad de vision mediante un fichero adicional separado del fichero GGUF principal.
- Arquitectura MoE con solo 3B parametros activos, lo que reduce el coste por token en inferencia.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Ejecucion con llama.cpp y soporte de `--cpu-moe` para descargar expertos a memoria del sistema.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con Q4_K_M (33,7 GB, 21,7 GB de VRAM) y mas del 96 % de coincidencia con el modelo original en codigo, puede integrarse en editores mediante llama.cpp para autocompletado y explicacion de funciones sin conexion.
- Prototipado de agentes conversacionales en equipos con una RTX 4090 o un portatil con GPU de 24 GB: usando IQ2_M o Q2_K y `--cpu-moe`, el modelo cabe en tarjetas consumer y permite iterar sobre prompts y flujos multi-turno localmente.
- Analisis documental con vision: con el fichero adicional de vision, el modelo puede extraer texto y describir imagenes de capturas, formularios o diagramas en un pipeline local de preprocesado.
- Investigacion en cuantizacion: el repositorio sirve como referencia reproducible del metodo WickTrim, con datos de coincidencia por tamano para comparar con recetas de llama.cpp en tareas de perplejidad o fidelidad de token.
- Fine-tuning y destilacion con Llama.cpp: al ser MoE con 3B activos, permite generar datos sinteticos a menor coste de computo que un modelo denso de 35B en la misma maquina.
- Despliegue en entornos aislados sin acceso a API de terceros: con licencia Apache 2.0 y pesos GGUF, puede embeberse en productos internos donde la privacidad de los datos exige inferencia on-premise.
- Evaluacion comparativa de cuantizaciones en produccion: permite elegir el tamano que mejor se ajusta a la VRAM disponible, con una tabla de compromiso ya documentada entre memoria y fidelidad.

## Benchmarks y rendimiento

La model card no reporta benchmarks academicos (MMLU, HumanEval, GSM8K). Reporta unicamente tasas de coincidencia de siguiente token frente al modelo original:

| Fichero | Descarga | Coincidencia Wikipedia (propia) | Coincidencia Wikipedia (llama.cpp) | Coincidencia codigo (propia) | Coincidencia codigo (llama.cpp) |
|---|---|---|---|---|---|
| 24.1GB-IQ2_M | 24 GB | 83,3 % | 75,3 % | 91,6 % | 88,6 % |
| 25.1GB-Q2_K | 25 GB | 85,6 % | 76,4 % | 92,5 % | 88,9 % |
| 26.1GB-IQ3_XXS | 26 GB | 86,9 % | 80,8 % | 93,4 % | 90,4 % |
| 27.2GB-IQ3_S | 27 GB | 88,3 % | 83,3 % | 94,0 % | 92,2 % |
| 29.4GB-Q3_K_M | 29 GB | 90,4 % | 84,6 % | 95,1 % | 92,8 % |
| 31.1GB-IQ4_XS | 31 GB | 91,3 % | 87,9 % | 95,5 % | 94,5 % |
| 33.7GB-Q4_K_M | 34 GB | 92,1 % | 88,9 % | 96,2 % | 94,8 % |
| 37.0GB-Q5_K_M | 37 GB | 92,9 % | 91,4 % | 96,6 % | 96,1 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada con expertos en GPU: 12,3 GB (IQ2_M) hasta 25,2 GB (Q5_K_M).
- VRAM estimada con expertos en CPU (`--cpu-moe`): 2,0 GB (IQ2_M a IQ3_S) hasta 2,5 GB (Q5_K_M), mas la memoria del contexto.
- GPU recomendadas: A100 o H100 para los ficheros grandes (Q5_K_M, Q4_K_M) sin descargar expertos; RTX 4090 (24 GB) para IQ2_M a Q3_K_M con expertos en GPU o para Q5_K_M con `--cpu-moe`.
- Cabe en GPU consumer: si. En GPUs de 24 GB caben IQ2_M, Q2_K, IQ3_XXS, IQ3_S y Q3_K_M; en GPUs de 16 GB solo IQ2_M, Q2_K o IQ3_XXS con `--cpu-moe` y suficiente RAM system.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando GGUF), y cualquier runtime compatible con GGUF. No se indica soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor no ha publicado tiempos para todos los ficheros y configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Qwen4-35B-A3B-GGUF (esta cuantizacion) | 56,38 B totales / 3 B activos | No disponible | Apache 2.0 | GGUF | Repositorio HF, 58.949 descargas |
| Qwen4-35B-A3B (modelo base) | 56,38 B totales / 3 B activos | No disponible | Apache 2.0 | No disponible | Repositorio Qwen en HF |
| Cuantizaciones GGUF generadas con la receta estandar de llama.cpp del mismo modelo base | 56,38 B totales / 3 B activos | No disponible | Apache 2.0 | GGUF | Disponibles en el ecosistema, no referenciadas en la ficha |

No se dispone de datos de rendimiento absoluto (perplejidad, MMLU) del modelo base ni de las cuantizaciones equivalentes, por lo que la comparativa se limita a fidelidad frente al original publicada por el autor.

## Limitaciones y advertencias

- Las cuantizaciones agresivas (IQ2_M, Q2_K) degradan la fidelidad: la coincidencia de siguiente token cae por debajo del 90 % en dominio Wikipedia, con riesgo de respuestas menos precisas.
- Es una cuantizacion no oficial de Alibaba; el autor indica que Alibaba no la respalda.
- No hay informacion sobre sesgos, idiomas soportados ni composicion del dataset de entrenamiento del modelo base.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fidelidad factual ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene sus propios terminos en el fichero LICENSE del repositorio Qwen/Qwen4-35B-A3B que conviene revisar.
- La ventana de contexto no esta documentada; no se debe asumir un valor concreto en produccion.
- El uso de `--cpu-moe` desplaza el cuello de botella a la memoria del sistema y al ancho de banda, con impacto en latencia no medido por el autor.
- El repositorio ocupa 444,9 GB en total, por lo que se debe descargar solo el fichero necesario.
- Existen ficheros no probados con todos los expertos en GPU; los numeros de memoria proceden de estimaciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Wicked-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Code en GitHub (WickTrim): https://github.com/MouseWurX/WickTrim
- Code en GitHub (Lamplight): https://github.com/MouseWurX/lamplight
- Code en GitHub (Lightsmith): https://github.com/MouseWurX/Lightsmith
- Paper tecnico (WickTrim): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Anuncio de Qwen en X: https://x.com/Alibaba_Qwen/status/2128672205282435077
- Historico de subidas del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/commits/main
- Historico de subidas de esta cuantizacion: https://huggingface.co/MouseWurX/Wicked-Qwen4-35B-A3B-GGUF/commits/main
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Perfil del autor: https://huggingface.co/MouseWurX
