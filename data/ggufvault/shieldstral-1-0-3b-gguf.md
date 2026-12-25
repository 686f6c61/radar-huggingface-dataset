# ggufvault/Shieldstral-1.0-3B-GGUF

## Resumen

Shieldstral-1.0-3B-GGUF es la version cuantizada en formato GGUF del modelo multimodal mistralai/Shieldstral-1.0-3B, publicada por el usuario ggufvault. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) de aproximadamente 3,85 mil millones de parametros segun la model card (3.429.006.336 parametros de pesos completos en los metadatos del Hub), construido sobre la arquitectura Mistral3ForConditionalGeneration y con linaje en mistralai/Ministral-3-3B-Base-2512. Su proposito es ofrecer un modelo visual pequeno y desplegable en local que acepta imagenes y texto y devuelve texto en ocho idiomas.

La relevancia de esta publicacion reside en la disponibilidad de cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, junto con el proyector multimodal mmproj, lo que permite ejecutar un modelo de vision en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, y tambien en servidores con vLLM. La licencia Apache 2.0 facilita el uso comercial sin las restricciones habituales de otros pesos abiertos.

El repositorio ocupa 11,9 GB e incluye todos los niveles de cuantizacion del mismo modelo, no un unico archivo de pesos. La plantilla de chat es la de Mistral, copiada del modelo base, con soporte para system prompt, herramientas y bloques de pensamiento e imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (multimodal vision-lenguaje, familia Mistral 3) |
| Parametros totales | 3,85B segun la model card; 3.429.006.336 en metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M y Q4_K_M (K-Quants estaticos); variantes iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado ggufvault/Shieldstral-1.0-3B-i1-GGUF |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas archivo mmproj para el codificador visual) |

Otros datos tecnicos: plantilla de chat Mistral de 13.222 caracteres embebida en el tokenizer del GGUF, compatible con `--jinja`; tokens de parada `[/INST]` y `</s>`; calibracion realizada con el corpus bartowski_v6 (mezcla de chat, herramientas, codigo y cadena de pensamiento: calibration_datav5 de Bartowski, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca).

## Arquitectura y entrenamiento

La arquitectura es Mistral3ForConditionalGeneration, el envoltorio multimodal de Mistral 3 para modelos que combinan un modelo de lenguaje con un codificador visual. No se dispone del detalle de dimensiones (capas, cabezas, dimension de atencion, ventana de contexto) ni de si emplea attention lineal o deslizante, porque la model card del repositorio cuantizado no lo documenta. El modelo deriva de la base Ministral-3-3B-Base-2512 y sobre ella mistralai aplico el alineamiento que da lugar a Shieldstral-1.0-3B; no se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de RLHF o DPO en este repositorio.

La contribucion de ggufvault es exclusivamente la conversion y cuantizacion: genera K-Quants estaticos con llama.cpp y publica una version i1 aparte con iQuants ponderados mediante iMatrix. El proceso de calibracion emplea un corpus estratificado multidominio para preservar capacidades de conversacion multiturno, function calling, matematicas con razonamiento paso a paso y generacion de codigo tras la cuantizacion. Adicionalmente, el formato de prompt admite un bloque `[THINK]` para contenido de razonamiento y marcas `[IMG]` para imagenes, tal como se refleja en la macro de la plantilla Jinja.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla Mistral y system prompt.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el proyector mmproj: descripcion de imagenes, preguntas sobre contenido visual y extraccion de informacion.
- Function calling y uso de herramientas mediante el bloque `[AVAILABLE_TOOLS]` y la respuesta `[TOOL_CALLS]` en JSON.
- Modo de pensamiento opcional con etiquetas think (`[THINK]` / `[/THINK]`) para razonamiento explicito.
- Soporte multilingue en ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Compatibilidad con ecosistemas: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (tags mistral-common, mistral3).
- Formato de pesos listo para ejecucion local en CPU y GPU.

## Casos de uso

