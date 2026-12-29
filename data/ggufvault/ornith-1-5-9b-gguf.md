# ggufvault/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Ornith-1.5-9B, publicado por el usuario ggufvault a partir de los pesos originales de ornith-ai/Ornith-1.5-9B. Se trata de un modelo de tipo image-text-to-text, es decir, procesa tanto texto como imagenes y videos, con una arquitectura basada en Qwen3_5ForConditionalGeneration y aproximadamente 9,65 mil millones de parametros (9.197.093.888 pesos completos segun los metadatos del Hub).

El valor practico de esta ficha esta en su distribucion: al ofrecer cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, el modelo puede ejecutarse en local mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin necesidad de GPU de datacenter. El repositorio ocupa 22,6 GB e incluye proyecciones multimodales (mmproj) para el tratamiento de imagen y video.

Es relevante para desarrolladores que necesitan un modelo conversacional multilingue y multimodal con licencia MIT, sin restricciones comerciales, y con soporte de plantilla de chat ChatML preparada para modo thinking y llamadas a herramientas. La calibracion de las cuantizaciones se realizo sobre un corpus hibrido propio de GGUFVault v6 que mezcla chat, tool calling, codigo y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyeccion vision-lenguaje) |
| Parametros totales | 9.65B (9.197.093.888 pesos completos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3_5 con arquitectura Qwen3_5ForConditionalGeneration, disenada para generacion condicionada multimodal. Incorpora un codificador visual y una proyeccion mmproj que permite a las capacidades de texto aceptar imagenes y fotogramas de video intercalados en la conversacion. La plantilla de chat, copiada del modelo original (7.756 caracteres, compatible con `--jinja`), utiliza ChatML con los tokens especiales `<|im_start|>`, `<|im_end|>`, `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`.

Las cuantizaciones de este repositorio se generaron con llama.cpp mediante conversion estatica K-Quant y se calibraron con el corpus GGUFVault v6 Hybrid, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratifica conversacion multi-turno, llamadas a funciones, razonamiento matematico encadenado y fragmentos de codigo. No se detallan en la informacion disponible el numero de tokens de preentrenamiento, la composicion completa del dataset del modelo base ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y etiquetas think para modo de razonamiento.
- Comprension de imagenes (image-text-to-text) mediante tokens de vision y la proyeccion mmproj distribuida en el repositorio.
- Comprension de video, segun la plantilla de chat que admite elementos `video` con `<|video_pad|>`.
- Llamadas a herramientas y funciones con formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>`.
- Generacion de codigo, respaldada en el corpus de calibracion y en el tipo de instrucciones empleadas.
- Razonamiento matematico, con ejemplos de GSM8K incluidos en la calibracion.
- Capacidades multilingues: no se especifican los idiomas concretos.
- Uso en flujos de agentes multi-paso, apoyado en tool calling y en el formato de chat.

## Casos de uso

- Analisis de documentos escaneados en local: el modelo puede recibir imagenes de facturas o formularios y extraer campos estructurados devolviendo JSON, aprovechando la combinacion de vision y tool calling sin salir del entorno de ejecucion.
- Atencion al cliente con contexto multimodal: un asistente que admite capturas de pantalla del problema del usuario y mantiene conversaciones multi-turno en ChatML; adecuado por su formato conversacional y su licencia MIT.
- Asistente de desarrollo integrado en el IDE: generacion y revision de codigo en un modelo de 9,65B ejecutable en una maquina de desarrollo, con capacidad de invocar herramientas como un buscador de ficheros o un linter.
- Clasificacion y triaje de imagenes en pipelines de produccion: etiquetado de contenido grafico o deteccion de defectos visuales en lotes procesados con llama.cpp o con la libreria transformers.
- Robots conversacionales de soporte interno o educativos: despliegue con Ollama o LM Studio en equipos de escritorio, dado que la cuantizacion Q4_K_M reduce el peso y permite ejecucion en GPU de consumo.
- Procesado de video de vigilancia o de archivado: la plantilla admite elementos de video y puede resumirse o describirse el contenido en lotes.
- Generacion de informes tecnicos con razonamiento: la combinacion de modo thinking y capacidades matematicas permite explicar calculos paso a paso.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de evaluacion del modelo base (`ornith_9b_eval.png`), pero no se aportan cifras numericas legibles en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se ofrecen cifras en la informacion; por tamano (9,65B parametros) las cuantizaciones Q4_K_M suelen rondar 5-6 GB de pesos, Q5_K_M entre 6-7 GB y Q6_K entre 7-8 GB, con margen adicional para la cache KV y el codificador visual.
- GPU recomendadas: no disponibles en la model card. El reparto de cuantizaciones sugiere ejecucion posible en GPU de consumo con 8 GB o mas para Q4_K_M y con 12-16 GB para Q6_K.
- Compatibilidad con GPU de consumo: si, aunque el autor no detalla modelos concretos; la inclusión de K-Quants y la distribucion via Ollama y LM Studio apuntan a ese escenario.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers (library_name). Tambien existe la variante i1-GGUF con cuantizaciones IQ4_NL, IQ4_XS e IQ3_M para un formato mas reducido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-GGUF (este) | 9,65B | no disponible | texto, imagen y video | MIT | Hugging Face, GGUF, Ollama, LM Studio |
| Ornith-1.5-9B (base) | no disponible (pesos completos similares) | no disponible | texto, imagen y video | MIT | Hugging Face |
| ggufvault/Ornith-1.5-9B-i1-GGUF | mismos pesos en IQ | no disponible | texto, imagen y video | MIT | Hugging Face |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- No se han faciliado los idiomas soportados; no conviene asumir un multilingue amplio sin validar.
- No se ha detallado la longitud de contexto; conviene verificar en el modelo base antes de usarlo en tareas de contexto largo.
- Las cuantizaciones K-Quant introducen perdida de precision frente a los pesos completos; la calibracion usa un corpus mixto que puede no representar dominios muy especificos.
- La imagen de evaluacion del modelo base no esta transcrita en la model card, por lo que el rendimiento real no puede verificarse con cifras a partir de la informacion disponible.
- La plantilla de chat rechaza imagenes o videos en el mensaje de sistema; si se introduce contenido visual en system, se lanza una excepcion.
- El riesgo de alucinacion no esta cuantificado en la informacion; cabe esperar comportamiento estandar de un modelo de 9B en tareas abiertas.
- La licencia MIT permite uso comercial sin restricciones documentadas; aun asi, conviene revisar la licencia del modelo base por si anadiese clausulas.
- Para produccion, el autor no publica datos de latency ni throughput ni guia de despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante i1-GGUF: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Imagen de evaluacion del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/resolve/main/assets/ornith_9b_eval.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
