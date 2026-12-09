# mradermacher/MiRAI-2.5-i1-GGUF

## Resumen

MiRAI-2.5-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo MiRAI-2.5, desarrollado originalmente por K-Ai-Official y cuantizado por mradermacher. El modelo base es un transformer denso de aproximadamente 7.250 millones de parametros (7,248,023,552 segun los pesos en safetensors), afinado mediante QLoRA sobre una base de la familia Mistral, orientado a tareas multilingues y conversacionales. Esta version concreta no es un modelo nuevo, sino un empaquetado optimizado para inferencia local eficiente mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que las cuantizaciones i1 (imatrix) permiten ejecutar un modelo de 7B en hardware de consumo con perdidas de calidad controladas, gracias al uso de matrices de importancia calculadas sobre el propio modelo. El repositorio ofrece un abanico amplio de niveles de cuantizacion, desde IQ1_S (1,7 GB) hasta Q6_K (6,0 GB), lo que facilita desplegar el modelo en escenarios que van desde GPUs modestas hasta estaciones de trabajo con VRAM abundante.

El modelo esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y declara soporte para indonesio, ingles y japones, ademas de estar etiquetado como multilingue. Su origen en QLoRA sobre Mistral y su entrenamiento con datasets como aya_dataset, tydiqa, gsm8k y mbpp sugieren un enfoque hacia conversacion, comprension lectora multilingue, matematicas y generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base familia Mistral), afinado con QLoRA |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien disponibles cuantizaciones estaticas en el repo MiRAI-2.5-GGUF |
| Idiomas soportados | indonesio (id), ingles (en), japones (ja); etiquetado como multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base MiRAI-2.5 es un transformer denso de aproximadamente 7B parametros construido sobre una base de la familia Mistral, segun indican las etiquetas del repositorio. El afinado se realizo mediante QLoRA, una tecnica de ajuste eficiente en parametros que congela los pesos originales y entrena adaptadores de bajo rango sobre una representacion cuantizada del modelo, reduciendo drasticamente los requisitos de memoria durante el entrenamiento. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla de los conjuntos declarados: CohereLabs/aya_dataset (instrucciones multilingues), google-research-datasets/tydiqa (comprension lectora multilingue), openai/gsm8k (problemas matematicos de primaria) y google-research-datasets/mbpp (generacion de codigo Python). No se especifica si se aplicaron fases de RLHF o DPO.

La innovacion principal de esta publicacion concreta es el uso de cuantizacion i1 con matrices de importancia (imatrix). Este enfoque calcula, a partir de un corpus de calibracion, la importancia relativa de cada tensor y asigna mas bits a los pesos mas sensibles, de modo que una cuantizacion de 4 bits con imatrix puede igualar o superar en perplejidad a una cuantizacion estatica de mayor tamano. El repositorio incluye el propio fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones con la misma calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en instrucciones y dialogo.
- Razonamiento matematico basico y de nivel escolar, derivado del entrenamiento con gsm8k.
- Generacion de codigo Python, apoyada por el dataset mbpp.
- Comprension lectora y respuesta a preguntas sobre pasajes, gracias a tydiqa.
- Capacidades multilingues en indonesio, ingles y japones, con cobertura adicional por el caracter multilingue de aya_dataset.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el modelo es solo texto.

## Casos de uso

