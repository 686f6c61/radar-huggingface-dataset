# ggufvault/Huihui-Qwen3.5-9B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.5-9B-abliterated-i1-GGUF es una cuantizacion GGUF en formato IQ4_XS del modelo Huihui-Qwen3.5-9B-abliterated, una variante "abliterated" (sin los mecanismos de rechazo habituales) del Qwen3.5-9B de Alibaba. La publica el usuario ggufvault, que actua como cuantizador, no como autor del modelo original. El pipeline declarado en el Hub es text-generation, aunque los tags incluyen image-text-to-text y la plantilla de chat conserva marcadores de vision.

El modelo resuelve el problema de ejecutar localmente un modelo de ~9.650 millones de parametros con requisitos de memoria reducidos mediante cuantizacion no lineal con proteccion de tensores de embedding y salida en Q8_0. Su relevancia reside en que permite desplegar el modelo abliterated en estaciones de trabajo con GPU de consumo o incluso en CPU mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin depender de infraestructura en la nube.

Se publico en el Hub el 28 de diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de redactar esta ficha. El repositorio ocupa 6,2 GB. El registro del Hub informa de 9.197.093.888 parametros, mientras que la model card indica 9,65B; la discrepancia no se explica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parametros totales | 9,65B segun la model card (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (esta variante); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI) |
| Plantilla de chat | ChatML (Qwen, preparada para think), 7.756 caracteres, compatible con --jinja |
| Tokens EOS | im_end, im_start |
| Perfil de cuantizacion | Proteccion de tensores Q8_0 en embedding y salida; perfil kaggle_27b_q8; corpus de referencia bartowski_v6 |
| Modelo base | huihui-ai/Huihui-Qwen3.5-9B-abliterated |
| Linaje | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, la clase de modelo multimodal de la familia Qwen3.5. La model card no detalla el tipo exacto de capas, el uso de atencion lineal, el numero de capas ni la configuracion de cabezas de atencion. La plantilla Jinja2 embebida en el GGUF incluye contadores de imagenes y videos y marcadores de vision, lo que confirma que el modelo base admite entradas multimodales de imagen y video, si bien la pipeline del Hub figura como text-generation y no se documenta el componente visual del checkpoint cuantizado.

Respecto al entrenamiento, esta ficha solo puede describir la cuantizacion, no el entrenamiento original. El proceso de cuantizacion empleo un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid, con mezcla de chat, herramientas, codigo y cadena de pensamiento), compuesto por calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Los detalles de datos de entrenamiento del modelo base (tokens, composicion, RLHF o DPO) no se proporcionan en la informacion disponible. La variante abliterated procede de huihui-ai y modifica los pesos del Qwen3.5-9B original para eliminar los comportamientos de rechazo; la metodologia exacta de esa ablacion no se detalla en la model card de esta cuantizacion.

## Capacidades

- Generacion de texto conversacional en formato ChatML con soporte de system prompt.
- Soporte de tool calling y function calling mediante el bloque de herramientas de la plantilla y la salida en formato de etiquetas tool_call con nombre y argumentos JSON.
- Modo de razonamiento ("thinking") integrado en la plantilla de chat, con las etiquetas think disponibles en el formato Qwen.
- Capacidad multimodal en el modelo base: la plantilla gestiona imagenes y videos con marcadores vision_start, image_pad, video_pad y vision_end. No se confirma que el archivo GGUF IQ4_XS incluya los tensores del proyector visual.
- Generacion de codigo y resolucion de problemas matematicos, inferida de la composicion del corpus de calibracion (GSM8K y Python code instructions) y de las cifras de referencia del modelo base.
- Multilinguismo: no disponible; el Hub no declara idiomas y la model card no los especifica.
- Comportamiento sin rechazo ("abliterated"): el modelo base modificado esta pensado para no responder con negativas predeterminadas ante solicitudes que el Qwen3.5-9B original rechazaria.
- Compatibilidad con endpoints del Hub (tag endpoints_compatible) y con motores de inferencia local basados en llama.cpp.

## Casos de uso

- Despliegue local en estacion de trabajo: el archivo IQ4_XS permite cargar un modelo de 9,65B en GPU de consumo mediante Ollama o LM Studio, sin exponer datos a servicios en la nube.
- Asistente conversacional privado: el formato ChatML y la ventana de contexto del Qwen3.5-9B (no documentada en esta ficha) permiten mantener dialogos multi-turno con system prompt personalizado en entornos con requisitos de privacidad.
- Automatizacion con herramientas: la plantilla incluye el bloque de herramientas y la salida estructurada de llamadas a funcion, lo que facilita integrar el modelo en agentes que consultan APIs o bases de datos mediante llama.cpp con modo --jinja.
- Generacion y revision de codigo en local: el corpus de calibracion incluye Python y codigo instructivo, y el modelo base de Qwen3.5 esta orientado a tareas de programacion, lo que lo hace apto para autocompletado, explicacion de funciones y generacion de scripts en IDE conectados a un servidor llama.cpp.
- Investigacion sobre seguridad y alineacion: la naturaleza abliterated permite estudiar como se comportan los modelos sin capas de rechazo, comparando respuestas frente al Qwen3.5-9B original en conjuntos de prompts sensibles.
- Procesamiento de imagenes y video en el modelo base: si el despliegue incluye el proyector visual del checkpoint original, la plantilla admite entradas de imagen y video para tareas de descripcion o extraccion de texto, aunque esta capacidad no esta confirmada en el GGUF IQ4_XS.
- Razonamiento matematico con cadena de pensamiento: el modo thinking de la plantilla permite activar el razonamiento paso a paso en tareas de aritmetica y problemas de palabra similares a GSM8K.
- Backend de agentes en aplicaciones de escritorio: la compatibilidad con Open WebUI, Jan y Ollama permite integrar el modelo como motor de un asistente de escritorio con llamadas a herramientas y sin coste de API.

