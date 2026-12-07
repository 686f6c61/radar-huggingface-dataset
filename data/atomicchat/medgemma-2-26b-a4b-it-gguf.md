# AtomicChat/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google especializado en dominios sanitarios, publicado bajo los terminos Health AI Developer Foundations (HAI-DEF). El modelo base combina un transformer con arquitectura de mezcla de expertos (MoE) de 25.233 millones de parametros totales, de los cuales solo una fraccion se activa por token (designacion A4B, aproximadamente 4.000 millones de parametros activos). Procesa entradas de imagen y texto (pipeline image-text-to-text) y esta afinado para instrucciones, lo que lo hace util en tareas de interpretacion de imagenes medicas, transcripcion de informes y respuesta a preguntas clinicas.

La ficha que nos ocupa, AtomicChat/medgemma-2-26B-A4B-it-GGUF, no es el modelo original sino una cuantizacion mixta en formato GGUF producida por AtomicChat. Empaqueta los pesos en variantes de baja precision (Q4_K_M entre otras) junto con un proyector visual BF16 separado, pensadas para inferencia local con llama.cpp. El repositorio ocupa 16,5 GB y acumula unas 2.277 descargas en el momento de redactar esta ficha.

Su relevancia actual radica en que permite ejecutar un modelo medico multimodal de ~25B parametros en una unica GPU profesional (RTX A6000, por ejemplo) con un pico de VRAM de 14,66 GiB usando 27 capas en GPU y contexto de 4.096 tokens, o 16,33 GiB con todas las capas en GPU. Esto rebaja sustancialmente la barrera de hardware frente a la inferencia en BF16 y facilita prototipado y evaluacion local, aunque la licencia HAI-DEF impone restricciones de uso que deben revisarse antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | Aproximadamente 4B (designacion A4B; cifra exacta no disponible) |
| Longitud de contexto | 4.096 tokens en la configuracion de referencia de llama.cpp (maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M (AD-Q4_K_M); atencion y proyecciones shared feed-forward en Q8; embedding tied en Q6_K; expert gate/up en Q4_K; expert down en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms) |
| Formato de pesos | GGUF (modelo principal) + proyector visual BF16 GGUF separado |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: de los 25,2B parametros totales solo se activa un subconjunto por token (denominacion A4B, en torno a 4B activos). Incluye un codificador visual que se conecta al modelo de lenguaje mediante un proyector multimodal, empaquetado aqui como archivo mmproj independiente en BF16. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card original de Google, no incluida en la informacion disponible.

La innovacion tecnica de esta ficha reside en el proceso de cuantizacion. AtomicChat aplico calibracion con 592 ventanas de 512 tokens extraidas de PubMedQA, un corpus mixto y prompts de vocabulario especifico, excluyendo el material etiquetado de PubMedQA del split de calibracion medica. Cubrieron 3.836 de las 3.840 combinaciones capa/experto; las cuatro restantes usaron pesos de importancia uniformes. La cuantizacion es mixta: mantiene atencion y proyecciones shared feed-forward en Q8 y el embedding tied en Q6_K para preservar fidelidad, mientras comprime los expertos a Q4_K y Q4_0. El proyector visual es el archivo BF16 sin modificar de la revision de ggml-org.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno con etiquetas de rol de chat.
- Procesamiento de imagenes medicas y texto combinados (image-text-to-text), incluyendo transcripcion de informes de laboratorio y lectura de campos estructurados.
- Razonamiento clinico y respuesta a preguntas sobre literatura biomedica (el calibrado uso PubMedQA como referencia).
- Comprension de vocabulario medico especializado, reforzada por los prompts de calibracion especificos del dominio.
- Soporte de plantillas de chat via `--jinja` en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y razonamiento agente multi-paso: no documentados en la informacion disponible.

## Casos de uso

- Transcripcion estructurada de informes de laboratorio: el modelo reproduce nombres y valores de campos a partir de texto o imagen; en la prueba sintetica de ocho campos del autor, tanto BF16 como las cuantizaciones recuperaron los ocho nombres y valores, aunque envolvieron la respuesta en un bloque Markdown que rompio el parseo JSON directo, por lo que conviene postprocesar la salida.
- Asistencia a la lectura de imagenes medicas en entornos de investigacion: con el proyector BF16 cargado, el modelo acepta pares imagen-texto y puede generar descripciones o extraer hallazgos; adecuado para prototipos y evaluacion, no para diagnostico clinico.
- Respuesta a preguntas sobre literatura biomedica: su calibracion con PubMedQA y su naturaleza instructiva lo orientan a tareas de QA sobre articulos y guias, con contexto de hasta 4.096 tokens.
- Prototipado local en una unica GPU profesional: con 14,66 GiB de pico en RTX A6000 (27 capas, 4.096 tokens) o 16,33 GiB con todas las capas, permite iterar sin infraestructura en la nube.
- Extraccion de informacion de documentos clinicos escaneados: la combinacion de vision y texto facilita convertir formularios o informes en campos estructurados para pipelines de datos, siempre con validacion humana.
- Evaluacion comparativa de cuantizaciones: util para equipos que quieran medir fidelidad frente a BF16 (KL y acuerdo de siguiente token) antes de fijar una variante en produccion.
- Generacion de resumenes de historiales: con contexto de 4.096 tokens puede condensar notas clinicas de extension moderada, aunque para historiales largos habria que trocear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card aporta metricas de inferencia y fidelidad de cuantizacion:

