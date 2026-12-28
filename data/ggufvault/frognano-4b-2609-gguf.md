# ggufvault/FrogNano-4B-2609-GGUF

## Resumen

FrogNano-4B-2609-GGUF es la version cuantizada en formato GGUF del modelo multimodal microsoft/FrogNano-4B-2609, publicada por el usuario ggufvault. El modelo base es un modelo de generacion imagen-texto (pipeline `image-text-to-text`) con arquitectura Qwen3_5ForConditionalGeneration, orientado a inferencia local con vision y texto, y esta preparado para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La contribucion de este repositorio no es el entrenamiento del modelo, sino la conversion a cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) con una plantilla de chat ChatML compatible con tool calling y modo de razonamiento. El repositorio ocupa 10.4 GB e incluye ficheros `mmproj` para el proyector visual, lo que permite ejecutar la parte de vision en entornos locales.

Es relevante porque ofrece una via de despliegue de un modelo multimodal de aproximadamente 4.6B parametros en hardware de consumo, con licencia Apache 2.0 y sin dependencia de APIs externas. Quienes necesiten cuantizaciones mas agresivas (IQ4_NL, IQ4_XS, IQ3_M) dispone de un repositorio hermano con formato iQuant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector visual) |
| Parametros totales | 4.36B segun metadatos del Hub (4.326.350.848); 4.66B segun la model card |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); cuantizaciones iQuant en el repositorio `ggufvault/FrogNano-4B-2609-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros `mmproj` para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, una arquitectura de tipo transformer multimodal que procesa entradas de texto e imagen mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`). La cuantizacion se ha realizado con llama.cpp mediante conversion estatica K-Quant, generando variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M. El repositorio incluye la plantilla Jinja2 de chat incrustada en `tokenizer.chat_template`, extraida del modelo base, con soporte para imagenes, videos y llamadas a herramientas.

No se dispone de informacion sobre el corpus de preentrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El unico detalle de entrenamiento documentado se refiere al corpus de calibracion usado para la cuantizacion: `bartowski_v6` (GGUFVault v6 Hybrid), que combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes y video (pipeline `image-text-to-text` con ficheros `mmproj`).
- Tool calling y function calling mediante bloques `<tool_call>` y definicion de herramientas en el mensaje de sistema.
- Modo de razonamiento ("thinking-ready" segun la model card, con etiquetas think).
- Capacidad de seguir instrucciones en contextos de codigo y matematicas, segun el corpus de calibracion empleado.
- Compatibilidad con los formatos de chat de Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Idiomas soportados: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto a la consulta del usuario y responder en el mismo turno, dentro de un chat multi-turno con plantilla ChatML.
- Extraccion de informacion de documentos escaneados: enviar imagenes de facturas o formularios y pedir extraccion estructurada en JSON, integrable en un pipeline de automatizacion de back-office.
- Asistentes de vision por computador en local: analisis de imagenes medicas no sensibles, inventario de almacen con fotos de estanterias o revision de defectos visuales en linea de produccion, sin enviar datos a APIs externas.
- Agente de codigo con acceso a herramientas: usando el formato `<tool_call>` documentado, el modelo puede orquestar llamadas a funciones como busqueda en repositorios, ejecucion de tests o consultas a bases de datos en flujos multi-paso.
- Tutoria educativa con imagenes: resolver problemas de matematicas o fisica a partir de una foto del enunciado, apoyandose en el corpus de calibracion con gsm8k y el modo de razonamiento.
- Prototipado rapido en estaciones de trabajo sin GPU dedicada: al estar disponible en Q4_K_M y Q5_K_M, permite a desarrolladores evaluar un modelo multimodal de ~4.6B en portatiles con ollama o LM Studio antes de escalar a un despliegue mayor.
- Generacion asistida de descripciones y alt-text: procesamiento por lotes de imagenes de un catalogo para generar metadatos textuales accesibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona la etiqueta `eval-results`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin contar cache KV ni proyector): Q8_0 en torno a 4.9 GB, Q6_K alrededor de 3.8 GB, Q5_K_M cerca de 3.3 GB y Q4_K_M aproximadamente 2.8 GB, calculados a partir de los 4.36B-4.66B parametros del modelo.
- El repositorio completo ocupa 10.4 GB en disco, incluyendo todas las cuantizaciones y los ficheros `mmproj` para vision.
- Cabe en GPU de consumo: las variantes Q4_K_M y Q5_K_M entran en GPUs con 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070); Q6_K y Q8_0 requieren 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090).
- GPU recomendadas para mayor comodidad: RTX 4090 (24 GB) permite Q8_0 con contexto amplio; A100 o H100 son innecesarias salvo para despliegues concurrentes o fine-tuning.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card no menciona vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponible. Dependen de la cuantizacion elegida, la GPU y el backend; no se documentan mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FrogNano-4B-2609-GGUF | 4.36B (Hub) / 4.66B (card) | no disponible | Apache 2.0 | GGUF, multimodal | Version cuantizada comunitaria del modelo de Microsoft |
| Qwen3 4B (referencia de arquitectura similar) | ~4B | no disponible en esta ficha | Apache 2.0 en sus variantes abiertas | GGUF y safetensors | La arquitectura del modelo base es Qwen3_5; no se confirma equivalencia funcional |
| Llama 3.2 3B Instruct | 3.2B | 128K tokens (segun publicacion oficial) | Llama Community License | GGUF y safetensors | Solo texto en las variantes Instruct de 3B, sin proyector visual |
| Gemma 3 4B | 4B | 128K tokens (segun publicacion oficial) | Gemma License | GGUF y safetensors | Multimodal, pero licencia mas restrictiva que Apache 2.0 |

No se dispone de datos de benchmark para FrogNano-4B-2609 que permitan comparar su rendimiento con los anteriores; los datos de contexto y licencia de los modelos de referencia se aportan como orientacion comparativa general.

## Limitaciones y advertencias

- Sesgos: no se documenta analisis de sesgos del modelo base ni del proceso de cuantizacion; su ausencia de informacion sobre idiomas y dataset de entrenamiento impide evaluar riesgos para aplicaciones sensibles.
- Riesgo de alucinacion: como en cualquier modelo de ~4B, la generacion de contenido factual sin verificacion es propensa a errores, especialmente en tareas multimodales y de codigo.
- La cuantizacion Q4_K_M, la mas agresiva del repositorio, degrada la calidad frente a Q8_0; en aplicaciones de extraccion de informacion o tool calling conviene validar el comportamiento de la variante elegida.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio es una cuantizacion comunitaria; conviene consultar la licencia del modelo base `microsoft/FrogNano-4B-2609` antes de desplegar en produccion.
- Longitud de contexto no disponible: no se puede planificar sin conocer el limite real de tokens del modelo base.
- Idiomas no especificados: no se garantiza cobertura multilingue fuera de lo que el modelo base soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validacion independiente de las cuantizaciones.
- La plantilla de chat es ChatML truncada en la extraccion; hay que usar la plantilla incrustada en el GGUF (`tokenizer.chat_template`) y no copiar el fragmento parcial.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/FrogNano-4B-2609-GGUF
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Repositorio con cuantizaciones iQuant: https://huggingface.co/ggufvault/FrogNano-4B-2609-i1-GGUF
- Pagina del autor de las cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