- Asistente visual en local para escritorio: un usuario arrastra una captura de pantalla a una interfaz Open WebUI o LM Studio y el modelo responde preguntas sobre su contenido, sin enviar datos a la nube gracias a la ejecucion local con llama.cpp.
- Triaje de documentos escaneados: integrado en un pipeline que renderiza paginas de PDF a imagen y pide al modelo la extraccion de campos clave (fechas, importes, nombres) en espanol o ingles, con salida estructurada mediante tool calling.
- Soporte al cliente multilingue: conversaciones multiturno en los ocho idiomas soportados, con adjunto de imagenes (fotos de producto, tickets, errores) para diagnosticar incidencias.
- Agente automatizado con herramientas: al soportar el bloque `[AVAILABLE_TOOLS]` y respuestas `[TOOL_CALLS]` en JSON, puede encadenarse con funciones locales (busqueda, calculo, acceso a ficheros) en flujos de varios pasos.
- Analisis de imagenes en dispositivos de borde: con cuantizaciones Q4_K_M o Q5_K_M cabe en GPUs de consumo, permitiendo clasificacion y descripcion de imagenes en equipos sin acceso a internet o con requisitos de privacidad.
- Generacion asistida de codigo a partir de diagramas o capturas: el modelo puede recibir una imagen de pseudocodigo o diagrama de flujo y producir codigo o explicaciones, un escenario respaldado por la inclusion de python_code_instructions en el corpus de calibracion.
- Evaluacion comparativa de cuantizaciones: los cuatro niveles K-Quant publicados permiten medir el impacto de la cuantizacion en calidad de respuesta visual y de function calling dentro de un mismo repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita el corpus de calibracion (bartowski_v6, GSM8K, OpenHermes-2.5, python_code_instructions_18k_alpaca) pero no reporta metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada: para un modelo de 3,85B en GGUF, Q8_0 se situa en torno a 4-4,5 GB de pesos mas overhead (habitualmente 5-6 GB de VRAM totales); Q4_K_M en torno a 2,2-2,5 GB mas overhead (3-4 GB totales). Hay que sumar la memoria del proyector multimodal mmproj, que no se detalla en el repositorio.
- GPU recomendadas: para Q8_0, GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, L4, A10G). Para Q4_K_M, GPU con 6 GB (RTX 3060, RTX 3050 8 GB, RTX 2060 12 GB). En servidor, A100 y H100 lo ejecutan con holgura y permiten alto paralelismo, aunque no son necesarias.
- Cabe en GPU de consumo: si, en todas las cuantizaciones publicadas con tarjetas de 6-8 GB; es viable incluso en CPU via llama.cpp para inferencia no interactiva.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos segun la model card) y vLLM con soporte mistral3/mistral-common; la plantilla es compatible con `--jinja`.
- Latencia y throughput: no disponible. No se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| Shieldstral-1.0-3B-GGUF | 3,85B (3,43B en metadatos) | no disponible | Si (vision, mmproj) | Apache 2.0 | Disponible (438 descargas, 0 likes; creado 2026-12-21) |
| mistralai/Shieldstral-1.0-3B (base) | 3,85B | no disponible | Si | Apache 2.0 | Disponible en Hugging Face; pesos sin cuantizar |
| ggufvault/Shieldstral-1.0-3B-i1-GGUF | 3,85B | no disponible | Si | Apache 2.0 | Repositorio hermano con iQuants iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |
| mistralai/Ministral-3-3B-Base-2512 | aproximadamente 3B | no disponible | no disponible | no disponible en esta ficha | Modelo base del linaje |

No se dispone de datos de rendimiento para comparar en terminos de calidad; la comparativa se limita a parametros, licencia y disponibilidad de formatos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card del repositorio cuantizado; al derivar de una base entrenada con datos web, son previsibles sesgos linguisticos y culturales, pero no hay evaluacion publicada.
- Alucinacion: no hay mediciones de factualidad ni de tasas de alucinacion, especialmente en tareas sobre imagenes con texto pequeno o de baja resolucion.
- Limitaciones de contexto e idioma: la longitud de contexto no se indica en la card, por lo que no puede asumirse un valor concreto; los idiomas soportados son ocho y no hay evaluacion por idioma del impacto de la cuantizacion.
- Cuantizacion: las K-Quants pueden degradar sensiblemente el function calling y el razonamiento en tareas sensibles; conviene validar Q4_K_M frente a Q8_0 antes de produccion. El modelo no dispone de benchmark publicado de comparacion entre niveles.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base mistralai/Shieldstral-1.0-3B y, por linaje, de Ministral-3-3B-Base-2512, cuyos terminos no constan en esta ficha.
- Reputacion del publicador: ggufvault es un publicador de cuantizaciones (438 descargas, 0 likes en este repositorio, creado el 2026-12-21 y actualizado el 2026-12-24), no el autor del modelo; la procedencia de los archivos conviene comprobarla frente al repositorio oficial.
- El repositorio de 11,9 GB contiene todas las cuantizaciones; descargar solo el archivo necesario y su mmproj correspondiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-GGUF
- Modelo base oficial: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Linaje (modelo base de ministral): https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio hermano con iQuants: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-i1-GGUF
- Perfil del publicador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
