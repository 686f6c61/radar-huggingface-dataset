# mradermacher/Gemma-7B-sft-gen-dpo-10k-GGUF

## Resumen

Gemma-7B-sft-gen-dpo-10k-GGUF es un paquete de cuantizaciones en formato GGUF del modelo Gemma-7B-sft-gen-dpo-10k, generado por el usuario mradermacher a partir del checkpoint publicado en Hugging Face por AmberYifan. Se trata, por tanto, de un artefacto de distribucion y no de un entrenamiento original: el modelo base es un ajuste de Gemma 7B de Google sometido a un proceso de supervised fine-tuning (SFT) y posteriormente a optimizacion por DPO (Direct Preference Optimization) sobre un conjunto de 10.000 pares, segun se deduce del nombre del identificador.

El modelo esta pensado para generacion de texto conversacional y refuerzo mediante prefereencias, con finalidad principal de experimentacion y despliegue local en entornos con memoria limitada. Al ofrecerse en cuantizaciones que van desde Q2_K (3,6 GB) hasta f16 (17,2 GB), permite ejecutar un transformador de aproximadamente 8.500 millones de parametros en GPUs de consumo y en CPU con llama.cpp.

Su relevancia actual es acotada pero practica: el repositorio data de enero de 2025 y acumula 162 descargas. No dispone de datos publicos de benchmarks ni de licencia declarada en la ficha de Hugging Face, lo que condiciona su uso en produccion a una verificacion previa de los terminos del modelo base original de Google (Gemma Terms of Use).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 7B) |
| Parametros totales | 8.537.680.896 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivos cuantizados); modelo base en safetensors/transformers |

Tabla de cuantizaciones disponibles con tamano en disco:

| Tipo | Tamano (GB) | Nota del autor |
|---|---:|---|
| Q2_K | 3,6 | — |
| Q3_K_S | 4,1 | — |
| Q3_K_M | 4,5 | calidad inferior |
| Q3_K_L | 4,8 | — |
| IQ4_XS | 4,9 | — |
| Q4_K_S | 5,1 | rapida, recomendada |
| Q4_K_M | 5,4 | rapida, recomendada |
| Q5_K_S | 6,1 | — |
| Q5_K_M | 6,2 | — |
| Q6_K | 7,1 | muy buena calidad |
| Q8_0 | 9,2 | rapida, mejor calidad |
| f16 | 17,2 | 16 bpw, excesiva |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 7B: un transformer decoder-only denso de 8.537.680.896 parametros, sin mezcla de expertos. El paquete GGUF conserva la topologia original y solo aplica cuantizacion por bloques sobre los tensores (indicado en la model card como output_tensor_quantised: 1 y convert_type: hf).

Respecto al entrenamiento, la ficha del autor solo indica las etiquetas generated_from_trainer, trl y dpo, junto al identificador del modelo base AmberYifan/Gemma-7B-sft-gen-dpo-10k. Por la nomenclatura del ID puede inferirse un pipeline SFT seguido de DPO sobre 10.000 muestras generadas, pero no se proporciona informacion sobre numero de tokens de entrenamiento, composicion del dataset, hiperparametros, ni si hubo etapas adicionales de RLHF o decodificacion especulativa. Tampoco se documentan innovaciones tecnicas propias del ajuste.

El cuantizador indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicar la ficha; solo se ofrecen cuantizaciones estaticas.

## Capacidades

- Generacion de texto en ingles en formato conversacional (etiqueta conversational y endpoints_compatible).
- Ajuste por preferencias humanas mediante DPO, orientado a mejorar la calidad y alineacion de las respuestas frente al checkpoint SFT.
- Razonamiento y respuestas multi-turno basicas, heredadas de la arquitectura Gemma 7B.
- Soporte de inferencia local mediante llama.cpp y de endpoints compatibles con la API de Hugging Face.
- Capacidad de ejecucion con distintos niveles de cuantizacion, desde 4 bits hasta 16 bits.
- No consta soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no documentada: el campo language declarado es unicamente en.

## Casos de uso

