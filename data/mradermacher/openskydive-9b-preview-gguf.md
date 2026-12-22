# mradermacher/OpenSkydive-9B-preview-GGUF

## Resumen

OpenSkydive-9B-preview es un modelo de vision-lenguaje (VLM) orientado a computer use, es decir, a controlar interfaces graficas de escritorio mediante agentes GUI. Lo desarrolla approximatelabs y esta disponible como research preview; esta ficha corresponde a la cuantizacion GGUF publicada por mradermacher a partir del modelo base approximatelabs/OpenSkydive-9B-preview. El modelo combina percepcion visual de la pantalla con generacion de acciones de control (clics, teclado, desplazamiento), actuando como politica motora para agentes de escritorio.

Con 9.197.093.888 parametros (aproximadamente 9,2 mil millones), se situa en la categoria de modelos 9B, un tamano que permite cuantizacion agresiva y despliegue en GPU de consumo. La etiqueta real-time y su enfasis en motor-policy sugieren un diseno pensado para bucles de interaccion de baja latencia, donde el modelo observa el estado de la pantalla y emite la siguiente accion. La licencia es de tipo research preview con componentes upstream CC-BY-4.0 y MIT, lo que condiciona su uso en produccion.

La relevancia actual radica en el auge de los agentes que operan ordenadores (computer-use agents): modelos capaces de interpretar capturas de pantalla y ejecutar tareas en entornos reales sin APIs especificas. OpenSkydive-9B-preview se posiciona como una alternativa abierta y ligera frente a modelos propietarios de mayor tamano para este tipo de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | research-preview-upstream-lumine2-ccby4-mit (other) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su naturaleza de vision-language model y su proposito como politica motora para agentes GUI. Los metadatos indican que el modelo base se distribuye con la libreria transformers y que la version GGUF incluye un proyector multimodal (mmproj) separado, lo que confirma una arquitectura multimodal con codificador visual y modelo de lenguaje acoplados mediante un proyector.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La etiqueta real-time y el enfasis en motor-policy apuntan a un entrenamiento orientado a la prediccion de acciones de control de escritorio a partir de observaciones visuales, pero no se proporcionan cifras concretas.

## Capacidades

- Percepcion visual de capturas de pantalla para interpretar el estado de una interfaz grafica.
- Generacion de acciones de control de escritorio (clics, movimiento de raton, teclado, desplazamiento) como politica motora.
- Soporte de agentes GUI y computer use en entornos de escritorio.
- Razonamiento multimodal orientado a tareas de interaccion paso a paso.
- Capacidad conversacional (etiqueta conversational en los metadatos).
- Diseno orientado a inferencia en tiempo real (etiqueta real-time).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas repetitivas de escritorio: el modelo observa la pantalla y emite acciones para completar flujos como rellenar formularios o navegar menus, adecuado por su naturaleza de politica motora para agentes GUI.
- Agentes de computer use en investigacion: permite experimentar con agentes que operan ordenadores reales sin depender de APIs propietarias, gracias a su disponibilidad abierta como research preview.
- Pruebas de usabilidad y QA de interfaces: un agente basado en el modelo puede recorrer una aplicacion, detectar elementos visuales y ejecutar interacciones para validar flujos de usuario.
- Asistentes de accesibilidad: el modelo puede traducir instrucciones en lenguaje natural a acciones concretas sobre la interfaz, ayudando a usuarios con dificultades motoras.
- Automatizacion de procesos robóticos de escritorio (RPA) asistida por vision: sustituye selectores fragiles por interpretacion visual de la pantalla, lo que aporta robustez ante cambios de layout.
- Evaluacion y benchmarking de agentes GUI: al ser un modelo ligero de 9B cuantizable, sirve como referencia reproducible en experimentos academicos sobre control de escritorio.
- Prototipado rapido en GPU de consumo: gracias a las cuantizaciones GGUF (desde 4,1 GB en Q2_K), permite desplegar un agente GUI en equipos modestos para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,1 GB; Q3_K_S ~4,5 GB; Q3_K_M ~4,9 GB; Q3_K_L ~5,3 GB; IQ4_XS ~5,5 GB; Q4_K_S ~5,6 GB; Q4_K_M ~5,9 GB; Q5_K_S ~6,6 GB; Q5_K_M ~6,8 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB. A esto hay que sumar el proyector multimodal mmproj (0,7 GB en Q8_0 o 1,0 GB en f16) y el espacio para el contexto KV.
- GPU recomendadas: no especificadas por el autor. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPU de consumo de 8-12 GB; Q8_0 requiere ~10 GB mas overhead; f16 requiere GPU de 24 GB o superior (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q4 o inferiores; en 6 GB solo con cuantizaciones Q2/Q3 y contexto reducido.
- Opciones de despliegue: llama.cpp y Ollama para los ficheros GGUF; el modelo base puede servirse con transformers, vLLM o TGI si el soporte multimodal esta disponible (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles. La etiqueta real-time sugiere objetivos de baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a aspectos estructurales conocidos:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenSkydive-9B-preview (GGUF) | ~9,2B | No disponible | research-preview-upstream-lumine2-ccby4-mit | GGUF en Hugging Face (mradermacher) |
| Modelos computer-use propietarios | No disponible | No disponible | Propietaria | Solo via API |
| Otros VLM abiertos de ~7-9B | No disponible | No disponible | Variables | Hugging Face |

No se identifican en la informacion proporcionada alternativas abiertas concretas de la misma categoria (agentes GUI / computer use) con las que comparar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Licencia de research preview: la denominacion research-preview-upstream-lumine2-ccby4-mit y la etiqueta license:other indican restricciones; es necesario revisar los terminos upstream antes de cualquier uso comercial.
- Modelo en fase preview: al tratarse de una version preview, cabe esperar inestabilidad, cambios de comportamiento y soporte limitado.
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion visual: como VLM aplicado a control de escritorio, puede interpretar erroneamente elementos de la interfaz y ejecutar acciones incorrectas; se recomienda supervision y limites de seguridad en entornos reales.
- Longitud de contexto no disponible: se desconoce la ventana maxima, lo que dificulta planificar tareas de multiples pasos con historial largo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para un equilibrio rapido/calidad.
- No se proporcionan datos de entrenamiento ni de alineamiento, lo que limita la evaluacion de riesgos de seguridad en produccion.
- El repositorio GGUF ocupa 85,6 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OpenSkydive-9B-preview-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OpenSkydive-9B-preview-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
