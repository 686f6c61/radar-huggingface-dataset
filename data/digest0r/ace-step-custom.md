# digest0r/ace-step-custom

## Resumen

ACE-Step 1.5 Custom Edition es una implementacion personalizada construida sobre el modelo base ACE-Step 1.5, un sistema de generacion de musica a partir de texto desarrollado por ACE Studio y Step Fun. Este repositorio, publicado por el usuario digest0r, no contiene pesos de modelo propios, sino una aplicacion Gradio que orquesta tres interfaces especializadas sobre el modelo oficial: una interfaz estandar de generacion texto-a-musica, un flujo de trabajo basado en linea temporal para composiciones largas y un estudio de entrenamiento de LoRA.

El modelo base ACE-Step es un sistema generativo de audio orientado a musica, disenado para producir clips musicales a partir de descripciones textuales, con control de estilo, edicion de letras y repintado de secciones. La edicion Custom anade capacidades de composicion por bloques de 32 segundos con fusion cruzada automatica y un contexto ajustable de 0 a 120 segundos para mantener coherencia estilistica a lo largo de una pieza.

Su relevancia radica en que democratiza flujos de produccion musical asistida por IA sobre hardware de consumo (los pesos se descargan automaticamente, aproximadamente 7 GB) y en que incorpora un modulo de entrenamiento de LoRA para especializar el modelo en voces, instrumentos o estilos concretos. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ACE-Step 1.5; este repositorio es una aplicacion Gradio, no un checkpoint) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | contexto ajustable de 0 a 120 segundos en el flujo de linea temporal; clips de 32 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la generacion es musical; las letras dependen del modelo base) |
| Licencia | MIT |
| Formato de pesos | no disponible (los pesos se descargan desde `ACE-Step/Ace-Step1.5`, ~7 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica sobre la arquitectura interna del modelo base ACE-Step 1.5 en la documentacion proporcionada. Este repositorio no publica pesos ni detalles de entrenamiento; unicamente describe una capa de aplicacion (Gradio 5.9.1, Python 3.11) que expone el modelo oficial y anade flujos de trabajo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable de esta edicion es la capa de composicion por linea temporal: genera fragmentos de 32 segundos con fusion cruzada automatica y permite ajustar la longitud de contexto entre 0 y 120 segundos para preservar la coherencia estilistica entre bloques. Ademas, incorpora un estudio de entrenamiento de LoRA que permite subir y preprocesar audio, configurar parametros de entrenamiento y continuar el ajuste desde LoRA existentes.

## Capacidades

- Generacion de musica a partir de texto con control de estilo.
- Generacion de variaciones sobre una pieza existente.
- Repintado de secciones concretas de una composicion.
- Edicion de letras de las canciones generadas.
- Composicion por linea temporal con clips de 32 segundos y fusion cruzada automatica.
- Extension, inpainting y remezcla de fragmentos musicales.
- Entrenamiento de LoRA para voces, instrumentos o estilos, con posibilidad de reanudar el entrenamiento.
- Descarga y reutilizacion de modelos LoRA entrenados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Creacion de maquetas musicales: musicos pueden generar pistas de acompañamiento e ideas de canciones a partir de descripciones de estilo, usando la interfaz estandar para iterar rapidamente sobre variaciones.
- Musica libre de regalias para creadores de contenido: la licencia MIT y la generacion local permiten producir bandas sonoras para videos sin dependencias de servicios de pago.
- Bandas sonoras adaptativas para videojuegos: el flujo de linea temporal permite construir piezas largas y coherentes mediante bloques de 32 segundos con fusion cruzada, adecuadas para niveles o menus.
- Especializacion en voces o instrumentos: el estudio de LoRA permite entrenar modelos personalizados con 20 o mas muestras de audio, util para identidades sonoras de marca o instrumentos concretos.
- Edicion y remezcla de composiciones: el repintado de secciones y la funcion de extension permiten corregir o alargar fragmentos sin regenerar la pieza completa.
- Investigacion en generacion musical: investigadores pueden experimentar con el modelo base, el ajuste fino por LoRA y distintas longitudes de contexto para estudiar coherencia estilistica.
- Produccion de contenido educativo o de fondo: generacion de pistas instrumentales para podcasts, cursos o presentaciones con control de estilo y temperatura (0,6-0,8 recomendado por el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; el autor indica una descarga de aproximadamente 7 GB de pesos, lo que sugiere que puede ejecutarse en GPU de consumo con memoria suficiente, aunque no se especifica la VRAM exacta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; la descarga de ~7 GB es compatible con tarjetas de 8-12 GB en funcion de la precision, pero no se documenta.
- Opciones de despliegue: aplicacion Gradio (sdk_version 5.9.1, Python 3.11) con `app_file: app.py`; los pesos se obtienen del repositorio oficial `ACE-Step/Ace-Step1.5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a generacion musical en este contexto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE-Step 1.5 Custom Edition (este repositorio) | no disponible | 0-120 s de contexto; clips de 32 s | MIT | Hugging Face (aplicacion Gradio) |
| ACE-Step 1.5 (base) | no disponible | no disponible | no disponible | Repositorio oficial `ACE-Step/Ace-Step1.5` |
| Alternativas de generacion musical | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Este repositorio es una aplicacion, no un checkpoint de modelo: la calidad de generacion depende enteramente del modelo base ACE-Step 1.5.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de audio, puede reflejar sesgos presentes en sus datos de entrenamiento (no detallados).
- Riesgo de alucinacion musical: las piezas generadas pueden no ajustarse al estilo solicitado o presentar artefactos; el autor recomienda temperaturas de 0,6-0,8 y contextos de 30-60 segundos para mejores resultados.
- La longitud de contexto esta limitada a 120 segundos en el flujo de linea temporal y los clips a 32 segundos.
- No se especifican idiomas soportados para las letras.
- Aunque la licencia declarada es MIT, el uso comercial debe verificar tambien la licencia del modelo base ACE-Step 1.5, que no se detalla en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-12), por lo que no cuenta con validacion de la comunidad.
- No se documentan requisitos de VRAM ni rendimiento medido, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/digest0r/ace-step-custom
- Modelo base en Hugging Face: https://huggingface.co/ACE-Step/Ace-Step1.5
- Sitio oficial de ACE-Step: https://ace-step.github.io/
