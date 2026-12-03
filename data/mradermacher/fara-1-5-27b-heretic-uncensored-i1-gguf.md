# mradermacher/Fara-1.5-27B-Heretic-Uncensored-i1-GGUF

## Resumen

Fara-1.5-27B-Heretic-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Fara-1.5-27B-Heretic-Uncensored, un modelo vision-lenguaje orientado a tareas de computer-use (CUA) y automatizacion de navegador. El modelo original deriva de la familia Fara de Microsoft Research, especializada en agentes que interactuan con interfaces graficas (navegadores web, escritorios) mediante capturas de pantalla y acciones de raton/teclado. La variante "Heretic-Uncensored" ha sido sometida a un proceso de abliteration/decensoring que elimina parte de los rechazos y restricciones de seguridad del modelo base.

Esta publicacion concreta la realiza mradermacher, un conocido cuantizador de la comunidad que genera versiones GGUF optimizadas con imatrix para su uso en llama.cpp y herramientas compatibles. El repositorio incluye un amplio abanico de cuantizaciones (desde IQ1_S de 7,8 GB hasta Q6_K de aproximadamente 22 GB), lo que permite ejecutar un modelo de casi 27.000 millones de parametros en hardware de consumo mediante cuantizacion agresiva.

El modelo cuenta con 26.895.998.464 parametros totales y esta pensado para flujos de agente multimodal: interpretar la pantalla, razonar sobre el estado de la interfaz y emitir acciones concretas. Su licencia MIT y su naturaleza "uncensored" lo hacen atractivo para investigacion en automatizacion de agentes, aunque tambien conlleva riesgos de uso que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (detalles de la arquitectura interna no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); modelo base original presumiblemente en safetensors |
| Tamano del repositorio | 305,8 GB |
| Modelo base | lmcfarlin/Fara-1.5-27B-Heretic-Uncensored |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. Por las etiquetas (multimodal, vision-language, computer-use) y el nombre del modelo base, se trata de un transformer multimodal que combina un codificador visual con un modelo de lenguaje de ~27 B de parametros, disenado para procesar capturas de pantalla y generar acciones de agente. La model card del cuantizador no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de "Heretic" / "Uncensored" / "abliterated" implica la modificacion de los pesos del modelo para eliminar direcciones de rechazo en el espacio de activaciones, reduciendo la tendencia a negarse a responder ciertas peticiones. Esta publicacion concreta es una cuantizacion con imatrix (importance matrix) que busca preservar la calidad del modelo original en tamanos reducidos, incluyendo ficheros mmproj para el componente visual en el repositorio estatico.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles.
- Comprension de imagenes y capturas de pantalla (vision-lenguaje).
- Computer-use / CUA: interpretacion de interfaces graficas y emision de acciones de raton y teclado.
- Automatizacion de navegador web (browser-automation) y flujos de agente web.
- Soporte de agentes multi-paso (magentic) para tareas que requieren planificacion secuencial.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el modelo base rechazaria.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Automatizacion de navegador para tareas repetitivas: el modelo puede interpretar capturas de la pagina y emitir clics y entradas de texto, adecuado para scraping guiado, rellenado de formularios y pruebas E2E de interfaces web.
- Agentes de escritorio para investigacion: al ser un modelo CUA, permite construir prototipos de agentes que operan sobre aplicaciones de escritorio capturando pantalla y decidiendo la siguiente accion.
- Testing de interfaces de usuario: generar trayectorias de interaccion para validar flujos de UI en pipelines de QA automatizados.
- Investigacion en seguridad de agentes: su naturaleza "uncensored" lo hace util para estudiar comportamientos de modelos sin las capas de rechazo habituales, en entornos controlados.
- Desarrollo de asistentes de soporte con vision: interpretar capturas enviadas por usuarios y guiar la resolucion de problemas paso a paso.
- Prototipado local en hardware de consumo: gracias a las cuantizaciones IQ2/IQ3, puede ejecutarse en GPUs de 12-24 GB para experimentacion con agentes sin depender de APIs.
- Extraccion de datos de documentos visuales: lectura de capturas o imagenes de pantalla para estructurar informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos, sin overhead de contexto ni del proyector visual):
  - IQ1_S: ~7,8 GB; IQ2_M: ~10,5 GB; IQ3_M: ~12,9 GB; IQ4_XS: ~15,4 GB; Q4_K_M: ~16,8 GB; Q5_K_M: ~19,4 GB; Q6_K: ~22 GB.
- El componente visual (mmproj) anade VRAM adicional y debe descargarse del repositorio estatico.
- GPUs recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4-Q5 con contexto moderado; A100/H100 para Q6 o precision mayor y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con cuantizaciones IQ2/IQ3 (calidad reducida) y en 24 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (soporte GGUF y vision via mmproj), Ollama, LM Studio y otros frontends compatibles con llama.cpp. vLLM y TGI no consumen GGUF directamente; requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel cualitativo:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Fara-1.5-27B (esta ficha) | ~26,9 B | no disponible | MIT | CUA / vision-lenguaje |
| Modelos CUA propietarios (p. ej. Claude Computer Use, OpenAI Operator) | no disponible | no disponible | propietaria | CUA / agentes |
| Modelos vision-lenguaje open source de ~27 B (p. ej. Qwen2.5-VL-32B) | ~32 B | no disponible | variable | vision-lenguaje general |

La comparacion detallada con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: se ha reducido deliberadamente la tasa de rechazos, lo que aumenta el riesgo de generar contenido danino, ilegal o eticamente problematico. No recomendado para produccion orientada al publico sin capas de moderacion externas.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo LLM, puede inventar acciones o interpretar mal el estado de la interfaz; en tareas CUA un error puede provocar acciones irreversibles (clics, envios de formularios).
- No hay benchmarks publicados que permitan validar su calidad frente al modelo base ni frente a alternativas.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El repositorio ocupa 305,8 GB, lo que requiere planificacion de almacenamiento al descargar varias cuantizaciones.
- Aunque la licencia es MIT, el uso comercial de un modelo decensored conlleva riesgos legales y reputacionales que deben evaluarse.
- La fecha de creacion indicada (2026-11-27) es posterior a la redaccion habitual de fichas; verificar la vigencia del repositorio antes de integrarlo.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/lmcfarlin/Fara-1.5-27B-Heretic-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Fara-1.5-27B-Heretic-Uncensored-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
