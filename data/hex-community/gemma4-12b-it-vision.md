# hex-community/gemma4-12b-it-vision

## Resumen

Gemma 4 12B it vision es una conversión del modelo multimodal Gemma 4 12B it de Google DeepMind al formato HNF v10 (Héctor Neural Format), empaquetada por el usuario hex-community para su uso con el motor de inferencia local Héctor (C++/CUDA). No se trata de un fine-tune ni de un modelo nuevo: los tensores originales se renombran y reempaquetan en un contenedor HNF v10, se cuantizan los pesos de texto (HQ44 y HQ52 calibrados) y se conserva el codificador de imagen en FP16. El resultado es un único archivo de 7,22 GB que acepta entrada de texto e imagen y produce salida de texto.

La relevancia de esta ficha es doble. Por un lado, documenta una alternativa de cuantización orientada a motores propietarios (Héctor) frente al ecosistema GGUF/llama.cpp. Por otro, aporta una métrica poco habitual: la tasa de acuerdo del siguiente token más probable con la implementación oficial en transformers (fp32) sobre 3.550 posiciones, que alcanza el 75,1 % frente al 73,1 % del GGUF Q4_K_M de Unsloth del mismo tamano. Esa comparación, con prueba de McNemar (p = 0,0079), sugiere una ventaja pequena pero estadísticamente significativa en fidelidad de cuantización.

El modelo hereda la arquitectura y capacidades de Gemma 4 12B it, incluida la entrada de imagen y una proyección de audio que en esta conversión se ha eliminado. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a la página oficial de Gemma 4 de Google, por lo que conviene verificar los términos aplicables antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-4-12B-it); empaquetado en contenedor HNF v10 |
| Parametros totales | 12B (según el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 96k tokens con contexto automático en RTX 4070 Ti (según la model card); máximo nativo no disponible |
| Tipos de cuantizacion | Pesos de texto en HQ44 con `attn.v` en HQ52, calibrados por columna; codificador de imagen en FP16 (100 MB) |
| Idiomas soportados | no disponible (la evaluación usa prosa técnica y narrativa en espanol, una model card en inglés y código Python) |
| Licencia | Apache 2.0 (con enlace a la licencia oficial de Gemma 4 de Google) |
| Formato de pesos | HNF v10 (archivo único `.v10.hnf`, 7,22 GB); tokenizer, plantilla de chat y marcas de chat embebidos |

## Arquitectura y entrenamiento

Esta publicacion no entrena el modelo: parte de google/gemma-4-12B-it y aplica una transformación de formato y cuantización. Los tensores se renombran y repaquetizan en el contenedor HNF v10; los pesos de texto se cuantizan con una importancia por columna para cada matriz, medida sobre 8.192 tokens de texto ajenos al conjunto de evaluación; el codificador de imagen se mantiene en FP16 y la proyección de audio se descarta. El archivo incluye tokenizer, plantilla de chat y marcas de chat, de modo que el motor no necesita artefactos externos.

La innovación técnica destacable es el esquema de cuantización calibrada HQ44/HQ52 (con atención de valor en precisión superior) y su validación mediante acuerdo de siguiente token con la implementación oficial en transformers con cómputo fp32, forzado por profesor sobre 3.550 posiciones de cuatro textos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset original ni si Gemma 4 12B it empleó RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida aquí.

## Capacidades

- Generación de texto a partir de entrada de texto e imagen (pipeline image-text-to-text).
- Razonamiento y respuesta conversacional multi-turno, con plantilla de chat embebida en el archivo.
- Procesamiento de imágenes mediante codificador en FP16 (100 MB), con salida exclusivamente textual.
- Generación de código, evidenciada por la evaluación sobre texto Python en el conjunto de validación.
- Capacidades multilingües: la evaluación cubre espanol e inglés, pero no se publica la lista oficial de idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: eliminadas en esta conversión (la proyección de audio se deja fuera).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente técnico local con contexto largo: con 96k tokens de contexto automático en una RTX 4070 Ti, permite cargar documentación extensa, manuales o repositorios completos y hacer preguntas sobre ellos sin salir del equipo local.
- Análisis de documentación técnica con imágenes: al aceptar entrada de imagen, puede interpretar diagramas de arquitectura, capturas de pantalla de errores o esquemas junto a texto explicativo, útil en soporte de ingeniería.
- Generación y revisión de código en estaciones de trabajo sin conexión: el modelo se evaluó sobre Python y se ejecuta en un motor C++/CUDA local, lo que encaja en entornos con requisitos de confidencialidad donde no se permite enviar código a la nube.
- Procesamiento de documentación en espanol: la evaluación incluye prosa técnica y narrativa en espanol, por lo que es adecuado para resumir informes, extraer datos de documentos y redactar borradores en ese idioma.
- Prototipado de aplicaciones multimodales: al ser un archivo único con tokenizer y plantilla incluidos, simplifica el despliegue de demos de image-text-to-text en un solo equipo con GPU de 12 GB.
- Inferencia de bajo coste en investigación: la cuantización calibrada de 7,12 GB de pesos de texto permite reproducir experimentos de evaluación de fidelidad de cuantización comparando con la implementación oficial en fp32.
- Extracción de información de capturas y formularios: combinando visión y generación de texto, puede transcribir y estructurar contenido de imágenes en un pipeline local.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). El único dato de calidad es la tasa de acuerdo del siguiente token más probable con la implementación oficial (transformers, fp32), forzado por profesor sobre 3.550 posiciones de cuatro textos:

