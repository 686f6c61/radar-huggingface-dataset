# mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-GGUF es la version cuantizada en formato GGUF del modelo Sundance-26B-A4B-it-qat-DPO, desarrollado por alphawolfdev y cuantizado por mradermacher. Se trata de un modelo conversacional orientado a escritura creativa, roleplay y narrativa ambientada en la frontera del siglo XIX, con capacidades declaradas para contenido NSFW y soporte bilingue en ingles y espanol. El sufijo "A4B" indica que es un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 4.000 millones de parametros activos sobre un total de 25.233.142.046 parametros.

El modelo parte de una base etiquetada como "gemma4" y ha sido afinado con tecnicas de QAT (quantization-aware training) e IT (instruction tuning) seguido de DPO (Direct Preference Optimization). Los datasets empleados incluyen The-Irish-Penny-Journal, Sundance-26B-DPO-SFW y Timberline-Bilingual-Western-Frontier-Narrative-Dataset, todos vinculados a tematica narrativa y de frontera. Es relevante para desarrolladores que necesitan un modelo especializado en generacion creativa de calidad en un rango de VRAM relativamente moderado gracias al MoE y a las cuantizaciones GGUF disponibles.

El repo GGUF proporciona cuantizaciones estaticas que van desde Q2_K (10,7 GB) hasta Q4_K_M (16,9 GB), ademas de dos variantes mmproj (Q8_0 de 0,9 GB y f16 de 1,3 GB), lo que apunta a capacidad multimodal en la version base. La licencia y la longitud de contexto no estan declaradas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en "gemma4" (nombre de arquitectura segun tags) |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | ~4 B (segun denominacion "A4B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles y espanol |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts etiquetada como "gemma4", con 25,2 B de parametros totales y aproximadamente 4 B activos por token, lo que reduce el coste de inferencia frente a un transformer denso del mismo tamano. Se trata de un modelo instruido (it) que ha pasado por quantization-aware training (qat) y posteriormente por DPO, segun indican el nombre y los metadatos.

Los datasets de entrenamiento declarados son The-Irish-Penny-Journal, Sundance-26B-DPO-SFW y Timberline-Bilingual-Western-Frontier-Narrative-Dataset, orientados a narrativa de frontera estadounidense del siglo XIX y a pares de preferencia. La existencia de archivos mmproj en el repo GGUF indica que el modelo baseincorpora un componente multimodal/proyector visual, aunque no se detalla el tipo de vision ni el numero de tokens de entrenamiento. Las innovaciones adicionales, como decodificacion especulativa, atencion lineal o regimen de thinking, no estan documentadas en la informacion disponible.

## Capacidades

- Generacion de texto narrativo y escritura creativa, especialmente ambientada en la frontera del siglo XIX.
- Roleplay conversacional multi-turno y mantenimiento de personajes.
- Generacion de contenido NSFW (segun tags y aviso "not-for-all-audiences"); existe una variante SFW en el dataset de DPO.
- Soporte bilingue ingles-espanol.
- Capacidad multimodal probable (scripts mmproj presentes en el repo GGUF, segun el propio listado de ficheros); el tipo concreto de entrada visual no esta documentado.
- Razonamiento, codigo, matematicas y tool calling: no disponibles de forma documentada en la informacion proporcionada.
- Compatibilidad con endpoints (tag "endpoints_compatible") y con la libreria transformers.

## Casos de uso

- Escritura creativa asistida: el modelo esta afinado sobre datasets narrativos de frontera del siglo XIX, por lo que resulta adecuado para generar relatos, dialogos y descripciones ambientadas en esa epoca, con control de estilo y tono.
- Roleplay interactivo y personajes historicos: el entrenamiento con DPO potencia la coherencia conversacional y el mantenimiento de personajes, util en proyectos de ficcion interactiva o videojuegos narrativos.
- Generacion bilingue ingles-espanol: adecuado para produccion bilingue de ficcion o doblaje narrativo, aunque las capacidades en espanol no estan cuantificadas.
- Prototipado de aplicaciones de ficcion interactiva en local: con cuantizaciones Q4_K_S/Q4_K_M de 15,6-16,9 GB puede ejecutarse en una RTX 4090 o en una A6000, integrandose con llama.cpp u Ollama para demo de escritura.
- Pipelines de contenido narrativo con moderacion: el propio modelo tiene variantes SFW y NSFW en los datos de entrenamiento, lo que permite elegir la configuracion adecuada segun el producto y filtrar contenido.
- Investigacion sobre MoE y cuantizacion: al ser un MoE con QAT y DPO, sirve como objeto de estudio para evaluar degradacion de calidad en cuantizaciones Q2-Q4 y el impacto en tareas creativas.
- Fine-tuning adicional en dominios especificos: su tamano (25 B totales) y la disponibilidad de cuantizaciones permiten a equipos con GPU consumer hacer evaluaciones rapidas y adjuntar datos propios antes de cuantizar.
- Narrativa ramificada o generacion de escenas: los archivos mmproj sugieren que podria combinarse con entrada visual para prompts multimodales, aunque esta opcion no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~10,7 GB; Q3_K_S ~12,3 GB; Q3_K_M ~13,4 GB; Q3_K_L ~13,9 GB; IQ4_XS ~14,2 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB. Sumar ~1-2 GB para KV cache de contexto (variable segun longitud) y overhead del runtime.
- Para multimodal (mmproj): anadir 0,9 GB (Q8_0) o 1,3 GB (f16).
- GPU recomendadas: con Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia con contexto moderado; A6000 (48 GB) o A100/H100 (80 GB) dan margen para contextos largos, mayor batch y serving concurrente.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas (RTX 3090/4090) usando Q4_K_S/Q4_K_M; en tarjetas de 16 GB probablemente solo con Q2_K o Q3_K_M y contexto corto; en 12 GB no hay una cuantizacion publicada que garantice encaje completo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; los quants estaticos de este repo son los adecuados para estos motores. Para el modelo base safetensors (25 B totales, ~4 B activos) serian necesarios vLLM o TGI con soporte MoE, pero no se documenta el soporte concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Orientativamente, con un MoE de ~4 B activos y Q4_K_M en RTX 4090 deberia lograrse una velocidad interactiva, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO-GGUF | 25,2 B totales / ~4 B activos (MoE) | no disponible | no disponible | no disponible | GGUF en HF (mradermacher); base safetensors en alphawolfdev |
| Modelos MoE tipo Mixtral 8x7B | ~46,7 B totales / ~12,9 B activos | 32 K | publicados | Apache 2.0 tipicos | GGUF y safetensors ampliamente disponibles |
| Gemma 2 / Gemma 3 densos de ~27 B (hypotetico, no confirmado) | ~27 B | segun version | publicados | terminos de Google | safetensors y GGUF |
| Modelos densos de escritura creativa (~13-30 B) | 13-30 B | variable | no disponible | variable | GGUF en HF |

Nota: la comparativa con alternativas concretas no esta documentada en la informacion proporcionada; la fila de Mixtral y Gemma son referencias de categoria que el lector debe verificar en sus model cards. No se dispone de benchmarks publicados de este modelo para establecer comparaciones numericas.

## Limitaciones y advertencias

- El modelo esta etiquetado como "not-for-all-audiences" y admite NSFW: no es adecuado para productos orientados a publico general sin filtrado adicional.
- No se especifica la licencia: introduce incertidumbre legal sobre uso comercial y redistribucion hasta que se confirme en la model card del modelo base (alphawolfdev/Sundance-26B-A4B-it-qat-DPO).
- Riesgo de alucinacion propio de modelos de lenguaje generativos; al estar especializado en narrativa, puede inventar hechos historicos con apariencia plausible.
- Longitud de contexto no declarada, lo que impide garantizar coherencia en conversaciones largas o documentos extensos.
- Capacidades documentadas limitadas a escritura creativa, roleplay y bilinguismo en/es; no hay evidencia publicada de tool calling, codigo, matematicas o agentes.
- Cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad creativa; las notas de la model card recomiendan Q4_K_S/Q4_K_M.
- El modelo base se etiqueta como "gemma4": conviene confirmar la arquitectura exacta y los terminos derivados antes de mezclarla o redistribuirla.
- Los ficheros mmproj indican multimodalidad, pero no hay documentacion sobre la calidad o el alcance del componente de vision; no asumir soporte solido de imagenes.
- Sesgos: el dataset se centra en la frontera estadounidense del siglo XIX y puede reproducir estereotipos de epoca si no se aplica moderacion.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Quants imatrix/weighted: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF
- Pagina de resumen de quants: https://hf.tst.eu/model#Sundance-26B-A4B-it-qat-DPO-GGUF
- Dataset The-Irish-Penny-Journal: https://huggingface.co/datasets/alphawolfdev/The-Irish-Penny-Journal
- Dataset Sundance-26B-DPO-SFW: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-DPO-SFW
- Dataset Timberline-Bilingual-Western-Frontier-Narrative-Dataset: https://huggingface.co/datasets/alphawolfdev/Timberline-Bilingual-Western-Frontier-Narrative-Dataset
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
