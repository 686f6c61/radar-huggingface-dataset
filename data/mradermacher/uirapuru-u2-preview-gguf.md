# mradermacher/Uirapuru-U2-Preview-GGUF

## Resumen

Uirapuru-U2-Preview es la version cuantizada en formato GGUF del modelo base SynastriaNetworks/Uirapuru-U2, publicada por el usuario mradermacher, especializado en la conversion de pesos a formatos optimizados para inferencia local. El modelo original esta orientado a tareas de codigo y uso como agente, con enfasis declarado en el idioma portugues, y se distribuye bajo la etiqueta "preview", lo que indica una version preliminar no necesariamente estable.

Con 56.376.690.560 parametros segun los metadatos del Hub (aproximadamente 56,4 mil millones), se situa en la categoria de modelos de gran tamano que requieren hardware de gama alta para inferencia en precision completa, aunque las cuantizaciones GGUF permiten reducir el requisito de memoria hasta unos 25,7 GB en Q2_K. El repositorio incluye tambien ficheros mmproj, lo que sugiere capacidades multimodales en el modelo base, si bien la model card no detalla la naturaleza de dicha modalidad.

La relevancia de esta ficha radica en que el modelo original carece de documentacion tecnica publica accesible: no se especifican arquitectura, longitud de contexto, licencia ni composicion del dataset de entrenamiento. Esta version GGUF permite ejecutar el modelo en entornos con llama.cpp u otros motores compatibles, pero la ausencia de informacion sobre el modelo base limita seriamente cualquier evaluacion rigurosa previa a su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 56.376.690.560 (~56,4 B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | portugues (pt), segun etiquetas de la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura del modelo base SynastriaNetworks/Uirapuru-U2. Los metadatos del Hub indican la etiqueta "transformers" como libreria, lo que apunta a una arquitectura basada en transformer, pero no se confirma si emplea mezcla de expertos, atencion lineal, estado recurrente o cualquier otra variante. Tampoco se especifica el numero de capas, dimensiones ocultas ni el mecanismo de atencion.

Respecto al entrenamiento, la model card no documenta el volumen de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruccion supervisada. Las etiquetas "code" y "agent" sugieren un enfasis en generacion de codigo y uso agentico, y "preview" indica que se trata de una version preliminar. La presencia de ficheros mmproj en el repositorio GGUF implica que el modelo base incorpora algun componente multimodal, presumiblemente vision, aunque no se detalla su alcance.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del Hub.
- Generacion y asistencia en codigo, segun la etiqueta "code".
- Uso como agente, segun la etiqueta "agent"; no se especifica si soporta tool calling o function calling de forma nativa.
- Capacidades multimodales inferidas de la presencia de ficheros mmproj (Q8_0 y f16); la modalidad concreta (vision, audio) no se documenta.
- Soporte del idioma portugues declarado explicitamente; el resto de idiomas no se detalla.
- No se confirma soporte de modo de razonamiento extendido, etiquetas think ni decodificacion especulativa.

## Casos de uso

- Asistencia a la programacion en portugues: el modelo puede emplearse para autocompletar codigo, explicar fragmentos o generar tests en entornos de desarrollo donde el equipo trabaja en portugues, aprovechando las etiquetas "code" y "pt" del modelo base.
- Automatizacion de tareas agenticas: dada la etiqueta "agent", puede integrarse en flujos de multiples pasos para orquestar llamadas a herramientas, aunque la ausencia de documentacion sobre tool calling obliga a validar este comportamiento empiricamente antes de desplegarlo.
- Procesamiento de documentacion tecnica en portugues: resumen y reescritura de manuales, articulos o incidencias en dicho idioma, con la salvedad de que la longitud de contexto no esta confirmada.
- Prototipado local con llama.cpp: las cuantizaciones Q4_K_M (36,7 GB) y Q4_K_S (35,3 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU, util para pruebas de concepto sin depender de infraestructura cloud.
- Experimentacion multimodal: los ficheros mmproj permiten cargar el modelo en motores compatibles con entrada de imagenes, aunque la funcionalidad concreta debe verificarse antes de usarla en produccion.
- Evaluacion comparativa interna: como modelo "preview" de 56 B en portugues, puede servir como referencia en pruebas A/B frente a otros modelos multilingues, siempre que se documenten las condiciones de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 25,7 GB en Q2_K, 31,8 GB en IQ4_XS, 35,3-36,7 GB en Q4_K_S/Q4_K_M, 41,6 GB en Q5_K_M, 51,8 GB en Q6_K y 60,4 GB en Q8_0. Los ficheros mmproj anaden 0,7-1,0 GB si se usa la modalidad multimodal.
- GPU recomendadas: para Q4_K_M se requiere al menos una GPU de 48 GB (A6000, L40S, A100 80 GB) o dos GPU de 24 GB (RTX 4090, RTX 3090) con reparto de capas; para Q8_0 se recomienda una A100 80 GB o H100.
- Cabe en GPU de consumo: solo en cuantizaciones bajas y con descarga parcial a RAM. Q2_K (25,7 GB) puede ejecutarse en una RTX 4090 de 24 GB con offload parcial a memoria del sistema, a costa de latencia. Q4_K_S y superiores no caben integramente en una GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), LM Studio, y servidores compatibles con la API de OpenAI (la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints estandar).
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y el backend.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre el modelo base (arquitectura, contexto, licencia, benchmarks) para establecer una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- La model card del modelo base no esta incluida en la informacion disponible: se desconocen arquitectura, contexto, dataset y proceso de alineacion, lo que impide evaluar sesgos y riesgos con rigor.
- Licencia no especificada: no puede confirmarse el uso comercial. Es imprescindible consultar el repositorio del modelo base SynastriaNetworks/Uirapuru-U2 antes de cualquier despliegue en produccion.
- Etiqueta "preview": version preliminar susceptible de cambios, errores o retirada; no recomendada para cargas de trabajo criticas sin validacion previa.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano; no se han publicado evaluaciones que lo cuantifiquen.
- Soporte idiomatico declarado unicamente para portugues; el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion Q2_K y Q3_K_M degradan la calidad de forma notable segun las notas del propio autor; para uso serio se recomienda Q4_K_M o superior.
- La funcionalidad multimodal (mmproj) no esta descrita: no debe asumirse que acepta imagenes sin verificacion empirica.
- El repositorio ocupa 413 GB en total por acumulacion de cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Uirapuru-U2-Preview-GGUF
- Modelo base: https://huggingface.co/SynastriaNetworks/Uirapuru-U2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Uirapuru-U2-Preview-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Uirapuru-U2-Preview-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
