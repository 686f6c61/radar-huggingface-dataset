# mradermacher/Mistral-Nemo-MCAI-SFT-revision-only-GGUF

## Resumen

`mradermacher/Mistral-Nemo-MCAI-SFT-revision-only-GGUF` es una coleccion de cuantizaciones GGUF del modelo `pbevan11/Mistral-Nemo-MCAI-SFT-revision-only`, un ajuste fino por SFT (supervised fine-tuning) de Mistral Nemo (12.247.782.400 parametros) realizado con `alignment-handbook` y `trl`. El autor original del ajuste es `pbevan11`, y las cuantizaciones las genera `mradermacher`, un cuantizador habitual del ecosistema Hugging Face.

El modelo parte de Mistral Nemo, un transformer denso de aproximadamente 12.200 millones de parametros, y se ha afinado sobre dos conjuntos de datos: `pbevan11/multilingual-constitutional-preference-pairs-revision-only` y `pbevan11/ultrafeedback_binarized_multilingual`. El objetivo declarado es una alineacion de tipo "constitutional" y de preferencias, orientada a mejorar el comportamiento conversacional del modelo base. La licencia es Apache 2.0, lo que facilita su uso comercial.

Su relevancia practica radica en que las cuantizaciones GGUF permiten ejecutar un modelo de 12B en hardware de consumo (desde unos 5 GB en Q2_K hasta 13,1 GB en Q8_0), lo que lo hace accesible para despliegues locales con llama.cpp, Ollama o LM Studio sin necesidad de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Nemo) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (segun metadatos; los datasets de ajuste son multilingues) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es Mistral Nemo, un transformer denso de 12.247.782.400 parametros. Sobre el se ha aplicado un ajuste fino supervisado (SFT) mediante `trl` y `alignment-handbook`, segun las etiquetas del repositorio. Los conjuntos de datos empleados son `pbevan11/multilingual-constitutional-preference-pairs-revision-only` y `pbevan11/ultrafeedback_binarized_multilingual`, ambos orientados a pares de preferencia y a alineacion constitucional multilingue.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF/DPO adicional ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card del repositorio de cuantizacion es generica y se centra en la lista de cuantizaciones disponibles, no en los detalles del entrenamiento. Existe una variante con cuantizaciones ponderadas/imatrix en `mradermacher/Mistral-Nemo-MCAI-SFT-revision-only-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional en ingles, con ajuste SFT orientado a alineacion.
- Razonamiento y respuesta a instrucciones derivadas del ajuste sobre pares de preferencia.
- Capacidad multilingue potencial por los datasets de ajuste multilingues, aunque el metadato de idioma del modelo solo declara `en`.
- Soporte de conversacion multi-turno (tag `conversational`).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama en una GPU de consumo gracias a las cuantizaciones de 5 a 13 GB, gestionando dialogos multi-turno sin depender de la nube.
- Prototipado de chatbots alineados: util para experimentar con tecnicas de alineacion constitucional y ajuste SFT en un modelo de 12B, comparando el comportamiento frente al Mistral Nemo original.
- Evaluacion de cuantizaciones: la variedad de niveles (Q2_K a Q8_0) permite medir el compromiso entre calidad y huella de memoria en tareas concretas de generacion.
- Generacion de texto en entornos con recursos limitados: la cuantizacion Q4_K_S (7,2 GB) o Q4_K_M (7,6 GB) cabe en GPUs de 8-12 GB y sirve para tareas de redaccion y resumen.
- Investigacion sobre sesgos y alineacion: al estar afinado sobre pares de preferencia, puede usarse como objeto de estudio de los efectos del SFT en el comportamiento del modelo.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones pequenas (Q2_K, 4,9 GB) permiten inferencia en CPU con llama.cpp para pruebas y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,9 GB en Q2_K, 7,2-7,6 GB en Q4_K_S/Q4_K_M, 8,6-8,8 GB en Q5_K_S/Q5_K_M, 10,2 GB en Q6_K y 13,1 GB en Q8_0 (tamanos de fichero; la VRAM real incluye overhead de contexto).
- GPU recomendadas: RTX 4090 (24 GB) ejecuta sin problemas hasta Q8_0; RTX 3080/4070 (10-12 GB) admiten Q4_K_M o Q5_K_M; GPUs de 8 GB admiten Q4_K_S con contexto moderado.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 segun la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Nemo-MCAI-SFT-revision-only-GGUF | 12,2B | no disponible | Apache 2.0 | GGUF | Ajuste SFT de Mistral Nemo con cuantizaciones Q2_K a Q8_0 |
| Mistral Nemo base | 12,2B | no disponible | Apache 2.0 | safetensors | Modelo original sin el ajuste SFT |
| Mistral-Nemo-MCAI-SFT-revision-only-i1-GGUF | 12,2B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix del mismo ajuste |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El metadato de idioma solo declara `en`; el soporte multilingue real no esta verificado.
- Riesgo de alucinacion inherente a los modelos de 12B, no cuantificado en la informacion disponible.
- Las cuantizaciones de baja precision (Q2_K, IQ3_XS) degradan la calidad; se recomienda Q4_K_M o superior para produccion.
- No hay datos de benchmarks ni de evaluaciones de seguridad o sesgos.
- La model card del repositorio de cuantizacion es generica y no documenta el proceso de entrenamiento ni el comportamiento esperado.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base Mistral Nemo y de los datasets empleados.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mistral-Nemo-MCAI-SFT-revision-only-GGUF
- Modelo base del ajuste: https://huggingface.co/pbevan11/Mistral-Nemo-MCAI-SFT-revision-only
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Mistral-Nemo-MCAI-SFT-revision-only-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mistral-Nemo-MCAI-SFT-revision-only-GGUF
- Dataset de preferencias: https://huggingface.co/datasets/pbevan11/multilingual-constitutional-preference-pairs-revision-only
- Dataset UltraFeedback multilingue: https://huggingface.co/datasets/pbevan11/ultrafeedback_binarized_multilingual
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
