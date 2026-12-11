# mradermacher/EEU-Spark-X2.6-4B-DualMode-Abliterated-i1-GGUF

## Resumen

EEU-Spark-X2.6-4B-DualMode-Abliterated-i1-GGUF es la versión cuantizada en formato GGUF del modelo EEU-Spark-X2.6-4B-DualMode-Abliterated, desarrollado por el colectivo EEU y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 4.100 millones de parametros (4.112.079.360 segun los pesos en safetensors) que incorpora tecnicas de "abliteration" (eliminacion de rechazos) y "biprojection" con preservacion de norma, orientadas a reducir las negativas del modelo a responder ante ciertas peticiones.

El modelo se presenta como "dual-mode", con capacidad declarada de razonamiento y uso como agente, y con una ventana de contexto anunciada de hasta 1 millon de tokens en las etiquetas del repositorio. Esta disponible bajo licencia Apache 2.0 y soporta los idiomas ingles y chino segun la model card. La cuantizacion i1 (imatrix) permite desplegar el modelo en hardware de consumo con tamanos que van desde 1,3 GB en IQ1_S hasta aproximadamente 2,7 GB en Q4_K_M.

La relevancia de esta ficha radica en que se trata de una version optimizada para inferencia local en llama.cpp y entornos compatibles con GGUF, lo que facilita su evaluacion rapida por parte de desarrolladores que necesitan un modelo pequeno con contexto largo y capacidad de agente. No obstante, conviene advertir que la informacion tecnica publicada por el autor es escasa y que muchas especificaciones no estan verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; etiquetas indican "custom_code") |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens (segun etiqueta "1m-context"; no verificado) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q3_K_L, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, IQ4_XS (imatrix i1) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de las etiquetas, que apuntan a un transformer con codigo personalizado ("custom_code") y a un proceso de "abliteration" combinado con "biprojection" y preservacion de norma. La abliteration es una tecnica de modificacion de pesos que busca eliminar la direccion de rechazo en el espacio de activaciones, mientras que la biproyeccion con preservacion de norma sugiere un ajuste cuidadoso para mantener la coherencia del modelo tras la intervencion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El aspecto "dual-mode" hace referencia a la capacidad declarada de operar en dos modos (presumiblemente uno conversacional y otro de razonamiento/agente), aunque no se documenta el mecanismo concreto. La cuantizacion i1 con imatrix ha sido generada por mradermacher a partir de los pesos originales en safetensors, empleando un fichero imatrix para mejorar la calidad de las cuantizaciones de baja precision. No se dispone de informacion sobre innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento declarado mediante el modo dual (etiquetas think, segun la model card).
- Uso como agente y razonamiento multi-paso (etiqueta "agent").
- Capacidad de contexto largo anunciada de hasta 1 millon de tokens.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades matematicas y de codigo: no documentadas de forma especifica.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un portatil con GPU de consumo gracias a sus cuantizaciones de 2,5-2,7 GB (Q4_K_S, Q4_K_M), ofreciendo respuestas multi-turno sin conexion.
- Procesamiento de documentos largos: la ventana de contexto anunciada de 1M tokens permitiria, en teoria, resumir o extraer informacion de documentos extensos, aunque la calidad en contextos muy largos no esta verificada.
- Prototipado de agentes: la etiqueta "agent" sugiere su uso en bucles de razonamiento multi-paso para tareas de automatizacion sencillas, siempre con validacion humana.
- Investigacion sobre alineacion y seguridad: al ser un modelo "abliterated", resulta util para estudiar el efecto de la eliminacion de rechazos en el comportamiento del modelo y en la tasa de respuestas a peticiones sensibles.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (1,5-2,1 GB) permiten ejecucion en CPU o GPUs con poca VRAM para tareas de baja latencia y calidad aceptable.
- Traduccion y generacion bilingue ingles-chino: el soporte declarado de ambos idiomas lo hace adecuado para tareas de traduccion o generacion de contenido en esos pares linguisticos.
- Educacion y demostraciones: su tamano reducido facilita su uso en talleres y cursos sobre cuantizacion y despliegue de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB en IQ1, 1,9-2,1 GB en IQ3, 2,5-2,7 GB en Q4_K, y alrededor de 3,5 GB en Q6_K (estimacion a partir del tamano de los ficheros GGUF).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM; las cuantizaciones IQ2 permiten incluso ejecucion en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EEU-Spark-X2.6-4B-DualMode-Abliterated (i1-GGUF) | 4,1B | 1M (declarado) | Apache 2.0 | GGUF | Modelo abliterated con modo dual |
| Qwen2.5-3B / 7B (GGUF) | 3B / 7B | 32K-128K | Apache 2.0 | GGUF | Alternativa consolidada, benchmarks publicos |
| Llama 3.2 3B (GGUF) | 3B | 128K | Llama 3.2 Community | GGUF | Buena calidad general, licencia restrictiva |
| Phi-3.5-mini (GGUF) | 3,8B | 128K | MIT | GGUF | Fuerte en razonamiento y codigo |

La comparativa es orientativa: no se dispone de benchmarks del modelo EEU que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- La condicion de "abliterated" implica que el modelo puede responder a peticiones que otros modelos rechazan, con el consiguiente riesgo de generar contenido danino, sesgado o inapropiado; no es recomendable su uso en produccion sin filtros adicionales.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones de muy baja precision (IQ1, IQ2) y en contextos largos.
- La ventana de contexto de 1M tokens esta declarada en las etiquetas pero no verificada; el rendimiento real en contextos muy largos puede degradarse.
- El soporte linguistico se limita a ingles y chino segun la model card; el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la legalidad de las modificaciones de pesos.
- La documentacion tecnica es escasa: no hay datos de entrenamiento, benchmarks ni evaluaciones independientes, lo que dificulta una evaluacion rigurosa.
- El repositorio incluye codigo personalizado ("custom_code"), lo que puede requerir versiones especificas de transformers y aumentar el riesgo de incompatibilidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EEU-Spark-X2.6-4B-DualMode-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/EEU-Spark-X2.6-4B-DualMode-Abliterated-GGUF
- Pagina de resumen de mradermacher: https://hf.tst.eu/model#EEU-Spark-X2.6-4B-DualMode-Abliterated-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
