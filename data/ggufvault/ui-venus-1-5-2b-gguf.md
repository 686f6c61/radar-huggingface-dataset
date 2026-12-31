# ggufvault/UI-Venus-1.5-2B-GGUF

## Resumen

UI-Venus-1.5-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/UI-Venus-1.5-2B, publicada por el usuario ggufvault. Se trata de un modelo de vision-lenguaje orientado a la comprension de interfaces graficas y a la automatizacion de agentes sobre GUI, es decir, recibe una imagen de pantalla junto con texto y genera respuestas o acciones en texto.

El modelo base emplea la arquitectura Qwen3VLForConditionalGeneration (familia qwen3_vl) y cuenta con aproximadamente 2.031.739.904 parametros segun los metadatos del Hub, aunque la model card declara 2,44B. Esta distribuido en cuatro cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutarlo en local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia actual reside en que ofrece un modelo multimodal pequeno y con licencia Apache 2.0, ejecutable en hardware de consumo, especializado en tareas de agente GUI, un nicho donde la mayoria de alternativas requieren GPU de datacenter o modelos de mayor tamano. El repositorio incluye el proyector multimodal (mmproj) y una plantilla de chat ChatML con soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), transformer multimodal con vision encoder |
| Parametros totales | 2.031.739.904 (metadatos del Hub); 2,44B segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix en repositorio i1 separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para el proyector visual) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3VLForConditionalGeneration de la familia Qwen3-VL, un transformer multimodal que combina un encoder de vision con un decoder de lenguaje y un proyector intermedio. La plantilla de chat embebida en el GGUF incluye marcadores especificos de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), lo que indica soporte tanto de imagenes como de video como entrada. La cuantizacion se ha realizado mediante conversion estatica K-Quant con llama.cpp.

La model card de esta cuantizacion no detalla el corpus de entrenamiento del modelo base ni si hubo fases de RLHF o DPO. Si documenta el corpus de calibracion empleado para generar las cuantizaciones: bartowski_v6, una mezcla estratificada que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientada a chat multi-turno, tool calling, razonamiento matematico con cadena de pensamiento y codigo.

## Capacidades

- Comprension de imagenes de interfaz (capturas de pantalla) y generacion de texto asociado.
- Entrada multimodal image-text-to-text, con marcadores de plantilla que tambien contemplan video.
- Tool calling / function calling mediante bloques XML `<tool_call>` con nombre y argumentos en JSON.
- Orientado a agentes GUI: etiquetado como `gui` y `agent` en el repositorio.
- Conversacion multi-turno con plantilla ChatML.
- Generacion de codigo y razonamiento matematico (reflejado en el corpus de calibracion).
- Modo pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de agentes GUI: el modelo recibe capturas de pantalla y genera la siguiente accion o el elemento objetivo, gracias a su soporte nativo de entrada visual y salida estructurada de tool calls. Es adecuado porque es ligero y puede ejecutarse en local sin enviar pantallas a un servicio externo.
- RPA asistida por vision en escritorio: integrado con un entorno tipo pyautogui o Playwright, el modelo interpreta el estado de la pantalla y propone clics o entradas de texto; su tamano de 2B permite latencias bajas en GPU de consumo.
- Accesibilidad y lectura de interfaces: el modelo describe el contenido de una captura de pantalla y responde preguntas sobre controles, menus y formularios, util para asistentes de accesibilidad.
- Extraccion de datos de documentos y formularios capturados: dada una imagen de pantalla o un formulario digitalizado, responde preguntas concretas con el contenido; su licencia Apache 2.0 facilita su uso comercial.
- Pipeline de pruebas de interfaz con verificacion visual: en CI/CD, el modelo compara capturas esperadas y reales y genera descripciones de las diferencias, integrándose como paso de tool calling.
- Prototipado local de asistentes de escritorio: con Ollama o LM Studio, se puede montar un asistente que observe ventanas y responda en tiempo real sin costes de API, usando cuantizaciones Q4_K_M o Q5_K_M.
- Filtrado y moderacion de imagenes con descripcion textual: permite clasificar capturas o contenido visual y emitir etiquetas y justificacion en texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 7,7 GB en total, pero ese tamano incluye todas las cuantizaciones; con Q4_K_M de un modelo de ~2B se estima aproximadamente 1,5-2 GB de VRAM, con Q6_K en torno a 2,5 GB y con Q8_0 alrededor de 3,5 GB, mas el coste del proyector visual (mmproj). Son estimaciones basadas en el tamano del modelo, no publicadas por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060, RTX 4090 o superiores; A100 y H100 como opcion de servidor aunque sobredimensionadas para 2B.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 o incluso laptops con 4-6 GB de VRAM para cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el tag `endpoints_compatible` sugiere compatibilidad con APIs estilo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UI-Venus-1.5-2B-GGUF | ~2,03B (metadatos) / 2,44B (card) | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF + i1-GGUF) |
| inclusionAI/UI-Venus-1.5-2B | 2,44B | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Qwen3-VL (familia base) | Variable, desde ~2B | No disponible | No disponible | Apache 2.0 (segun repositorio Qwen) | Hugging Face |
| Modelos GUI-agent de mayor tamano (p. ej. familia UI-Venus completa) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un derivado de Qwen3-VL y de un modelo especializado en GUI, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se ha publicado evaluacion de fidelidad; en tareas de agentes GUI, una accion incorrecta sobre la interfaz es un riesgo directo, por lo que conviene validar en entorno controlado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar el rendimiento multilingue ni el uso con conversaciones extensas.
- Restricciones de licencia: el modelo base y esta cuantizacion se distribuyen bajo Apache 2.0, permisiva para uso comercial con atribucion y aviso de licencia; conviene verificar los terminos del modelo base inclusionAI/UI-Venus-1.5-2B antes de su uso en produccion.
- Caveat para produccion: las cuantizaciones K-Quant estaticas (Q4_K_M inclusive) pueden degradar la precision del modelo base; en tareas criticas de agentes GUI, se recomienda validar con Q6_K o Q8_0.
- La model card de esta cuantizacion no incluye evaluacion del mmproj ni instrucciones de integracion del proyector en todos los runtimes, por lo que el soporte multimodal dependera de la version de llama.cpp/Ollama utilizada.
- Discrepancia de parametros: los metadatos del Hub reportan 2.031.739.904 parametros mientras la card declara 2,44B; no se ha aclarado la causa.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/ggufvault/UI-Venus-1.5-2B-GGUF
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-i1-GGUF
- Perfil del cuantizador ggufvault: https://huggingface.co/ggufvault
- Modelo base inclusionAI/UI-Venus-1.5-2B: https://huggingface.co/inclusionAI/UI-Venus-1.5-2B
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
