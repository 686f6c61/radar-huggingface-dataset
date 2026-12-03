# mradermacher/Eternity-AI-9B-i1-GGUF

## Resumen

Eternity-AI-9B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Eternity-AI-9B, desarrollado originalmente por el usuario Muthu88 y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 8.950 millones de parámetros (8,95 B) orientado a tareas agénticas, contexto largo y tool calling, con soporte bilingüe inglés-tamil. La model card lo etiqueta como derivado de la familia Qwen3.5 y sin censura ("uncensored"), lo que lo sitúa en la órbita de los modelos afinados para uso libre en entornos controlados.

El valor práctico de esta ficha concreta reside en el trabajo de cuantización: mradermacher publica un conjunto amplio de cuantizaciones i1 (con fichero imatrix) que van desde IQ1_S (~3,0 GB) hasta Q6_K (~7,5 GB), lo que permite ejecutar un modelo de casi 9 B en hardware de consumo con distintos compromisos de calidad y velocidad. El repositorio ocupa 111,7 GB en total debido a la acumulación de todas las variantes.

La licencia Apache 2.0 y la disponibilidad de pesos en GGUF lo convierten en una opción interesante para prototipado local, despliegue en edge y experimentación con agentes que requieran tool calling y ventanas de contexto amplias. No obstante, la ausencia de benchmarks publicados y de una model card detallada del modelo base limita la evaluación rigurosa de su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5, segun etiquetas del autor) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (en) y tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base original esta en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "qwen3_5" que aparece en los tags del repositorio, lo que sugiere que el modelo base Eternity-AI-9B se construyo sobre la familia Qwen3.5. Se trata, por tanto, de un transformer decoder-only de aproximadamente 8,95 B de parametros, sin indicios de que sea un modelo de mezcla de expertos (MoE). No se especifica el numero de capas, dimensiones ocultas, cabezas de atencion ni el tipo de atencion empleado.

Tampoco se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card unicamente menciona caracteristicas de alto nivel (agentic, long-context, tool-calling, uncensored, bilingual-tamil) sin aportar detalles tecnicos sobre el proceso de entrenamiento o las innovaciones arquitectonicas. El trabajo de cuantizacion de mradermacher, en cambio, si esta documentado: emplea ficheros imatrix para generar cuantizaciones i1 de mayor calidad que las estaticas equivalentes, siguiendo la metodologia habitual del autor.

## Capacidades

- Generacion de texto conversacional en ingles y tamil.
- Razonamiento agéntico y ejecucion de tareas multi-paso (segun los tags "agentic" y "tool-calling").
- Soporte de tool calling / function calling, lo que permite integracion con frameworks de agentes.
- Manejo de contexto largo (etiqueta "long-context"), aunque sin cifra oficial de ventana.
- Modelo "uncensored": el autor indica que no se aplicaron filtros de rechazo, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Capacidad bilingue ingles-tamil, poco comun en modelos de este tamano.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes locales de automatizacion: gracias al soporte de tool calling, el modelo puede integrarse en frameworks como LangChain o LlamaIndex para orquestar llamadas a APIs, consultas a bases de datos y ejecucion de acciones en pipelines internos, ejecutandose en local con cuantizaciones Q4_K_M (~5,8 GB).
- Asistencia conversacional en tamil: para organizaciones que atienden a comunidades tamilofonas, el modelo ofrece generacion de texto nativa en tamil sin depender de traduccion intermedia, algo poco habitual en modelos de menos de 10 B.
- Prototipado rapido en estaciones de trabajo: con cuantizaciones IQ3_M (~4,6 GB) o Q4_K_S (~5,5 GB) cabe en GPUs de consumo de 8-12 GB de VRAM, permitiendo iterar sobre prompts y flujos agénticos sin coste de API.
- Procesamiento de documentos largos: la orientacion a contexto largo lo hace adecuado para resumir o extraer informacion de contratos, informes o transcripciones extensas, siempre que se valide empiricamente la ventana efectiva.
- Generacion de contenido sin restricciones editoriales: en entornos de investigacion o creacion literaria donde se requiere un modelo sin filtros de rechazo, el caracter "uncensored" evita bloqueos en temas sensibles (con las advertencias legales correspondientes).
- Despliegue en edge o entornos air-gapped: al distribuirse en GGUF y con licencia Apache 2.0, puede ejecutarse con llama.cpp u Ollama en maquinas sin conexion, util en sanidad, defensa o industria con requisitos de soberania de datos.
- Experimentacion academica en modelos bilingues de bajo resource: investigadores en PLN para lenguas dravidicas pueden usar el modelo como baseline cuantizado para estudios de rendimiento en tamil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - i1-IQ1_S (~3,0 GB): ~3,5-4 GB de VRAM con contexto corto.
  - i1-IQ2_M (~3,8 GB): ~4,5 GB.
  - i1-IQ3_M (~4,6 GB): ~5,5 GB.
  - i1-Q4_K_M (~5,8 GB): ~7 GB.
  - i1-Q5_K_M (~6,6 GB): ~8 GB.
  - i1-Q6_K (~7,5 GB): ~9 GB.
  - El modelo base en safetensors (fp16) requeriria del orden de 18 GB de VRAM.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q6 con contexto moderado.
  - Profesional: A100 40/80 GB, H100, L40S para fp16 o contexto largo con cuantizaciones altas.
