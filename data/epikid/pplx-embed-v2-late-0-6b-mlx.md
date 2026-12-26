# epikid/pplx-embed-v2-late-0.6b-mlx

## Resumen

PPLX Embed v2 Late 0.6B · MLX es un port no oficial a MLX del modelo de retrieval de Perplexity `perplexity-ai/pplx-embed-v2-late-0.6b`, publicado por el usuario `epikid`. El modelo es un encoder de texto para recuperacion de informacion que emplea interaccion tardia (late interaction) con puntuacion MaxSim: en lugar de devolver un unico vector por documento, devuelve un vector normalizado de 128 dimensiones por cada token retenido, y puntua la similitud mediante suma de max-productos escalares entre tokens de consulta y documento.

El port esta pensado para ejecutarse en Apple silicon con el framework MLX, con pesos en FP16 (988 MB, 493.859.776 parametros segun metadatos del Hub) y manteniendo en FP32 la recurrencia gated-delta y la normalizacion final. El repositorio ocupa 1,0 GB e incluye un encoder propio (`native_mlx.py`) independiente de librerias de MLX para transformers. Es relevante porque permite desplegar localmente un modelo de retrieval de calidad competitiva (nDCG@10 medio de 0,59348 sobre BEIR en MLX FP16, practicamente identico al FP32 de referencia) en un MacBook Air M1 de 16 GB, con un footprint pico de 1,59 GiB en busqueda y tiempos de carga de 1,52 s.

El modelo original ha sido desarrollado por Perplexity AI. Esta version concreta omite el codificador de vision presente en el modelo base y conserva solo la torre de texto. La licencia es MIT, tanto en el port como, por herencia del metadato del Hub, en el modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de tokens con atencion hibrida: atencion completa tipo FlashAttention-style y atencion linear con recurrencia gated-delta (requiere kernel propio); head de embeddings por token de 128 dimensiones con normalizacion final |
| Parametros totales | 493.859.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens para consultas y 4.096 tokens para documentos (truncado aplicado por el encoder) |
| Tipos de cuantizacion | FP16 para los pesos; FP32 para la recurrencia gated-delta y la normalizacion final; no se documentan otros formatos en el repositorio |
| Idiomas soportados | Multilingue (etiqueta declarada en tags); lista concreta de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, 988 MB), libreria MLX; repositorio de 1,0 GB |

## Arquitectura y entrenamiento

El encoder combina atencion completa y atencion linear con una recurrencia gated-delta, procesada en FP32 para preservar estabilidad numerica, y una normalizacion final tambien en FP32. Cada token retenido produce un vector normalizado de 128 dimensiones, y la puntuacion consulta-documento es un MaxSim exacto: para cada token de consulta se toma el maximo producto escalar contra los tokens del documento y se suman esos maximos. El encoder antepone prefijos distintos a consultas y documentos, enmascara la puntuacion aislada en los documentos y trunca a 1.024 tokens en consultas y 4.096 en documentos.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El port omite el codificador de vision del modelo base. El rendimiento del port se ha validado en un entorno con exact MaxSim sobre corpus completos de BEIR en una A100 NVIDIA, comparando los rankings con la referencia PyTorch FP32 y reportando una coincidencia del 99,7 % en el documento top-1 sobre 2.677 consultas.

## Capacidades

- Generacion de embeddings de documento y de consulta con prefijos diferenciados, orientado a recuperacion de texto (feature-extraction).
- Puntuacion por interaccion tardia con MaxSim exacto, no solo similitud coseno de un unico vector global.
- Recuperacion multilingue segun la etiqueta del modelo (lista de idiomas no disponible).
- Procesamiento de documentos de hasta 4.096 tokens y consultas de hasta 1.024 tokens.
- Ejecucion nativa en Apple silicon via MLX, con cache de 512 MiB configurable en el ejemplo del autor.
- No es un modelo generativo: no soporta generacion de texto, razonamiento, tool calling, agentes, vision ni audio en esta version (el codificador de vision esta omitido).
- No se documentan modo thinking, etiquetas think ni capacidades de function calling.

## Casos de uso

