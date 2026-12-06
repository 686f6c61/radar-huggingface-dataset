# mangaba-ai/Mangaba-Financeiro-8B

## Resumen

Mangaba Financeiro 8B es un adaptador LoRA sobre el modelo base Qwen3-8B desarrollado por Mangaba AI, un proyecto brasileño en fase de constitucion liderado por Dheiver Santos. El modelo esta especializado en regulacion financiera brasileña: responde preguntas sobre el Sistema Financeiro Nacional, arreglos de pago, secreto bancario, prevencion de lavado de dinero (PLD/FT) y cambio, citando el articulo y la norma exactos. No es un modelo de conocimiento cerrado, sino un componente de un pipeline RAG: se apoya en fragmentos de texto normativo recuperados de una base de busqueda propia.

El adaptador se entrena sobre el texto vigente de cinco normas brasileñas (Lei 4.595/1964, Lei 12.865/2013, LC 105/2001, Lei 9.613/1998 y Lei 14.286/2021) recolectadas del portal Planalto el 19 de octubre de 2026. La innovacion principal es la segunda etapa de entrenamiento, en la que se enseña al modelo a responder a partir de fragmentos recuperados y a citar la etiqueta exacta del articulo, incluso cuando se mezclan fragmentos parecidos pero incorrectos. Segun la evaluacion del autor, el adaptador eleva la tasa de respuesta correcta del 67% (Qwen3-8B con busqueda) al 82%, y la de respuesta correcta con articulo exacto del 55% al 78%.

