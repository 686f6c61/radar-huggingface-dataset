# mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-i1-GGUF

## Resumen

`mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-i1-GGUF` es una recuantizacion en formato GGUF con calibracion imatrix de un ajuste fino (fine-tune) del modelo Gemma 4 E4B-it publicado por el usuario Amyclas. El repositorio lo mantiene mradermacher, un autor habitual en el ecosistema de cuantizacion GGUF, y su proposito principal es ofrecer versiones comprimidas del modelo base para su ejecucion local con llama.cpp y derivados.

El modelo original parte de Gemma 4 E4B-it, la variante instruct de 4B "efectivos" de la familia Gemma 4 de Google, y ha sido sometido a un ajuste fino orientado a conversacion de rol (roleplay), segun indican los sufijos del identificador (`SDFT_Heretic_RP`) y la etiqueta `conversational`. Es relevante ahora porque permite desplegar en hardware de consumo un modelo conversacional afinado, con cuantizaciones que abarcan desde IQ1_S hasta Q6_K, aunque el repositorio no incluye licencia, idiomas soportados ni resultados de evaluacion explicitos.

Al tratarse de una recuantizacion derivada, toda la informacion tecnica detallada (arquitectura, datos de entrenamiento, evaluaciones) depende del modelo original y no esta documentada en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Gemma 4 E4B-it; no se detalla en el repo) |
| Parametros totales | 7.463.013.674 segun metadatos del Hub (aproximadamente 7,46B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 23 variantes GGUF: Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL (small), IQ4_XS, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (convertido desde formato Hugging Face) |
| Metodo de cuantizacion | imatrix / weighted (`imatrix`, `quantize_version: 2`, `output_tensor_quantised: 1`) |
| Tamano del repositorio | 4,4 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura concreta del modelo base dentro de esta ficha: el repositorio no documenta si se trata de un transformer denso, un modelo hibrido o una arquitectura MoE, ni detalla la composicion de datos, el numero de tokens de entrenamiento ni si se aplicaron tecnicas como RLHF o DPO. Lo unico verificable es que el modelo deriva de Gemma 4 E4B-it y que se ha recuantizado mediante una herramienta de conversiones GGUF con imatrix (calibracion de matrices de importancia), lo que produce cuantizaciones de baja perdida en rangos Q2 a Q6.

El ajuste fino de Amyclas (`SDFT_Heretic_RP-ApostateRerun`) sugiere un entrenamiento orientado a conversacion de rol, pero el repositorio no aporta hiperparametros, dataset ni validacion de calidad. Los metadatos de codigo de la model card (`weighted/imatrix quants of ...`) confirman que el unico proceso tecnico documentado es la cuantizacion, no el entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional en formato instruct, orientado segun la nomenclatura del ajuste fino a conversacion de rol.
- Soporte de inferencia local mediante llama.cpp, Ollama y otros motores compatibles con GGUF.
- Compatibilidad con `endpoints_compatible` segun los tags del Hub (uso a traves de APIs compatibles con OpenAI).
- Capacidades de razonamiento, codigo, matematicas y multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision o multimodalidad: no disponible.

## Casos de uso

- Inferencia local en portatil con cuantizaciones Q4_K_S o IQ4_XS: el modelo cabe en tarjetas de 8 GB y permite ejecutar un asistente conversacional sin conexion a servicios externos.
- Chat de rol y escritura creativa asistida: el ajuste fino `RP` y el tag `conversational` lo orientan a generar dialogos de personaje y narrativa; se usaria junto con plantillas de prompt de chat desde llama.cpp o Ollama.
- Prototipado de chatbots con APIs compatibles: gracias a `endpoints_compatible`, puede exponerse mediante un servidor llama.cpp compatible con OpenAI y probar flujos de atencion al cliente antes de migrar a infraestructura gestionada.
- Despliegue en entornos con GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) mediante Ollama, donde el fichero GGUF se carga directamente sin pasos de conversion.
- Investigacion sobre cuantizacion de bajo bit: las variantes IQ1_S a IQ3_XXS permiten estudiar trade-offs de calidad y tamano al ejecutar el modelo en CPU o GPUs con VRAM limitada.
- Generacion de respuestas en pipelines de bajo coste (esqueleto de prototipo): la versatilidad multilingue y de razonamiento no esta confirmada, por lo que no se recomienda como modelo de produccion hasta validar el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM aproximada segun cuantizacion (estimacion a partir de los 7,46B parametros y el peso del repo de 4,4 GB): Q2_K/IQ2 aprox. 2,5-3,5 GB; Q3_K_M/Q4_K_S aprox. 4-5 GB; Q4_K_M/IQ4_XS aprox. 5-6 GB; Q5_K_M aprox. 6-7 GB; Q6_K aprox. 7-8 GB, mas overhead del contexto.
- Cabe en GPU de consumo: las variantes Q2 a Q4_K_M admiten RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y RTX 4090. La variante Q6_K cabe con contexto corto en 8-12 GB.
- GPUs profesionales soportadas para mayor contexto: A100, H100, L40S y similares; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server / llama-cli), Ollama (importando el GGUF con un Modelfile), y servidores compatibles con OpenAI como el servidor GGUF de llama.cpp o vLLM solo si dispone de soporte GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles en el repositorio; dependen del motor, la cuantizacion y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-i1-GGUF (este repo) | 7,46B (metadatos) | no disponible | no disponible | GGUF | Hub HF, 0 descargas |
| Modelo base citado: Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun | no disponible | no disponible | no disponible | HF nativo | Hub HF |
| Gemma 4 E4B-it (Google) | no disponible en esta ficha | no disponible | no disponible | HF / GGUF | Referencia de la familia |
| Alternativas de 7-8B con ajuste de rol (por ejemplo, series Mistral/Llama fine-tuned) | no disponible | no disponible | no disponible | GGUF | No comparable con datos verificables |

No se dispone de datos suficientes para una comparativa cuantitativa: ninguna de las filas tiene evaluaciones publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: antes de cualquier uso comercial es obligatorio consultar la licencia del modelo base (Gemma) y la del ajuste fino original; la ausencia de licencia explicita en este repo genera incertidumbre legal.
- El ajuste fino orientado a roleplay puede sesgar el tono y el estilo hacia respuestas narrativas o de personaje, reduciendo la utilidad como asistente general.
- Riesgo de alucinacion: no hay evaluaciones ni evidencia publicada de fiabilidad factual; en cuantizaciones muy bajas (IQ1, IQ2, Q2) la degradacion es esperable.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingue concreto sin validar el modelo base.
- Longitud de contexto no disponible: no hay que asumir ventanas largas; la ejecucion en llama.cpp dependera del valor configurado y de la VRAM disponible.
- Metadatos inconsistentes: el nombre indica E4B (4B efectivos), mientras los parametros totales del Hub son 7,46B; conviene verificar la arquitectura en el repositorio original antes de planificar el despliegue.
- Repositorio sin interacciones (0 descargas, 0 likes) y sin benchmarks: no hay evidencia de calidad contrastada.
- Contexto de uso sensible: los fine-tunes de roleplay pueden producir contenido no apropiado segun el caso; se recomienda filtrado y validacion en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-i1-GGUF
- Modelo original cuantizado (referenciado en la model card): https://huggingface.co/Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