| Metrica | AtomicChat AD-Q4_K_M | Unsloth UD-Q4_K_XL |
|---|---:|---:|
| Tamano en disco (GiB) | 14,21 | 15,84 |
| Pico de VRAM con vision (GiB) | 16,33 | 17,96 |
| Prompt (tokens/s) | 4.561 | 4.310 |
| Generacion (tokens/s) | 117,9 | 111,6 |
| PubMedQA KL (menor mejor) | 0,465 | 0,381 |
| PubMedQA acuerdo con BF16 | 80,1% | 82,8% |
| Neutral KL (menor mejor) | 0,342 | 0,304 |
| Neutral acuerdo con BF16 | 81,2% | 83,0% |

Las cifras de throughput son la media de tres ejecuciones de llama-bench en una RTX A6000 con todas las capas en GPU, flash attention activado y 4.096 tokens de contexto, con 512 tokens de prompt y 128 de generacion.

## Requisitos de hardware

- VRAM estimada: 14,66 GiB de pico con 27 capas en GPU y contexto de 4.096 tokens; 16,33 GiB con todas las capas en GPU (`-ngl 99`). Hay que reservar margen para el escritorio y otros procesos.
- GPU recomendadas: RTX A6000 (48 GiB, la usada en las pruebas), A100 y H100 para mayor contexto o concurrencia. En GPUs de consumo de 24 GiB (RTX 4090) cabria con todas las capas en Q4, aunque el margen es ajustado; en GPUs de 16 GiB habria que descargar capas a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 24 GiB o mas con Q4_K_M; en 16 GiB requiere offload parcial.
- Despliegue: llama.cpp (llama-server) con `--mmproj` para vision y `--jinja` para plantillas de chat; el autor probo el commit 2d4f84836c8c1d1722496b9eb3d5d99dd1ed1ba5. Otros runtimes (vLLM, TGI, Ollama) no estan documentados en la informacion disponible.
- Latencia y throughput: 4.561 tokens/s de prompt y 117,9 tokens/s de generacion en RTX A6000 con la configuracion indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat/medgemma-2-26B-A4B-it-GGUF (AD-Q4_K_M) | 25,2B totales / ~4B activos | 4.096 (config. probada) | GGUF + mmproj BF16 | HAI-DEF | 14,21 GiB en disco, 16,33 GiB pico VRAM, 117,9 tok/s generacion |
| Unsloth/medgemma-2-26B-A4B-it-GGUF (UD-Q4_K_XL) | 25,2B totales / ~4B activos | No disponible | GGUF | HAI-DEF | 15,84 GiB en disco, 17,96 GiB pico VRAM, 111,6 tok/s; mejor fidelidad a BF16 (82,8% vs 80,1% en PubMedQA) |
| ggml-org/medgemma-2-26B-A4B-it-GGUF (BF16) | 25,2B totales / ~4B activos | No disponible | GGUF BF16 | HAI-DEF | Referencia de fidelidad; mayor huella de memoria |

No se dispone de comparaciones con modelos medicos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF: el uso y la distribucion de estas derivadas se rigen por los Health AI Developer Foundations Terms, incluida la seccion 3.2 de restricciones de uso; revisar LICENSE.txt y Notice.txt antes de cualquier uso comercial o clinico.
- No es un dispositivo medico: la model card advierte que el ejemplo de transcripcion sintetica de un unico informe no proporciona estimacion alguna de precision diagnostica; no debe usarse para diagnostico sin validacion clinica.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar valores, hallazgos o referencias; en dominio medico esto es especialmente critico y exige revision humana.
- Formato de salida: en la prueba del autor, la respuesta envolvio el objeto en un bloque Markdown, lo que rompio el parseo JSON directo; conviene implementar postprocesado o prompts que fuercen JSON limpio.
- Fidelidad de cuantizacion: el Q4_K_M de AtomicChat muestra mayor divergencia frente a BF16 que la variante de Unsloth (KL de 0,465 vs 0,381 en PubMedQA); si la precision es critica, considerar Q8 o BF16.
- Contexto limitado: la configuracion de referencia usa 4.096 tokens; documentos o historiales mas largos requieren troceado o ampliar contexto con el coste de VRAM correspondiente.
- Idiomas: no hay informacion sobre cobertura multilingue; asumir rendimiento optimo en ingles salvo verificacion.
- Capacidades de agente y tool calling no documentadas; no asumir su disponibilidad sin pruebas.
- Cuatro combinaciones capa/experto usaron pesos de importancia uniformes durante la calibracion, lo que puede introducir pequenas desviaciones en esas capas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/medgemma-2-26B-A4B-it-GGUF
- Modelo base en Hugging Face: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Model card de Google y uso previsto: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Fuente BF16 y proyector (ggml-org): https://huggingface.co/ggml-org/medgemma-2-26B-A4B-it-GGUF/tree/45b0d6b03715c0b5616e54c66ea91f3aa46830ee
- Comparacion GGUFs de Unsloth: https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF/tree/355d36e82e0e1758b3c956f283d9352ea75d6d15
- Corpus de evaluacion neutral: https://huggingface.co/datasets/AtomicChat/calib-corpora/blob/7c6e80da63170ebabb3110800b377309240f79de/eval/neutral/eval_neutral.txt
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de uso prohibido HAI-DEF: https://developers.google.com/health-ai-developer-foundations
- Build de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/2d4f84836c8c1d1722496b9eb3d5d99dd1ed1ba5
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
