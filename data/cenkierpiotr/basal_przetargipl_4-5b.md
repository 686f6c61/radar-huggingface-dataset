# cenkierpiotr/basal_PrzetargiPL_4.5B

## Resumen

`basal_PrzetargiPL_4.5B` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Remek/basal-1.5-4.5B`, publicado por el usuario `cenkierpiotr`. Su tarea es acotada y unica: recibir los datos extraidos de una licitacion publica polaca (BZP/TED) junto con el perfil de cartera de una empresa y emitir una decision de cualificacion en formato JSON, con una de tres etiquetas: GO, NO-GO o MAYBE. No redacta texto libre ni resume: clasifica.

El modelo resuelve un problema operativo concreto de los equipos de bid management en contratacion publica polaca: el cribado inicial de decenas de anuncios diarios contra los requisitos de participacion y la adecuacion del objeto del contrato al perfil de la empresa. Forma parte de un pipeline de tres piezas, donde un modelo extractor previo (`cenkierpiotr/Przetargi-PL-4B`) convierte el anuncio bruto en un objeto JSON de 13 claves que alimenta a este clasificador.

Su relevancia radica en la combinacion de especializacion estrecha, ejecucion local (formatos GGUF, llama.cpp, Ollama, vLLM) y licencia Apache 2.0. El autor declara un 87,2 % de exactitud (170 de 195 casos) en un conjunto de test etiquetado por un experto, frente al 41,0 % del modelo base sin entrenar y el 71,3 % de un modelo comercial grande via API sin ajuste para esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `Remek/basal-1.5-4.5B`; entrenado con QLoRA |
| Parametros totales | No disponible de forma verificada; el nombre del modelo base indica 4.5B y el recuento de parametros del repositorio no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye artefactos GGUF); no se detallan niveles concretos |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y GGUF |
| Tamano del repositorio | 29,6 GB |
| Libreria | peft |
| Pipeline | text-generation |
| Modelo base | Remek/basal-1.5-4.5B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado mediante QLoRA sobre el modelo base `Remek/basal-1.5-4.5B`, que la model card vincula al ecosistema Basal/Bielik. El adaptador modifica los pesos del modelo base sin reentrenarlo por completo, de modo que la inferencia requiere cargar el base mas el adaptador (o bien emplear los artefactos GGUF ya fusionados que el repositorio distribuye). No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion ni la configuracion de rangos y modulos objetivo del LoRA.

El entrenamiento consistio en 764 pasos (una epoca), con la perdida descendiendo de aproximadamente 1,06 a 0,20. El autor indica que el mejor punto de control se alcanzo ya en el paso 250, con un 86,7 % de exactitud en la validacion, y que se guardo esa version como adaptador final en lugar de la ultima. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO; la tarea es de clasificacion supervisada con etiquetas de experto. La model card menciona un experimento A/B sobre datos de entrenamiento generados por IA cuya conclusion no aparece en el extracto disponible.

## Capacidades

- Clasificacion de licitaciones publicas polacas en tres clases: GO, NO-GO y MAYBE.
- Salida estricta en JSON con una unica decision; el modelo no genera explicaciones ni texto libre.
- Razonamiento acotado sobre criterios de participacion: adecuacion del objeto del contrato al perfil de la empresa, autorizaciones o habilitaciones exigidas, escala del contrato, plazos.
- Consume como entrada el objeto JSON de 13 claves producido por el extractor `cenkierpiotr/Przetargi-PL-4B`, mas un perfil de cartera de la empresa.
- Capacidad conversacional declarada en los tags, aunque la funcion principal es de clasificacion; no se documenta soporte de tool calling ni de function calling.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidad multilingue: solo polaco.
- Capacidad de vision o audio: no disponible.
- Capacidad especial: deteccion conservadora de casos ambiguos (clase MAYBE) y ausencia declarada de confusiones entre NO-GO y GO.

## Casos de uso

- Cribado diario de anuncios BZP/TED: el clasificador recibe la extraccion JSON de cada nuevo anuncio y la compara con el perfil de la empresa, generando una lista priorizada de licitaciones a revisar antes de que un bid manager abra los pliegos.
- Enrutado de carga entre equipos comerciales: las decisiones GO se asignan automaticamente al equipo responsable del area del contrato, mientras que los NO-GO se archivan sin intervencion humana.
- Prefiltrado en un pipeline automatizado de contratacion publica: encadenado con `Przetargi-PL-4B` (extraccion) y una capa de revision humana, permite procesar lotes de cientos de anuncios en local sin enviar documentos a una API externa.
- Control de calidad sobre decisiones humanas: el modelo actua como segunda opinion sobre la clasificacion manual de un bid manager, marcando discrepantes para revision (en particular los MAYBE).
- Filtrado temprano de licitaciones con bloqueadores duros: al no confundir NO-GO con GO segun la matriz de confusion declarada, sirve como puerta de entrada para descartar contratos que exigen autorizaciones que la empresa no posee.
- Analisis retrospectivo de historicos: clasificar licitaciones pasadas para medir la tasa de adecuacion del perfil de la empresa y calibrar su politica de participacion.
- Despliegue en entornos con requisitos de confidencialidad: al distribuirse en GGUF y ejecutarse con llama.cpp u Ollama, puede correr en estaciones de trabajo locales sin salida de datos a terceros.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente). Conjunto de test: "Przetargi qualified-decisions test set", N=195, etiquetas asignadas por un experto.

| Modelo | Exactitud en GO/NO-GO/MAYBE |
|---|---|
| basal_PrzetargiPL_4.5B (adaptador LoRA) | 87,2 % (170/195) |
| GLM-5.3 via API (sin ajuste para la tarea) | 71,3 % |
| Modelo base Remek/basal-1.5-4.5B (sin entrenar) | 41,0 % |
| Clasificador aleatorio (3 clases) | 33,3 % |

Observaciones de error declaradas por el autor: ninguna confusion entre NO-GO y GO (la fila NO-GO de la matriz de confusion no presenta errores hacia GO); el error mas frecuente es GO clasificado como MAYBE (10 casos). Durante el entrenamiento, el mejor punto de control se registro en el paso 250 con 86,7 % de exactitud, frente a los 764 pasos totales.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato del autor. El recuento de parametros del repositorio no esta verificado y no debe inferirse de el el tamano de pesos ni la VRAM. El repositorio ocupa 29,6 GB, cifra que incluye adaptador, artefactos GGUF y ficheros auxiliares.
- El modelo base se denomina `basal-1.5-4.5B`, lo que sugiere del orden de 4.500 millones de parametros; con cuantizacion de 4 bits el peso en memoria seria del orden de 2,5 a 3 GB, pero esta cifra es una estimacion, no un dato publicado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor; dado el tamano aparente del modelo base, probablemente cabe en GPU de consumo de 8 a 24 GB con cuantizacion, pero no hay declaracion al respecto.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y el ecosistema PEFT/Transformers, segun los tags del repositorio y la disponibilidad de artefactos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal_PrzetargiPL_4.5B | Adaptador LoRA sobre Basal 1.5 4.5B | No disponible | 87,2 % exactitud (N=195, declarado) | Apache 2.0 | Hugging Face, pesos safetensors y GGUF |
| Remek/basal-1.5-4.5B (modelo base) | Modelo base sin ajuste | No disponible | 41,0 % exactitud (N=195, declarado) | No disponible en la informacion proporcionada | Hugging Face |
| GLM-5.3 via API | Modelo comercial de gran tamano | No disponible | 71,3 % exactitud (N=195, declarado) | Comercial | API |
| cenkierpiotr/Przetargi-PL-4B | Modelo de extraccion de anuncios a JSON de 13 claves | No disponible | No comparable (tarea distinta) | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo emite una decision GO/NO-GO/MAYBE en JSON; no sirve para generacion de texto abierto, resumenes ni traduccion.
- Depende de la calidad de la extraccion previa: si el objeto JSON de entrada es incompleto o erroneo, la decision resultante carece de fiabilidad.
- Unico idioma: polaco. No se documento comportamiento en castellano ni en ingles.
- Evaluacion declarada por el autor y no verificada, sobre un conjunto de test pequeno (N=195) y de dominio muy concreto; no hay validacion externa.
- Riesgo de alucinacion en el sentido de falsos positivos de clasificacion: aunque el autor declara cero confusiones NO-GO a GO, otros tipos de error (GO a MAYBE) y errores en direccion inversa no se detallan en el extracto disponible.
- No se documentan sesgos conocidos ni el metodo de muestreo del dataset; el uso de datos generados por IA en el entrenamiento (mencionado en un experimento A/B) puede introducir sesgos del modelo que genero esos datos.
- Licencia Apache 2.0 del adaptador: permite uso comercial, pero conviene verificar la licencia del modelo base `Remek/basal-1.5-4.5B`, que no consta en la informacion proporcionada.
- Requisitos de hardware no publicados; la estimacion de VRAM no puede confirmarse con los datos disponibles.
- El modelo se presenta como el segundo eslabon de un sistema mayor y la herramienta final de software esta "en preparacion"; no hay documentacion de integracion ni interfaz estable publicada.
- El recuento de descargas (4.356) y los likes (0) se registran en una fecha de creacion muy reciente (22 de diciembre de 2026), por lo que la adopcion real esta por evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/cenkierpiotr/basal_PrzetargiPL_4.5B
- Modelo base: https://huggingface.co/Remek/basal-1.5-4.5B
- Modelo extractor del pipeline: https://huggingface.co/cenkierpiotr/Przetargi-PL-4B
