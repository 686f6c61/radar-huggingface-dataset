# mradermacher/fara-9b-heretic-uncensored-i1-GGUF

## Resumen

`mradermacher/fara-9b-heretic-uncensored-i1-GGUF` es una coleccion de cuantizaciones GGUF (generadas con el metodo imatrix de mradermacher) del modelo base `FerroLoop/Fara-1.5-9B-Heretic-Uncensored`. Se trata de un modelo de vision-lenguaje de aproximadamente 9B de parametros orientado a tareas de computer-use (CUA), automatizacion de navegador y agentes web, con etiquetas que indican que ha sido "abliterated"/"decensored" (eliminacion de mecanismos de rechazo) y posteriormente sometido a "capability-healing" y "authorization-healing" mediante LoRA.

El modelo esta pensado para desarrolladores que necesitan ejecutar agentes que interactuan con interfaces graficas y navegadores, y que requieren un modelo de vision-lenguaje desplegable en hardware local o en servidores con GPU de consumo. Al estar distribuido en GGUF, puede ejecutarse con llama.cpp, Ollama y otros runtimes compatibles, lo que reduce la barrera de entrada frente a pesos en safetensors.

La relevancia actual radica en la combinacion de tres factores: soporte multimodal (vision-lenguaje), orientacion explicita a agentes de navegador y computer-use, y una licencia MIT permisiva. No obstante, la informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje; arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible (el identificador sugiere ~9B, pero no hay confirmacion en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (tambien existe repositorio estatico con cuantizaciones no imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de las etiquetas `multimodal`, `vision-language`, `computer-use`, `cua`, `web-agent` y `magentic`. El identificador `9B` sugiere un transformer de aproximadamente 9.000 millones de parametros, pero no se confirma el numero exacto, la composicion de capas, el mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

En cuanto al entrenamiento, las etiquetas indican un proceso en varias fases: el modelo original fue sometido a "abliteration" (eliminacion de direcciones de rechazo en los pesos) para producir la variante "Heretic Uncensored", y posteriormente se aplicaron adaptadores LoRA de "capability-healing" y "authorization-healing" para recuperar capacidades y ajustar el comportamiento de autorizacion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

Las cuantizaciones de este repositorio son de tipo imatrix (i1), generadas por mradermacher a partir del modelo base, lo que implica que se calculo una matriz de importancia para mejorar la calidad de las cuantizaciones de baja precision. El repositorio incluye tambien el fichero `imatrix.gguf` (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades de vision-lenguaje: el modelo es multimodal y acepta entradas de imagen (la model card indica que es un modelo de vision y que los ficheros `mmproj` estan en el repositorio estatico).
- Computer-use (CUA): interaccion con interfaces graficas y entornos de escritorio.
- Automatizacion de navegador (browser-automation) y agentes web.
- Soporte de agentes y razonamiento multi-paso, segun las etiquetas `agent` y `magentic`.
- Comportamiento "uncensored"/"decensored": el modelo ha sido modificado para reducir los rechazos ante peticiones.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de navegador para tareas repetitivas: el modelo puede interpretar capturas de pantalla y decidir acciones sobre paginas web, integrándose en pipelines de scraping o rellenado de formularios donde se requiere comprension visual del DOM renderizado.
- Agentes de computer-use en escritorio: adecuado para pilotar aplicaciones de escritorio mediante vision, por ejemplo en tareas de QA automatizado o pruebas de regresion de interfaces.
- Asistentes de soporte tecnico con contexto visual: puede analizar capturas de pantalla enviadas por usuarios y sugerir pasos de resolucion, aprovechando su naturaleza vision-lenguaje.
- Generacion de codigo asistida por capturas: util para convertir mockups o capturas de interfaces en codigo HTML/CSS, aunque la calidad no esta verificada con benchmarks.
- Investigacion sobre alineacion y seguridad: al ser una variante "abliterated" con "capability-healing", sirve como objeto de estudio para analizar el efecto de la eliminacion de rechazos y su recuperacion posterior.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en GPUs de consumo o incluso en CPU, facilitando prototipado local de agentes web.
- Evaluacion de agentes en entornos simulados: puede integrarse en frameworks de evaluacion de agentes (por ejemplo, entornos tipo Magentic) para medir tasas de exito en tareas multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano de los ficheros GGUF (no confirmada por el autor), las cuantizaciones van desde ~3,0 GB (IQ1_S) hasta ~7,5 GB (Q6_K); a ello hay que sumar la VRAM del proyector multimodal (`mmproj`) y la memoria para el contexto KV.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 8-12 GB de VRAM usando cuantizaciones Q4_K_M (~5,8 GB) o inferiores, siempre que se anada el proyector multimodal y el contexto. No confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers. No se menciona soporte explicito de vLLM o TGI para la version GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa. Se indica "no disponible" para la comparativa con alternativas de la misma categoria (modelos vision-lenguaje de ~9B orientados a computer-use), ya que no hay informacion verificable en la model card.

## Limitaciones y advertencias

- El modelo ha sido sometido a "abliteration" (eliminacion de mecanismos de rechazo), lo que implica que puede generar contenido que otros modelos rechazarian; esto supone un riesgo relevante para uso en produccion sin filtros adicionales.
- Las etiquetas "capability-healing" y "authorization-healing" sugieren que se intento recuperar capacidades tras la abliteration, pero no hay datos que cuantifiquen el exito de ese proceso.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de computer-use y agentes web, las alucinaciones sobre el estado de la interfaz pueden provocar acciones erroneas.
- Limitacion de idioma: solo ingles segun el campo `language: en`; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos sin verificacion previa.
- Licencia MIT: permisiva para uso comercial, pero el modelo base y los adaptadores LoRA pueden tener condiciones adicionales no detalladas en esta ficha; conviene revisar la licencia del modelo base `FerroLoop/Fara-1.5-9B-Heretic-Uncensored`.
- El repositorio ocupa 111,7 GB en total por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.
- Los ficheros `mmproj` (proyector multimodal) no estan en este repositorio, sino en el repositorio estatico enlazado; sin ellos, el modelo no puede procesar imagenes.
- No se proporcionan datos de entrenamiento ni de evaluacion, lo que dificulta la reproducibilidad y la confianza en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/fara-9b-heretic-uncensored-i1-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-9B-Heretic-Uncensored
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/fara-9b-heretic-uncensored-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#fara-9b-heretic-uncensored-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