El modelo tiene 8.000 millones de parametros (heredados del Qwen3-8B base), responde en portugues de Brasil y se distribuye con licencia Apache-2.0, aunque el acceso a los archivos esta controlado por un formulario de registro (gated). El repositorio ocupa 0,4 GB, coherente con un adaptador LoRA y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-8B base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | portugues (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |
| Rango y alpha del LoRA | r=32, alpha=64, aplicado a todas las proyecciones lineales |
| Modelo base | Qwen/Qwen3-8B |
| Tamano del repositorio | 0,4 GB |
| Acceso | controlado mediante formulario (gated) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones lineales del Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento se realizo en dos etapas sobre dos GPUs NVIDIA L40S en servidores de Mangaba AI en Brasil. La etapa 1 consistio en 3 epocas con pares pregunta-respuesta generados por articulo y con recuperacion del texto de cada articulo por su numero. La etapa 2 consistio en 1 epoca en la que la pregunta se acompaña de fragmentos recuperados, incluyendo deliberadamente fragmentos parecidos pero incorrectos junto al dispositivo correcto, para enseñar al modelo a responder exclusivamente a partir de los fragmentos y a citar la etiqueta exacta del articulo.

La base de conocimiento cubre el texto vigente de cinco normas: Lei 4.595/1964 (Sistema Financeiro Nacional), Lei 12.865/2013 (arreglos de pago), LC 105/2001 (secreto bancario), Lei 9.613/1998 (lavado de dinero) y Lei 14.286/2021 (cambio). El pipeline de recuperacion utiliza los modelos bge-m3 (embeddings) y bge-reranker-v2-m3 (reranking) de BAAI, con el corpus y los embeddings almacenados en `busca/corpus/` del repositorio. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil, orientada a consultas sobre regulacion financiera.
- Respuesta fundamentada en fragmentos recuperados (RAG): sintetiza la respuesta a partir del contexto proporcionado y cita el articulo y la norma.
- Citacion precisa de etiquetas de articulo y norma (92% de acierto en articulo, 95% en norma segun la evaluacion del autor).
- Manejo de fragmentos distractores: entrenado para ignorar fragmentos parecidos pero incorrectos mezclados con el dispositivo correcto.
- Cobertura de cinco normas concretas del derecho financiero brasileño (SFN, arreglos de pago, secreto bancario, PLD/FT y cambio).
- Modo de pensamiento desactivado por recomendacion del autor (`enable_thinking: false` en el chat template).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del portugues.

## Casos de uso

- Atencion al cliente en banca y fintechs: el modelo responde consultas de usuarios sobre obligaciones regulatorias, limites de cambio o requisitos de PLD/FT, citando la norma aplicable para que el agente humano pueda verificar la respuesta.
- Compliance interno: un analista consulta el articulado vigente sobre secreto bancario o comunicacion de operaciones sospechosas y obtiene la referencia exacta (ley y articulo) que necesita para documentar una decision.
- Asistentes RAG para equipos juridicos: integrado en un pipeline de recuperacion con bge-m3 y bge-reranker-v2-m3, el modelo genera borradores de respuesta fundamentados en el texto normativo recuperado, reduciendo el tiempo de busqueda manual.
- Formacion y onboarding: explicacion de conceptos del Sistema Financeiro Nacional y de arreglos de pago a nuevos empleados, con respuestas trazables a la norma de origen.
- Soporte a mesas de cambio: consultas sobre la Lei 14.286/2021 y requisitos operativos de operaciones de cambio, con citacion del articulo correspondiente.
- Generacion de resumenes regulatorios: a partir de fragmentos recuperados de una norma, el modelo produce sintesis con referencias verificables para informes internos o circulares.
- Verificacion de citas: dado un fragmento normativo, el modelo puede contrastar si la etiqueta de articulo propuesta por un documento es correcta, gracias al entrenamiento especifico en citacion exacta.

## Benchmarks y rendimiento

Evaluacion del autor sobre 60 preguntas fuera del conjunto de entrenamiento, con Mangaba Titan 122B como juez:

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Financeiro 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 67% | 82% |
| Correcta y con el articulo exacto | 0% | 55% | 78% |
| Cita el articulo correcto | 15% | 93% | 92% |
| Cita la norma correcta | 47% | 95% | 95% |
| Nota media de contenido (1-5) | 1,03 | 4,10 | 4,30 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; el modelo base Qwen3-8B debe cargarse aparte y es el que determina los requisitos de memoria.
- VRAM estimada para el modelo base en BF16: aproximadamente 16 GB de pesos, mas overhead de KV cache (dependiente de la longitud de contexto configurada).
- VRAM estimada con cuantizacion de 8 bits: alrededor de 8-9 GB; con cuantizacion de 4 bits: alrededor de 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: NVIDIA L40S (configuracion usada en el entrenamiento), A100, H100 para despliegue en produccion con contexto largo; RTX 4090 (24 GB) suficiente para BF16 en inferencia con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en BF16 y en tarjetas de 8 GB con cuantizacion de 4 bits.
- Despliegue recomendado por el autor: vLLM con soporte LoRA, mediante `vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules financeiro=mangaba-ai/Mangaba-Financeiro-8B`, con `chat_template_kwargs={"enable_thinking": false}`.
- Alternativas de despliegue no documentadas por el autor (llama.cpp, Ollama, TGI): requeririan fusionar el adaptador con el modelo base o usar soporte LoRA especifico de cada runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Mangaba Financeiro 8B | 8.000 M (LoRA sobre Qwen3-8B) | no disponible | Regulacion financiera brasileña + RAG | Apache-2.0 | Gated (formulario) |
| Qwen3-8B (base) | 8.000 M | no disponible | Proposito general, multilingue | Apache-2.0 | Abierto |
| Mangaba Titan 122B | 122.000 M (segun el autor) | no disponible | Juez de evaluacion en la propia ficha | no disponible | no disponible |
| bge-m3 (componente de recuperacion) | no disponible | no disponible | Embeddings multilingues para RAG | no disponible | Abierto |

La comparacion mas directa es con el Qwen3-8B base: el adaptador mejora la respuesta correcta del 67% al 82% y la respuesta correcta con articulo exacto del 55% al 78% cuando ambos operan con busqueda, segun la evaluacion del autor. No se dispone de comparaciones con otros modelos especializados en regulacion financiera brasileña.

## Limitaciones y advertencias

- Dependencia critica del contexto recuperado: sin el fragmento correcto en la busqueda, la calidad cae drasticamente, segun reconoce el propio autor.
- Cobertura limitada: solo cubre cinco normas; las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- No sustituye el parecer de un profesional: el autor lo indica explicitamente y el formulario de acceso exige aceptarlo.
- Riesgo de alucinacion: aunque el entrenamiento en citacion reduce errores, el modelo puede generar referencias plausibles pero incorrectas si el contexto recuperado es ambiguo o incompleto.
- Idioma unico: responde en portugues de Brasil; no se documenta soporte de otros idiomas.
- Acceso restringido: los pesos estan sujetos a aprobacion manual por parte de Mangaba AI, lo que limita la reproducibilidad y la auditoria independiente.
- Evaluacion limitada: los benchmarks proceden del propio autor, con 60 preguntas y un juez tambien propiedad del autor (Mangaba Titan 122B); no hay validacion externa.
- Situacion legal del proyecto: Mangaba AI esta en constitucion y la titularidad de la propiedad intelectual figura a nombre del fundador hasta la apertura del CNPJ, lo que puede afectar a la seguridad juridica de un uso comercial.
- Licencia: el adaptador se declara Apache-2.0, pero la ficha incluye una clausula de propiedad intelectual sobre el ajuste y los pesos resultantes; conviene revisar la compatibilidad antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Financeiro-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
- Lei 4.595/1964 (Planalto): https://www.planalto.gov.br/ccivil_03/leis/l4595.htm
- Lei 12.865/2013 (Planalto): https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12865.htm
- LC 105/2001 (Planalto): https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp105.htm
- Lei 9.613/1998 (Planalto): https://www.planalto.gov.br/ccivil_03/leis/l9613.htm
- Lei 14.286/2021 (Planalto): https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14286.htm
- bge-m3 (BAAI): https://huggingface.co/BAAI/bge-m3
- bge-reranker-v2-m3 (BAAI): https://huggingface.co/BAAI/bge-reranker-v2-m3
