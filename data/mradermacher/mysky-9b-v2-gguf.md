# mradermacher/MySky-9B-v2-GGUF

## Resumen

MySky-9B-v2 es un modelo vision-language de tipo merged orientado a computer use, es decir, a la interaccion con interfaces graficas de escritorio y con agentes GUI. Lo desarrolla syding9 y esta construido sobre un transformer con aproximadamente 8.953.803.264 parametros de pesos completos (unos 9B), segun los metadatos del Hub. La arquitectura declarada en las etiquetas incluye capacidades full-duplex, algo poco comun en modelos de este tamano y relevante para agentes que deben procesar flujos continuos de pantalla y comandos.

Esta ficha documenta la distribucion GGUF publicada por mradermacher el 24 de diciembre de 2026, que incluye cuantizaciones estaticas desde Q2_K hasta f16, ademas de dos variantes del proyector multimodal (mmproj-Q8_0 y mmproj-f16). El modelo base es syding9/MySky-9B-v2 y la informacion disponible esta limitada al README de la cuantizacion y a los metadatos del Hub: no se publican detalles de entrenamiento, licencia ni benchmarks en la informacion proporcionada.

Su relevancia actual radica en que los modelos de agentes GUI de ~9B pueden ejecutarse en GPU de consumo con cuantizaciones Q4_K_M (~5,8 GB) y Q5_K_M (~6,6 GB), lo que facilita prototipado local de automatizacion de escritorio sin depender de APIs externas. No obstante, la ausencia de licencia explicita y de evaluaciones publicadas obliga a tratarlo con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language con etiqueta full-duplex (detalles de bloques no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj-Q8_0 y mmproj-f16; existe tambien variante imatrix (i1-GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (carpeta de 83,5 GB en el repo, con todas las cuantizaciones); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que MySky-9B-v2 es un modelo merged (tag "merged"), lo que sugiere una fusion de pesos de otros modelos, aunque no se detalla que tecnicas de merge se emplearon. Las etiquetas del Hub y de la model card describen un vision-language model con soporte full-duplex, computer-use, gui-agent y desktop-agent, lo que apunta a un transformer multimodal que combina un codificador visual con un modelo de lenguaje; el proyector multimodal se distribuye por separado en los ficheros mmproj.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas concretas (por ejemplo, decodificacion especulativa o atencion lineal). Tampoco se indica la longitud de contexto ni la arquitectura exacta del backbone de lenguaje. El autor de la cuantizacion indica que las cuantizaciones estaticas se han generado con quantize_version 2 y output_tensor_quantised 1, y que existen cuantizaciones ponderadas/imatrix en el repositorio mradermacher/MySky-9B-v2-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Comprension de imagenes y capturas de pantalla como modelo vision-language (proyector multimodal incluido en mmproj).
- Computer use: interaccion con interfaces graficas y agentes de escritorio (tags computer-use, gui-agent, desktop-agent).
- Procesamiento full-duplex segun la etiqueta del modelo, orientado a flujos continuos de entrada (grabacion de pantalla y comandos) aunque no se detallan mecanismos concretos.
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible") y con la libreria transformers y llama.cpp/GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y modo "thinking": no disponible en la informacion proporcionada.
- Vision y audio: vision si (vision-language-model); audio no disponible.
- Multilingue: solo ingles segun la model card.

## Casos de uso

- Automatizacion de tareas de escritorio repetitivas: dado que el modelo tiene etiquetas gui-agent y desktop-agent, puede utilizarse para interpretar capturas de pantalla y decidir la siguiente accion (clic, escritura, navegacion) en flujos de trabajo internos, como rellenar formularios o lanzar aplicaciones.
- Agentes de navegador web: el modelo puede analizar el estado visual de una pagina y coordinar acciones sobre elementos de la interfaz; su tamano de ~9B permite ejecutarlo en local para pruebas de agentes sin costes de API.
- Asistencia en soporte tecnico con capturas de pantalla: el usuario envia una captura de un error y el modelo describe el problema en ingles y propone pasos; el contexto multimodal es suficiente para diagnosticar pantallas de error o dialogos de sistema.
- Prototipado de asistentes full-duplex: la etiqueta full-duplex sugiere idoneidad para experimentos con interacciones continuas (por ejemplo, transcripcion de acciones de pantalla y respuesta en tiempo casi real), aunque el rendimiento real no esta documentado.
- Generacion de datos sinteticos para entrenar policy models de GUI: el modelo puede etiquetar capturas con descripciones de acciones, acelerando la creacion de datasets de trayectorias de escritorio dentro de pipelines de investigacion.
- Evaluacion local de agentes de computer use en entornos aislados (maquinas virtuales o contenedores con escritorio remoto): la disponibilidad de cuantizaciones Q4_K_M (~5,8 GB) y Q5_K_M (~6,6 GB) permite desplegar el modelo en una sola GPU de consumo para pruebas de seguridad y reproducibilidad antes de llevarlo a produccion.
- Demostraciones interactivas de VLM en portatiles con GPU RTX: al existir variantes Q2_K de 4 GB, es posible ejecutarlo en equipos con 6-8 GB de VRAM para prototipos academicos, siempre que se acepte la perdida de calidad de las cuantizaciones bajas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos GGUF, sin contar overhead de contexto y KV cache): Q2_K ~4,0 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,8 GB; Q3_K_L ~5,1 GB; IQ4_XS ~5,4 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_S ~6,4 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB. El proyector multimodal anade 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16).
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) dejan margen amplio para contexto largo y cache KV; una RTX 4060 Ti de 16 GB o una RTX 4080 de 16 GB son suficientes para Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con cuantizaciones Q3 o Q4_K_S (con contexto corto) y en tarjetas de 12-16 GB con Q4_K_M/Q5_K_M.
- Opciones de despliegue: llama.cpp y Ollama (GGUF nativo); tambien es compatible con endpoints de inferencia segun la etiqueta del Hub. Para vLLM o TGI convendria usar el modelo base en formato transformers (syding9/MySky-9B-v2), dado que esta publicacion es solo GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota sobre disco: el repositorio GGUF ocupa 83,5 GB porque incluye todas las cuantizaciones; en produccion solo se descargaria la variante elegida mas el mmproj correspondiente.