- Busqueda semantica local en Apple silicon: indexar un corpus de documentos con Qdrant Edge y consultar mediante MaxSim, aprovechando el footprint pico de 1,59 GiB en busqueda y los 126-128 ms de busqueda mediana en M1 con 16 GB.
- Recuperacion aumentada para asistentes sobre documentacion tecnica: emplear documentos de hasta 4.096 tokens y consultas de hasta 1.024 tokens para alimentar un LLM generativo con pasajes relevantes.
- Prototipado offline en portatiles Mac: validar pipelines de RAG y evaluaciones BEIR sin GPU dedicada, con carga del modelo en 1,52 s.
- Recuperacion multilingue en aplicaciones de soporte: usar la etiqueta multilingue del modelo para consultas en varios idiomas sobre una base documental unica, aunque la lista de idiomas soportados no esta documentada.
- Re-ranking ligero con late interaction: combinar una primera fase de recuperacion por embeddings y una segunda fase MaxSim sobre los candidatos top-k, dado el bajo coste de busqueda medido (128 ms de mediana para primera consulta).
- Evaluacion comparativa de backends en Mac: reproducir el protocolo del autor (256 documentos de SciFact, 100 consultas, semilla 42) para comparar MLX FP16 frente a MPS FP32 y MPS con kernels Metal personalizados.
- Aplicaciones de busqueda personal en notebooks de 16 GB: mantener en memoria pesos FP16 de 988 MB y un cache MLX de 512 MiB, dentro del presupuesto de memoria de un MacBook Air M1 16 GB.

## Benchmarks y rendimiento

Resultados de retrieval (nDCG@10) exact MaxSim sobre corpus completos de BEIR en NVIDIA A100, comparando PyTorch FP32, PyTorch FP16 y MLX FP16:

| Dataset | Consultas | PyTorch FP32 | PyTorch FP16 | MLX FP16 |
|:--|--:|--:|--:|--:|
| SciFact | 300 | 0,78129 | 0,78246 | 0,78129 |
| NFCorpus | 323 | 0,40909 | 0,40867 | 0,40896 |
| ArguAna | 1.406 | 0,65915 | 0,65933 | 0,65915 |
| FiQA | 648 | 0,52449 | 0,52430 | 0,52451 |
| Media | 2.677 | 0,59350 | 0,59369 | 0,59348 |

Coincidencia del documento top-1 de MLX frente a PyTorch FP32: 99,7 % (2.669 de 2.677 consultas).

Tiempos en M1 MacBook Air (16 GB), 256 documentos y 100 consultas muestreadas de SciFact, semilla 42, una entrada cada vez:

| Backend | Carga | Indexacion | Busqueda mediana (primera / repetida) | Footprint pico (index / search) | Top1 / top5 ordenado |
|:--|--:|--:|--:|--:|--:|
| MLX FP16 | 1,52 s | 51,0 s | 128 / 126 ms | 2,54 / 1,59 GiB | 100 / 97 |
| MPS FP32 | 7,27 s | 814,5 s | 200 / 199 ms | 15,62 / 16,62 GiB | 100 / 100 |
| MPS FP32 + Metal personalizado | 7,33 s | 218,9 s | 151 / 144 ms | 8,96 / 9,45 GiB | 100 / 100 |
| MPS FP16 | 3,56 s | 858,1 s | 244 / 259 ms | 14,60 / 15,60 GiB | 97 / 61 |
| MPS FP16 + Metal personalizado | 3,48 s | 251,4 s | 211 / 203 ms | 7,97 / 8,48 GiB | 94 / 56 |

Notas del autor: la ultima columna cuenta consultas que coinciden con el ranking de referencia MPS FP32 de 100; los kernels Metal personalizados aplican softmax online estilo FlashAttention y un kernel fusionado gated-delta; MPS estandar uso PyTorch 2.6.0 con swapping intenso y los kernels personalizados usaron PyTorch 2.9.1, por lo que las diferencias de tiempo reflejan tanto runtime como kernels. La memoria es footprint del proceso en macOS muestreado cada 20 ms; MLX uso limite de cache de 512 MiB. En ArguAna se excluyeron auto-matches y se retuvieron cinco juicios para documentos ausentes; la ejecucion MLX se reanudo desde vectores guardados tras un fallo en entradas largas de FiQA, con los ultimos 38 documentos codificados uno a uno.

## Requisitos de hardware

