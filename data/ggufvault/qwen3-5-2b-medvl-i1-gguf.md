# ggufvault/Qwen3.5-2B-MedVL-i1-GGUF

## Resumen

Qwen3.5-2B-MedVL-i1-GGUF es una version cuantizada en formato GGUF del modelo multimodal OpenMed/Qwen3.5-2B-MedVL, un modelo de vision-lenguaje orientado a preguntas visuales en el ambito medico (VQA). La cuantizacion la publica ggufvault bajo el perfil i1 (iMatrix), pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base deriva a su vez de la familia Qwen3.5-2B de Qwen y emplea la arquitectura Qwen3_5ForConditionalGeneration, con unos 2,21 mil millones de parametros segun la model card (el Hub informa de 1.881.825.088 parametros en los metadatos).

Su relevancia reside en ofrecer un VLM de tamano reducido, con licencia Apache 2.0, que puede ejecutarse en equipos de consumo gracias a cuantizaciones de 4 y 3 bits (IQ4_NL, IQ4_XS, IQ3_M) y a un proyector multimodal separado (mmproj). El ajuste fino del modelo base mejora notablemente el rendimiento en conjuntos medicos: el promedio de exact match (EM) pasa de 0,4972 a 0,5716, con incrementos del 24,2 % en PathVQA y del 22,5 % en SLAKE. El repositorio ocupa 3,9 GB e incluye plantilla de chat ChatML compatible con modo thinking y function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal vision-lenguaje, proyector mmproj) |
| Parametros totales | 2,21B segun la model card; 1.881.825.088 en los metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil iMatrix / i1) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo mmproj aparte para la parte de vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, una arquitectura multimodal en la que un codificador visual se conecta mediante un proyector (mmproj) al modelo de lenguaje. La plantilla de chat es ChatML con etiquetas de vision propias (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), lo que indica soporte de imagenes y de entradas de video en la plantilla Jinja embebida en el GGUF. El proceso de cuantizacion emplea iMatrix con proteccion de tensores del modulo multimodal (perfil `vlm_mmproj_sota`) y un corpus de calibracion estratificado denominado `bartowski_v6`, que combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientado a chat multi-turno, tool calling, razonamiento matematico y codigo.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset de vision ni el uso de RLHF o DPO. El ajuste fino de OpenMed se documento mediante evaluacion en tres conjuntos de VQA medica (VQA-RAD, PathVQA y SLAKE), sin detallar el corpus de entrenamiento supervisado empleado.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (image-text-to-text) sobre imagenes, con entrada de imagenes y video contemplada en la plantilla de chat.
- Visual question answering en ambito medico: interpretacion de imagenes clinicas y radiologicas con preguntas abiertas o de opcion multiple.
- Soporte de tool calling / function calling mediante llamadas en formato `<tool_call>` con argumentos JSON.
- Plantilla pensada para razonamiento multi-paso (ChatML "thinking-ready"), con etiquetas think cuando el modelo base las active.
- Conversacion multi-turno con rol de sistema, usuario y asistente.
- Capacidad multilingue limitada al ingles segun los metadatos.
- Compatible con `--jinja` y con el runtime llama.cpp, por lo que funciona como modelo de chat en herramientas locales.

## Casos de uso

- Triage asistido de imagenes radiologicas en entornos de investigacion: el modelo responde preguntas estructuradas sobre radiografias o imagenes histologicas y sirve como primer filtro en estudios retrospectivos, gracias a su ajuste especifico en VQA-RAD y PathVQA.
- Educacion medica y formacion de residentes: integrado en una aplicacion local con Ollama o LM Studio, permite practicar preguntas visuales sobre casos clinicos anonimizados sin enviar datos a la nube.
- Procesamiento por lotes de informes de imagen medica: mediante llama.cpp en un servidor modesto se pueden generar descripciones preliminares o etiquetas para miles de imagenes con coste bajo, dado el tamano de 2,21B parametros.
- Asistente de documentacion clinica: combinando el modo conversacional ChatML y tool calling, el modelo puede invocar funciones que consulten bases de datos de pacientes o codigos CIE y redactar resumenes a partir de imagenes y texto.
- Investigacion en VQA multimodal: como punto de partida para experimentos de destilacion o evaluacion comparativa, el perfil IQ4_NL ofrece un equilibrio razonable entre precision y consumo de VRAM en una unica GPU de consumo.
- Prototipado de aplicaciones de vision con agentes: la plantilla soporta llamadas a herramientas, lo que permite construir flujos donde el modelo inspecciona una imagen y decide invocar una API de analisis adicional (por ejemplo, segmentacion o OCR).
- Despliegue en portatiles o equipos de borde: al cuantizar en IQ3_M o IQ4_XS, el conjunto de pesos y mmproj cabe en VRAM reducida, habilitando demos offline en clinicas o laboratorios sin infraestructura dedicada.

