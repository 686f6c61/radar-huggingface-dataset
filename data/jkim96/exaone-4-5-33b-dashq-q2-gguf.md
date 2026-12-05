# jkim96/EXAONE-4.5-33B-DASHQ-Q2-GGUF

## Resumen

EXAONE-4.5-33B-DASHQ-Q2-GGUF es una familia de cuantizaciones de 2 bits del modelo EXAONE-4.5-33B de LG AI Research, publicada por el usuario jkim96. El modelo base es un transformer denso de aproximadamente 32.530 millones de parametros (32,53 B) orientado a generacion de texto y conversacion, del que este repositorio ofrece cuatro variantes GGUF de baja precision (IQ2_XXS, IQ2_XS, IQ2_M y Q2_K_XL) generadas con la herramienta DASH-Q, un metodo de cuantizacion propia del autor. La relevancia de esta ficha esta en que permite ejecutar un modelo de 33 B en hardware de consumo, con tamanos de fichero que van de 9,10 GB a 12,46 GB.

El autor declara que todos los ficheros usan exclusivamente tipos de tensor estandar de llama.cpp (ningun tensor por encima de 4 bits), por lo que cargan en cualquier build reciente de llama.cpp. La model card incluye mediciones de perplejidad comparativas frente a las cuantizaciones equivalentes nativas de llama.cpp con imatrix, lo que permite evaluar la perdida de calidad de forma objetiva. Esta version es solo texto: la torre de vision del modelo base no esta incluida.

El repositorio tiene un volumen de descargas modesto (219 descargas, 1 like) y fue creado el 2 de octubre de 2026, con ultima actualizacion el 4 de octubre de 2026. La licencia es "other" y hereda la del modelo base, por lo que las condiciones de uso comercial dependen de lo que establezca LGAI-EXAONE/EXAONE-4.5-33B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base EXAONE-4.5-33B) |
| Parametros totales | 32.527.504.448 (32,53 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ejemplo de uso con `-c 8192` en llama.cpp) |
| Tipos de cuantizacion | IQ2_XXS (2,20 bits/peso), IQ2_XS (2,51), IQ2_M (2,74), Q2_K_XL (3,01) |
| Idiomas soportados | No disponible |
| Licencia | other (hereda la del modelo base LGAI-EXAONE/EXAONE-4.5-33B) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32,53 B de parametros desarrollado por LG AI Research. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento posteriores al preentrenamiento; estos datos deben consultarse en la model card del modelo base. La model card de esta cuantizacion tampoco especifica innovaciones arquitectonicas del modelo original (atencion lineal, decodificacion especulativa, mezcla de expertos, etc.), por lo que se indica como no disponible.

La innovacion tecnica destacable de este repositorio es el metodo de cuantizacion DASH-Q, desarrollado por el autor (repositorio github.com/JaeminK/dashq). Se trata de una tecnica de cuantizacion de 2 bits que produce ficheros GGUF con tipos de tensor estandar de llama.cpp y sin ningun tensor por encima de 4 bits. La model card reporta que, a tamanos comparables, DASH-Q obtiene perplejidades inferiores a las cuantizaciones imatrix nativas de llama.cpp en tres de las cuatro variantes (IQ2_XS, IQ2_M y Q2_K_XL) y ligeramente superior en IQ2_XXS sobre C4. El proceso de cuantizacion no se describe en detalle en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation) y la etiqueta "conversational".
- Razonamiento y conocimiento general: capacidades heredadas del modelo base EXAONE-4.5-33B; no se detallan areas concretas (codigo, matematicas, etc.) en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base es de LG AI Research (Corea del Sur) y probablemente soporta coreano e ingles, pero no se confirma en la informacion proporcionada.
- Capacidades multimodales: no incluidas. La model card indica explicitamente que la torre de vision no esta incluida y que el modelo es solo texto.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: con ficheros de 9,10 GB a 12,46 GB, el modelo puede ejecutarse en GPUs consumer de 12-16 GB de VRAM (por ejemplo, RTX 3060 de 12 GB con IQ2_XXS o IQ2_XS, o RTX 4060 Ti de 16 GB con Q2_K_XL) mediante llama.cpp, lo que permite disponer de un modelo de 33 B en equipos de sobremesa.
- Prototipado y evaluacion local de un modelo de 33 B: util para investigadores que quieran probar el comportamiento de EXAONE-4.5-33B sin acceso a GPUs de datacenter, aceptando la perdida de calidad de la cuantizacion de 2 bits.
- Generacion de texto conversacional en entornos con memoria limitada: la variante IQ2_XXS (9,10 GB) permite mantener conversaciones multi-turno en portatiles con GPU de 12 GB, con contexto configurable en llama.cpp (el ejemplo usa 8192 tokens).
- Inferencia en CPU o entornos sin GPU dedicada: los GGUF de 2 bits son candidatos para ejecucion en CPU con llama.cpp, aunque la latencia sera alta para un modelo de 33 B; util para pruebas por lotes no interactivas.
- Integracion en pipelines de llama.cpp: al usar solo tipos de tensor estandar, los ficheros se pueden cargar con `llama-cli`, `llama-server` (compatible con endpoints) y otras herramientas del ecosistema llama.cpp sin conversiones adicionales.
- Comparacion de metodos de cuantizacion: las mediciones de perplejidad publicadas (WikiText-2 y C4) permiten a desarrolladores comparar DASH-Q frente a las cuantizaciones imatrix de llama.cpp y decidir que variante usar segun el equilibrio tamano/calidad.