- Pesos FP16 de 988 MB (repositorio de 1,0 GB): cabe en Macs Apple silicon con 16 GB sin cuantizacion adicional.
- En M1 MacBook Air de 16 GB: footprint pico de 2,54 GiB durante indexacion y 1,59 GiB durante busqueda, con cache MLX de 512 MiB.
- Entorno de referencia: GPU NVIDIA A100 para las evaluaciones BEIR exact MaxSim.
- Opcion MPS con kernels Metal personalizados: footprint pico de 8,96 GiB (indexacion) y 9,45 GiB (busqueda) en FP32; en FP16 estandar MPS alcanzo 14,60 / 15,60 GiB con swapping intenso.
- El port esta limitado a Apple silicon (MLX); no se documenta soporte para GPU NVIDIA, AMD ni CPU generica en esta informacion.
- Despliegue: repositorio local con `python -m pip install -r requirements.txt` y `native_mlx.py`, con `mx.set_cache_limit(512 * 1024**2)` en el ejemplo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput no disponible; latencia de busqueda mediana medida: 128 ms primera consulta y 126 ms repetida en M1.
- Recomendacion del autor: usar lotes pequenos para documentos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio BEIR | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|
| epikid/pplx-embed-v2-late-0.6b-mlx | 493.859.776 (FP16) | 1.024 consulta / 4.096 documento | 0,59348 (MLX FP16) | MIT | Hugging Face, port no oficial MLX |
| perplexity-ai/pplx-embed-v2-late-0.6b | no disponible | no disponible (el port trunca a 1.024/4.096) | 0,59350 (PyTorch FP32, referencia en el port) | MIT (segun metadatos del Hub del port) | Hugging Face, modelo base oficial |
| Otras alternativas de retrieval de ~0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye comparativas frente a otros modelos de retrieval de la misma categoria, por lo que no se pueden listar alternativas con datos verificables.

## Limitaciones y advertencias

- Port no oficial: no esta mantenido ni respaldado por Perplexity AI; los pesos y el tokenizador provienen del modelo base, pero el encoder MLX es una implementacion independiente del autor del port.
- El codificador de vision del modelo base esta omitido: el modelo solo maneja texto en esta version.
- Ventana limitada: las consultas se truncan a 1.024 tokens y los documentos a 4.096; informacion relevante fuera de esos limites se pierde.
- Dependencia de Apple silicon y MLX: no se documentan alternativas de despliegue en GPU NVIDIA, CPU ni servidores Linux en esta informacion.
- Rendimiento validado principalmente en corpus BEIR; el autor advierte de un fallo en entradas largas de FiQA que requirio reanudacion con vectores guardados y codificacion individual de los ultimos 38 documentos, lo que sugiere problemas de memoria o estabilidad con documentos largos.
- En MPS FP16 los rankings divergen de la referencia FP32 (61 de 100 en top-5 ordenado), por lo que FP16 fuera de MLX puede degradar el orden de resultados.
- En el test local de 100 consultas, MLX FP16 coincide en top-5 ordenado en 97 de 100 casos frente a MPS FP32; el reordenamiento fino puede diferir.
- Riesgo de alucinacion no aplicable a un encoder de retrieval, pero las recuperaciones erróneas si afectan a sistemas RAG aguas abajo; no se documentan datos sobre sesgos.
- La lista de idiomas soportados no esta disponible; la etiqueta multilingue no esta respaldada por evaluaciones en idiomas distintos del ingles en la informacion proporcionada.
- Detalles de licencia: MIT segun el metadato del Hub del port; la licencia del modelo base debe verificarse en su propia model card (no presente en la informacion suministrada).
- Ambiguedad del metadato de parametros: 493.859.776 parametros de pesos completos en el Hub frente a la denominacion 0.6B del nombre y a los 988 MB de pesos FP16; el conteo de parametros no coincide exactamente con 0,6B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epikid/pplx-embed-v2-late-0.6b-mlx
- Modelo base en Hugging Face: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Revision del modelo base citada en la model card: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b/tree/7bba8e7cf2075dec747fa8557f41eb90e70361ed
- Model card del modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Archivo del encoder en el repositorio: native_mlx.py (no se proporciona URL directa, localizable en el repositorio)
- Archivo UPSTREAM_MODEL_CARD.md con la cita del modelo base: UPSTREAM_MODEL_CARD.md (no se proporciona URL directa, localizable en el repositorio)
