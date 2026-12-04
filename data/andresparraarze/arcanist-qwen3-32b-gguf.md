# andresparraarze/Arcanist-Qwen3-32B-GGUF

## Resumen

Arcanist-Qwen3-32B es un ajuste fino QLoRA de Qwen3-32B desarrollado por Andres Parra Arze, especializado en ingenieria de hardware y el flujo de trabajo EDA (Electronic Design Automation). El modelo esta orientado especificamente a KiCad: captura de esquematicos, diseno de PCB, huellas y simbolos, verificacion ERC/DRC, listas de materiales (BOM), scripting en Python para KiCad y generacion de salidas de fabricacion. Es el motor de IA detras del producto Vibe Engineer.

El repositorio publicado contiene unicamente la build GGUF cuantizada en Q4_K_M, pensada para ejecutarse en Ollama, llama.cpp, LM Studio y otros runtimes compatibles con GGUF. El adaptador LoRA original se distribuye por separado. El modelo parte de Qwen3-32B, un transformer denso de 32.762 millones de parametros con una longitud de contexto nativa de 32.768 tokens, aunque la configuracion recomendada para esta build es de 8.192 tokens.

Su relevancia radica en la especializacion vertical: en lugar de un asistente generalista, ofrece respuestas alineadas con estandares IPC y salida en formato S-expression valido para ficheros de KiCad, lo que lo hace util en pipelines de diseno electronico asistido. La licencia CC-BY-SA-4.0 impone condiciones de atribucion y comparticion bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino QLoRA |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens recomendados; hasta 32.768 nativos del modelo base |
| Tipos de cuantizacion | Q4_K_M (unica disponible en esta release) |
| Idiomas soportados | en, fr |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (safetensors del modelo base: 32.762.123.264 parametros) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA sobre Qwen3-32B, un transformer denso de 32.762 millones de parametros. El adaptador LoRA se fusiono con el modelo base y posteriormente se cuantizo a Q4_K_M mediante la exportacion GGUF de Unsloth basada en llama.cpp. El dataset de entrenamiento declarado es Ailiance-fr/mascarade-kicad-dataset, orientado a conversaciones sobre KiCad y EDA.

El ajuste se realizo sobre respuestas directas sin trazas de razonamiento, por lo que el modo de pensamiento heredado de Qwen3 no fue entrenado y debe desactivarse en produccion. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional especializada en ingenieria de hardware y electronica.
- Diseno de PCB: captura de esquematicos, layout, seleccion de componentes y flujo EDA completo.
- Generacion de ficheros KiCad en formato S-expression valido.
- Explicacion de huellas, simbolos, verificacion ERC/DRC y elaboracion de BOM.
- Scripting en Python para KiCad y generacion de salidas de fabricacion.
- Aplicacion de estandares IPC en las recomendaciones de diseno.
- Capacidades multilingues limitadas a ingles y frances.
- Modo de pensamiento heredado de Qwen3 (no entrenado; se recomienda desactivarlo con `/no_think`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en captura de esquematicos: el modelo puede proponer conexiones, seleccionar simbolos y generar fragmentos de esquematico en S-expression para importar en KiCad, gracias a su ajuste especifico sobre el formato.
- Revision de reglas de diseno (DRC/ERC): interpretar avisos de verificacion y sugerir correcciones concretas de layout o de asignacion de huellas, apoyandose en el conocimiento de estandares IPC adquirido en el ajuste.
- Seleccion de componentes y huellas: responder consultas como que huella usar para una resistencia 0603, con justificacion tecnica, un escenario de uso directo reflejado en los ejemplos de la model card.
- Generacion de listas de materiales (BOM): estructurar y validar BOMs a partir de descripciones de diseno, util en flujos de aprovisionamiento y fabricacion.
- Scripting de automatizacion en KiCad: generar scripts Python para tareas repetitivas como renombrado de nets, exportacion de ficheros Gerber o manipulacion de proyectos.
- Formacion y documentacion tecnica: servir como asistente conversacional para ingenieros noveles que necesitan explicaciones sobre el flujo EDA, con respuestas en ingles o frances.
- Integracion en herramientas de autor (Vibe Engineer): desplegado via Ollama o llama.cpp con contexto de 8k, actua como motor conversacional dentro de un producto de asistencia al diseno electronico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento aportada por el autor es un throughput medido de aproximadamente 69 tokens/s sobre una unica RTX 5090 con la cuantizacion Q4_K_M a contexto de 8k.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB para Q4_K_M a contexto de 8.192 tokens.
- GPU recomendadas: RTX 5090 (medicion oficial del autor, ~69 tokens/s); GPUs profesionales tipo A100 o H100 para mayor throughput y contexto extendido.
- Cabe en GPU de consumo de gama alta con al menos 20-24 GB de VRAM (por ejemplo, RTX 5090); no cabe en GPUs de 16 GB o menos con esta cuantizacion.
- Opciones de despliegue: Ollama (`ollama run andresparraarze/arcanist`), llama.cpp (`llama-server` con `--jinja`), LM Studio y llama-cpp-python.
- Parametros de inferencia recomendados: temperatura 0.3, top_p 0.9, top_k 40, repeat_penalty 1.15, num_ctx 8192.
- Contexto ampliable a 32.768 tokens si se dispone de memoria suficiente.
- Latencia y throughput: ~69 tokens/s en una RTX 5090 segun el autor; sin datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arcanist-Qwen3-32B | 32,8B | 8k recomendado / 32k nativo | KiCad y EDA | CC-BY-SA-4.0 | GGUF en HF y Ollama |
| Qwen3-32B (base) | 32,8B | 32.768 | Generalista | Apache-2.0 (segun modelo base) | safetensors y GGUF |
| Alternativas especializadas en EDA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con modelos de la misma categoria. La comparacion con Qwen3-32B se limita a parametros, contexto y licencia; el rendimiento especifico en tareas de KiCad no esta documentado en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo fue ajustado sin trazas de razonamiento; el modo de pensamiento de Qwen3 no esta entrenado y debe desactivarse (`/no_think`, `--reasoning-budget 0` o `"think": false`) para obtener el comportamiento esperado.
- Solo se distribuye la cuantizacion Q4_K_M, lo que limita la eleccion de precision y puede afectar a la fidelidad en tareas muy sensibles.
- Idiomas soportados unicamente ingles y frances; no hay soporte declarado de castellano.
- La licencia CC-BY-SA-4.0 exige atribucion y que las obras derivadas se compartan bajo la misma licencia, lo que puede condicionar el uso comercial en productos propietarios.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en recomendaciones de diseno electronico donde un error puede traducirse en fallos de fabricacion; se recomienda validacion humana.
- No hay informacion publica sobre sesgos especificos, numero de tokens de entrenamiento ni evaluaciones de seguridad.
- El contexto recomendado es de 8.192 tokens; ampliarlo a 32.768 requiere mas memoria y no esta validado por el autor.
- El modelo base Qwen3-32B tiene su propia licencia; conviene verificar la compatibilidad con CC-BY-SA-4.0 para usos derivados.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-GGUF
- Adaptador LoRA: https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-LoRA
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Pagina en Ollama: https://ollama.com/andresparraarze/arcanist
- Dataset de entrenamiento: https://huggingface.co/datasets/Ailiance-fr/mascarade-kicad-dataset
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Licencia: https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-GGUF/blob/main/LICENSE