## Comparativa con modelos similares

En la informacion proporcionada no se incluyen modelos comparables especificos con datos verificables (parametros, contexto, rendimiento, licencia). Se indica "no disponible" para una comparativa cuantitativa. Como referencia estructural, el propio modelo base syding9/MySky-9B-v2 es el punto de partida en formato transformers, pero no se dispone de sus metricas ni de alternativas evaluadas en la misma informacion.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MySky-9B-v2 (GGUF) | ~8,95B | no disponible | no disponible | no disponible | GGUF en HF (esta publicacion) y modelo base en transformers |
| syding9/MySky-9B-v2 | ~8,95B (base) | no disponible | no disponible | no disponible | HF transformers |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: sin terminos explicitos no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Solo ingles: la model card declara unicamente el idioma en, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Modelo merged sin documentacion de entrenamiento: no se conocen los datasets, el proceso de alineacion ni los posibles sesgos heredados de los modelos fusionados.
- Riesgo de alucinacion en tareas de computer use: al no haber benchmarks publicados, no hay evidencia de fiabilidad en la prediccion de acciones sobre GUI; en agentes de escritorio un error de accion puede tener consecuencias reales (borrado, compras, envio de datos), por lo que se recomienda ejecucion en entorno aislado y supervision humana.
- Longitud de contexto desconocida: dificulta planificar agentes que requieran historiales largos de capturas y comandos.
- Cuantizaciones bajas (Q2_K, Q3_*) degradan la calidad; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como equilibrio velocidad/calidad, y Q8_0/f16 para maxima calidad.
- El proyector multimodal es un fichero separado (mmproj): si no se carga junto con los pesos, se pierden las capacidades de vision, algo critico para un modelo orientado a computer use.
- Repositorio de 83,5 GB: hay que seleccionar los ficheros concretos al descargar para no consumir disco innecesariamente.
- Ausencia de resultados de benchmarks y de detalles de arquitectura limita la evaluacion objetiva frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MySky-9B-v2-GGUF
- Modelo base: https://huggingface.co/syding9/MySky-9B-v2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/MySky-9B-v2-i1-GGUF
- Pagina de descarga y vision general de cuantizaciones: https://hf.tst.eu/model#MySky-9B-v2-GGUF
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke citado en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del patrocinador (nethype GmbH): https://www.nethype.de/
