# mradermacher/Melody1437-26B-A4B-v0.4-GGUF

## Resumen

Melody1437-26B-A4B-v0.4-GGUF es la versión cuantizada en formato GGUF del modelo ReadyArt/Melody1437-26B-A4B-v0.4, un modelo de lenguaje orientado a roleplay, conversación instructiva y contenido explícito, construido sobre la arquitectura Gemma 4. La cuantización la ha realizado mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad, y ofrece un abanico de tipos de cuantización que van desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), además de ficheros mmproj para capacidades multimodales.

El modelo base cuenta con 25.233.142.046 parámetros totales (aproximadamente 26B) y la nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con unos 4B de parámetros activos, aunque este dato no está confirmado de forma explícita en la información disponible. Está etiquetado como "unaligned" y "dangerous", lo que indica que ha sido desprovisto de las capas de alineamiento y rechazo habituales, y está pensado para escenarios de roleplay adulto (ERP) sin restricciones de contenido.

La relevancia de esta ficha radica en que permite desplegar localmente un modelo de gran tamaño con requisitos de hardware moderados gracias a la cuantización, y en que su licencia Apache 2.0 facilita el uso comercial, si bien el contenido explícito y la falta de alineamiento exigen precauciones importantes en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 (posible MoE, no confirmado) |
| Parametros totales | 25.233.142.046 (aprox. 26B) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mmproj-Q8_0, mmproj-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repositorio | 184,9 GB |
| Descargas | 309 |
| Fecha de creacion | 2026-08-25 |

## Arquitectura y entrenamiento

El modelo base se apoya en la familia arquitectónica Gemma 4, según la etiqueta "gemma-4" de la model card. El sufijo "A4B" en el nombre sugiere una configuración de mezcla de expertos con aproximadamente 4 mil millones de parámetros activos por token, aunque la información proporcionada no detalla la configuración exacta de expertos, el número de capas ni la dimensión oculta. El recuento real de parámetros en safetensors es de 25.233.142.046.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras formas de alineamiento. De hecho, las etiquetas "unaligned" y "dangerous" indican lo contrario: el modelo ha sido deliberadamente desalineado para eliminar los mecanismos de rechazo, lo que es habitual en modelos orientados a roleplay sin filtros. La presencia de ficheros mmproj en el repositorio GGUF confirma que el modelo incorpora capacidades multimodales (visión), aunque no se detalla la arquitectura del adaptador visual.

## Capacidades

- Generación de texto conversacional y de roleplay multi-turno, con especial énfasis en escenarios adultos y explícitos (ERP).
- Modo instructivo para seguir instrucciones en inglés.
- Capacidades multimodales: los ficheros mmproj (Q8_0 y f16) permiten el procesamiento de imágenes junto con texto.
- Conversación sin restricciones de contenido: al estar desalineado, no aplica rechazos ni filtros de seguridad propios.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Roleplay conversacional local: el modelo está específicamente ajustado para mantener personajes y narrativas multi-turno, por lo que puede desplegarse en aplicaciones de ficción interactiva o juegos de rol por texto sin depender de servicios en la nube.
- Creación de contenido narrativo adulto: gracias a su falta de alineamiento, es adecuado para generar ficción explícita o guiones para plataformas de contenido para adultos, siempre que se cumplan los requisitos legales y de edad.
- Asistente de escritura sin filtros: para autores que necesitan explorar tramas oscuras o diálogos crudos sin que el modelo rechace la petición por políticas de contenido.
- Prototipado de chatbots de personaje: con cuantizaciones Q4_K_M (16,9 GB) puede ejecutarse en una GPU de consumo de 24 GB, lo que permite iterar rápidamente en el diseño de personalidades y guiones.
- Análisis de imágenes en contexto conversacional: los ficheros mmproj permiten incorporar descripciones visuales en una conversación de roleplay, por ejemplo para interpretar una escena a partir de una imagen de referencia.
- Investigación sobre desalineamiento y seguridad: el modelo sirve como caso de estudio para evaluar cómo se comportan modelos sin capas de rechazo y para diseñar sistemas de moderación externos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp u Ollama, los datos conversacionales no salen del equipo, lo que es relevante para contenido sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para Q2_K, 17 GB para Q4_K_M, 19 GB para Q5_K_M, 23 GB para Q6_K y 27 GB para Q8_0, más el espacio adicional para el contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M y Q5_K_M; RTX 3090 (24 GB) con las mismas opciones; A100 (40/80 GB) o H100 para Q8_0 y contextos largos; GPU con 12-16 GB para Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con cuantizaciones Q4_K_M o Q5_K_M; en tarjetas de 16 GB con Q3_K_M o IQ4_XS; en tarjetas de 12 GB solo con Q2_K y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros frontends compatibles con GGUF. Para los ficheros mmproj se requiere un runtime con soporte multimodal (por ejemplo, llama.cpp con soporte de visión).
- Latencia y throughput estimados: no disponibles. Al tratarse de una posible arquitectura MoE con ~4B activos, la velocidad de generación debería ser superior a la de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Melody1437-26B-A4B-v0.4-GGUF | 25,2B totales | no disponible | Apache 2.0 | GGUF | Roleplay sin alinear, multimodal |
| Modelos Gemma 4 densos de tamano similar | no disponible | no disponible | Gemma license | safetensors/GGUF | Alineados y con filtros de seguridad |
| Otros roleplay GGUF de ~20-30B | variable | variable | variable | GGUF | Comunidad de roleplay, habitualmente sin alinear |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Modelo deliberadamente desalineado: no aplica rechazos ni filtros de seguridad, lo que puede producir contenido ofensivo, ilegal o dañino si se usa sin moderación externa.
- Contenido explícito y NSFW: no apto para todos los públicos; requiere verificación de edad y cumplimiento normativo en la jurisdicción de despliegue.
- Riesgo elevado de alucinación: al carecer de alineamiento, puede generar afirmaciones falsas con alta confianza y sin advertencias.
- Idiomas: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas sin pruebas previas.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede infringir leyes de obscenidad, protección de menores o difamación; la responsabilidad recae en el desplegador.
- Etiquetas de la comunidad ("dangerous", "unaligned"): indican que el modelo puede ser utilizado para fines maliciosos; se recomienda aislarlo y monitorizar su uso.
- Cuantizaciones de baja calidad (Q2_K, Q3_K_M): pueden degradar notablemente la coherencia y la calidad del roleplay.
- Datos de rendimiento y benchmarks ausentes: no hay evidencia publicada que respalde su calidad frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Melody1437-26B-A4B-v0.4-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Melody1437-26B-A4B-v0.4
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Melody1437-26B-A4B-v0.4-i1-GGUF
- Página de resumen del publicador: https://hf.tst.eu/model#Melody1437-26B-A4B-v0.4-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
