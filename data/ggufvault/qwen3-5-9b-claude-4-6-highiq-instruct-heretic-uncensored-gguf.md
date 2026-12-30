# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED-GGUF

## Resumen

Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED-GGUF es la version cuantizada en formato GGUF de un fine-tune sobre la familia Qwen3.5 de 9B, publicado por el usuario ggufvault. El modelo base es DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED, cuyo linaje procede de trohrbaugh/Qwen3.5-9B-heretic-v2. La cuantizacion se ha generado con llama.cpp y esta pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo es multimodal en la modalidad image-text-to-text, con arquitectura Qwen3_5ForConditionalGeneration, 9.41B de parametros y soporte de plantilla ChatML compatible con razonamiento (etiquetas think) y con function calling mediante bloques de herramientas. Su orientacion declarada es la escritura creativa y la generacion de ficcion, con un ajuste "heretic" que reduce el numero de rechazos frente al modelo original de Qwen.

Su relevancia practica reside en que ofrece una alternativa de ~9B parametros cuantizada en K-quants estaticos (Q8_0, Q6_K, Q5_K_M) con capacidad de vision mediante fichero mmproj, lo que permite ejecutarla en hardware de consumo y en entornos sin conexion. El repositorio ocupa 25,1 GB e incluye todas las variantes de cuantizacion del mismo peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 9,41B (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M (GGUF estaticos) + variantes iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision; repositorio base en transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3_5ForConditionalGeneration de la familia Qwen3.5, con encoder de vision acoplado para entrada image-text-to-text. El pipeline del Hub es image-text-to-text y la plantilla Jinja2 embebida en el GGUF gestiona imagenes y videos con tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). No se ha publicado en la informacion disponible el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa.

El ajuste del modelo base combina un proceso "heretic" (reduccion de rechazos mediante intervencion sobre representaciones internas) con un entrenamiento instructivo orientado a creatividad y ficcion. La cuantizacion se ha realizado con K-quants estaticos de llama.cpp y el corpus de calibracion es `bartowski_v6` en su variante GGUFVault v6 Hybrid, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML (`<|im_start|>`, `<|im_end|>`).
- Modo de razonamiento opcional mediante etiquetas think, desactivado por defecto en la plantilla Jinja2.
- Entrada multimodal image-text-to-text: imagenes y videos (tokens de vision y video en la plantilla).
- Soporte de tool calling / function calling mediante el bloque `<tools>` y respuestas `<tool_call>`.
- Escritura creativa: ficcion, generacion de tramas, subtramas, continuacion de escenas y storytelling.
- Capacidad de codigo y matematicas derivada del corpus de calibracion (OpenHermes, GSM8K, Python code instructions), aunque no es su foco declarado.
- Multilingue limitado a ingles y chino.
- Ajuste "heretic" que reduce la tasa de rechazos: 6/100 refusals frente a 100/100 del modelo original Qwen/Qwen3.5-9B.

## Casos de uso

- Escritura de ficcion asistida: generacion de tramas, subtramas y continuacion de escenas, tarea para la que el modelo esta explicitamente etiquetado y ajustado. Adecuado por su entrenamiento en narrativa y su licencia permisiva.
- Generacion de guiones y storytelling interactivo: el modelo puede mantener personajes y continuidad en conversaciones multi-turno gracias a la plantilla ChatML con historial completo.
- Asistente local de escritura creativa en LM Studio u Ollama: con las variantes Q5_K_M o Q6_K el modelo cabe en GPUs de consumo, permitiendo flujos de trabajo sin conexion para autores.
- Analisis de imagenes con descripcion textual: la variante mmproj permite pasar imagenes y obtener descripciones o narraciones, util para catalogacion de ilustraciones o generacion de descripciones para portadas.
- Prototipado de agentes con tool calling local: el bloque `<tools>` habilita llamadas estructuradas a funciones en un runtime llama.cpp, util para pruebas de pipelines de agentes sin coste de API.
- Generacion de codigo en entornos aislados: aunque no es su especialidad, el corpus de calibracion incluye instrucciones de codigo Python y GSM8K, lo que permite usarlo como asistente de codigo basico en despliegues air-gapped.
- Juegos de rol por texto y simulaciones narrativas: la reduccion de rechazos (6/100) hace viable contenido de ficcion adulta o tematicas que el modelo original rechazaria.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q8_0, Q6_K y Q5_K_M del mismo modelo, util para estudios de degradacion por cuantizacion en tareas de generacion creativa.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del modelo base antes de cuantizar, copiados de DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED:

| Metrica | Este modelo (base pre-cuantizacion) | Modelo original (Qwen/Qwen3.5-9B) |
|---|---|---|
| KL divergence | 0,0793 | 0 (por definicion) |
| Refusals | 6/100 | 100/100 |

La model card incluye una imagen de resultados de benchmark de Qwen3.5 small-size, pero no se proporcionan valores numericos de MMLU, HumanEval, GSM8K ni otros en el texto disponible. No se han publicado resultados de benchmarks especificos de las cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41B de parametros): aproximadamente 10 GB en Q8_0, 7,5 GB en Q6_K y 6,5 GB en Q5_K_M, mas overhead de contexto y del proyector de vision mmproj.
- GPU recomendadas: A100 40GB, H100, RTX 4090 24GB, RTX 4080 16GB y RTX 3090 24GB para las cuantizaciones mas altas con contexto amplio.
- Cabe en GPUs de consumo: RTX 4090, RTX 4080, RTX 3090, RTX 4070 Ti y GPUs con 8-12 GB para Q5_K_M con contexto moderado. En GPUs de 8 GB conviene Q5_K_M o las variantes iQuants IQ4 disponibles en el repositorio separado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints y con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El repositorio completo ocupa 25,1 GB, por lo que conviene descargar solo el fichero de cuantizacion deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (ggufvault GGUF) | 9,41B | no disponible | apache-2.0 | GGUF + mmproj | Fine-tune "heretic" orientado a ficcion, multimodal |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED | 9,41B | no disponible | apache-2.0 | transformers (safetensors) | Modelo base pre-cuantizacion del que deriva este |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | Modelo original de la familia, 100/100 refusals |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | no disponible | no disponible | no disponible | no disponible | Linaje upstream del ajuste heretic |

No se dispone de datos de benchmarks comparativos entre estas variantes mas alla del KL divergence y la tasa de rechazos indicados.

## Limitaciones y advertencias

- El ajuste "heretic" reduce deliberadamente los rechazos (6/100 frente a 100/100), lo que implica una menor alineacion de seguridad y mayor probabilidad de generar contenido sensible o no filtrado. No es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de 9B en tareas de ficcion, puede inventar hechos y debe verificarse en usos factuales.
- Idiomas soportados limitados a ingles y chino; no hay soporte declarado de castellano, por lo que la calidad en espanol no esta garantizada.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificarla experimentalmente.
- Las cuantizaciones Q5_K_M y Q6_K introducen degradacion respecto al modelo en precision completa; el KL divergence de 0,0793 corresponde al modelo base, no a cada cuantizacion.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el linaje upstream (heretic-v2) deberian revisarse por si imponen condiciones adicionales no reflejadas en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-30, por lo que no existe validacion comunitaria de su calidad.
- El pipeline declarado es image-text-to-text; el uso solo de texto es posible, pero el proyector mmproj debe cargarse solo si se necesita vision.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED
- Linaje upstream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de iQuants: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