- Asistente conversacional local en indonesio, ingles o japones: el modelo puede mantener dialogos multi-turno en estas tres lenguas y desplegarse en una GPU de consumo con la cuantizacion Q4_K_M (4,5 GB), lo que lo hace adecuado para prototipos de atencion al cliente en mercados del sudeste asiatico y Japon.
- Generacion de codigo Python en entornos con recursos limitados: gracias al entrenamiento con mbpp, puede emplearse como autocompletado o generador de funciones en un IDE local, ejecutandose con llama.cpp u Ollama sobre una RTX 3060 de 12 GB.
- Resolucion de problemas matematicos escolares: el ajuste con gsm8k permite usarlo como tutor o corrector automatico de ejercicios de aritmetica, con la ventaja de que la cuantizacion IQ3_M (3,4 GB) cabe en GPUs de 6-8 GB.
- Respuesta a preguntas sobre documentos (QA extractiva): con tydiqa en el entrenamiento, puede responder preguntas sobre pasajes largos en varios idiomas, integrándose en pipelines de busqueda documental con llama.cpp como backend.
- Traduccion y transcripcion asistida entre indonesio, ingles y japones: el caracter multilingue permite usarlo como borrador de traduccion o para normalizar texto en aplicaciones de soporte regional.
- Despliegue en dispositivos de borde o portatiles sin GPU dedicada: las cuantizaciones IQ2_M (2,6 GB) e IQ3_XS (3,1 GB) permiten ejecucion en CPU con llama.cpp a velocidades aceptables para tareas de baja latencia.
- Prototipado rapido de agentes conversacionales: al ser compatible con endpoints de la API de transformers y con formatos GGUF, puede integrarse en frameworks de orquestacion sin necesidad de infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos; solo se documentan tamanos de fichero y notas cualitativas sobre la calidad relativa de cada cuantizacion (por ejemplo, que IQ4_XS es preferible a IQ4_NL, o que IQ3_M suele superar a Q3_K_L).

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto): IQ1_S ~1,7 GB; IQ2_M ~2,6 GB; IQ3_M ~3,4 GB; IQ4_XS ~4,0 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB. Anadir entre 0,5 y 2 GB adicionales para KV cache segun longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para cuantizaciones Q4-Q5 con contexto amplio; A100 40 GB o H100 para servir el modelo en FP16 o con lotes grandes.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB con IQ3_M o IQ4_XS, hasta una RTX 4090 24 GB con Q6_K y contexto extendido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server. Tambien puede cargarse con transformers si se usa el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiRAI-2.5 (esta ficha) | ~7,25B | no disponible | Apache 2.0 | GGUF (i1) | Multilingue id/en/ja, base Mistral, QLoRA |
| Mistral-7B-Instruct | ~7,24B | 32k (segun version) | Apache 2.0 | safetensors, GGUF | Referencia generalista en ingles; contexto documentado |
| Qwen2.5-7B-Instruct | ~7,6B | 128k | Apache 2.0 | safetensors, GGUF | Multilingue amplio, buen rendimiento en codigo y matematicas |
| Llama-3.1-8B-Instruct | ~8,0B | 128k | Llama 3.1 Community | safetensors, GGUF | Multilingue, fuerte en instrucciones; licencia con restricciones |

La comparativa se ofrece como referencia de categoria (modelos densos de 7-8B); no se dispone de datos de rendimiento de MiRAI-2.5 que permitan una comparacion numerica directa con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse con datasets multilingues de origen diverso, es probable que herede sesgos de aya_dataset y tydiqa, pero no hay evaluacion publicada.
- Riesgo de alucinacion: inherente a los modelos de 7B; no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Limitaciones de contexto: la longitud de contexto no esta documentada; conviene verificar la configuracion del modelo base antes de usarlo con ventanas largas.
- Limitaciones de idioma: el soporte declarado se limita a indonesio, ingles y japones; el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los datasets de entrenamiento (aya_dataset, tydiqa, gsm8k, mbpp) si redistribuye derivados.
- Caveat de produccion: las cuantizaciones de baja calidad (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la coherencia; para produccion se recomienda Q4_K_M o superior. Ademas, el autor del repositorio es un cuantizador independiente, no el desarrollador original, por lo que la responsabilidad sobre el comportamiento del modelo recae en el modelo base K-Ai-Official/MiRAI-2.5.
- Fecha de creacion del repositorio: 2026-12-06, lo que indica una publicacion reciente; puede haber poca validacion comunitaria (1 like, 3398 descargas).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiRAI-2.5-i1-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/MiRAI-2.5
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/MiRAI-2.5-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#MiRAI-2.5-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
