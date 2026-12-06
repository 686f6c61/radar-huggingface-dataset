# mradermacher/The-Omega-Directive-M-22B-v1.0-GGUF

## Resumen

The-Omega-Directive-M-22B-v1.0-GGUF es la versión cuantizada en formato GGUF del modelo base ReadyArt/The-Omega-Directive-M-22B-v1.0, un modelo de lenguaje de 22.247.282.688 parámetros (aproximadamente 22,2 mil millones) orientado a roleplay conversacional y contenido para adultos. La cuantización la ha realizado mradermacher, un autor habitual en la comunidad de Hugging Face especializado en generar versiones GGUF de modelos populares para su uso con llama.cpp y herramientas compatibles.

El modelo se distribuye con etiquetas explícitas que lo clasifican como NSFW, explicit, roleplay, unaligned, dangerous y ERP (erotic roleplay), lo que indica que está diseñado para interacciones sin los alineamientos de seguridad habituales en modelos comerciales. El idioma declarado es únicamente inglés. La licencia es "mrl" (license: other), un tipo de licencia personalizada que conviene revisar antes de cualquier uso.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de 22B en hardware de consumo mediante cuantizaciones que van desde 8,4 GB (Q2_K) hasta 23,7 GB (Q8_0), lo que lo hace accesible para entusiastas del roleplay que quieren evitar dependencias de API. No obstante, la información técnica publicada por el autor es mínima y la mayoría de especificaciones de arquitectura y entrenamiento no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no publicados) |
| Parametros totales | 22.247.282.688 (~22,2B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | mrl (license: other) |
| Formato de pesos | GGUF (safetensors disponibles en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo base más allá de que se trata de un modelo transformer de aproximadamente 22,2 mil millones de parámetros, según el recuento de safetensors del repositorio. La model card del repositorio cuantizado no detalla el número de capas, la dimensión oculta, el mecanismo de atención ni si emplea alguna variante como grouped-query attention o sliding window attention.

Tampoco se documentan los datos de entrenamiento: no se especifica el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o fine-tuning supervisado. Las etiquetas "unaligned" y "dangerous" sugieren que el modelo ha sido deliberadamente descafeinado de las capas de alineamiento de seguridad, pero no hay información técnica sobre cómo se logró. La cuantización realizada por mradermacher emplea el formato GGUF estándar con versiones estáticas y versiones ponderadas con imatrix (disponibles en un repositorio separado), lo que permite elegir entre tamaño y calidad según el hardware.

## Capacidades

- Generación de texto conversacional en inglés, optimizada para roleplay multi-turno.
- Roleplay explícito y contenido para adultos (ERP), según las etiquetas del autor.
- Interacciones sin alineamiento de seguridad ("unaligned"), lo que implica menor rechazo a peticiones sensibles.
- Conversación multi-turno con mantenimiento de personaje y contexto narrativo (la longitud de contexto no está documentada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Roleplay conversacional local: el modelo puede ejecutarse en llama.cpp u Ollama con cuantizaciones Q4_K_M (13,4 GB) para mantener conversaciones de rol multi-turno sin depender de servicios en la nube, gracias a su tamaño de 22B que cabe en GPUs de consumo con 16-24 GB de VRAM.
- Escritura creativa para adultos: útil para generar narrativa explícita o ficción interactiva donde los modelos alineados rechazarían el contenido, aprovechando la etiqueta "unaligned".
- Simulación de personajes en juegos de texto: la naturaleza conversacional y el enfoque en roleplay lo hacen adecuado para motores de aventuras conversacionales o chatbots de personaje.
- Investigación sobre alineamiento y seguridad: permite estudiar el comportamiento de modelos sin capas de rechazo, comparando respuestas frente a modelos alineados del mismo tamaño.
- Prototipado de aplicaciones de chat sin API: con Q2_K (8,4 GB) puede ejecutarse en GPUs de 8-12 GB para pruebas de concepto de interfaces conversacionales.
- Fine-tuning posterior sobre dominio específico: al disponer de pesos safetensors en el modelo base, es posible partir de él para ajuste con LoRA en tareas creativas o de rol especializado.
- Evaluación de cuantizaciones: la disponibilidad de 11 variantes GGUF permite comparar degradación de calidad entre Q2_K y Q8_0 en tareas de generación creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización GGUF):
  - Q2_K: ~8,4 GB (cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB).
  - Q3_K_M: ~10,9 GB (RTX 3060 12 GB, RTX 4070).
  - Q4_K_M: ~13,4 GB (RTX 4080 16 GB, RTX 4090 24 GB).
  - Q5_K_M: ~15,8 GB (RTX 4080 16 GB, RTX 4090).
  - Q6_K: ~18,4 GB (RTX 4090 24 GB).
  - Q8_0: ~23,7 GB (RTX 4090 24 GB, A100 40 GB, H100).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K/Q8_0; RTX 4080 o 4070 Ti Super (16 GB) para Q4/Q5; RTX 3060 12 GB para Q2/Q3. En entornos profesionales, A100 40 GB o H100 80 GB para FP16 completo.
- Cabe en GPU de consumo: sí, desde Q2_K en 8 GB hasta Q8_0 en 24 GB. Las cuantizaciones Q4_K_M son las recomendadas por el autor como equilibrio velocidad/calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF. El repositorio está etiquetado como "endpoints_compatible", lo que sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. Dependen fuertemente del hardware y del backend; como referencia orientativa, un modelo de 22B en Q4_K_M en una RTX 4090 suele generar del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| The-Omega-Directive-M-22B-v1.0-GGUF | ~22,2B | no disponible | mrl (other) | Roleplay/ERP sin alinear | GGUF en HF |
| Modelos roleplay 20-24B de la comunidad (p. ej. variantes Mistral/Mixtral fine-tuned) | ~20-24B | variable (4K-32K) | variable | Roleplay/NSFW | GGUF y safetensors |
| Modelos alineados de ~20-24B (p. ej. familia Mistral Small) | ~22-24B | 32K-128K | Apache 2.0 / otras | Uso general con alineamiento | Multiples formatos |

No se dispone de datos de rendimiento comparativo para este modelo concreto. La comparación se limita a parámetros, licencia y disponibilidad, ya que no hay benchmarks publicados.

## Limitaciones y advertencias

- Contenido explícito y NSFW: el modelo está diseñado para generar material para adultos; no es apto para uso en entornos laborales, educativos o con menores.
- Modelo "unaligned" y "dangerous": no incorpora las capas de rechazo habituales, por lo que puede producir contenido dañino, ilegal o éticamente problemático sin filtros.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación; al ser un modelo orientado a ficción, la fidelidad factual no es prioritaria.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Longitud de contexto desconocida: no se documenta la ventana de contexto, lo que impide planificar conversaciones largas con garantías.
- Licencia "mrl" (other): es una licencia personalizada no estándar; es imprescindible revisar sus términos antes de cualquier uso comercial o redistribución.
- Sin benchmarks: no hay evaluaciones públicas que permitan comparar su calidad frente a alternativas.
- Fecha de actualización futura (2026): el repositorio muestra una fecha de actualización posterior a la creación, lo que puede indicar revisiones; conviene verificar la integridad de los archivos descargados.
- Uso en producción: la falta de documentación técnica, benchmarks y garantías de licencia desaconseja su despliegue en entornos productivos comerciales sin una evaluación previa exhaustiva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/The-Omega-Directive-M-22B-v1.0-GGUF
- Modelo base: https://huggingface.co/ReadyArt/The-Omega-Directive-M-22B-v1.0
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/The-Omega-Directive-M-22B-v1.0-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#The-Omega-Directive-M-22B-v1.0-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
