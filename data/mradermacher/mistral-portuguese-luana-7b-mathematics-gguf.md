# mradermacher/Mistral-portuguese-luana-7b-Mathematics-GGUF

## Resumen

Mistral-portuguese-luana-7b-Mathematics-GGUF es la version cuantizada en formato GGUF del modelo rhaymison/Mistral-portuguese-luana-7b-Mathematics, un modelo de lenguaje de 7.241.732.096 parametros especializado en matematicas y en idioma portugues. La cuantizacion la realiza mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, a partir del modelo base afinado por rhaymison sobre el dataset rhaymison/orca-math-portuguese-64k.

El modelo parte de la familia Mistral (arquitectura transformer decoder-only de 7B) y ha sido ajustado especificamente para resolver problemas matematicos en portugues, lo que lo convierte en una opcion practica para aplicaciones educativas, tutoria matematica y procesamiento de texto tecnico en portugues que requieran ejecucion local en hardware modesto.

Su relevancia actual radica en que permite desplegar un modelo matematico en portugues en GPUs de consumo gracias a las cuantizaciones GGUF (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), con licencia Apache 2.0 que facilita su uso comercial y su integracion en herramientas como llama.cpp, Ollama o servidores compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo base rhaymison/Mistral-portuguese-luana-7b-Mathematics deriva de la arquitectura Mistral de 7B parametros, un transformer decoder-only con atencion por ventanas deslizantes y Grouped-Query Attention, caracteristico de la familia Mistral 7B. Sobre esa base, rhaymison realizo un ajuste fino supervisado utilizando el dataset rhaymison/orca-math-portuguese-64k, un conjunto de datos de problemas matematicos en portugues de aproximadamente 64.000 ejemplos, orientado a mejorar el razonamiento matematico y la resolucion de problemas en ese idioma.

Esta version concreta es una cuantizacion estatica generada por mradermacher mediante herramientas de conversion de Hugging Face a GGUF (convert_type: hf), con cuantizacion de tensores de salida. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Existe tambien una variante con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Mistral-portuguese-luana-7b-Mathematics-i1-GGUF, que suele ofrecer mejor calidad por tamano que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto en portugues con enfasis en contenido matematico.
- Resolucion de problemas matematicos: aritmetica, algebra, problemas verbales y razonamiento paso a paso en portugues.
- Conversacion multi-turno (etiqueta conversational en los metadatos del Hub).
- Formato de chat compatible con plantillas de la familia Mistral.
- Ejecucion local mediante llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite servir el modelo con APIs compatibles con OpenAI.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Tutoria matematica en portugues para estudiantes: el modelo puede explicar paso a paso la resolucion de problemas aritmeticos y algebraicos en portugues, aprovechando su ajuste fino sobre orca-math-portuguese-64k para generar explicaciones didacticas.
- Asistente educativo embebido en aplicaciones moviles o de escritorio: con cuantizaciones Q4_K_M de 4,5 GB puede ejecutarse en portatiles con GPU de consumo, permitiendo tutoria offline sin conexion.
- Generacion automatica de ejercicios y problemas matematicos en portugues: util para plataformas de e-learning que necesiten bancos de problemas con soluciones razonadas.
- Procesamiento de documentacion tecnica en portugues: extraccion y resolucion de calculos presentes en informes, facturas o textos tecnicos en ese idioma.
- Chatbot de soporte para consultas cuantitativas en portugues: atencion a usuarios que planteen dudas de calculo, porcentajes, intereses o conversiones dentro de una conversacion multi-turno.
- Prototipado rapido de aplicaciones NLP en portugues: gracias a la licencia Apache 2.0 y al formato GGUF, sirve como base para experimentos de investigacion o productos internos sin coste de licencia.
- Servicio de inferencia local con API compatible con OpenAI: el tag endpoints_compatible permite desplegarlo en infraestructura propia y consumirlo desde clientes que ya usen el esquema de la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 2,8 GB; Q3_K_M aproximadamente 3,6 GB; Q4_K_M aproximadamente 4,5 GB; Q5_K_M aproximadamente 5,2 GB; Q6_K aproximadamente 6,0 GB; Q8_0 aproximadamente 7,8 GB; f16 aproximadamente 14,6 GB (tamanos de fichero del repositorio, a los que hay que sumar el overhead de contexto KV).
- GPU recomendadas: para f16 o Q8_0, GPUs con 16 GB o mas (RTX 4080/4090, A10, A100, H100); para Q4_K_M o Q5_K_M, GPUs de 8 GB en adelante (RTX 3060 8 GB, RTX 4060, RTX 4070).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q4_K_M o inferiores; en tarjetas de 6 GB con Q3_K_M o Q2_K; tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (tag endpoints_compatible), y variantes derivadas de llama.cpp como llama-cpp-python. El modelo base puede servirse tambien con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-portuguese-luana-7b-Mathematics-GGUF (este) | 7,24B | no disponible | Matematicas en portugues | Apache 2.0 | GGUF en Hugging Face |
| rhaymison/Mistral-portuguese-luana-7b-Mathematics (base) | 7,24B | no disponible | Matematicas en portugues | Apache 2.0 | Safetensors en Hugging Face |
| mradermacher/Mistral-portuguese-luana-7b-Mathematics-i1-GGUF | 7,24B | no disponible | Matematicas en portugues (imatrix) | Apache 2.0 | GGUF imatrix en Hugging Face |
| Mistral-7B-v0.1 (familia original) | 7,24B | 8.192 tokens (segun documentacion publica de Mistral) | Proposito general multilingue | Apache 2.0 | Multiples formatos |

La comparativa se limita a variantes del mismo modelo base, ya que en la informacion proporcionada no se detallan otros modelos matematicos en portugues con los que contrastar rendimiento. No hay datos de benchmarks que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Mistral 7B y de un dataset matematico en portugues, puede heredar sesgos del corpus original y del dataset de ajuste.
- Riesgo de alucinacion: como cualquier modelo de 7B, puede generar razonamientos matematicos incorrectos con apariencia de plausibilidad; no debe usarse como unica fuente de verdad en contextos criticos sin verificacion.
- Limitaciones de idioma: el modelo esta ajustado exclusivamente para portugues (tag pt); su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- Longitud de contexto: no disponible en la informacion proporcionada; conviene verificar la configuracion del modelo base antes de usarlo en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar las condiciones del modelo base y del dataset orca-math-portuguese-64k por si imponen requisitos adicionales.
- Caveat de produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior, o las variantes imatrix del repositorio i1-GGUF.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que dependan de esas capacidades sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mistral-portuguese-luana-7b-Mathematics-GGUF
- Modelo base: https://huggingface.co/rhaymison/Mistral-portuguese-luana-7b-Mathematics
- Variante imatrix: https://huggingface.co/mradermacher/Mistral-portuguese-luana-7b-Mathematics-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/rhaymison/orca-math-portuguese-64k
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mistral-portuguese-luana-7b-Mathematics-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