- Evaluacion de ajustes DPO en local: sirve para inspeccionar de forma cualitativa como las 10.000 muestras de preferencia del modelo base modifican el estilo de respuesta de Gemma 7B antes de decidir un despliegue.
- Prototipado de chatbots conversacionales en ingles sobre hardware de consumo: con la cuantizacion Q4_K_M (5,4 GB) cabe en una GPU de 8 GB y permite iterar sobre prompts sin costes de API.
- Infraestructura de bajo presupuesto para PRUEBAS unitarias de pipelines de generacion: permite validar integraciones con llama.cpp o endpoints compatibles antes de escalar a un modelo mayor.
- Investigacion academica sobre DPO: al ser un checkpoint derivado de SFT+DPO, es un ejemplo practico para reproducir comparativas entre el modelo ajustado y el Gemma base.
- Despliegue en entornos aislados sin conexion a internet: al distribuirse en archivos GGUF autocontenidos, permite ejecutar generacion de texto en maquinas sin GPU de centro de datos.
- Experiencias educativas sobre cuantizacion: la disponibilidad de doce variantes de cuantizacion (desde Q2_K hasta f16) facilita demostrar de forma empirica el compromiso entre tamano de memoria, velocidad y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun cuantizacion: 3,6 GB (Q2_K), 5,4 GB (Q4_K_M), 7,1 GB (Q6_K), 9,2 GB (Q8_0) y 17,2 GB (f16) solo para los pesos; anadir aproximadamente 1-2 GB para la ventana de contexto y el estado de la sesion.
- GPUs recomendadas: RTX 3060 12 GB o superiores para Q4_K_M y Q5_K_M; RTX 4070/4080 o RTX 4090 para Q6_K y Q8_0; A100/H100 solo si se busca maxima precision en f16.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_S o Q4_K_M; en tarjetas de 12 GB con Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, interfaces con soporte GGUF (LM Studio, text-generation-webui). vLLM y TGI requieren habitualmente el checkpoint original en safetensors/transformers.
- Latencia y throughput: no se han documentado cifras en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-7B-sft-gen-dpo-10k-GGUF (este) | 8,5 B | no disponible | no disponible | GGUF en HF |
| Gemma-7B (base, Google) | 8,5 B | 8.192 tokens segun documentacion de Google, no verificada en esta ficha | Gemma Terms of Use | Safetensors y GGUF |
| Mistral-7B-v0.3 | 7,2 B | 32.768 tokens | Apache 2.0 | Safetensors y GGUF |
| Llama 3.1 8B Instruct | 8 B | 128.000 tokens | Llama 3.1 Community License | Safetensors y GGUF |

No hay datos de benchmarks para el modelo de esta ficha, por lo que la comparativa de rendimiento no puede establecerse con cifras. La diferencia principal frente a las alternativas es el ajuste DPO especifico sobre 10.000 pares, del que no hay evaluacion publica.

## Limitaciones y advertencias

- Licencia no declarada en la ficha de Hugging Face: debe verificarse la procedencia AmberYifan/Gemma-7B-sft-gen-dpo-10k y los terminos del modelo base Gemma antes de uso comercial.
- Sesgos conocidos: hereda los sesgos del modelo Gemma 7B original y los del dataset de DPO, sin documentacion de mitigacion.
- Idiomas: el campo language indica solo en, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion elevado en un modelo ajustado sobre datos generados sin evaluacion publicada.
- Longitud de contexto no documentada: debe asumirse la de Gemma 7B y validarse antes de cargas con prompts largos.
- No se dispone de resultados de benchmarks, por lo que el modelo no debe desplegarse en produccion sin una evaluacion propia.
- Cuantizaciones pequeñas (Q2_K, Q3_K) degradan notablemente la calidad; el autor recomienda Q4_K_S, Q4_K_M y Q8_0.
- No hay cuantizaciones imatrix ponderadas publicadas para esta version.
- Repositorio con muy poca traccion (162 descargas, 0 likes) y creado en enero de 2025: soporte y mantenimiento no garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-7B-sft-gen-dpo-10k-GGUF
- Modelo base: https://huggingface.co/AmberYifan/Gemma-7B-sft-gen-dpo-10k
- Pagina de listado de cuantizaciones del autor: https://hf.tst.eu/model#Gemma-7B-sft-gen-dpo-10k-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
