# mradermacher/Arsenal-core-12B-GGUF

## Resumen

Arsenal-core-12B-GGUF es la version cuantizada en formato GGUF del modelo Arsenal-core-12B, desarrollado originalmente por el usuario dframes44 y empaquetado para inferencia local por mradermacher. Se trata de un modelo de lenguaje de 12.247.782.400 parametros (aproximadamente 12,2 mil millones) orientado a tareas de ciberseguridad, con la particularidad de estar "abliterated", es decir, con las capas de rechazo eliminadas o atenuadas para reducir las negativas del modelo ante peticiones sensibles. El modelo base se distribuye bajo licencia Apache 2.0.

El repositorio no incluye informacion sobre arquitectura interna, datos de entrenamiento ni proceso de alineacion mas alla de las etiquetas de la model card. La informacion disponible se limita a los metadatos de Hugging Face, el recuento de parametros proveniente de los archivos safetensors y la lista de cuantizaciones GGUF generadas. No se documentan resultados de benchmarks ni capacidades verificadas.

La relevancia de esta ficha radica en que permite evaluar rapidamente la disponibilidad, el peso en disco y las opciones de cuantizacion de un modelo especializado en seguridad ofensiva/defensiva, un nicho con pocas alternativas publicas. No obstante, la ausencia de documentacion tecnica del modelo base obliga a tratar cualquier afirmacion sobre su rendimiento con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 12B segun recuento de parametros; no confirmado en la model card) |
| Parametros totales | 12.247.782.400 (12,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base dframes44/Arsenal-core-12B. Por el recuento de parametros (12,2B) y la etiqueta `transformers`, se trata presumiblemente de un transformer decoder-only, pero la model card no confirma capa de atencion, numero de capas, dimension oculta ni tipo de posicional encoding. Tampoco se documenta si emplea atencion lineal, decodificacion especulativa u otra innovacion.

Respecto al entrenamiento, la unica informacion disponible son las etiquetas `cybersecurity`, `abliterated`, `arsenal` y `ghost-labs`. El termino "abliterated" indica que se ha aplicado una tecnica de edicion de pesos para eliminar la direccion de rechazo en el espacio de activaciones, lo que reduce las negativas del modelo ante contenido potencialmente sensible. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o fine-tuning supervisado. Las cuantizaciones de esta ficha son estaticas; el autor indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de publicacion.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Especializacion declarada en ciberseguridad (etiqueta `cybersecurity`), sin detalle de tareas concretas cubiertas.
- Modelo "abliterated": menor probabilidad de rechazo ante peticiones que el modelo base rechazaria; util para investigacion de seguridad ofensiva y analisis de contenido sensible.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Analisis de vulnerabilidades y redaccion de informes de pentesting: el modelo puede generar descripciones tecnicas de fallos y recomendaciones de mitigacion en ingles, aprovechando su especializacion declarada en ciberseguridad.
- Investigacion en seguridad ofensiva controlada: al estar abliterated, permite explorar respuestas del modelo ante prompts que un modelo alineado rechazaria, util en entornos de laboratorio con sandbox.
- Generacion de reglas de deteccion (Sigma, YARA, Snort): el modelo puede producir borradores de reglas a partir de descripciones de comportamiento malicioso, que el analista debe validar manualmente.
- Formacion y concienciacion: generacion de escenarios de phishing simulados y material didactico en ingles para programas internos de seguridad.
- Asistente de triaje en SOC: borradores de resumen de alertas y clasificacion inicial de incidentes, siempre con revision humana dada la ausencia de benchmarks.
- Despliegue local en estaciones de trabajo aisladas: al distribuirse en GGUF, puede ejecutarse en equipos sin conexion, lo que encaja con requisitos de confidencialidad en entornos de seguridad.
- Experimentacion con cuantizaciones: el rango de Q2_K a Q8_0 permite ajustar el equilibrio calidad/memoria en hardware modesto para pruebas comparativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repositorio GGUF ni los metadatos de Hugging Face incluyen puntuaciones de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de ciberseguridad (por ejemplo, CyberSecEval). Tampoco se aportan comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de archivo GGUF y overhead de contexto):
  - Q2_K (4,9 GB): ~6-7 GB de VRAM.
  - Q3_K_M (6,2 GB): ~8 GB.
  - Q4_K_M (7,6 GB): ~9-10 GB.
  - Q5_K_M (8,8 GB): ~11 GB.
  - Q6_K (10,2 GB): ~12-13 GB.
  - Q8_0 (13,1 GB): ~15-16 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q5; RTX 4090 24 GB para Q8_0 con contexto amplio; A100 40/80 GB o H100 para despliegues concurrentes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_S/Q4_K_M; Q8_0 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que para estos se requeriria el modelo base en safetensors.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparacion se limita a caracteristicas estructurales. Se incluyen alternativas de tamano similar con especializacion en seguridad o uso general, indicando solo datos verificables.

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Arsenal-core-12B (este) | 12,2B | no disponible | Apache 2.0 | Ciberseguridad, abliterated | GGUF en HF |
| WhiteRabbitNeo 13B | ~13B | no disponible | no disponible en esta ficha | Ciberseguridad ofensiva/defensiva | HF (safetensors/GGUF) |
| Mistral-Nemo-Base 12B | 12B | 128k | Apache 2.0 | Uso general | HF, ampliamente soportado |
| Llama 3.1 8B | 8B | 128k | Llama 3.1 Community | Uso general | HF, ecosistema amplio |

La comparacion de rendimiento no es posible por falta de benchmarks publicados del modelo Arsenal-core-12B.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica del modelo base: no se conocen arquitectura, contexto, datos de entrenamiento ni proceso de alineacion, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo elevado de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia de fidelidad factual en tareas de seguridad.
- Modelo "abliterated": la eliminacion de rechazos puede producir contenido danino, ofensivo o tecnicamente incorrecto sin advertencia; requiere supervision humana y uso en entornos controlados.
- Solo ingles declarado: no se garantiza calidad en castellano ni en otros idiomas.
- Contexto desconocido: no se puede planificar el uso en conversaciones largas o documentos extensos sin verificar empiricamente la ventana real.
- Licencia Apache 2.0: permite uso comercial, pero el autor del modelo base no ofrece garantias ni asume responsabilidad; conviene revisar la model card original por si anade restricciones de uso aceptable.
- Cuantizaciones estaticas unicamente: no hay versiones imatrix/ponderadas, lo que puede penalizar la calidad en cuantizaciones bajas (Q2_K, Q3_K_S).
- Repositorio con 0 descargas y 0 likes en el momento del registro: sin validacion comunitaria ni reportes de uso.
- El uso de un modelo abliterated en produccion puede violar politicas de proveedores cloud o de plataformas; verificar terminos antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Arsenal-core-12B-GGUF
- Modelo base: https://huggingface.co/dframes44/Arsenal-core-12B
- Pagina de descargas del autor: https://hf.tst.eu/model#Arsenal-core-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
