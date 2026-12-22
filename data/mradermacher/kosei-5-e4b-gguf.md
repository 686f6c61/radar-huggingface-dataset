# mradermacher/Kosei-5-E4B-GGUF

## Resumen
Kosei-5-E4B-GGUF es la version cuantizada en formato GGUF del modelo Kosei-5-E4B, desarrollado por K-Ai-Official y distribuida por el usuario mradermacher. Se trata de un modelo de lenguaje multilingue orientado a indonesio, ingles y japones, con soporte explicito para tool use y entrenado sobre un conjunto diverso de datasets que incluye aya_dataset, tydiqa, gsm8k, hendrycks_math, mbpp, OpenCodeInstruct, ai2_arc, Global-MMLU, auto-wiki-qa y un dataset propio de SFT (Kosei-5-SFT).

El modelo base emplea una arquitectura derivada de la familia Gemma 4 (segun la etiqueta `gemma4`) y fue ajustado mediante QLoRA. La nomenclatura "E4B" sugiere una variante eficiente de 4B, aunque el recuento exacto de parametros no esta verificado en la informacion disponible. Esta version GGUF facilita el despliegue en entornos con llama.cpp, Ollama y otras herramientas compatibles, con cuantizaciones desde Q2_K (4,5 GB) hasta f16 (15,1 GB).

Su relevancia actual radica en que ofrece una alternativa ligera, multilingue y con licencia Apache 2.0 para casos de uso en indonesio, japones e ingles, incluyendo soporte multimodal mediante los ficheros mmproj incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Gemma 4 (etiqueta `gemma4`), ajustada con QLoRA |
| Parametros totales | No disponible (recuento sin verificar; la nomenclatura sugiere ~4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base Kosei-5-E4B emplea una arquitectura derivada de Gemma 4, segun la etiqueta `gemma4` presente en la model card. El ajuste se realizo mediante QLoRA, una tecnica de fine-tuning parametrizado eficiente en memoria que congela los pesos originales e introduce adaptadores de bajo rango entrenables. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El conjunto de datos de entrenamiento combina fuentes diversas: aya_dataset y tydiqa para cobertura multilingue, gsm8k y hendrycks_math para razonamiento matematico, mbpp y OpenCodeInstruct para generacion de codigo, ai2_arc y Global-MMLU para conocimiento general, auto-wiki-qa para QA en japones, y Kosei-5-SFT como dataset propio de instrucciones. Esta mezcla sugiere un entrenamiento orientado a capacidades generales con enfasis en multilingue, matematicas, codigo y tool use.

## Capacidades
- Generacion de texto conversacional en indonesio, ingles y japones.
- Razonamiento matematico, entrenado sobre gsm8k y hendrycks_math.
- Generacion de codigo, entrenado sobre mbpp y OpenCodeInstruct.
- Soporte de tool use / function calling (etiqueta `tool-use` en la model card).
- Capacidades multimodales mediante los ficheros mmproj incluidos (Q8_0 y f16), que actuan como suplemento multimodal.
- Resolucion de preguntas y respuestas de conocimiento general (Global-MMLU, ai2_arc).
- Capacidad de conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso
- Atencion al cliente en indonesio y japones: el modelo puede gestionar conversaciones multi-turno en los tres idiomas soportados, lo que lo hace adecuado para mercados del sudeste asiatico y Japon sin necesidad de modelos separados por idioma.
- Asistentes de codigo en produccion: gracias al entrenamiento sobre mbpp y OpenCodeInstruct y al soporte de tool calling, puede integrarse en pipelines de CI/CD para sugerencias de codigo, explicaciones y generacion de tests.
- Tutoria matematica automatizada: el entrenamiento sobre gsm8k y hendrycks_math permite resolver problemas de aritmetica y algebra paso a paso en contextos educativos.
- Despliegue en local con cuantizacion Q4_K_M: con 5,4 GB de peso, puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 12 GB o superiores) mediante llama.cpp u Ollama, habilitando asistentes privados sin conexion.
- Procesamiento multimodal ligero: los ficheros mmproj permiten incorporar entrada visual en aplicaciones de descripcion de imagenes o extraccion de informacion de documentos, siempre que el runtime GGUF soporte multimodalidad.
- Analisis de documentos en japones: el dataset auto-wiki-qa sugiere buen rendimiento en QA sobre contenido japones, util para buscadores internos o sistemas de preguntas y respuestas sobre documentacion corporativa.
- Agentes con uso de herramientas: la etiqueta `tool-use` y la compatibilidad con endpoints permiten construir agentes que consulten APIs externas, ejecuten funciones y encadenen pasos de razonamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion (peso del fichero GGUF): Q2_K ~4,5 GB; Q4_K_M ~5,4 GB; Q8_0 ~8,1 GB; f16 ~15,1 GB. A estos valores hay que sumar el overhead de contexto KV cache, que depende de la longitud de contexto (no disponible).
- Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,1 GB (f16) si se usa la capacidad multimodal.
- GPU recomendadas: para Q4_K_M, GPUs de consumo con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070). Para Q8_0 o f16, se recomienda RTX 4090 (24 GB) o GPUs de datacenter como A100/H100 si se requiere contexto largo.
- Cabe en GPU de consumo en cuantizaciones Q2_K a Q6_K; f16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base (safetensors) es compatible con transformers y, por extension, con vLLM o TGI si se usa el formato original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kosei-5-E4B-GGUF | ~4B (sin verificar) | No disponible | id, en, ja | Apache 2.0 | GGUF |
| Gemma 2 2B / 9B | 2B / 9B | 8K | Multilingue | Gemma Terms | safetensors, GGUF |
| Qwen2.5 3B / 7B | 3B / 7B | 32K-128K | Multilingue (incluye ja) | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | 3B | 128K | Multilingue (8 idiomas) | Llama License | safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos de benchmarks del modelo Kosei-5-E4B en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, idiomas y licencia.

## Limitaciones y advertencias
- El recuento de parametros no esta verificado; la nomenclatura "E4B" sugiere ~4B pero no debe asumirse como dato firme.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- La cobertura linguistica se limita a indonesio, ingles y japones; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion inherente a modelos de ~4B, especialmente en tareas de conocimiento general y razonamiento complejo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de K-Ai-Official y conviene verificar los terminos del modelo original y de los datasets de entrenamiento (algunos, como Global-MMLU o aya_dataset, tienen sus propias condiciones).
- El ajuste QLoRA puede introducir sesgos derivados de los datasets de instrucciones (Kosei-5-SFT) y de la distribucion de idiomas de los datasets multilingues.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_M o superior para produccion.
- La capacidad multimodal depende del runtime GGUF; no todos los clientes soportan mmproj.
- No se han publicado benchmarks, por lo que no es posible validar el rendimiento frente a alternativas.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Kosei-5-E4B-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/Kosei-5-E4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Kosei-5-E4B-i1-GGUF
- Pagina de descarga del modelo: https://hf.tst.eu/model#Kosei-5-E4B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora de las cuantizaciones: https://www.nethype.de/