## Benchmarks y rendimiento

La model card no incluye tablas numericas de benchmarks del modelo cuantizado. Se limita a enlazar una imagen con resultados del modelo base Qwen/Qwen3.5-9B ("qwen3.5_small_size_score.png"), sin cifras transcritas, y a describir el corpus de calibracion. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para IQ4_XS: el repositorio completo ocupa 6,2 GB, por lo que el archivo IQ4_XS ronda los 5 a 6 GB en disco; en memoria, con overhead de contexto y buffers, se estiman entre 6 y 8 GB de VRAM para contexto moderado.
- GPU recomendadas: tarjetas de 8 GB o superior para IQ4_XS (RTX 3060 Ti, RTX 4060, RTX 4070); tarjetas de 12 a 24 GB (RTX 4080, RTX 4090, A5000) permiten contextos mas largos y mayor throughput. Las cuantizaciones Q5_K_M y Q6_K del repositorio hermano requieren algo mas de memoria; Q8_0 se acerca a los 7-8 GB de pesos.
- GPU de consumo: si, cabe en tarjetas de 8 GB con IQ4_XS y en 12 GB o mas con margen para contexto amplio.
- CPU: ejecucion posible con llama.cpp compilado con AVX2 o AVX-512, usando mmap de los pesos; el rendimiento dependera del ancho de banda de memoria.
- Opciones de despliegue: llama.cpp (con --jinja para usar la plantilla embebida), Ollama, LM Studio, Jan y Open WebUI; tambien es posible servirlo como backend compatible con la API de OpenAI de llama.cpp para conectarlo a frameworks de agentes.
- Latencia y throughput: no disponible; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3.5-9B-abliterated-i1-GGUF | 9,65B | no disponible | IQ4_XS (i1-GGUF) | apache-2.0 | Hugging Face, 0 descargas al publicar |
| ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF | 9,65B | no disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M | apache-2.0 | Hugging Face, repo hermano con k-quants estaticos |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | 9,65B | no disponible | pesos originales (no cuantizados) | apache-2.0 | Hugging Face, modelo base |
| Qwen/Qwen3.5-9B | 9,65B | no disponible | pesos originales | apache-2.0 | Hugging Face, modelo original con rechazo activo |

La diferencia principal entre esta ficha y el repositorio hermano de k-quants es el esquema de cuantizacion: IQ4_XS con calibracion iMatrix y proteccion Q8_0 de embedding y salida, frente a Q4_K_M, Q5_K_M, Q6_K y Q8_0 estaticos. Frente a los modelos sin cuantizar, esta variante reduce la huella a 6,2 GB totales de repositorio. La comparativa de rendimiento numerico con los modelos de la misma categoria no esta disponible porque no se publican cifras.

## Limitaciones y advertencias

- El modelo es una variante "abliterated": se ha modificado para reducir los rechazos, por lo que puede generar contenido que el Qwen3.5-9B original bloquearia. Es responsabilidad del despliegue anadir filtros y politicas de uso adecuadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad para esta cuantizacion; las cuantizaciones IQ4_XS pueden degradar ligeramente la precision frente a los pesos originales, sobre todo en tareas de razonamiento largo.
- La clase de modelo es multimodal y la plantilla incluye marcadores de vision, pero no se confirma que el archivo IQ4_XS incluya el proyector visual; conviene verificar los tensores del GGUF antes de usarlo con imagenes o video.
- Idiomas soportados no disponibles: no hay lista oficial de idiomas en esta ficha, aunque el modelo base Qwen3.5 suele cubrir varios idiomas.
- Longitud de contexto no disponible: no se documenta el limite de tokens en la informacion proporcionada.
- Licencia Apache 2.0 en la ficha, pero el modelo base abliterated y el Qwen3.5-9B original deben revisarse para confirmar condiciones de uso comercial y atribucion; la licencia del Hub no sustituye a la del modelo original.
- Publicacion muy reciente (28 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia comunitaria de calidad, estabilidad ni comparativas independientes.
- Diferencia entre el numero de parametros del Hub (9.197.093.888) y el de la model card (9,65B): conviene comprobar la configuracion real del modelo antes de planificar memoria.
- El modelo se distribuye como cuantizacion IQ4_XS; para tareas que requieran maxima fidelidad numerica se recomienda usar las versiones Q6_K o Q8_0 del repositorio hermano.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-abliterated-i1-GGUF
- Repositorio hermano con k-quants estaticos: https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Imagen de resultados del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
