# mradermacher/RISTA-Gemma-4-26B-A4B-GGUF

## Resumen

RISTA-Gemma-4-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo RISTA-Gemma-4-26B-A4B, desarrollado por RISys-Lab sobre la base de Gemma 4 y especializado en ciberseguridad y ciberinteligencia de amenazas (cyber-threat-intelligence). La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF de modelos open source, y esta pensada para facilitar el despliegue en entornos locales con llama.cpp y herramientas compatibles.

El modelo cuenta con aproximadamente 25.230 millones de parametros totales (segun los metadatos del Hub) y una nomenclatura "A4B" que sugiere una arquitectura Mixture of Experts con unos 4.000 millones de parametros activos por token, aunque este dato no esta confirmado en la informacion disponible. La ventana de contexto, los idiomas soportados y los detalles de entrenamiento no estan documentados en la model card proporcionada.

Su relevancia actual radica en que ofrece una alternativa especializada en tareas de analisis de amenazas y razonamiento sobre seguridad, con licencia Apache 2.0 declarada en el Hub y pesos disponibles en multiples niveles de cuantizacion (desde Q2_K de 10,7 GB hasta Q8_0 de 27,0 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura A4B sugiere MoE, sin confirmar) |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | No disponible (posiblemente ~4 B por el sufijo A4B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (derivado de safetensors via transformers) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no documenta la arquitectura interna del modelo base. El sufijo "A4B" en el nombre sugiere una arquitectura Mixture of Experts con aproximadamente 4.000 millones de parametros activos, pero no se proporciona confirmacion explicita ni el numero de expertos, el mecanismo de enrutamiento ni la estructura de capas.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los unicos datos disponibles son que el modelo base es RISys-Lab/RISTA-Gemma-4-26B-A4B, que se entreno sobre el dataset RISys-Lab/RISTA-Datasets y que la model card incluye las etiquetas "cybersecurity", "cyber-threat-intelligence", "gemma4", "halo" y "reasoning", lo que indica especializacion en ciberseguridad y capacidades de razonamiento. La mencion a "halo" podria referirse a una tecnica o modulo especifico, pero no se aporta informacion al respecto.

## Capacidades

- Generacion de texto en ingles con enfasis en dominios de ciberseguridad y ciberinteligencia de amenazas.
- Razonamiento (etiqueta "reasoning" en la model card), probablemente con modo de pensamiento o cadenas de razonamiento extendidas, aunque no se documenta el mecanismo.
- Analisis de amenazas y datos de ciberseguridad, segun los tags del repositorio.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (mmproj-Q8_0 y mmproj-f16), lo que indica soporte de entrada multimodal (probablemente vision), aunque la model card no lo detalla.
- Soporte conversacional (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (aunque el tag "reasoning" sugiere capacidad de razonamiento).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Analisis de informes de amenazas: el modelo puede procesar descripciones de incidentes, indicadores de compromiso (IoC) y tacticas MITRE ATT&CK para generar resumenes estructurados y recomendaciones de mitigacion, aprovechando su especializacion en cyber-threat-intelligence.
- Triaje de alertas de seguridad: integrado en un SOC, el modelo puede clasificar alertas de SIEM/SOAR, priorizar incidentes y redactar notas de analisis para el analista humano, reduciendo el tiempo de triaje.
- Generacion de reglas de deteccion: el modelo puede redactar reglas Sigma, YARA o consultas KQL/Splunk a partir de descripciones en lenguaje natural de comportamiento malicioso.
- Asistente de respuesta a incidentes: con capacidad conversacional y de razonamiento, puede guiar a un analista paso a paso en la contencion y erradicacion de un incidente, manteniendo contexto multi-turno.
- Analisis de codigo malicioso asistido: el modelo puede resumir el comportamiento de muestras de malware descritas en texto o extraidas de informes, generando hipotesis sobre su funcionalidad.
- Despliegue local en entornos air-gapped: al estar disponible en GGUF, puede ejecutarse en infraestructura aislada sin conexion a internet, requisito habitual en equipos de seguridad que manejan informacion sensible.
- Generacion de documentacion de threat intelligence: el modelo puede producir fichas de actores de amenaza, campanas y TTPs a partir de datos estructurados, acelerando la produccion de informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,7 GB (Q2_K) y 27,0 GB (Q8_0) solo para los pesos; hay que anadir el overhead de contexto KV cache, que depende de la longitud de contexto (no disponible).
- Cuantizaciones recomendadas por el autor: Q4_K_S (15,6 GB) y Q4_K_M (16,9 GB), marcadas como "fast, recommended"; Q8_0 (27,0 GB) como "fast, best quality".
- GPU recomendadas: no disponible de forma explicita. Por tamano de pesos, Q4_K_M cabe en GPUs de 24 GB (RTX 4090, RTX 3090, A5000) con margen limitado para contexto; Q8_0 requiere GPUs de 32 GB o superiores (A100 40 GB, H100, RTX 6000 Ada) o descarga parcial a CPU.
- Cabe en consumer GPU: si, en cuantizaciones Q2_K a Q4_K_S en GPUs de 12-16 GB con contexto reducido; Q4_K_M y superiores requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj permiten despliegue multimodal en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de informacion suficiente sobre alternativas especializadas en ciberseguridad del mismo tamano para realizar una comparativa rigurosa. La tabla siguiente recoge solo los datos verificables del modelo frente a su modelo base:

| Modelo | Parametros | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| RISTA-Gemma-4-26B-A4B-GGUF | ~25,2 B | GGUF (multiples cuantizaciones) | Apache 2.0 | No disponible | Version cuantizada por mradermacher |
| RISTA-Gemma-4-26B-A4B | ~25,2 B | Safetensors (transformers) | Apache 2.0 | No disponible | Modelo base de RISys-Lab |
| Gemma 4 (base) | No disponible | No disponible | Licencia Gemma 4 | No disponible | Modelo fundacional sobre el que se construye RISTA |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado principalmente en ingles y en dominio de ciberseguridad, es probable que tenga sesgos hacia ese dominio y un rendimiento inferior en otros temas.
- Riesgo de alucinacion: no cuantificado; en tareas de ciberseguridad, la generacion de IoCs, reglas de deteccion o atribuciones incorrectas puede tener consecuencias operativas graves, por lo que requiere validacion humana.
- Limitaciones de contexto o idioma: solo ingles segun la model card; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: el Hub declara Apache 2.0, pero la model card enlaza a la licencia de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license), lo que introduce ambiguedad sobre los terminos reales de uso comercial; conviene revisar la licencia del modelo base antes de produccion.
- Los ficheros mmproj indican capacidad multimodal, pero no se documenta que modalidades soporta ni con que calidad.
- La model card no documenta la arquitectura, el entrenamiento ni el contexto, lo que dificulta evaluar su idoneidad para casos concretos.
- No hay resultados de benchmarks publicados, por lo que no es posible verificar el rendimiento declarado en tareas de ciberseguridad.
- El repositorio ocupa 184,9 GB en total por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/RISTA-Gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B
- Dataset: https://huggingface.co/datasets/RISys-Lab/RISTA-Datasets
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#RISTA-Gemma-4-26B-A4B-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
