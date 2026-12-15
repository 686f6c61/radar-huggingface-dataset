# mradermacher/insight-1-26b-GGUF

## Resumen

insight-1-26b es un modelo de lenguaje de 25.233.142.046 parametros (aproximadamente 25,2 mil millones) especializado en interpretacion de resultados de laboratorio y analiticas de sangre, desarrollado por kantesti. La version aqui documentada es una cuantizacion GGUF estatica publicada por mradermacher a partir del modelo base `kantesti/insight-1-26b`, orientada a su despliegue en entornos locales y de produccion con llama.cpp y derivados.

El modelo esta disenado para el ambito sanitario y de laboratorio clinico, con soporte multilingue en 30 idiomas (entre ellos espanol, ingles, aleman, frances, turco, arabe, chino, japones o hindi) y entrenado sobre el dataset `kantesti/insight-1-lab-reports`. Los tags de la model card lo vinculan a la familia arquitectonica de Gemma 4 y al ecosistema de fine-tuning de Unsloth, aunque la model card no detalla la arquitectura exacta ni la longitud de contexto.

Su relevancia actual radica en que ofrece una alternativa cuantizada y ejecutable localmente para tareas de interpretacion de informes clinicos, un nicho donde la privacidad de los datos del paciente y la capacidad de despliegue on-premise son requisitos criticos. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tags de la model card apuntan a la familia Gemma 4) |
| Parametros totales | 25.233.142.046 (aprox. 25,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | 30: tr, en, de, fr, es, it, pt, nl, pl, ru, ar, ro, el, az, uk, zh, ja, ko, hi, id, vi, fa, he, th, cs, hu, sv, bg, da, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |
| Modelo base | kantesti/insight-1-26b |
| Tamano del repositorio | 184,9 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo, el numero de tokens de entrenamiento, la composicion del dataset mas alla de su nombre (`kantesti/insight-1-lab-reports`), ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. Los tags incluyen referencias a `gemma4` y `unsloth`, lo que sugiere que el modelo base se construyo sobre una arquitectura de la familia Gemma 4 y que el ajuste se realizo con el framework Unsloth, pero no hay confirmacion explicita en la informacion disponible.

La presencia de ficheros `mmproj` (multi-modal supplement) en el repositorio GGUF indica que el modelo incorpora un componente multimodal, previsiblemente vision, aunque la model card no especifica que modalidades soporta ni como se integra el proyector. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Interpretacion de resultados de laboratorio y analiticas de sangre, segun los tags y el dataset de entrenamiento.
- Generacion de texto conversacional en 30 idiomas, con foco en turco, ingles, espanol y principales lenguas europeas y asiaticas.
- Capacidad multimodal aparente: el repositorio incluye ficheros `mmproj` (proyector multimodal) en cuantizaciones Q8_0 y f16, lo que sugiere soporte de entrada de imagenes, aunque la model card no lo detalla.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional (tag `conversational`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Interpretacion de analiticas en aplicaciones de salud personal: el modelo puede recibir informes de laboratorio y generar explicaciones en lenguaje natural para el paciente en cualquiera de los 30 idiomas soportados, aprovechando su entrenamiento especifico en el dataset `insight-1-lab-reports`.
- Asistencia a profesionales sanitarios en la revision de paneles de sangre: integrado en un sistema de historia clinica electronica, el modelo puede resumir valores fuera de rango y sugerir correlaciones clinicas, con el medico como validador final.
- Despliegue on-premise en hospitales y laboratorios: al estar disponible en GGUF, el modelo puede ejecutarse en servidores locales sin enviar datos de pacientes a la nube, cumpliendo requisitos de privacidad y RGPD.
- Traduccion y localizacion de informes clinicos: su cobertura de 30 idiomas permite generar versiones de un mismo informe de laboratorio para pacientes de distintas nacionalidades sin depender de servicios externos.
- Chatbot de orientacion preanalitica: el modelo puede responder preguntas frecuentes sobre preparacion de pruebas (ayuno, medicacion, horarios) y explicar que significa cada parametro de un analisis, en conversaciones multi-turno.
- Procesamiento por lotes de informes para investigacion epidemiologica: con cuantizaciones Q4_K_M o Q5_K_M (16,9-19,2 GB), el modelo puede ejecutarse en GPU de gama alta para extraer y normalizar informacion de miles de informes en un pipeline offline.
- Integracion en aplicaciones moviles o de escritorio: las cuantizaciones Q2_K (10,7 GB) y Q3_K_S (12,3 GB) permiten ejecutar el modelo en equipos con 16 GB de RAM o VRAM, habilitando asistentes de salud locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K ~10,7 GB; Q3_K_S ~12,3 GB; Q3_K_M ~13,4 GB; Q3_K_L ~13,9 GB; IQ4_XS ~14,2 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB; Q5_K_S ~18,1 GB; Q5_K_M ~19,2 GB; Q6_K ~22,7 GB; Q8_0 ~27,0 GB. A estas cifras hay que sumar el proyector multimodal (0,9-1,3 GB) si se usa la entrada de imagenes.
- GPU recomendadas: para Q8_0 y Q6_K, GPU de 32 GB o mas (A100 40 GB, H100, RTX 5090); para Q4_K_M y Q5_K_M, GPU de 24 GB (RTX 4090, RTX 3090, A10G); para Q3_K_S y Q2_K, GPU de 12-16 GB (RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_M; en RTX 4070 Ti Super (16 GB) con Q3_K_S o Q4_K_S; en GPUs de 12 GB solo con Q2_K o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La tabla siguiente recoge unicamente los datos verificables del modelo frente a su modelo base.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| insight-1-26b-GGUF (esta ficha) | 25,2 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas de mradermacher |
| kantesti/insight-1-26b | 25,2 B | no disponible | Apache 2.0 | safetensors | Modelo base original |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la informacion disponible |

## Limitaciones y advertencias

- Ambito clinico: el modelo esta especializado en interpretacion de analiticas, pero no se documentan validaciones clinicas ni certificaciones regulatorias; cualquier uso en salud requiere supervision profesional.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar interpretaciones incorrectas de valores de laboratorio; no debe usarse como unico criterio diagnostico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto: no documentada, lo que impide planificar usos con informes muy extensos o historiales largos.
- Idiomas: aunque se listan 30 idiomas, no hay datos de calidad por idioma; el turco y el ingles parecen ser los idiomas principales por el origen del proyecto (kantesti).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento pueden tener condiciones adicionales no reflejadas en esta ficha.
- Cuantizaciones de baja calidad: las versiones Q2_K y Q3_K pueden degradar notablemente la precision en tareas clinicas; se recomienda Q4_K_M o superior para produccion.
- Componente multimodal: la presencia de ficheros mmproj sugiere vision, pero no se documenta su funcionamiento ni su calidad.
- Repositorio de 184,9 GB: el espacio en disco necesario para descargar todas las cuantizaciones es elevado; conviene descargar solo el fichero GGUF requerido.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/insight-1-26b-GGUF
- Modelo base: https://huggingface.co/kantesti/insight-1-26b
- Pagina de descargas de cuantizaciones: https://hf.tst.eu/model#insight-1-26b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-1-lab-reports
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
