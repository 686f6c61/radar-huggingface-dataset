# mradermacher/samantha-yi-34b-GGUF

## Resumen

Samantha-yi-34b-GGUF es la distribucion en formato GGUF del modelo Samantha-yi-34b, un fine-tuning conversacional desarrollado por QuixiAI sobre la base de Yi-34B de 01.AI. Esta version concreta la publica mradermacher, un conocido cuantizador de la comunidad que genera versiones optimizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo resuelve el problema de ejecutar un LLM de 34.000 millones de parametros en hardware de consumo o en entornos sin GPU dedicada de gama alta, ofreciendo un abanico de cuantizaciones desde Q2_K (12,9 GB) hasta Q8_0 (36,6 GB).

La arquitectura subyacente es un transformer decoder-only denso de 34.388.917.248 parametros, heredado de Yi-34B, con un contexto nativo de 200.000 tokens (aunque esta ficha solo documenta lo que consta en la informacion disponible). El modelo esta orientado a conversacion en ingles y se distribuye bajo la licencia Yi, que impone restricciones de uso comercial distintas de las de Apache 2.0.

La relevancia actual de esta ficha radica en que permite desplegar un modelo de 34B con calidad conversacional en estaciones de trabajo con 24 GB de VRAM o incluso en CPU con suficiente RAM, usando cuantizaciones Q4_K_M o Q5_K_M. Es una opcion practica para prototipado, investigacion y despliegues on-premise donde no se quiere depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Yi-34B) |
| Parametros totales | 34.388.917.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | yi-license (la model card declara apache-2.0 en el frontmatter, pero la licencia real indicada es yi-license) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base QuixiAI/samantha-yi-34b es un fine-tuning de Yi-34B, un transformer decoder-only denso de 34.000 millones de parametros desarrollado por 01.AI. Yi-34B se entreno sobre un corpus multilingue (predominantemente ingles y chino) y emplea atencion estandar con RoPE. La model card de esta distribucion GGUF no detalla la composicion del dataset de fine-tuning de Samantha ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica de esta publicacion concreta no esta en la arquitectura, sino en la cuantizacion: mradermacher genera cuantizaciones estaticas (Q2_K a Q8_0) y, por separado, cuantizaciones ponderadas con imatrix en el repositorio samantha-yi-34b-i1-GGUF, que suelen ofrecer mejor calidad por bit que las estaticas equivalentes. El proceso de conversion parte de los pesos en safetensors del modelo base y los transforma a GGUF mediante herramientas de llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en dialogos multi-turno.
- Razonamiento general y respuesta a instrucciones, heredado de las capacidades de Yi-34B.
- Generacion de codigo basica (no es un modelo especializado en codigo).
- Capacidades matematicas limitadas, sin modo de razonamiento explicito documentado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles segun la model card (aunque Yi-34B base soporta chino e ingles, esta variante declara unicamente en).
- Capacidad especial: ninguna documentada (sin vision, audio ni modo thinking).

## Casos de uso

- Prototipado de asistentes conversacionales en local: con la cuantizacion Q4_K_M (20,8 GB) el modelo cabe en una GPU de 24 GB y permite iterar sobre prompts y flujos de dialogo sin coste de API.
- Despliegue on-premise para entornos con requisitos de privacidad: al ejecutarse con llama.cpp sobre CPU o GPU local, los datos no salen de la infraestructura, lo que encaja en sectores regulados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad conversacional con un mismo modelo.
- Generacion de texto asistida en estaciones de trabajo sin GPU dedicada: la variante Q2_K (12,9 GB) o Q3_K_S (15,1 GB) puede ejecutarse en CPU con 16-32 GB de RAM, util para pruebas de integracion.
- Base para fine-tuning posterior: al ser un modelo de 34B con licencia Yi, sirve como punto de partida para adaptaciones de dominio en ingles antes de cuantizar de nuevo.
- Chatbot de documentacion tecnica en ingles: con contexto suficiente (segun la version de Yi subyacente) puede ingerir manuales y responder preguntas, aunque la longitud de contexto de esta variante no esta documentada.
- Educacion e investigacion: permite a estudiantes e investigadores experimentar con un modelo de 34B en hardware asequible, comparando calidad entre cuantizaciones Q4, Q5 y Q8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): Q2_K ~13-14 GB; Q4_K_M ~21-23 GB; Q5_K_M ~25-27 GB; Q8_0 ~37-40 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con contexto moderado; A100 40 GB o H100 para Q6_K y Q8_0 con contexto largo; RTX 3090 (24 GB) equivalente a la 4090 en VRAM.
- Cabe en consumer GPU: si, en RTX 3090/4090 con cuantizaciones Q4_K_M o inferiores. Q5_K_M puede requerir offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server. vLLM y TGI no soportan GGUF de forma nativa para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| samantha-yi-34b-GGUF (este) | 34,4 B | no disponible | yi-license | GGUF | Fine-tuning conversacional en ingles |
| Yi-34B (base) | 34 B | 200 K (segun documentacion de 01.AI) | yi-license | safetensors | Modelo base sin fine-tuning conversacional |
| Llama 3.1 8B Instruct | 8 B | 128 K | Llama 3.1 Community License | safetensors, GGUF | Menor tamano, mas facil de desplegar, multilingue |
| Mistral 7B Instruct | 7 B | 32 K | Apache 2.0 | safetensors, GGUF | Mucho menor, licencia permisiva, calidad inferior en tareas complejas |

La comparativa con Llama 3.1 8B y Mistral 7B es orientativa: son alternativas mas pequenas y con licencias mas permisivas, pero con menor capacidad bruta. Frente a Yi-34B base, la diferencia principal es el fine-tuning conversacional y el formato GGUF listo para llama.cpp.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Yi-34B, hereda los sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier LLM de esta generacion; no hay evaluaciones publicadas de fidelidad para esta variante.
- Limitacion de idioma: la model card declara unicamente ingles, aunque el modelo base Yi-34B soporta chino; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no documentada en esta publicacion; conviene verificar la configuracion de llama.cpp antes de asumir contextos largos.
- Restricciones de licencia: la licencia real es yi-license, no Apache 2.0, pese a lo que indica el frontmatter de la model card. El uso comercial esta sujeto a los terminos de la licencia Yi, que pueden requerir autorizacion para ciertos usos.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior, o bien las variantes imatrix del repositorio i1-GGUF.
- Repositorio de gran tamano: 234,3 GB en total, lo que implica descargar solo la variante necesaria y no el repositorio completo.
- Sin soporte de tool calling ni agentes documentado: no apto para pipelines que dependan de function calling sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/samantha-yi-34b-GGUF
- Modelo base: https://huggingface.co/QuixiAI/samantha-yi-34b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/samantha-yi-34b-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#samantha-yi-34b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
