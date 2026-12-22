# BH-Language-AI/bs-chat-2.4b-rag-v1

## Resumen

`bs-chat-2.4b-rag-v1` es un modelo de lenguaje de 2,4 mil millones de parametros desarrollado por BH-Language-AI, entrenado desde cero para las lenguas bosnia, croata y serbia (BCS). Se trata de un ajuste fino (SFT) del modelo base `bs-chat-2.4b-v1` especializado como lector extractivo de RAG (Retrieval-Augmented Generation): responde unicamente a partir del texto suministrado en el prompt, adjunta la cita exacta del fragmento utilizado y se abstiene de responder cuando la respuesta no aparece en el contexto.

La relevancia del modelo radica en su enfoque para un nicho poco cubierto: la generacion aumentada por recuperacion en lenguas del espacio BCS, con un comportamiento de citacion y abstencion explicitamente entrenado. Frente a la linea base sin ajuste RAG (0,4 % de acierto conjunto en el benchmark interno sealed250), el modelo alcanza un 81,2 % de acierto conjunto respuesta+cita. Su contexto es de 1024 tokens, lo que limita su uso a fragmentos cortos y obliga a un recuperador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (clase personalizada `BsLlmForCausalLM`), 34 capas, hidden size 2304 |
| Parametros totales | 2.316.987.648 (2,41B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Bosnia (bs), croata (hr), serbio (sr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bf16, ~4,8 GB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 34 capas con dimension oculta de 2304 y ventana de contexto de 1024 tokens, con tokenizador propio `bs-65k` y vocabulario de 65.536 entradas. Se inicializa desde la serie SFT `bs-chat-2.4b` (`sft_chat_2p4b_v2/final.pt`) y se ajusta mediante SFT supervisado durante 1.200 pasos (batch 2, acumulacion 2, 8 GCD, secuencia 1024, bf16) sobre LUMI MI250X con PyTorch/FSDP/PEFT. No se incluye DPO en esta version, ya que no mejoro la tasa de abstencion (67,5 % en dev, 25/80 rechazos).

Los datos de entrenamiento son 29.000 filas del mix DocQA-BHS: 20.000 ejemplos respondibles (pregunta, respuesta literal y cita del fragmento), 5.000 no respondibles (salida exacta `Nema odgovora u tekstu.`) y 4.000 de replay de chat con grounding. El texto fuente proviene de 570.950 fragmentos limpios de Wikipedia en bosnio y croata (CC-BY-SA-4.0); las respuestas son subcadenas literales del texto suministrado, generadas programaticamente. Los documentos de dev y sealed se reservaron por hash, con 0 solapamiento verificado.

## Capacidades

- Generacion de texto en bosnio, croata y serbio con formato de prompt especifico (`Korisnik:` / `ID:` / `Pitanje:` / `Tekst:` / `Asistente:`).
- QA extractivo con grounding: la respuesta debe ser una subcadena literal del texto proporcionado.
- Citacion exacta del fragmento mediante el identificador `[<chunk_id>]`.
- Abstencion explicita: cuando la respuesta no esta en el texto, emite literalmente `Nema odgovora u tekstu.` sin cita.
- Seguimiento de instrucciones de formato estricto aprendido durante el SFT.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni sintesis de informacion entre fragmentos.
- No dispone de modo de pensamiento (etiquetas think), vision ni audio.
- No tiene conocimiento general de dominio cerrado (closed-book); su uso esta restringido al contexto suministrado.

## Casos de uso

- Atencion al ciudadano sobre documentacion oficial en BCS: el modelo responde a consultas extrayendo la frase literal del fragmento normativo recuperado y adjunta la cita `[ID]`, lo que permite auditar la respuesta contra la fuente. Es adecuado porque el corpus administrativo en bosnio, croata y serbio suele requerir citas verificables.
- Buscadores corporativos con respuestas citadas: integrado detras de un recuperador hibrido (BM25 + vectorial, por ejemplo Qdrant), el modelo convierte los 1-3 fragmentos recuperados en una respuesta con referencia exacta. La ventana de 1024 tokens obliga a mantener `Tekst` en torno a 650 tokens.
- Verificacion de cumplimiento normativo en documentos legales: para consultas sobre clausulas concretas de contratos o reglamentos en BCS, el modelo extrae la clausula y la cita; si la clausula no esta en el fragmento, se abstiene y senala que hace falta recuperar mas contexto.
- Asistentes de soporte tecnico sobre manuales internos: el modelo responde preguntas frecuentes extrayendo el parrafo exacto del manual y devolviendo su identificador, lo que reduce el riesgo de respuestas inventadas frente a un chat generativo generalista.
- Pipelines de evaluacion de calidad de corpus: dado que la salida es una subcadena literal y una cita comprobable, el modelo sirve para anotar pares pregunta-respuesta sobre Wikipedia en BCS y verificar automaticamente que la respuesta aparece en el texto fuente.
- Enrutamiento con puerta de abstención: la salida `Nema odgovora u tekstu.` puede usarse como senal para derivar la consulta a un re-ranking adicional o a un humano. La tasa de abstencion no esta calibrada (31 % de falsos rechazos en dev), por lo que conviene colocar un verificador determinista de puntuacion de rerank o de cita delante o detras del modelo.
- Prototipado de RAG en lenguas minoritarias: al ser un modelo de 2,4B entrenado desde cero en BCS, permite experimentar con grounding y citacion en un entorno de recursos limitados sin depender de modelos multilingues grandes.

## Benchmarks y rendimiento

Resultados en DocQA-BHS (benchmark interno del autor), decodificacion greedy con `max_new=128`. La puntuacion conjunta exige que la cadena de respuesta aparezca en la salida y que `[chunk_id]` sea exacto en los casos respondibles; en los no respondibles exige `Nema odgovora u tekstu.` sin `[ID]`.

| Conjunto | Items | Acierto conjunto respuesta+cita | Respuesta correcta | Cita correcta | Abstencion correcta (no respondibles) |
|---|---:|---:|---:|---:|---:|
| dev200 | 200 (120 resp. + 80 no resp.) | 67,0 % (109/110/119) | 110/120 | 119/120 | 25/80 (31,3 %) |
| sealed250 | 250 (150 resp. + 100 no resp.) | 81,2 % (118/119/144) | 119/150 | 144/150 (96,0 %) | 85/100 (85,0 %) |
| Baseline (mismo base sin SFT RAG, sealed250) | 250 | 0,4 % | 41/150 | 0/150 | 1/100 |

Advertencia del autor: sealed250 es un benchmark interno, no una clasificacion de terceros, y n=250 implica una incertidumbre de aproximadamente ±5 puntos porcentuales. Existe una version posterior, `bs-chat-2.4b-rag-v3`, con dev 76,5 %, sealed 81,6 % y abstencion 91/100, que no forma parte de esta release.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,8 GB de pesos mas memoria de activaciones y cache KV para 1024 tokens; en la practica, entre 6 y 8 GB en bf16.
- En cuantizacion de 8 bits: alrededor de 2,5-3 GB; en 4 bits, alrededor de 1,5-2 GB (no se publican pesos cuantizados oficiales; habria que generarlos).
- GPU recomendadas: cabe en GPU de consumo como RTX 4090, RTX 3090, RTX 4080 o incluso RTX 3060 de 12 GB en bf16; en entornos de servidor, A100, H100 o MI250X son sobredimensionadas para este tamano.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map="auto"` es la via documentada. No se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI; al usar una clase personalizada (`modeling_bs.py` / `modeling_bs_llm.py`) la compatibilidad con esos motores no esta garantizada y requeriria conversion a GGUF o registro de la arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento: LUMI MI250X, 8 GCD por nodo, solo particiones GPU.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la informacion disponible. La unica referencia interna es el modelo base `BH-Language-AI/bs-chat-2.4b-v1` (misma arquitectura, 2,41B, contexto 1024), sobre el que se aplica este ajuste RAG, y la version posterior `bs-chat-2.4b-rag-v3` del mismo autor.

| Modelo | Parametros | Contexto | Acierto conjunto (sealed250) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| bs-chat-2.4b-rag-v1 | 2,41B | 1024 | 81,2 % | CC-BY-SA-4.0 | Hugging Face |
| bs-chat-2.4b-v1 (base sin RAG) | 2,41B | 1024 | 0,4 % | CC-BY-SA-4.0 | Hugging Face |
| bs-chat-2.4b-rag-v3 | 2,41B | no disponible | 81,6 % (segun el autor) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Extraccion pura: las respuestas son subcadenas literales del texto; no hay sintesis ni razonamiento multi-paso entre fragmentos.
- Un solo fragmento y limite de 1024 tokens: requiere un recuperador externo (Qdrant, BM25 hibrido) y chunking pequeno-a-grande; el modelo nunca ve el resto del corpus. Se recomienda mantener `Tekst` en 650 tokens o menos y recuperar 1-3 fragmentos.
- Abstencion no calibrada: 31 % de falsos rechazos en dev frente a 85 % de abstencion correcta en sealed. Conviene intercalar un verificador determinista de puntuacion de rerank o de cita antes o despues del modelo.
- Sin chat general ni conocimiento de dominio cerrado: fuera de alcance; para eso debe usarse un modelo de chat general.
- Benchmark interno: DocQA-BHS es del propio autor, no una clasificacion de terceros; sealed250 (n=250) tiene ±5 puntos porcentuales de incertidumbre y sesgo de seleccion.
- Licencia CC-BY-SA-4.0: obliga a atribucion y a compartir bajo la misma licencia las obras derivadas; el corpus de Wikipedia en bosnio y croata tambien es CC-BY-SA-4.0.
- Codigo personalizado: la carga exige `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar `modeling_bs.py` y `modeling_bs_llm.py` antes de usarlo en produccion.
- Cobertura linguistica limitada a bs, hr y sr; el comportamiento fuera de estas lenguas no esta documentado.
- Riesgo de alucinacion: reducido por diseno en la tarea de grounding, pero no eliminado; el propio autor recomienda verificacion determinista de la cita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-2.4b-rag-v1
- Modelo base: https://huggingface.co/BH-Language-AI/bs-chat-2.4b-v1
- Version posterior: https://huggingface.co/BH-Language-AI/bs-chat-2.4b-rag-v3
- Ficheros de evidencia citados en la model card: `eval/eval_docqa_2p4b_rag_v1_dev.json`, `eval/eval_docqa_2p4b_rag_v1_sealed.json`, `eval/eval_docqa_2p4b_rag_v3_dev.json` (dentro del repositorio del modelo)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
