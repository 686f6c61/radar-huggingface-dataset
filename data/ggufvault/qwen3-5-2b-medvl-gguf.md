# ggufvault/Qwen3.5-2B-MedVL-GGUF

## Resumen

Qwen3.5-2B-MedVL-GGUF es la version cuantizada en formato GGUF del modelo multimodal OpenMed/Qwen3.5-2B-MedVL, un modelo de vision-lenguaje de 2,21 mil millones de parametros especializado en preguntas y respuestas visuales (VQA) en el dominio medico. Lo publica el usuario ggufvault, que toma el modelo base de OpenMed (a su vez derivado de Qwen/Qwen3.5-2B) y lo distribuye en cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) con su proyector multimodal mmproj, listo para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El problema que resuelve es doble. Por un lado, pone al alcance de estaciones de trabajo y equipos de consumo un modelo especializado en interpretacion de imagenes medicas que, en su version fine-tuned, mejora de forma notable el modelo base en benchmarks de VQA clinica (por ejemplo, +24,2 % en PathVQA y +22,5 % en SLAKE). Por otro, reduce el coste de despliegue mediante cuantizacion, con un repositorio de 7,0 GB que contiene todas las variantes de pesos.

Es relevante ahora porque la combinacion de un modelo de 2 B con arquitectura multimodal Qwen3_5ForConditionalGeneration, licencia Apache-2.0 y soporte nativo de plantilla ChatML permite prototipar asistentes de analisis de imagenes medicas en local sin depender de APIs externas, siempre teniendo en cuenta que el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector mmproj) |
| Parametros totales | 1,88 mil millones segun metadatos del Hub; 2,21 B segun la model card (aproximadamente 2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas, llama.cpp); las iQuants IQ4_NL, IQ4_XS, IQ3_M estan en un repositorio aparte |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base OpenMed/Qwen3.5-2B-MedVL) |

Otros datos tecnicos: plantilla de chat ChatML de Qwen, lista para modo thinking (etiquetas think) y con soporte `--jinja`; tokens de parada `<|im_end|>` y `<|im_start|>`; pipeline `image-text-to-text`; tamano total del repositorio 7,0 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration de Qwen3.5-2B, un transformer multimodal que combina un decodificador de lenguaje con un codificador de vision y un proyector `mmproj`; la plantilla de chat incluye marcadores especificos de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video. OpenMed realizo un fine-tuning especifico sobre el modelo base Qwen/Qwen3.5-2B para tareas de VQA medica, segun se desprende de las mejoras reportadas en VQA-RAD, PathVQA y SLAKE.

La cuantizacion la realiza ggufvault con llama.cpp en modo estatico (K-quants) y con un corpus de calibracion propio llamado GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla busca calibrar de forma equilibrada conversacion multiturno, llamadas a funciones, razonamiento matematico y codigo. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion detallada del dataset de fine-tuning medico ni sobre uso de RLHF o DPO.

## Capacidades

- Generacion de texto e interpretacion de imagenes (image-text-to-text) con respuesta conversacional.
- Visual question answering (VQA) en dominio medico: descripcion de imagenes radiologicas y patologicas y respuesta a preguntas sobre ellas.
- Soporte de tool calling y function calling mediante un bloque `<tools>` en el prompt y salida estructurada `<tool_call>`.
- Compatible con agentes y razonamiento de varios pasos, dado el soporte de llamadas a funciones y la plantilla "thinking-ready".
- Capacidad multimodal extendida a video segun la plantilla de chat (`<|video_pad|>`), aunque el tag del repositorio solo declara `vision`.
- Plantilla de chat ChatML con soporte `--jinja`, compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Apoyo a la revision de imagenes radiologicas en entornos de investigacion: el modelo puede recibir una imagen y responder a preguntas de VQA (por ejemplo, presencia de hallazgos o caracteristicas de una lesion) en local; su fine-tuning especifico en VQA-RAD, PathVQA y SLAKE lo hace adecuado para prototipos academicos.
- Asistentes de documentacion clinica: transcribir y describir hallazgos a partir de imagenes medicas para generar borradores de informes, usando el modo conversacional multiturno de la plantilla ChatML.
- Sistemas de ayuda al diagnostico con tool calling: integrar el modelo en un agente que, tras analizar la imagen, invoque funciones externas (consulta de historial, calculo de scores o busqueda en bases de conocimiento) mediante el bloque `<tool_call>`.
- Pipelines de investigacion medica reproducible: desplegar el modelo en llama.cpp u Ollama para experimentos de VQA en serie sobre datasets (SLAKE, PathVQA) sin depender de APIs externas y con cuantizacion Q4_K_M para ahorrar memoria.
- Procesamiento en el borde o en portatiles: al ser un modelo de ~2 B y ofrecerse en Q4_K_M, cabe en GPU de consumo y permite demos interactivas en LM Studio o Jan para pruebas de concepto clinicas.
- Educacion y formacion sanitaria: preguntas guiadas sobre imagenes medicas en ingles para estudiantes, con el modelo ejecutandose en local y sin enviar datos de pacientes a servicios en la nube.
- Extraccion estructurada de informacion de figuras: combinar el modelo con prompts de tool calling para convertir descripciones de imagenes en JSON con campos definidos, util para indexacion de literatura.

