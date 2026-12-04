# mradermacher/Qwensploit-V2-27B-heretic-i1-GGUF

## Resumen

Qwensploit-V2-27B-heretic-i1-GGUF es una coleccion de cuantizaciones GGUF, generadas con imatrix, del modelo dsdsdewe/Qwensploit-V2-27B-heretic. El trabajo de cuantizacion lo realiza mradermacher, un autor habitual en el ecosistema GGUF, mientras que el modelo base deriva de la familia Qwen (etiquetado como "qwen3.8" en los tags) y esta especializado en ciberseguridad. El modelo base se presenta como un ajuste con tecnicas de "abliteration" (etiquetas heretic, ablation, reduced-refusals), orientado a reducir los rechazos del modelo original en tareas de seguridad ofensiva y defensiva.

El paquete incluye 27.320.697.856 parametros (unos 27,3 mil millones) en el modelo original en safetensors, y ofrece cuantizaciones que van desde i1-Q2_K (11,3 GB) hasta i1-Q6_K (22,5 GB). El repositorio completo ocupa 220,5 GB e incluye tambien un fichero imatrix para generar cuantizaciones propias. La model card indica que se trata de un modelo de vision, con ficheros mmproj (si existen) alojados en el repositorio estatico paralelo.

Su relevancia actual radica en que permite ejecutar un modelo de 27B especializado en ciberseguridad con rechazos reducidos en hardware de consumo, mediante llama.cpp u otros motores compatibles con GGUF. La licencia es "see-base-models" (other), por lo que las condiciones de uso comercial dependen de los terminos del modelo base y deben verificarse antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, tag "qwen3.8"); detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | see-base-models (other); enlace a licencia del modelo base Qwensploit-V2-27B-CyberSecurity-Qwen3.8 |
| Formato de pesos | GGUF (cuantizaciones); el base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la pertenencia a la familia Qwen (tag "qwen3.8") y del tamaño de 27,3B parametros. El modelo base dsdsdewe/Qwensploit-V2-27B-heretic incorpora tecnicas de "abliteration" (etiquetas heretic, ablation, reduced-refusals), un proceso que modifica los pesos para reducir la tendencia del modelo a rechazar peticiones, sin reentrenar desde cero. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La contribucion tecnica de este repositorio concreto es la cuantizacion con imatrix (importance matrix), que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas. La model card menciona que las cuantizaciones estaticas equivalentes estan en un repositorio paralelo, y que, al tratarse de un modelo de vision, los ficheros mmproj (si los hay) se alojan en ese repositorio estatico. No se documentan innovaciones adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto conversacional en ingles, con foco en dominios de ciberseguridad.
- Razonamiento y asistencia tecnica en tareas de seguridad (analisis, explicacion de conceptos, apoyo a auditorias), segun la especializacion declarada del modelo base.
- Reduccion de rechazos ("reduced-refusals") gracias al proceso de abliteration, lo que amplia el rango de peticiones que el modelo esta dispuesto a responder.
- Capacidad de vision declarada en la model card (modelo multimodal; ficheros mmproj en el repositorio estatico), aunque no se detallan las tareas de vision soportadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de vulnerabilidades en laboratorio: el modelo, al tener rechazos reducidos y especializacion en ciberseguridad, puede ayudar a interpretar informes de escaneo y explicar tecnicas de explotacion en entornos controlados de pentesting.
- Formacion y concienciacion en seguridad: generar escenarios de phishing simulados y explicaciones de tecnicas de ingenieria social para programas internos de formacion.
- Asistente de respuesta a incidentes: resumir alertas de SIEM, proponer pasos de triaje y redactar notas de incidente, ejecutandose en local con cuantizacion i1-Q4_K_M (17,1 GB) para mantener la confidencialidad de los datos.
- Analisis de codigo con fines de seguridad: revisar fragmentos de codigo en busca de patrones inseguros y sugerir mitigaciones, aprovechando su orientacion a seguridad.
- Apoyo a red teaming autorizado: generar hipotesis de ataque y tecnicas de evasion en el marco de ejercicios contratados, con la ventaja de que el modelo corre en infraestructura propia.
- Despliegue en estaciones de trabajo con GPU de consumo: al ofrecer cuantizaciones desde 11,3 GB, permite ejecutar un modelo de 27B en equipos con 12-16 GB de VRAM usando llama.cpp u Ollama, sin depender de APIs externas.
- Procesamiento de capturas o documentacion tecnica con vision: si se usa el mmproj del repositorio estatico, puede analizar imagenes de dashboards o diagramas de red en tareas de documentacion de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF mas overhead. i1-Q2_K ~11,3 GB; i1-IQ3_M ~13,1 GB; i1-Q4_K_S ~15,9 GB; i1-Q4_K_M ~17,1 GB; i1-Q5_K_M ~19,7 GB; i1-Q6_K ~22,5 GB.
- GPU recomendadas: para i1-Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten cargar el modelo completo en VRAM. Para cuantizaciones mayores (Q5/Q6) se recomienda A100 40/80 GB, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas para cuantizaciones Q3/IQ3 y Q4_K_S; en tarjetas de 12 GB solo con Q2_K o descarga parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (no verificado para esta variante).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwensploit-V2-27B-heretic-i1-GGUF | 27,3B | no disponible | Ciberseguridad, rechazos reducidos | see-base-models (other) | GGUF |
| Qwensploit-V2-27B-heretic (base) | 27,3B | no disponible | Ciberseguridad, rechazos reducidos | other | safetensors |
| Qwensploit-V2-27B-CyberSecurity-Qwen3.8 | no disponible | no disponible | Ciberseguridad | other | no disponible |

No se dispone de datos de rendimiento comparado con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado con rechazos reducidos: puede generar contenido ofensivo o peligroso si se usa fuera de entornos autorizados; requiere politicas de uso y supervision humana.
- Riesgo de alucinacion: como cualquier LLM, puede inventar comandos, CVEs, referencias o tecnicas inexistentes; verificar siempre sus salidas tecnicas.
- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto: no disponible; conviene probar empiricamente antes de disenar flujos con contextos largos.
- Licencia: "see-base-models" (other), con enlace a la licencia del modelo base; es imprescindible revisar los terminos del modelo base y de Qwen antes de cualquier uso comercial.
- Procedencia de los datos: el modelo base y sus ajustes no documentan dataset ni proceso de entrenamiento en la informacion disponible, lo que dificulta evaluar sesgos y calidad.
- Cuantizaciones de baja precision (Q2, IQ2) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Fecha de creacion del repositorio (2026-11-27) y ausencia de likes: la validacion comunitaria es practicamente nula; tratar con cautela.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/Qwensploit-V2-27B-heretic-i1-GGUF
- Modelo base: https://huggingface.co/dsdsdewe/Qwensploit-V2-27B-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwensploit-V2-27B-heretic-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Qwensploit-V2-27B-heretic-i1-GGUF
- Licencia del modelo base (Qwensploit-V2-27B-CyberSecurity-Qwen3.8): https://huggingface.co/xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
