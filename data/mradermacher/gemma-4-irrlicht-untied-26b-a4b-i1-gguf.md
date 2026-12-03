# mradermacher/Gemma-4-Irrlicht-Untied-26B-A4B-i1-GGUF

## Resumen

Gemma-4-Irrlicht-Untied-26B-A4B-i1-GGUF es una cuantizacion en formato GGUF del modelo Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, un merge de la familia Gemma 4 con arquitectura Mixture of Experts (MoE) de 26B parametros totales y aproximadamente 4B parametros activos (segun el sufijo A4B). El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema GGUF, que publica tanto cuantizaciones estaticas como versiones ponderadas con imatrix (prefijo i1) para mejorar la calidad por bit.

El modelo esta orientado a roleplay, character-RP, escritura creativa, storytelling y conversacion, con etiquetas explicitas de low-refusal y nsfw. Incorpora dos innovaciones tecnicas destacadas en sus tags: un lm_head "untied" (no compartido con los embeddings de entrada) y un proceso de lm_head-tuning, lo que suele traducirse en una mejor calibracion de la distribucion de salida sobre el vocabulario.

Es relevante para desarrolladores que quieran desplegar localmente un modelo conversacional de 26B con activacion dispersa (4B activos) en hardware de consumo, gracias a las multiples cuantizaciones disponibles desde IQ1_S (8,6 GB) hasta Q6_K. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Gemma 4, con lm_head untied |
| Parametros totales | 25.971.339.550 (26B) |
| Parametros activos | ~4B (segun sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1, ponderadas con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un merge de la familia Gemma 4 con arquitectura MoE: 25.971.339.550 parametros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un denso del mismo tamano. Segun las etiquetas del autor, el merge incorpora un lm_head untied (no atado a los embeddings de entrada) y ha pasado por un proceso de lm_head-tuning, una tecnica de ajuste fino centrada en la capa de salida que puede mejorar la coherencia y la calibracion de las probabilidades del vocabulario.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en la informacion proporcionada. El autor lo etiqueta como merge orientado a roleplay y escritura creativa, con low-refusal, lo que sugiere un ajuste deliberado para reducir rechazos en contextos creativos y conversacionales. Las cuantizaciones i1 se generan con fichero imatrix, que pondera la cuantizacion segun la importancia de los tensores para preservar calidad en tamanos pequenos.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a personajes y roleplay.
- Escritura creativa, storytelling y narrativa larga.
- Modo low-refusal: menor tendencia a rechazar peticiones creativas o de ficcion adulta (nsfw).
- Capacidad multimodal declarada: el autor indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo esta afinado especificamente para character-RP, por lo que puede mantener personalidad y coherencia en dialogos largos con contexto acumulado.
- Escritura creativa asistida: generacion de relatos, dialogos y ficcion por capitulos, aprovechando el modo low-refusal para tematicas adultas o sensibles.
- Prototipado de videojuegos narrativos: integracion como motor de dialogo de NPCs en juegos indie, con despliegue local en una sola GPU gracias a los 4B parametros activos.
- Chat local privado: despliegue en Ollama o llama.cpp en hardware de consumo para conversacion sin enviar datos a la nube, usando cuantizaciones Q4_K_M (~17,3 GB) o IQ4_XS (~14,4 GB).
- Generacion de contenido para comunidades de escritura: borradores de escenas, continuaciones y variaciones estilisticas con control de tono mediante prompting.
- Experimentacion con merges y tecnicas de lm_head-tuning: util como caso de estudio para investigadores que analicen el efecto del lm_head untied y del ajuste de la capa de salida en la calidad generativa.
- Fine-tuning posterior sobre el modelo base: al ser Apache 2.0 y estar disponible en safetensors, permite derivados comerciales con atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos): desde ~8,6 GB (i1-IQ1_S) hasta ~22 GB o mas (i1-Q6_K, tamano exacto no indicado en el corte de la tabla).
- Rangos recomendados: i1-Q4_K_M (~17,3 GB) como equilibrio calidad/velocidad; i1-IQ4_XS (~14,4 GB) para GPUs de 16 GB; i1-IQ3_S (~12,6 GB) para GPUs de 12-16 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; en RTX 4080/4070 Ti (16 GB) con IQ4_XS o Q3_K_L; en GPUs de 12 GB con IQ3_S o IQ3_M.
- GPU profesionales: A100 40/80 GB y H100 permiten cargar Q6_K o el modelo en precision superior, con margen para contexto largo.
- Despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI (soporte MoE de Gemma 4 segun version).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con ~4B activos, el throughput esperado es superior al de un denso de 26B.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-Irrlicht-Untied-26B-A4B (este) | 26B | ~4B | no disponible | Apache 2.0 | GGUF, safetensors |
| Gemma 4 base (familia) | no disponible | no disponible | no disponible | Gemma license (segun variante) | safetensors |
| Mixtral 8x7B | 46,7B | ~12,9B | 32k | Apache 2.0 | safetensors, GGUF |
| Qwen MoE de clase similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoria no puede completarse con datos verificados en la informacion proporcionada; las filas de alternativas se incluyen solo como referencia de categoria y deben contrastarse con las fichas oficiales de cada modelo.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Contenido nsfw y low-refusal: requiere moderacion adicional si se despliega en productos de cara al publico; puede generar contenido no apto sin filtros externos.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- Merge no oficial: al ser un merge de la comunidad (Nimbz) sobre Gemma 4, no cuenta con la validacion del equipo original de Gemma.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Gemma 4, que puede imponer condiciones adicionales segun la variante.
- Contexto: se desconoce la longitud de contexto soportada; no asumir ventanas largas sin probar.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; el autor las marca como "for the desperate" o "very low quality".
- Vision: los ficheros mmproj no estan en este repositorio i1, sino en el repositorio estatico; verificar disponibilidad antes de asumir soporte multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-Irrlicht-Untied-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Gemma-4-Irrlicht-Untied-26B-A4B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-Irrlicht-Untied-26B-A4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