## Benchmarks y rendimiento

Resultados del modelo base antes de cuantizar, copiados de OpenMed/Qwen3.5-2B-MedVL (EM = exact match):

| Split | VQA-RAD | PathVQA | SLAKE | Avg EM |
|---|---|---|---|---|
| Base (Qwen3.5-2B) | 0,5477 | 0,3822 | 0,5617 | 0,4972 |
| Fine-tuned (MedVL) | 0,5521 | 0,4748 | 0,6880 | 0,5716 |
| Delta | +0,8 % | +24,2 % | +22,5 % | +15,0 % |

No se han publicado resultados de benchmarks de la version cuantizada GGUF en la informacion disponible; los valores corresponden al modelo base sin cuantizar y sirven como referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,5 y 2,5 GB con Q4_K_M y Q5_K_M, y algo mas (en torno a 2-3 GB) con Q8_0, ademas del overhead del proyector mmproj y de la clave-valor del contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, A10, L4) sirve para ejecutar el modelo con holgura; para cargas en servidor con mayor concurrencia, A100 o H100 permiten batch alto.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas; la cuantizacion Q4_K_M permite incluso CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base tambien puede ejecutarse con transformers (la ficha declara `library_name: transformers`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la cuantizacion, el hardware y el numero de tokens de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-2B-MedVL-GGUF | ~2 B | no disponible | VQA medica cuantizada (GGUF) | Apache-2.0 | Hugging Face, llama.cpp, Ollama |
| OpenMed/Qwen3.5-2B-MedVL | ~2 B | no disponible | VQA medica (pesos originales) | Apache-2.0 | Hugging Face (transformers) |
| Qwen/Qwen3.5-2B | ~2 B | no disponible | Modelo multimodal generico | Apache-2.0 | Hugging Face |
| ggufvault/Qwen3.5-2B-MedVL-i1-GGUF | ~2 B | no disponible | VQA medica en iQuants (IQ4_NL, IQ4_XS, IQ3_M) | Apache-2.0 | Hugging Face |

Los cuatro modelos comparten linaje y licencia Apache-2.0; la diferencia principal es la especializacion en VQA medica (Qwen3.5-2B generico frente a MedVL) y el formato/cuantizacion (safetensors frente a GGUF K-quant frente a iQuant). No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la ficha; al ser un modelo entrenado con datos medicos, hereda los sesgos de las distribuciones de sus datasets (VQA-RAD, PathVQA, SLAKE) y del modelo base Qwen3.5-2B.
- Riesgo de alucinacion: propio de modelos generativos de ~2 B; en un dominio medico, cualquier salida debe validarse por profesionales. No debe usarse como herramienta diagnostica sin supervision humana.
- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que dificulta el dimensionamiento de memoria y planificacion de conversaciones largas.
- Cuantizacion: las variantes K-quant introducen perdida de precision frente al modelo base; no se han publicado evaluaciones especificas de los GGUF en los benchmarks medicos.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo esta pensado para investigacion; no sustituye el criterio clinico ni cumple, por si mismo, requisitos regulatorios de dispositivos medicos.
- Contenido de la plantilla: la plantilla Jinja del modelo base restringe imagenes y video en mensajes de sistema; conviene respetar esa restriccion en el pipeline de aplicacion.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-MedVL-GGUF
- Modelo base OpenMed: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de iQuants: https://huggingface.co/ggufvault/Qwen3.5-2B-MedVL-i1-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
