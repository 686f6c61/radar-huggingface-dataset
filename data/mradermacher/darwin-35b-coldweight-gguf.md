# mradermacher/Darwin-35B-ColdWeight-GGUF

## Resumen

Darwin-35B-ColdWeight-GGUF es la version cuantizada en formato GGUF del modelo Darwin-35B-ColdWeight, desarrollado originalmente por FINAL-Bench y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 34.660 millones de parametros (34,66B) orientado a razonamiento, con arquitectura de mezcla de expertos (MoE) segun las etiquetas de la model card, y disenado para despliegue en infraestructura propia (on-prem) y escenarios de IA soberana.

El modelo se presenta con un enfoque en recuperacion aumentada (retrieval-augmented) y razonamiento multi-paso, con soporte para ingles, coreano y otros idiomas. La version GGUF permite ejecutar el modelo en hardware de consumo y en entornos sin GPU de datacenter, mediante cuantizaciones que van desde Q2_K (13,0 GB) hasta Q8_0 (37,0 GB).

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de 35B en local usando llama.cpp u Ollama, manteniendo la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial y su integracion en pipelines privados sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun etiquetas de la model card; detalles de capas y atencion no disponibles |
| Parametros totales | 34.660.610.688 (34,66B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y F16 segun metadatos de quantizacion) |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base usa safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE (mezcla de expertos), con enfasis en razonamiento y recuperacion aumentada. Sin embargo, no se proporcionan detalles sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas, la dimension del modelo ni el mecanismo de atencion (si es attention lineal, decodificacion especulativa u otra innovacion). Tampoco se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares.

La informacion disponible se limita a los metadatos de cuantizacion: la conversion se realizo con convert_type hf, output_tensor_quantised activado y quantize_version 2, lo que indica un proceso estandar de conversion de safetensors a GGUF mediante las herramientas de llama.cpp. No se documentan innovaciones tecnicas adicionales en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, segun las etiquetas reasoning y conversational.
- Soporte de recuperacion aumentada (retrieval-augmented), orientado a integrarse con bases de conocimiento externas.
- Capacidades multilingues limitadas a ingles, coreano y otros idiomas no especificados.
- Orientacion a despliegue on-prem y soberania de datos (etiquetas on-prem y sovereign-ai).
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere integracion con APIs compatibles con OpenAI.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Asistente de razonamiento en local para equipos de investigacion: el modelo puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo con GPU de consumo, permitiendo experimentar con razonamiento multi-paso sin enviar datos a la nube.
- Recuperacion aumentada sobre documentacion interna: gracias a su orientacion retrieval-augmented, puede conectarse a un indice vectorial para responder preguntas sobre manuales tecnicos, contratos o bases de conocimiento privadas.
- Atencion al cliente multilingue (ingles y coreano): adecuado para empresas con operaciones en ambos idiomas que necesiten un chatbot desplegado on-prem con licencia Apache 2.0.
- Generacion de codigo en pipelines privados: aunque no se documenta tool calling, el modelo puede integrarse en flujos de autocompletado y revision de codigo dentro de entornos aislados.
- Analisis de documentos largos con contexto moderado: util para resumen y extraccion de informacion en entornos con requisitos de soberania de datos (sector publico, sanidad, legal).
- Prototipado rapido de agentes: la cuantizacion Q4_K_M (21,3 GB) permite levantar un servidor de inferencia en una sola GPU de 24 GB, facilitando pruebas de concepto de agentes multi-paso.
- Despliegue en edge o servidores sin GPU de datacenter: las cuantizaciones Q2_K (13,0 GB) y Q3_K_S (15,3 GB) permiten ejecucion en hardware mas modesto, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, incluyendo overhead de contexto):
  - Q2_K: ~13,0 GB de pesos; ~14-16 GB de VRAM en total.
  - Q3_K_S: ~15,3 GB de pesos; ~16-18 GB de VRAM.
  - Q3_K_M: ~16,9 GB; ~18-20 GB.
  - Q3_K_L: ~18,2 GB; ~19-21 GB.
  - Q4_K_S: ~20,0 GB; ~21-23 GB.
  - Q4_K_M: ~21,3 GB; ~22-24 GB.
  - Q5_K_S: ~24,1 GB; ~25-27 GB.
  - Q5_K_M: ~24,8 GB; ~26-28 GB.
  - Q6_K: ~28,6 GB; ~30-32 GB.
  - Q8_0: ~37,0 GB; ~38-40 GB.
- GPU recomendadas: A100 40GB o H100 para Q6_K y Q8_0; RTX 4090 (24 GB) para Q4_K_M y Q4_K_S; RTX 3090 (24 GB) para Q4_K_M; GPUs de 16 GB (RTX 4080, 4070 Ti Super) para Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 para Q4_K_M y en GPUs de 16 GB para Q3_K_S; las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse parcialmente en CPU con offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este modelo sin conversion adicional.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Darwin-35B-ColdWeight-GGUF | 34,66B (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizaciones Q2_K a Q8_0; enfoque en razonamiento y on-prem |
| Modelos MoE de ~30-35B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de modelos directamente comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas de razonamiento, codigo o matematicas no puede verificarse.
- La model card no detalla sesgos conocidos, pero al ser un modelo entrenado principalmente en ingles y coreano, el rendimiento en castellano y otros idiomas puede ser inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La longitud de contexto no esta disponible, lo que impide planificar casos de uso con documentos largos.
- Las cuantizaciones Q2_K y Q3_K_M presentan perdida de calidad segun la propia model card (Q3_K_M marcada como "lower quality"); se recomienda Q4_K_M o superior para produccion.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base (FINAL-Bench/Darwin-35B-ColdWeight) para confirmar compatibilidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se documenta soporte de tool calling ni de agentes, por lo que su uso en pipelines agenticos requiere validacion previa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Darwin-35B-ColdWeight-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-35B-ColdWeight
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Darwin-35B-ColdWeight-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