## Benchmarks y rendimiento

La model card solo publica mediciones de perplejidad (menor es mejor), con `llama-perplexity`, contexto 2048, WikiText-2 test y C4 validation (256 x 2048 tokens). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Tipo | Modelo | Tamano | WikiText-2 | C4 |
|---|---|---|---|---|
| Q8_0 | Referencia | 35,14 GB | 7,14 | 16,53 |
| IQ2_XXS | llama.cpp IQ2_XXS (imatrix) | 9,27 GB | 9,70 | 21,02 |
| IQ2_XXS | DASH-Q IQ2_XXS | 9,10 GB | 9,54 | 21,80 |
| IQ2_XS | llama.cpp IQ2_XS (imatrix) | 10,19 GB | 8,92 | 19,65 |
| IQ2_XS | DASH-Q IQ2_XS | 10,39 GB | 8,40 | 19,08 |
| IQ2_M | llama.cpp IQ2_M (imatrix) | 11,49 GB | 8,23 | 18,22 |
| IQ2_M | DASH-Q IQ2_M | 11,34 GB | 7,99 | 18,12 |
| Q2_K_XL | llama.cpp Q2_K (imatrix) | 12,42 GB | 8,20 | 18,33 |
| Q2_K_XL | DASH-Q Q2_K_XL | 12,46 GB | 7,88 | 18,07 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el contexto y los buffers de llama.cpp. Orientativamente, IQ2_XXS (9,10 GB) requiere unos 10-11 GB con contexto moderado; Q2_K_XL (12,46 GB) requiere unos 13-15 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 12 GB para IQ2_XXS e IQ2_XS; RTX 4060 Ti 16 GB, RTX 4080 16 GB o RTX 4090 24 GB para IQ2_M y Q2_K_XL. En datacenter, A100 o H100 permiten cargar cualquier variante con contexto amplio.
- Cabe en GPU consumer: si, en GPUs de 12 GB o mas, con la variante adecuada al tamano de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y cualquier frontend compatible con GGUF (Ollama, LM Studio, etc., siempre que acepten los tipos de tensor usados). El repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con las cuantizaciones imatrix nativas de llama.cpp del mismo modelo base, que son la alternativa directa:

| Variante | Tamano | Perplejidad WikiText-2 | Perplejidad C4 | Formato | Licencia |
|---|---|---|---|---|---|
| DASH-Q IQ2_XXS | 9,10 GB | 9,54 | 21,80 | GGUF | Hereda base (other) |
| llama.cpp IQ2_XXS (imatrix) | 9,27 GB | 9,70 | 21,02 | GGUF | Hereda base (other) |
| DASH-Q IQ2_XS | 10,39 GB | 8,40 | 19,08 | GGUF | Hereda base (other) |
| llama.cpp IQ2_XS (imatrix) | 10,19 GB | 8,92 | 19,65 | GGUF | Hereda base (other) |
| DASH-Q IQ2_M | 11,34 GB | 7,99 | 18,12 | GGUF | Hereda base (other) |
| llama.cpp IQ2_M (imatrix) | 11,49 GB | 8,23 | 18,22 | GGUF | Hereda base (other) |
| DASH-Q Q2_K_XL | 12,46 GB | 7,88 | 18,07 | GGUF | Hereda base (other) |
| llama.cpp Q2_K (imatrix) | 12,42 GB | 8,20 | 18,33 | GGUF | Hereda base (other) |

No se dispone de datos para comparar con otros modelos de 33 B de la misma categoria (por ejemplo, variantes cuantizadas de otros modelos densos de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: la perplejidad de las variantes de 2 bits es notablemente superior a la referencia Q8_0 (7,14 en WikiText-2 frente a 7,88-9,54), lo que implica degradacion en tareas sensibles a la precision.
- La variante IQ2_XXS empeora la perplejidad en C4 respecto a la imatrix nativa (21,80 frente a 21,02), por lo que DASH-Q no es uniformemente mejor en todas las configuraciones.
- Solo texto: la torre de vision del modelo base no esta incluida; no se pueden realizar tareas multimodales.
- Idiomas soportados no documentados en esta ficha; verificar en la model card del modelo base antes de usar en produccion multilingue.
- Licencia "other" heredada del modelo base: es imprescindible revisar las condiciones de LGAI-EXAONE/EXAONE-4.5-33B antes de cualquier uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva de 2 bits.
- Repositorio con muy poca traccion (219 descargas, 1 like) y creado recientemente; no hay evidencia de validacion independiente de las mediciones publicadas.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jkim96/EXAONE-4.5-33B-DASHQ-Q2-GGUF
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B
- Repositorio de la herramienta DASH-Q: https://github.com/JaeminK/dashq
- Banner DASH-Q: https://raw.githubusercontent.com/JaeminK/dashq/main/assets/dashq_banner.png
