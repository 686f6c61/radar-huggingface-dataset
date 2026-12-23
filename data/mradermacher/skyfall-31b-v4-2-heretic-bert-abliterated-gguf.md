# mradermacher/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-GGUF

## Resumen

Skyfall-31B-v4.2-Heretic-BERT-Abliterated-GGUF es la version cuantizada en formato GGUF del modelo Skyfall-31B-v4.2-Heretic-BERT-Abliterated, publicado por el usuario mradermacher a partir del repositorio original de hf92739. Se trata de un modelo de lenguaje conversacional de aproximadamente 31.350 millones de parametros, distribuido en 12 variantes de cuantizacion (desde Q2_K hasta F16) para facilitar su ejecucion en hardware con distintos presupuestos de memoria.

El modelo original parece ser un ajuste fino o derivado de una arquitectura de tipo transformer de ~31B, aunque la model card no documenta la arquitectura base, los datos de entrenamiento ni el proceso de alineamiento. El nombre sugiere una modificacion orientada a eliminar o atenuar comportamientos de rechazo ("abliterated") y un tratamiento especifico de componentes BERT ("Heretic-BERT"), pero no hay documentacion tecnica que lo confirme.

Su relevancia practica radica en que ofrece pesos GGUF listos para usar con llama.cpp, Ollama o servidores compatibles con la API de OpenAI, lo que permite desplegar un modelo de 31B en GPUs de consumo mediante cuantizaciones agresivas como Q4_K_M o Q3_K_M. No obstante, la ausencia de licencia, idiomas declarados y benchmarks limita seriamente su evaluacion para entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no especificada; inferida por el formato GGUF y el tamano) |
| Parametros totales | 31.352.980.480 (~31,35B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el repo original) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. El identificador y el tamano de pesos (31,35B) apuntan a un transformer denso de aproximadamente 31 mil millones de parametros, pero no se documenta el numero de capas, dimensiones de atencion, tipo de atencion (MHA/GQA/MQA) ni si emplea tecnicas como RoPE o decodificacion especulativa.

Tampoco se especifican los datos de entrenamiento: no hay numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. El sufijo "Heretic-BERT-Abliterated" sugiere que el modelo original fue sometido a un proceso de "abliteration" (una tecnica que modifica pesos para reducir rechazos) y posiblemente a una manipulacion de componentes relacionados con BERT, pero no hay evidencia tecnica en la model card que lo verifique. La model card de esta version GGUF se limita a listar las cuantizaciones generadas y enlazar al repositorio original.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints mediante la etiqueta "endpoints_compatible", lo que sugiere soporte para despliegue via API compatible con OpenAI.
- Razonamiento, codigo, matematicas, vision, tool calling y capacidades de agente: no documentadas en la informacion disponible.
- Capacidades multilingues: no documentadas; no se declaran idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar un modelo de ~31B en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, util para prototipado y experimentacion sin coste de API.
- Servidor de inferencia compatible con OpenAI: la etiqueta "endpoints_compatible" permite integrar el modelo en aplicaciones existentes que consumen la API de OpenAI (por ejemplo, clientes de chat o pipelines de agentes) cambiando la URL base.
- Evaluacion de modelos "abliterated" en investigacion: util para estudiar el efecto de la eliminacion de rechazos en la calidad de las respuestas, siempre que se disponga de un marco de evaluacion propio.
- Generacion de texto conversacional en entornos aislados: al ejecutarse localmente, el modelo puede usarse en escenarios con requisitos de privacidad donde no se envian datos a servicios externos.
- Fine-tuning posterior sobre la base GGUF o safetensors: el repositorio original en safetensors permite continuar el ajuste con LoRA o QLoRA para dominios especificos, aunque la licencia no disponible es un bloqueo para uso comercial.
- Benchmarking de cuantizaciones: el conjunto de 12 variantes permite comparar calidad y velocidad entre Q2_K, Q4_K_M, Q8_0 y F16 en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de pesos y cuantizacion):
  - F16: ~63 GB (el repo completo pesa 63,0 GB).
  - Q8_0: ~33-35 GB.
  - Q6_K: ~26-28 GB.
  - Q5_K_M / Q5_K_S: ~22-24 GB.
  - Q4_K_M / Q4_K_S / IQ4_XS: ~18-20 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: ~14-16 GB.
  - Q2_K: ~11-12 GB.
- GPU recomendadas: A100 80GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q5_K_M hacia abajo; RTX 3090 (24 GB) o RTX 4080 (16 GB) para Q4_K_M y Q3_K_M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferior; en GPUs de 16 GB con Q3_K_M o Q2_K; en GPUs de 12 GB solo con Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, servidores GGUF compatibles con la API de OpenAI (por la etiqueta "endpoints_compatible"). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; requeririan los safetensors del repo original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, licencia, idiomas) que permitan una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; en produccion debe tratarse como no autorizado hasta confirmar la licencia del repositorio original.
- Idiomas no declarados: no hay garantia de soporte multilingue ni de calidad en castellano.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas.
- El sufijo "Abliterated" implica que el modelo ha sido modificado para reducir rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o no alineado con politicas de seguridad.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Riesgo de alucinacion: no evaluado; al no haber documentacion de entrenamiento ni alineamiento, el riesgo es desconocido.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni informes de uso.
- El nombre del modelo ("Skyfall", "Heretic") no aporta informacion tecnica verificable; procede de un autor no identificado en la informacion disponible.

## Enlaces

- Hugging Face (version GGUF): https://huggingface.co/mradermacher/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-GGUF
- Repositorio original (safetensors): https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated
