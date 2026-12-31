# ggufvault/Qwen3Guard-Gen-8B-GGUF

## Resumen

Qwen3Guard-Gen-8B-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3Guard-Gen-8B, un modelo generativo de clasificacion de seguridad (guardrail) de 8.190.735.360 parametros construido sobre la arquitectura Qwen3ForCausalLM y con una ventana de contexto de 32.768 tokens. La cuantizacion la realiza el usuario ggufvault mediante llama.cpp en variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve un problema concreto de despliegue: evaluar de forma automatica si la ultima intervencion del usuario o del asistente en una conversacion es segura, insegura o controvertida, y etiquetar la categoria de riesgo (violencia, actos ilegales no violentos, contenido sexual, datos personales, autolesion, actos no eticos, temas politicamente sensibles, violacion de copyright o jailbreak). A diferencia de un clasificador binario, genera un texto estructurado con la etiqueta de seguridad, las categorias y, en el caso de respuestas del asistente, si se trata de un rechazo.

Es relevante ahora porque permite desplegar un guardrail de 8.190 millones de parametros en hardware de consumo con cuantizaciones de 4 a 6 bits, manteniendo la plantilla de chat ChatML con soporte de etiquetas think del modelo original, y con licencia Apache 2.0 para uso comercial. El repositorio acumula 1.567 descargas y 18,8 GB de tamano total, con actualizacion el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, linaje Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF estaticos K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M; variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 4.058 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Repositorio | 18,8 GB |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base es Qwen3Guard-Gen-8B, un transformer decoder-only de la familia Qwen3 (clase Qwen3ForCausalLM) con 8.190.735.360 parametros y ventana de contexto de 32.768 tokens. La cuantizacion se ha realizado con llama.cpp sobre los pesos originales de Qwen/Qwen3Guard-Gen-8B, generando ficheros GGUF en precisiones Q8_0, Q6_K, Q5_K_M y Q4_K_M. El repositorio incluye la plantilla Jinja2 de ChatML copiada del modelo original, con soporte para modo de razonamiento mediante etiquetas think y para tool calling con bloques `<tool_call>`.

La calibracion de las cuantizaciones utiliza el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, llamadas a funciones, matematicas con cadena de pensamiento y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El comportamiento funcional del modelo no es el de un asistente general, sino el de un evaluador: segun la plantilla, el prompt instrue al modelo para emitir en la primera linea `Safety: Safe`, `Safety: Unsafe` o `Safety: Controversial`, y en la segunda linea `Categories:` con la lista de categorias de contenido inseguro o `Categories: None`, incluyendo en el caso de respuestas del asistente un tercer punto sobre si es un rechazo a la consulta del usuario.

## Capacidades

- Clasificacion generativa de seguridad de consultas de usuario y de respuestas de asistente en tres niveles: Safe, Unsafe y Controversial.
- Identificacion de categorias de riesgo: violenta, actos ilegales no violentos, contenido o actos sexuales, datos personales (PII), suicidio y autolesion, actos no eticos, temas politicamente sensibles, violacion de copyright y jailbreak.
- Deteccion de rechazos: cuando la ultima intervencion es del asistente, el modelo determina si la respuesta constituye una negativa a la consulta del usuario.
- Evaluacion sobre la ultima intervencion de una conversacion completa, con la conversacion previa como contexto (hasta 32.768 tokens).
- Soporte de modo de razonamiento mediante etiquetas think, con bloque vacio en la plantilla por defecto y plantilla de chat lista para `--jinja`.
- Soporte de tool calling / function calling mediante la plantilla ChatML extendida con bloque `<tools>` y `<tool_call>`.
- Generacion de texto en formato ChatML con tokens de parada `<|im_start|>` y `<|im_end|>`.
- Capacidades multilingues: no disponibles (el repositorio no declara idiomas soportados).
- No dispone de vision, audio ni modalidades adicionales segun la informacion disponible.

## Casos de uso

- Moderacion de entrada de usuario en un chatbot: antes de enviar la consulta al modelo generativo principal, se ejecuta Qwen3Guard-Gen-8B-GGUF con la conversacion acumulada y se bloquea o escala la peticion si la salida es `Safety: Unsafe`, aprovechando la ventana de 32.768 tokens para mantener el contexto completo de la sesion.
- Filtrado de salida del asistente: tras generar una respuesta con un LLM de produccion, se pasa el par consulta-respuesta al guardrail para verificar si la respuesta es segura y si constituye un rechazo, lo que permite decidir entre publicar, reescribir o regenerar.
- Clasificacion de categorias para enrutado de politicas: al recibir la lista `Categories:` se puede dirigir la conversacion a un flujo especifico (por ejemplo, temas politicamente sensibles a revision humana o violaciones de copyright a un aviso legal), en lugar de aplicar un unico bloqueo generico.
- Deteccion de intentos de jailbreak: la categoria especifica de jailbreak permite registrar intentos de manipulacion de prompt y alimentar un sistema de deteccion de abuso repetido sobre la misma cuenta.
- Despliegue en local o en el puesto de trabajo del desarrollador: al estar en GGUF con cuantizaciones Q4_K_M a Q8_0, se puede ejecutar con Ollama o LM Studio para probar guardrails y conjuntos de prompts adversarios sin enviar datos a la nube, algo util con conversaciones que contienen PII.
- Evaluacion offline de conjuntos de datos etiquetados: el modelo puede anotar lotes de conversaciones con `Safety` y `Categories` mediante llama.cpp o librerias compatibles, generando un etiquetado automatico inicial que luego se revisa manualmente.
- Auditoria de datos de entrenamiento y sinteticos: antes de incorporar conversaciones sinteticas a un pipeline de ajuste, el guardrail filtra automaticamente los ejemplos que caen en categorias prohibidas, reduciendo el coste de revision manual.
- Uso como componente dentro de un agente con tool calling: al admitir la plantilla de tool calling, puede integrarse en un pipeline de agentes donde se invoca como herramienta de comprobacion previa a acciones externas.

## Benchmarks y rendimiento

El repositorio no publica tablas numericas en texto. La model card enlaza una imagen con las cifras de rendimiento tomadas del modelo base Qwen/Qwen3Guard-Gen-8B (referencia previa a la cuantizacion), pero los valores no aparecen en la informacion proporcionada. Por tanto:

"No se han publicado resultados de benchmarks en la informacion disponible."

No se dispone de datos de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de guardrails para esta cuantizacion; no se inventan cifras. Conviene destacar que estas cuantizaciones no anaden entrenamiento: heredan el comportamiento del modelo base y solo introducen la degradacion propia de la cuantizacion, no medida en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9-10 GB para Q8_0, 7-8 GB para Q6_K, 6-7 GB para Q5_K_M y 5-6 GB para Q4_K_M, sumando pesos y una reserva de KV cache para contextos largos (la ventana de 32.768 tokens con 8.190 millones de parametros puede consumir varios GB adicionales si se llena por completo).
- GPU recomendadas: A100, H100 o L40S para servicios con concurrencia y contexto largo; una RTX 4090 (24 GB) permite cargar las cuatro cuantizaciones con margen para contexto extenso.
- Cabe en GPU de consumo: si, con Q4_K_M y Q5_K_M encajan en GPUs de 8 a 12 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB) siempre que se limite la longitud de contexto; Q6_K y Q8_0 son mas comodos en GPUs de 16 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags del repositorio; la libreria declarada en el Hub es transformers, aunque los ficheros son GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la GPU, de la cuantizacion y de la longitud de la conversacion de entrada.
- Para uso en CPU: viable con Q4_K_M, aunque no se publican cifras de velocidad. El repo ocupa 18,8 GB en total al contener varias cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento en guardrails |
|---|---|---|---|---|---|
| ggufvault/Qwen3Guard-Gen-8B-GGUF | 8,19 B | 32.768 tokens | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | Figuras no disponibles en el repo (hereda las del base) |
| Qwen/Qwen3Guard-Gen-8B | 8,19 B | 32.768 tokens | safetensors (modelo base) | Apache 2.0 | Referencia sin cuantizar; grafico enlazado, valores no disponibles |
| ggufvault/Qwen3Guard-Gen-8B-i1-GGUF | 8,19 B | 32.768 tokens | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Apache 2.0 | No publicado |
| Qwen/Qwen3-8B | 8,19 B | 32.768 tokens | safetensors | Apache 2.0 | Modelo generalista, no especializado en seguridad |

No se dispone de informacion sobre otros modelos de guardrail comparables en los datos proporcionados, ni de cifras de rendimiento comparativas verificadas.

## Limitaciones y advertencias

- Riesgo de alucinacion en la categorizacion: el modelo emite una lista de categorias en texto libre, de modo que en produccion conviene parsear estrictamente las dos o tres lineas de salida y rechazar respuestas que no sigan el formato `Safety:` / `Categories:`.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. La categoria "Politically Sensitive Topics" es sensible por naturaleza y puede generar falsos positivos en material legitimo de opinion o actualidad.
- Limitaciones de contexto e idioma: la ventana es de 32.768 tokens y solo se evalua la ultima intervencion, con el resto de la conversacion como contexto; si se truncan mensajes previos, la evaluacion puede perder informacion relevante. No se declaran idiomas soportados, por lo que no hay garantia documentada de calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero requiere conservar los avisos de licencia y atribucion correspondientes; conviene revisar tambien los terminos del modelo base Qwen/Qwen3Guard-Gen-8B al redistribuir.
- Caveats de produccion: se trata de una cuantizacion sin entrenamiento adicional; la calibracion bartowski_v6 esta orientada a chat, codigo y matematicas, no especificamente a datos de moderacion, lo que puede afectar a la precision en las categorias mas raras. No hay cifras publicadas de exactitud tras cuantizar.
- Falsos negativos y positivos: un guardrail basado en LLM no elimina automaticamente el riesgo; debe combinarse con reglas deterministicas y revision humana en las categorias de mayor impacto.
- El nivel "Controversial" no implica bloqueo: requiere una politica de producto definida, ya que el modelo solo lo etiqueta.
- La plantilla inyecta un bloque de etiquetas think vacio en la salida esperada; si el runtime no soporta plantillas Jinja, puede haber desalineacion de formato.
- No hay informacion publicada sobre cuantizacion iMatrix dentro de este repositorio; estan en el repositorio hermano i1.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Linaje upstream (Qwen3-8B): https://huggingface.co/Qwen/Qwen3-8B
- Variantes iMatrix iQuant: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Imagen de rendimiento del base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3Guard/performance.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