## Benchmarks y rendimiento

Los resultados proceden de la model card del modelo base (OpenMed/Qwen3.5-2B-MedVL) y corresponden a evaluaciones en VQA medica antes de la cuantizacion. La cuantizacion puede degradar ligeramente estos valores; no se publican metricas post-cuantizacion.

| Split | VQA-RAD | PathVQA | SLAKE | Avg EM |
|---|---|---|---|---|
| Base (Qwen3.5-2B) | 0,5477 | 0,3822 | 0,5617 | 0,4972 |
| Fine-tuned (MedVL) | 0,5521 | 0,4748 | 0,6880 | 0,5716 |
| Delta | +0,8 % | +24,2 % | +22,5 % | +15,0 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con IQ4_NL el conjunto de pesos ronda los 1,2-1,4 GB, a lo que se suma el proyector mmproj (varias decenas a cientos de MB segun resolucion de imagen); con IQ3_M el peso baja de 1 GB. La KV cache depende de la longitud de contexto efectiva, que no se detalla.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM permite inferencia con IQ4_NL; RTX 3060 12 GB, RTX 4070 y superiores ofrecen margen amplio para imagenes de alta resolucion y contextos largos. Para lotes en servidor, A100 o H100 no aportan ventaja significativa frente a una RTX 4090 dado el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB (RTX 3060, RTX 4060 Ti, RTX 3070) con cuantizaciones IQ4_XS o IQ3_M; incluso en 4 GB si se limita la resolucion de imagen.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con endpoints y plantilla Jinja para `--jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada. En la practica, un modelo de 2B en 4 bits suele generar decenas de tokens por segundo en GPUs de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-MedVL-i1-GGUF (este) | 2,21B | no disponible | Apache 2.0 | VQA medica multimodal | GGUF en Hugging Face |
| OpenMed/Qwen3.5-2B-MedVL (base) | 2,21B | no disponible | Apache 2.0 | VQA medica multimodal | Pesos completos en HF |
| Qwen/Qwen3.5-2B | ~2B | no disponible | Apache 2.0 | Lenguaje general | Pesos completos en HF |
| ggufvault/Qwen3.5-2B-MedVL-GGUF (K-quants) | 2,21B | no disponible | Apache 2.0 | VQA medica | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 |

Los datos de contexto y rendimiento comparativo de los modelos de la familia Qwen3.5-2B no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y ajustado unicamente en ingles; su uso en castellano u otros idiomas puede producir respuestas degradadas o mezclas de idioma.
- Al ser un modelo medico, existe riesgo de alucinacion en la interpretacion de imagenes clinicas; no debe usarse como herramienta diagnostica sin validacion profesional y no dispone de certificacion sanitaria.
- La cuantizacion i1 reduce precision por diseno; para tareas sensibles conviene preferir IQ4_NL o los K-quants del repositorio hermano.
- El modelo base puede reflejar sesgos presentes en los datasets de Qwen3.5-2B y de los conjuntos medicos de ajuste; no se documentan evaluaciones de sesgo.
- La longitud de contexto no esta publicada; no debe asumirse una ventana superior a la estandar de la familia Qwen3.5 hasta verificar la configuracion del modelo.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el ambito medico añade requisitos regulatorios (por ejemplo, MDR en la UE) que recaen sobre el integrador.
- No se publican benchmarks post-cuantizacion, por lo que la perdida real de exactitud frente al modelo base es desconocida.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ggufvault/Qwen3.5-2B-MedVL-i1-GGUF
- Modelo base: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de K-quants: https://huggingface.co/ggufvault/Qwen3.5-2B-MedVL-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
