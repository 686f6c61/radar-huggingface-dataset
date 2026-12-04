# mradermacher/M7Yamshadowexperiment28_CalmeInex12-GGUF

## Resumen

M7Yamshadowexperiment28_CalmeInex12-GGUF es una distribucion de cuantizaciones GGUF del modelo M7Yamshadowexperiment28_CalmeInex12, publicada por el usuario mradermacher el 3 de enero de 2025. El modelo original, alojado por MaziyarPanahi, es un merge de modelos de la familia Mistral de 7B, con 7.241.732.096 parametros reales confirmados en los safetensors del repositorio. La licencia es Apache 2.0 y el idioma declarado es exclusivamente ingles.

El interes practico de este repositorio no reside en el modelo base, sino en la bateria de cuantizaciones estaticas GGUF que ofrece, desde Q2_K (2,8 GB) hasta f16 (14,6 GB), pasando por IQ4_XS, Q4_K_M y Q8_0. Esto permite ejecutar un transformer denso de 7B en hardware de consumo con requisitos de VRAM que van desde aproximadamente 3 GB hasta 8 GB, segun la cuantizacion elegida.

Se trata de un modelo derivado de un merge experimental, sin model card tecnica detallada, sin benchmarks publicados y con cero likes y 107 descargas en el momento de la consulta. Es relevante para desarrolladores que quieran evaluar rapidamente un merge de 7B en local con llama.cpp u Ollama, pero no debe considerarse un modelo de proposito general con garantias de calidad documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de la familia Mistral 7B, segun el nombre y el tamano) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el nombre (M7Yamshadowexperiment28_CalmeInex12), el tamano (7.241.732.096 parametros) y la etiqueta `merge` de la model card, se trata de un modelo de 7B obtenido mediante la fusion de dos o mas modelos, presumiblemente de la familia Mistral. No se especifica si la fusion se realizo con tecnicas tipo SLERP, TIES, DARE o linear, ni los modelos de origen exactos.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento. La model card del repositorio GGUF es puramente operativa: describe los ficheros de cuantizacion disponibles y remite a los README de TheBloke para el uso de GGUF. El autor de las cuantizaciones indica que no ha generado cuantizaciones con imatrix/weighted para este modelo y que no tiene previsto hacerlo salvo peticion explicita.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado unicamente con `en`, por lo que su uso fiable se limita a ese idioma.
- Razonamiento general y conversacion: al ser un merge de 7B, se espera capacidad de dialogo multi-turno, aunque sin benchmarks que lo confirmen.
- Generacion de codigo: no documentada especificamente; no hay evidencia de entrenamiento orientado a codigo.
- Matematicas: no documentada; sin datos de GSM8K ni similares.
- Tool calling / function calling: no disponible; no se menciona soporte en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; sin documentacion al respecto.
- Capacidades multilingues: limitadas al ingles declarado; el castellano no esta soportado oficialmente.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Evaluacion local de merges de 7B: descargar la cuantizacion Q4_K_M (4,5 GB) y probarla en llama.cpp u Ollama para comparar cualitativamente el comportamiento del merge frente a Mistral 7B Instruct en tareas de chat en ingles.
- Prototipado rapido en portatiles con GPU de consumo: la variante Q2_K (2,8 GB) o IQ4_XS (4,0 GB) permite arrancar un servidor de inferencia en una RTX 3060 de 6 GB o incluso en CPU con RAM suficiente, para validar flujos de generacion de texto antes de invertir en un modelo mayor.
- Generacion de texto creativo en ingles: el modelo puede emplearse para redaccion de borradores, resumenes y reescritura en ingles, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones de atribucion adicionales.
- Filtrado y clasificacion de texto: tareas de etiquetado simple o extraccion de informacion en ingles sobre lotes de documentos, ejecutando la cuantizacion Q8_0 (7,8 GB) en una GPU de 12 GB para maximizar la fidelidad respecto al modelo original.
- Base para fine-tuning ligero con LoRA: aunque el repositorio solo distribuye GGUF, el modelo base en safetensors (MaziyarPanahi/M7Yamshadowexperiment28_CalmeInex12) puede adaptarse con PEFT/LoRA en una A100 o RTX 4090, y luego cuantizarse de nuevo a GGUF para despliegue.
- Experimentacion educativa con cuantizacion: comparar la perplejidad y la calidad de salida entre Q2_K, Q4_K_M y Q8_0 sobre el mismo prompt permite ilustrar el impacto de la cuantizacion en un modelo de 7B, usando la grafica de ikawrakow enlazada en la model card como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y no se dispone de evaluaciones independientes del merge original.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del fichero GGUF mas overhead de contexto):
  - Q2_K: ~3 GB
  - Q3_K_M: ~4 GB
  - IQ4_XS: ~4,5 GB
  - Q4_K_M: ~5 GB
  - Q5_K_M: ~5,5 GB
  - Q6_K: ~6,5 GB
  - Q8_0: ~8,5 GB
  - f16: ~15 GB
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M a Q8_0 con contexto moderado; RTX 4090 24 GB para f16 o Q8_0 con contexto largo; A100/H100 solo si se necesita batch grande o servicio concurrente.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB con Q2_K hasta una RTX 4070 12 GB con Q8_0. Para f16 se recomienda 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server. El modelo base en safetensors puede servirse con vLLM o TGI, pero el repositorio GGUF no es compatible directamente con esas dos herramientas.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion. Como referencia orientativa para un 7B en Q4_K_M, una RTX 4090 suele superar las 100 tokens/s en generacion, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| M7Yamshadowexperiment28_CalmeInex12-GGUF | 7,24B | no disponible | Apache 2.0 | GGUF | Merge experimental, solo ingles, sin benchmarks |
| Mistral 7B Instruct v0.2 (TheBloke GGUF) | 7,24B | 32k (documentado en el original) | Apache 2.0 | GGUF | Modelo de referencia con benchmarks publicos y amplia adopcion |
| Llama 3.1 8B Instruct (GGUF) | 8,03B | 128k | Llama 3.1 Community License | GGUF | Mayor contexto y benchmarks publicos; licencia con restricciones |
| Qwen2.5 7B Instruct (GGUF) | 7,62B | 128k | Apache 2.0 | GGUF | Multilingue y con soporte de tool calling documentado |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni evaluaciones humanas, por lo que su uso en produccion requiere validacion propia.
- Modelo solo en ingles: no esta entrenado ni evaluado para castellano; su uso en espanol producira resultados poco fiables.
- Origen experimental: el nombre incluye "experiment28", lo que sugiere un merge de prueba sin documentacion de los modelos de origen ni del metodo de fusion.
- Riesgo de alucinacion: inherente a los modelos de 7B sin alineamiento documentado; no se especifica si hubo RLHF o DPO.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse compatibilidad con pipelines que requieran function calling.
- Contexto desconocido: al no documentarse la longitud de contexto, no se recomienda usar ventanas largas sin probar el comportamiento en cada cuantizacion.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S degradan notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como opcion rapida.
- Sin cuantizaciones imatrix: el autor indica que no las ha generado y que no tiene previsto hacerlo salvo peticion, lo que limita la calidad maxima alcanzable en tamanos pequenos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero al ser un merge sin documentacion de procedencia, conviene verificar que los modelos de origen sean compatibles con dicha licencia.
- Repositorio con muy poca traccion (107 descargas, 0 likes): no hay comunidad que reporte problemas ni correcciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/M7Yamshadowexperiment28_CalmeInex12-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/M7Yamshadowexperiment28_CalmeInex12
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#M7Yamshadowexperiment28_CalmeInex12-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