- Cabe en GPU de consumo: si, desde cuantizaciones IQ2/IQ3 en GPUs de 6-8 GB; Q4_K_M es la opcion recomendada para 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI (requiere conversion a safetensors para mejor rendimiento). El repositorio incluye fichero imatrix para generar cuantizaciones propias.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto. Como referencia cualitativa, el autor senala Q4_K_M como "fast, recommended" y Q4_0 como "fast, low quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Eternity-AI-9B-i1-GGUF | 8,95 B | no disponible | Apache 2.0 | GGUF (i1) | Bilingue en/ta, agéntico, uncensored |
| Qwen2.5-7B-Instruct (GGUF) | 7,6 B | 32.768 tokens (oficial) | Apache 2.0 | GGUF, safetensors | Referencia solida en tool calling y multilingue |
| Llama 3.1 8B Instruct (GGUF) | 8,0 B | 128.000 tokens | Llama 3.1 Community | GGUF, safetensors | Amplio ecosistema, contexto largo verificado |
| Mistral 7B Instruct v0.3 (GGUF) | 7,2 B | 32.768 tokens | Apache 2.0 | GGUF, safetensors | Buen equilibrio calidad/tamano, sin tamil nativo |

La comparacion es orientativa: no hay benchmarks publicados de Eternity-AI-9B que permitan situarlo frente a estos modelos en MMLU, HumanEval o GSM8K. La principal ventaja diferencial es el soporte nativo de tamil y el caracter uncensored; la principal desventaja, la falta de documentacion tecnica y de evaluaciones reproducibles.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible verificar el rendimiento en razonamiento, codigo o matematicas frente a alternativas establecidas.
- Model card del modelo base muy escasa: se desconoce la composicion del dataset, el volumen de entrenamiento y el proceso de alineacion, lo que dificulta evaluar sesgos.
- Riesgo elevado de alucinacion: al ser un modelo "uncensored" sin documentacion sobre RLHF, la tendencia a inventar hechos puede ser mayor y no hay garantias de calibracion.
- Ventana de contexto no verificada: la etiqueta "long-context" no viene acompanada de cifra oficial; conviene medir empiricamente la degradacion antes de usarlo en produccion con documentos largos.
- Cobertura linguistica limitada a ingles y tamil; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Contenido sin filtros: el caracter "uncensored" implica que el modelo puede generar contenido ofensivo, ilegal o peligroso; requiere moderacion externa en cualquier despliegue publico.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre las salidas y sobre el cumplimiento normativo (RGPD, AI Act) en su jurisdiccion.
- El repositorio pesa 111,7 GB por acumulacion de cuantizaciones; conviene descargar unicamente la variante necesaria para evitar consumo de disco y ancho de banda innecesarios.
- Sin pipeline declarado en Hugging Face ni likes, lo que sugiere adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Eternity-AI-9B-i1-GGUF
- Modelo base original: https://huggingface.co/Muthu88/Eternity-AI-9B
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Eternity-AI-9B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Eternity-AI-9B-i1-GGUF
- Guia de uso de GGUF (README de TheBloke referenciado): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Analisis de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
