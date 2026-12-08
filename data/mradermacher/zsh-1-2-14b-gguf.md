# mradermacher/ZSH-1.2-14B-GGUF

## Resumen

ZSH-1.2-14B-GGUF es la distribucion en formato GGUF del modelo ZSH-1.2-14B, un modelo de lenguaje conversacional de 14.770.033.664 parametros (aproximadamente 14,8 mil millones) desarrollado originalmente por el usuario helloman7 y cuantizado por mradermacher. El modelo esta construido sobre la arquitectura Qwen2.5, segun indican las etiquetas de la model card, y ha sido sometido a un proceso de "abliteration" que elimina los mecanismos de rechazo y filtrado, dando lugar a una variante sin censura (uncensored).

La relevancia de esta publicacion reside en que ofrece el modelo original en multiples niveles de cuantizacion GGUF (desde Q2_K hasta Q8_0), lo que permite ejecutarlo en hardware de consumo con llama.cpp u otros runners compatibles. El modelo esta orientado a generacion de codigo y conversacion en ingles, y se distribuye bajo licencia Apache 2.0.

Cabe senalar que el repositorio no incluye informacion detallada sobre el proceso de entrenamiento, los datos utilizados ni resultados de benchmarks, por lo que muchos de los datos tecnicos de esta ficha figuran como no disponibles. La fecha de creacion del repositorio es el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2.5 (segun etiquetas de la model card) |
| Parametros totales | 14.770.033.664 (aproximadamente 14,8 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base original se distribuye en safetensors) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2.5, una familia de transformers decoder-only con atencion causal estandar, segun la etiqueta `qwen2.5` de la model card. El modelo original fue publicado por helloman7 y posteriormente cuantizado por mradermacher en formato GGUF mediante su pipeline de conversion (convert_type: hf, quantize_version: 2). Las cuantizaciones son de tipo estatico; el autor indica que las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. La etiqueta "abliterated" indica que el modelo ha sido modificado para eliminar las direcciones de activacion asociadas al rechazo de peticiones, lo que produce una variante sin censura. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Generacion de codigo, segun la etiqueta `code` de la model card.
- Comportamiento sin censura (uncensored) y sin mecanismos de rechazo (abliterated), lo que implica que responde a practicamente cualquier peticion sin filtros de seguridad.
- Capacidades multilingues limitadas al ingles segun el campo `language`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Generacion de codigo en local: el modelo puede emplearse para autocompletar y generar funciones en un entorno de desarrollo integrado, ejecutandose con llama.cpp u Ollama sobre GPU de consumo gracias a las cuantizaciones Q4_K_M (9,1 GB) y Q5_K_M (10,6 GB).
- Asistencia conversacional sin filtros: util para investigacion sobre comportamiento de modelos sin alineamiento de seguridad, analisis de sesgos o estudios de robustez frente a peticiones maliciosas en entornos controlados.
- Prototipado de chatbots en ingles: permite desplegar un asistente conversacional en una maquina con 12-16 GB de VRAM usando cuantizaciones Q4 o Q5, con latencia aceptable para uso interactivo.
- Experimentacion academica sobre abliteration: sirve para comparar el comportamiento del modelo base frente a la variante sin censura en tareas de generacion abierta.
- Generacion de texto creativo sin restricciones: redaccion de ficcion, guiones o contenido narrativo donde los filtros de seguridad de modelos alineados resultan limitantes.
- Evaluacion de cuantizaciones: el repositorio ofrece once niveles de cuantizacion, lo que permite estudiar el impacto de la compresion en la calidad de salida para un modelo de 14,8 B en tareas de codigo y conversacion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, los datos no salen del equipo, lo que resulta adecuado para procesar informacion sensible en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 5,9 GB; Q3_K_M aproximadamente 7,4 GB; IQ4_XS aproximadamente 8,3 GB; Q4_K_M aproximadamente 9,1 GB; Q5_K_M aproximadamente 10,6 GB; Q6_K aproximadamente 12,2 GB; Q8_0 aproximadamente 15,8 GB.
- GPU recomendadas: para Q4_K_M o Q5_K_M basta una RTX 4060 Ti de 16 GB o una RTX 4070 Ti Super; para Q6_K se recomienda una RTX 4080 o RTX 4090; para Q8_0 se necesita una RTX 4090 (24 GB) o una GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones bajas (Q2_K a Q3_K_M) y en tarjetas de 12-16 GB para cuantizaciones medias (Q4 a Q6).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runner compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, aunque el repositorio GGUF no incluye esos formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZSH-1.2-14B-GGUF | 14,8 B | no disponible | Apache 2.0 | GGUF | Variante abliterated/uncensored basada en Qwen2.5 |
| Qwen2.5-14B-Instruct | 14,8 B | 32.768 tokens (segun la familia Qwen2.5) | Apache 2.0 | safetensors, GGUF | Modelo base alineado de referencia de la familia |
| Mistral-Nemo-12B-Instruct | 12 B | 128.000 tokens | Apache 2.0 | safetensors, GGUF | Alternativa europea de tamano similar con contexto largo |

La comparacion con Qwen2.5-14B-Instruct se basa en que ZSH-1.2-14B declara la etiqueta `qwen2.5`, lo que sugiere que deriva de esa familia; sin embargo, no se dispone de datos que confirmen la relacion exacta ni el proceso de ajuste. No se dispone de resultados de benchmarks que permitan comparar el rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): responde a peticiones que los modelos alineados rechazarian, lo que supone un riesgo elevado de generar contenido danino, ilegal o inseguro. No es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual; como todo modelo de lenguaje, puede inventar informacion con aparente seguridad.
- Limitacion idiomatica: solo se declara soporte de ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no documentada: se desconoce la ventana real del modelo, lo que dificulta planificar su uso en tareas de contexto largo.
- Ausencia de benchmarks: no hay datos publicos que permitan estimar su calidad frente a alternativas, lo que desaconseja su adopcion en produccion sin una evaluacion propia.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo aplicable.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun el propio autor; se recomienda Q4_K_M o superior para tareas de codigo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ZSH-1.2-14B-GGUF
- Modelo base original: https://huggingface.co/helloman7/ZSH-1.2-14B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ZSH-1.2-14B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
