# ggufvault/LensVLM-9B-i1-GGUF

## Resumen

LensVLM-9B-i1-GGUF es una cuantizacion en formato GGUF del modelo multimodal apple/LensVLM-9B, un vision-language model de 9.410 millones de parametros (8.953.803.264 segun los metadatos del Hub) construido sobre la arquitectura Qwen3_5ForConditionalGeneration, cuyo linaje ascendente es Qwen/Qwen3.5-9B. Lo publica el usuario ggufvault, que actua como cuantizador, no como desarrollador del modelo original, que es Apple.

El modelo resuelve tareas de image-text-to-text, es decir, comprension conjunta de imagenes y texto con generacion de respuestas en lenguaje natural, e incluye soporte para plantilla de chat tipo ChatML compatible con modo thinking y con tool calling. La cuantizacion emplea iMatrix (perfil i1-GGUF) con los tipos IQ4_NL e IQ4_XS, generados con llama.cpp y con el proyector multimodal mmproj, lo que permite ejecutarlo en entornos locales como Ollama, LM Studio, Jan o Open WebUI.

Es relevante porque ofrece una version comprimida de un VLM de casi 9.000 millones de parametros con etiquetas que apuntan a contexto largo y compresion visual-textual, pensada para despliegue en hardware de consumo. El repositorio ocupa 12,3 GB y la licencia es apple-amlr, una licencia propia de Apple que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector visual) |
| Parametros totales | 9,41B segun la model card; 8.953.803.264 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en cifras; la model card etiqueta el modelo como long-context |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (i1-GGUF con iMatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se distribuyen en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (con archivo mmproj para la parte visual) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, una variante multimodal de la familia Qwen3.5 que combina un modelo de lenguaje con un codificador visual y un proyector que inyecta las representaciones de imagen en la secuencia de tokens. La plantilla Jinja2 incrustada en el tokenizer.chat_template confirma el soporte de imagenes y videos mediante marcadores especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, ademas de bloques `<tool_call>` para llamadas a funciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, porque la model card del repositorio cuantizado no los detalla. Lo que si se documenta es el proceso de cuantizacion: se uso llama.cpp con iMatrix y un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). El perfil aplica proteccion de tensores sota_protect.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto (pipeline image-text-to-text).
- Comprension de imagenes y, segun la plantilla de chat, tambien de videos.
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con parametros.
- Modo thinking habilitado por la plantilla ChatML de Qwen.
- Conversacion multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Capacidades multilingues: no disponibles como dato explicito, aunque el linaje Qwen sugiere soporte de varios idiomas.
- Compresion visual-textual y contexto largo, segun las etiquetas de la model card.

## Casos de uso

- Atencion al cliente con imagenes: el modelo puede recibir capturas de pantalla o fotos de producto y responder preguntas en conversaciones multi-turno usando la plantilla ChatML y el proyector mmproj.
- Analisis documental local: extraccion de informacion de facturas, tickets o formularios escaneados en un portatil con GPU de consumo gracias a la cuantizacion IQ4.
- Asistentes de accesibilidad: descripcion de imagenes y generacion de texto alternativo en aplicaciones de escritorio integradas con Ollama o LM Studio.
- Automatizacion con agentes: gracias al soporte de tool calling, el modelo puede decidir llamar a funciones externas (busqueda, calculo, APIs) en pipelines de automatizacion.
- Revision de codigo asistida por capturas: interpretar diagramas, errores en pantalla o interfaces y proponer cambios de codigo, apoyandose en el corpus de calibracion que incluye instrucciones de Python.
- Prototipado de investigacion en vision-lenguaje: evaluar un VLM de 9B en local sin depender de APIs en la nube, con contexto largo para tareas de resumen de documentos extensos.
- Educacion y tutoria visual: resolver problemas de matematicas o ciencias a partir de fotografias de enunciados, con el modo thinking activado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 12,3 GB, por lo que la inferencia con IQ4_NL o IQ4_XS requiere aproximadamente entre 6 y 8 GB de VRAM para los pesos, mas el proyector mmproj y la cache KV, que dependen de la longitud de contexto.
- GPU recomendadas: RTX 4090, RTX 3090 o GPUs con 12 GB o mas para contexto comodo; A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 a 12 GB con cuantizacion IQ4 y contexto moderado; en 6 GB puede requerir reducir el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LensVLM-9B-i1-GGUF (este) | 9,41B | no disponible (etiqueta long-context) | apple-amlr | GGUF en Hugging Face |
| apple/LensVLM-9B | 9,41B | no disponible | apple-amlr | Pesos originales en Hugging Face |
| ggufvault/LensVLM-9B-GGUF | 9,41B | no disponible | apple-amlr | GGUF con K-quants estaticos |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | Hugging Face |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia apple-amlr es una licencia propia de Apple con condiciones que deben revisarse antes de cualquier uso comercial.
- No se documentan sesgos conocidos, pero al ser un modelo multimodal hereda los sesgos de sus datos de entrenamiento, no detallados.
- Riesgo de alucinacion en la descripcion de imagenes y en tareas de razonamiento, sin datos de evaluacion que lo cuantifiquen.
- La cuantizacion IQ4 introduce perdida de precision frente a los pesos originales; para tareas sensibles conviene usar los K-quants de mayor bit o el modelo base.
- No se dispone de informacion sobre la longitud exacta de contexto soportada ni sobre el rendimiento en idiomas distintos del ingles.
- El repositorio es una cuantizacion de terceros (ggufvault), no una publicacion oficial de Apple; la trazabilidad de los cambios debe verificarse contra el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Linaje Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
