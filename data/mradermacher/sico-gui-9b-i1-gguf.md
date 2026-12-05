# mradermacher/Sico-GUI-9B-i1-GGUF

## Resumen

Sico-GUI-9B-i1-GGUF es una cuantizacion en formato GGUF del modelo multimodal microsoft/Sico-GUI-9B, realizada por mradermacher. El modelo original es un vision-language model de aproximadamente 8.950 millones de parametros, disenado especificamente como agente de interfaz grafica (GUI agent) para entornos moviles Android y tareas de computer-use. Resuelve el problema de la automatizacion de interacciones con interfaces de usuario mediante comprension visual de capturas de pantalla y generacion de acciones sobre elementos de la UI.

La relevancia de esta ficha radica en que las cuantizaciones GGUF permiten ejecutar el modelo en hardware de consumo, algo critico para agentes GUI que a menudo necesitan inferencia local o de baja latencia. Esta version concreta emplea cuantizacion con imatrix (i1), lo que segun el autor mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. Existe tambien un repositorio hermano con cuantizaciones estaticas.

El modelo base esta etiquetado con licencia MIT y soporta unicamente el idioma ingles segun la metadata disponible. La cuantizacion esta publicada por mradermacher, no por Microsoft, por lo que las garantias de calidad y soporte recaen sobre el cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (detalles especificos no disponibles) |
| Parametros totales | 8.953.803.264 (aprox. 8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K disponible en este repo; el autor lista Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (con archivo imatrix adicional) |

## Arquitectura y entrenamiento

El modelo base microsoft/Sico-GUI-9B es un vision-language model orientado a tareas de agente GUI y computer-use, con capacidades multimodales que combinan comprension de imagenes (capturas de pantalla) con generacion de texto y acciones. La informacion disponible no detalla la arquitectura interna exacta (composicion del encoder visual, backbone de lenguaje, mecanismo de atencion) ni los datos de entrenamiento, numero de tokens, composicion del dataset o si se aplicaron tecnicas de RLHF/DPO. Tampoco se especifica si emplea decodificacion especulativa u otras innovaciones de inferencia.

La contribucion tecnica de esta ficha concreta es la cuantizacion i1 con imatrix realizada por mradermacher. El flujo de cuantizacion incluye un archivo imatrix (0,1 GB) que permite generar cuantizaciones propias con mejor calidad. Segun el autor, las cuantizaciones IQ suelen ser preferibles a cuantizaciones no-IQ de tamano similar. Los archivos mmproj (necesarios para la parte visual) se alojan en el repositorio estatico hermano, no en este.

## Capacidades

- Comprension visual de capturas de pantalla de interfaces moviles Android.
- Generacion de acciones de agente GUI (gui-agent, mobile-agent, computer-use).
- Razonamiento multimodal vision-lenguaje para interpretar elementos de la UI.
- Capacidades de agente para tareas de automatizacion de interacciones.
- Generacion de texto conversacional (etiqueta conversational).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: implicito por su naturaleza de gui-agent, aunque no se detalla.
- Capacidades multilingues: limitadas a ingles segun la metadata.
- Modo thinking, audio: no disponible.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede interpretar capturas de pantalla y generar acciones sobre elementos de la UI, permitiendo pruebas end-to-end sin scripts fragiles basados en coordenadas fijas.
- Agentes de computer-use en escritorio: integrado en un pipeline de automatizacion, el modelo observa el estado de la pantalla y decide la siguiente accion, adecuado para tareas repetitivas de oficina.
- Asistencia a usuarios moviles: un asistente que comprende la pantalla actual del telefono y guia o ejecuta pasos para completar tareas (configuracion, formularios, navegacion).
- RPA (automatizacion robotica de procesos) con entrada visual: sustituye selectores DOM por comprension visual, util en aplicaciones sin API o con interfaces dinamicas.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF (desde ~4 GB en Q2_K), puede ejecutarse en portatiles o estaciones sin GPU de datacenter, util para privacidad de datos de pantalla.
- Investigacion en agentes GUI: base para experimentar con politicas de accion, evaluacion de trayectorias y aprendizaje por refuerzo sobre entornos moviles.
- Prototipado de automatizacion en entornos aislados: usar la cuantizacion Q4_K_M o Q5_K_M para equilibrar calidad y VRAM en pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion i1-Q2_K ocupa 4,0 GB en disco; el resto de cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, etc.) no reportan tamano en la informacion disponible, pero por el tamano del modelo (8,95 B) se situarian aproximadamente entre 5 y 7 GB segun el tipo.
- GPU recomendadas: no disponible de forma especifica; por el tamano, cabe en GPUs de consumo con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para cuantizaciones bajas y en 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090) para cuantizaciones altas.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion elegida.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el repo declara libreria transformers y endpoints_compatible. Para la parte visual se requieren los archivos mmproj del repositorio estatico.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo pertenece a la categoria de vision-language agents de ~9 B orientados a GUI, donde alternativas habituales serian otros modelos de computer-use de tamano similar; sin embargo, no se aportan datos verificables para comparar parametros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Sico-GUI-9B (este, cuantizado) | 8,95 B | no disponible | MIT | GGUF |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles segun la metadata; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de acciones, especialmente con UIs complejas o poco comunes.
- La cuantizacion i1-Q2_K es de baja calidad (el propio autor sugiere que IQ3_XXS es probablemente mejor); para produccion conviene usar cuantizaciones mayores.
- Los archivos mmproj necesarios para la parte visual estan en el repositorio estatico, no en este; un despliegue incompleto puede perder capacidades multimodales.
- Licencia MIT permite uso comercial, pero el modelo base es de Microsoft y la cuantizacion es de un tercero; no hay garantias de soporte ni de calidad por parte del autor original.
- No se dispone de informacion sobre sesgos, contexto maximo ni limitaciones especificas de produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Sico-GUI-9B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Sico-GUI-9B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Sico-GUI-9B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes del cuantizador: https://huggingface.co/mradermacher/model_requests