| Modelo | Tamano (texto) | Acuerdo |
|---|---:|---:|
| Este archivo (HNF v10, HQ44/HQ52) | 7,12 GB | 75,1 % |
| Unsloth `gemma-4-12b-it-Q4_K_M.gguf` | 7,12 GB | 73,1 % |

El autor indica que el archivo supera al GGUF en los cuatro textos evaluados, con prueba de McNemar p = 0,0079. En una RTX 4070 Ti (12 GB) carga en unos 18 s con contexto automático de 96k tokens y genera a 43-47 tokens/s.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 12 GB; el archivo pesa 7,22 GB en disco y los pesos de texto 7,12 GB, más overhead de contexto KV para 96k tokens.
- GPU recomendadas: RTX 4070 Ti (12 GB) verificada por el autor; GPUs de 16 GB o más (RTX 4080, RTX 4090, A100, H100) ofrecen margen para contextos mayores y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más, según la prueba del autor.
- Opciones de despliegue: exclusivamente el motor Héctor (`helios_runtime`), en la versión Hector-engine-v1.1 commit `6ed3d58` (rama `gemma-marcas-del-hnf`) o releases posteriores; las versiones antiguas no pueden abrir el archivo. No es compatible con llama.cpp, vLLM, TGI ni Ollama, que no leen HNF v10.
- Latencia y throughput: 43-47 tokens/s en RTX 4070 Ti; tiempo de carga de aproximadamente 18 s con contexto automático.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Calidad | Licencia |
|---|---|---|---|---|---|
| Este archivo (HNF v10) | 12B | 96k (auto, verificado) | HNF v10 / Héctor | 75,1 % de acuerdo | Apache 2.0 |
| Unsloth `gemma-4-12b-it-Q4_K_M.gguf` | 12B | no disponible | GGUF / llama.cpp | 73,1 % de acuerdo | Apache 2.0 |
| google/gemma-4-12B-it (original) | 12B | no disponible | safetensors / transformers | referencia (fp32) | Apache 2.0 |

La comparación se limita al mismo modelo base en distintas cuantizaciones; no se dispone de datos de benchmarks frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- Dependencia de un motor específico: el archivo solo se abre con Héctor en versiones recientes; no hay soporte en llama.cpp, vLLM, TGI, Ollama ni transformers.
- La proyección de audio se ha eliminado, por lo que no hay capacidades de audio pese a que el modelo base podría tenerlas.
- La tasa de acuerdo del 75,1 % implica que aproximadamente uno de cada cuatro tokens más probables difiere de la implementación oficial en fp32; en generación libre esto puede acumular desviaciones.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta conversión.
- Sesgos conocidos: no disponibles en la información proporcionada; deben consultarse en la model card de google/gemma-4-12B-it.
- Idiomas: no se publica la lista oficial; la evidencia empírica se limita a espanol e inglés.
- Licencia: se declara Apache 2.0, pero el enlace apunta a la página de licencia de Gemma 4 de Google; conviene verificar los términos exactos y las obligaciones de atribución antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados declarados.
- El contexto de 96k se declara como "automático" en una GPU de 12 GB; contextos mayores pueden agotar la VRAM y requerir GPUs con más memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hex-community/gemma4-12b-it-vision
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
