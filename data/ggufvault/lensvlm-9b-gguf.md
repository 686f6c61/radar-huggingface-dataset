# ggufvault/LensVLM-9B-GGUF

## Resumen

LensVLM-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal apple/LensVLM-9B, publicada por el usuario ggufvault. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) de aproximadamente 9.000 millones de parametros, derivado de la linea Qwen3.5 y adaptado por Apple para tareas de comprension de imagenes y texto con contexto largo. La cuantizacion la realiza llama.cpp con el metodo estatico de K-quants, generando ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M, mas un fichero mmproj para el proyector de vision.

El modelo resulta relevante porque permite ejecutar en local, mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, un VLM de 9B con soporte de tool calling y modo de razonamiento, algo que hasta ahora solia requerir GPU con memoria significativa. El repositorio incluye la plantilla de chat ChatML heredada de Qwen con etiquetas think listas para usar con `--jinja`, y su corpus de calibracion cubre chat multi-turno, llamadas a herramientas, razonamiento matematico y codigo.

La licencia apple-amlr condiciona el uso comercial y de redistribucion, por lo que conviene revisarla antes de integrarlo en productos. El modelo acumula 2841 descargas desde su publicacion el 15 de diciembre de 2026, y su ultima actualizacion data del 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision, sin confirmar si es MoE) |
| Parametros totales | 8.953.803.264 segun metadatos del Hub (9.41B segun la model card); discrepancia de ~450M no aclarada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona la etiqueta long-context sin cifra) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edicion estatica K-quants); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj para el codificador de vision y template Jinja embebido (7756 caracteres) |

## Arquitectura y entrenamiento

El modelo base apple/LensVLM-9B se construye sobre Qwen/Qwen3.5-9B y emplea la clase Qwen3_5ForConditionalGeneration, un transformer multimodal con proyector de vision que procesa imagenes y video (la plantilla Jinja admita tokens `<|image_pad|>` y `<|video_pad|>`). La plantilla de chat es ChatML de Qwen, con soporte de bloque de herramientas `<tools>` y de etiquetas think para razonamiento encadenado. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La cuantizacion corresponde a llama.cpp con K-quants estaticos. El corpus de calibracion fue `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, procesado con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion). Esta mezcla esta disenada para cubrir chat multi-turno, llamadas a funciones, razonamiento matematico y fragmentos de codigo, lo que influye en el comportamiento de las cuantizaciones de menor precision.

## Capacidades

- Generacion de texto y comprension de imagenes (image-text-to-text) con pipeline multimodal.
- Soporte de entrada de video en la plantilla de chat (tokens `<|video_pad|>`), aunque no se especifica si el modelo base lo procesa realmente.
- Tool calling y function calling mediante el formato `<tool_call>` con argumentos JSON.
- Modo de razonamiento tipo thinking, con etiquetas think en la plantilla (requiere `--jinja` en llama.cpp).
- Conversacion multi-turno con plantilla ChatML.
- Contexto largo segun la etiqueta `long-context`; sin cifra concreta disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Generacion de codigo, aunque no hay datos que lo confirmen en el propio modelo.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de productos y responder en conversaciones multi-turno usando la plantilla ChatML y el modo de razonamiento.
- Automatizacion de soporte tecnico: a partir de una captura de error, el modelo puede invocar herramientas (`<tool_call>`) para consultar logs o ticketing e integrarse en un pipeline de agentes.
- Extraccion estructurada de documentos escaneados: procesar imagenes de facturas o formularios y devolver JSON usable, ejecutandose en local con Q4_K_M sobre una GPU consumer.
- Asistente de escritorio offline: despliegue con Ollama o LM Studio y Open WebUI para consultas sobre imagenes sin enviar datos a la nube.
- Analisis de capturas de interfaz en pruebas de QA: describir diferencias visuales y sugerir correcciones, encajando en flujos CI que no pueden enviar imagenes a APIs externas.
- Educacion y tutorizacion visual: explicar diagramas o figuras paso a paso aprovechando el modo de razonamiento y la ventana de contexto larga.
- Razonamiento matematico con imagenes: resolucion de problemas escritos en pizarra o capturas, gracias al entrenamiento de calibracion con gsm8k y etiquetas think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9B, sin contar proyector de vision):
  - Q8_0: aproximadamente 10-11 GB.
  - Q6_K: aproximadamente 8-9 GB.
  - Q5_K_M: aproximadamente 7-8 GB.
  - Q4_K_M: aproximadamente 6-7 GB.
  - Sumar 1-3 GB adicionales por el fichero mmproj y el KV cache segun la longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100/H100 (40-80 GB) para contexto largo o lotes grandes; RTX 4080/4070 Ti Super en Q4_K_M.
- Cabe en consumer GPU: si, en tarjetas de 8 GB o mas con Q4_K_M/Q5_K_M (con margen limitado) y en 12-16 GB con mayor comodidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card); vLLM y TGI no estan confirmados para esta cuantizacion GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LensVLM-9B-GGUF (este) | 9.41B (card) / 8.95B (metadatos) | no disponible | no disponible | apple-amlr | GGUF en HF |
| apple/LensVLM-9B (base) | 9.41B | no disponible | no disponible | apple-amlr | HF |
| Qwen/Qwen3.5-9B (linea upstream) | no disponible | no disponible | no disponible | no disponible | HF |
| ggufvault/LensVLM-9B-i1-GGUF (variante iQuant) | mismo modelo | no disponible | no disponible | apple-amlr | HF |

No se dispone de datos suficientes para comparativas de rendimiento con otros VLM de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en descripciones de imagenes y videos, inherente a modelos multimodales; conviene validar salidas en produccion.
- Cifra de parametros contradictoria entre metadatos (8.95B) y model card (9.41B); verificar antes de estimar memoria.
- Contexto maximo no documentado pese a la etiqueta long-context; no asumir ventanas superiores a las del modelo base sin comprobacion.
- La cuantizacion Q4_K_M puede degradar la precision del analisis visual fino frente a Q8_0.
- La licencia apple-amlr puede restringir uso comercial y redistribucion; hay que leer sus terminos antes de integrar.
- El proyecto es una cuantizacion de terceros (ggufvault) y no cuenta con validacion oficial de Apple; el repo tiene 0 likes.
- El modo de razonamiento (etiquetas think) requiere `--jinja` en llama.cpp; sin esa opcion la plantilla de chat puede no renderizarse correctamente.
- No se especifican idiomas soportados; asumir buen rendimiento en castellano no esta respaldado por datos.

## Enlaces

- Repo GGUF: https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iQuant: https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
