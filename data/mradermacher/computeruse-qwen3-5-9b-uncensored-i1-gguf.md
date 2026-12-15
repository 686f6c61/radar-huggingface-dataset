# mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher mediante el metodo imatrix (i1), del modelo base master-is-six/ComputerUse-Qwen3.5-9B-Uncensored. Se trata de un modelo de lenguaje multimodal (VLM) de aproximadamente 8.950 millones de parametros, derivado de la familia Qwen3.5, orientado a tareas de computer use (interaccion con interfaces graficas mediante vision y lenguaje) y con un post-entrenamiento de tipo abliterated o zero-refusal que elimina los mecanismos de rechazo del modelo original.

El modelo esta disenado para aplicaciones de agentes que operan sobre pantallas, escritorios y aplicaciones, combinando comprension visual con generacion de texto y razonamiento. Su relevancia actual radica en la combinacion de tres factores: tamano contenido (9B), soporte multimodal y una politica de rechazo reducida que permite su uso en entornos de automatizacion donde los modelos alineados de forma agresiva suelen bloquear tareas legitimas.

La ficha se centra en la variante cuantizada i1-GGUF, que ofrece un amplio abanico de niveles de cuantizacion (desde IQ1_S de unos 3,0 GB hasta Q6_K de mayor tamano) para facilitar su despliegue en hardware de consumo mediante llama.cpp y runtimes compatibles. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), derivada de Qwen3.5 |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, entre otras |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion i1/imatrix); el modelo base en safetensors/transformers |
| Tamano del repositorio | 112,0 GB (todas las variantes) |
| Modelo base | master-is-six/ComputerUse-Qwen3.5-9B-Uncensored |
| Libreria | transformers |
| Etiquetas destacadas | qwen3.5, 9b, uncensored, abliterated, zero-refusal, computer-use, multimodal, vlm |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un VLM (vision-language model) de la familia Qwen3.5 con aproximadamente 8,95B parametros. El modelo base ha sido sometido a un proceso de abliteration (abliterated / zero-refusal / dual-mode-uncensored), una tecnica de post-entrenamiento que identifica y suprime las direcciones de activacion asociadas a la negativa a responder, reduciendo el comportamiento de rechazo del modelo original. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion i1-GGUF se ha generado con el metodo imatrix de mradermacher, que utiliza una matriz de importancia calculada sobre un corpus de calibracion para asignar mas bits a los tensores mas sensibles. El repositorio incluye el archivo imatrix (.imatrix.gguf, ~0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones. Al tratarse de un modelo de vision, los archivos mmproj (proyector multimodal) se distribuyen en el repositorio estatico hermano (mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF), no en este repositorio i1.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles y chino.
- Capacidades multimodales (VLM): comprension de imagenes, capturas de pantalla y elementos de interfaz grafica.
- Computer use: interpretacion de pantallas y generacion de acciones orientadas a la automatizacion de tareas en escritorio y aplicaciones.
- Modo dual uncensored / zero-refusal: el post-entrenamiento abliterated reduce los rechazos, permitiendo un rango mas amplio de solicitudes.
- Soporte de conversaciones multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (endpoints_compatible) para despliegue en infraestructuras de inferencia.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de escritorio (RPA con vision): el modelo puede analizar capturas de pantalla e interpretar elementos de la interfaz para generar acciones de clic, escritura o navegacion, siendo adecuado por su naturaleza VLM y su orientacion a computer use.
- Agentes de navegacion web: integrado en un bucle de agente que recibe capturas del navegador y decide el siguiente paso, aprovechando la comprension visual y la generacion de texto.
- Asistentes de soporte tecnico con capturas: el modelo puede recibir una captura de error o de pantalla y explicar al usuario que ocurre y como resolverlo, gracias a su capacidad multimodal.
- Generacion de scripts de automatizacion a partir de descripciones visuales: dado un flujo de pantallas, el modelo puede redactar scripts (por ejemplo, de automatizacion de GUI) que reproduzcan el proceso.
- Entornos de investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas frente al modelo original.
- Procesamiento de documentos con imagenes en ingles y chino: extraccion y resumen de informacion de capturas, formularios o interfaces en ambos idiomas soportados.
- Despliegue local en estaciones de trabajo: al ofrecerse en cuantizaciones GGUF desde ~3 GB, puede ejecutarse en equipos con GPU de consumo para prototipado de agentes de computer use sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion GGUF):
  - IQ1_S (~3,0 GB): ~3,5-4 GB de VRAM con overhead.
  - IQ2_M (~3,8 GB): ~4,5 GB de VRAM.
  - IQ3_M (~4,6 GB): ~5,5 GB de VRAM.
  - Q4_K_M (~5,8 GB, recomendada): ~7 GB de VRAM.
  - Q5_K_M / Q6_K: ~7-8 GB de VRAM.
  - Nota: al ser un modelo de vision, debe sumarse la memoria del proyector mmproj y de las imagenes de entrada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q6; A100/H100 solo si se requiere alto throughput o contexto muy largo.
- Cabe en GPU de consumo: si, desde cuantizaciones IQ2/IQ3 en GPUs de 6-8 GB, y Q4_K_M en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runtimes compatibles con GGUF; para el modelo base en transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored (i1-GGUF) | ~8,95B | no disponible | Si (VLM) | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B (base, sin uncensor) | ~9B | no disponible | no disponible | Apache 2.0 (segun familia Qwen) | HF |
| Modelos VLM de ~7-9B para computer use (p. ej. variantes de Qwen2.5-VL-7B) | ~7B | no disponible | Si | Apache 2.0 | HF |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; los datos de contexto y rendimiento de los modelos comparables no se han incluido para no inventar cifras.

## Limitaciones y advertencias

- El post-entrenamiento abliterated/zero-refusal elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino o inapropiado; no es recomendable su despliegue directo en aplicaciones orientadas al publico sin una capa adicional de moderacion.
- Riesgo de alucinacion inherente a los modelos de ~9B, especialmente en tareas de razonamiento complejo y en la interpretacion de imagenes ambiguas.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto no esta disponible, lo que dificulta planificar tareas de computer use con historiales largos de pantallas.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- Los archivos mmproj (proyector multimodal) no estan en este repositorio i1, sino en el repositorio estatico hermano; es necesario descargarlos para usar las capacidades de vision.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden conllevar obligaciones o caveats no documentados en la informacion disponible.
- El modelo tiene 0 likes y fue creado en diciembre de 2026; su madurez y soporte comunitario son limitados.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
