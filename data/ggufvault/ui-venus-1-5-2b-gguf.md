# ggufvault/UI-Venus-1.5-2B-GGUF

## Resumen
UI-Venus-1.5-2B-GGUF es una cuantizacion en formato GGUF del modelo multimodal inclusionAI/UI-Venus-1.5-2B, realizada por ggufvault mediante llama.cpp. El original es un modelo vision-lenguaje orientado a interacciones con interfaces graficas (GUI), construido sobre la arquitectura Qwen3VLForConditionalGeneration (familia qwen3_vl) y entrenado para tareas de agente sobre pantallas, comprension de capturas y razonamiento paso a paso con imagenes.

El repositorio empaqueta el modelo en cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal (mmproj), de modo que puede ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Su relevancia radica en que reduce un modelo multimodal de aproximadamente 2.0B parametros a archivos ligeros, permitiendo inferencia sobre imagen y texto en hardware de consumo sin perder el soporte de conversacion multi-turno y tool calling.

El modelo se distribuye bajo licencia Apache 2.0, mantiene la plantilla de chat ChatML del modelo base y conserva los valores por defecto de muestreo del original (temperature=0.7, top_p=0.8, top_k=20). Segun los metadatos del Hub, los pesos completos suman 2.031.739.904 parametros, mientras que la model card del repositorio cuantizado declara 2,44B, probablemente incluyendo los componentes de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (qwen3_vl) |
| Parametros totales | 2.031.739.904 (pesos completos en el Hub); la model card declara 2,44B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); iQuants en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Proyector multimodal | mmproj (requerido para entrada de imagen y video) |
| Plantilla de chat | ChatML (5.291 caracteres, compatible con --jinja) |
| Tokens de parada | `<\|im_end\|>`, `<\|im_start\|>` |
| Muestreo por defecto | temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.0 |
| Tamano del repositorio | 7,7 GB |

## Arquitectura y entrenamiento
El modelo original pertenece a la familia qwen3_vl y sigue la arquitectura Qwen3VLForConditionalGeneration, un transformer multimodal con un codificador de vision acoplado al modelo de lenguaje mediante proyeccion de tokens visuales. La plantilla de chat incrustada en el GGUF confirma soporte para marcadores `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>` y `add_vision_id`, es decir, entrada de imagenes y video con identificadores opcionales.

La cuantizacion realizada por ggufvault usa el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid, que combina chat multi-turno, tool calling, chain-of-thought y codigo). La composicion declarada incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada se emplea unicamente para reducir errores en la conversion a K-quants, no como entrenamiento adicional. Los metodos de entrenamiento originales (numero de tokens, RLHF/DPO, datos de GUI) no estan disponibles en la informacion proporcionada.

## Capacidades
- Comprension de imagenes y capturas de pantalla (pipeline image-text-to-text).
- Entrada de video mediante marcadores de token especificos de qwen3_vl.
- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Tool calling / function calling con formato JSON dentro de etiquetas `<tool_call>` y definiciones en `<tools>`.
- Orientado a agentes de interfaz grafica (tags gui y agent), razonamiento multi-paso sobre elementos visuales.
- Razonsamiento matemático y generacion de codigo (presentes en el corpus de calibracion, aunque no se aportan benchmarks).
- Modo conversacional con valores de muestreo definidos por el autor.
- Capacidades detalladas de vision, audio o thinking mode: no disponibles.

## Casos de uso
- Automatizacion de escritorio con agentes: el modelo recibe capturas de pantalla y coordina tool calls para hacer clic, escribir o navegar, adecuado por su soporte nativo de imagen y de function calling en ChatML.
- Pruebas de interfaces (QA visual): analiza capturas de UI para detectar elementos mal alineados o texto incorrecto ejecutandose en local con llama.cpp.
- Asistentes de accesibilidad: describe el contenido de una pantalla y responde preguntas en lenguaje natural en un dispositivo sin conexion gracias a su tamano de ~2B en Q4_K_M.
- RPA ligero en escritorios corporativos: inspecciona formularios o dialogos y decide acciones, con despliegue via Ollama o LM Studio y sin enviar datos fuera.
- Asistencia a desarrolladores front-end: interpreta una captura de la aplicacion y sugiere cambios de CSS o de codigo con tool calling para consultar repositorios.
- Chat multimodal en local para documentacion tecnica: describe diagramas, bocetos y tablas extraidos de PDFs dentro de un flujo Open WebUI.
- Clasificacion y resumen de imagenes en lotes: etiquetado de capturas en pipelines de datos con llama.cpp y mmproj separado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; por el tamano (~2B parametros + codificador de vision) cabe aproximadamente en 1-2 GB en Q4_K_M y en 2-3 GB en Q8_0, excluyendo el coste de tokens de imagen.
- Ademas del archivo del modelo, es imprescindible cargar el archivo mmproj para procesar imagenes y video.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090) es suficiente; para mayor throughput se puede usar A100/H100, aunque no se aportan cifras de rendimiento.
- Cabe en GPU consumer: si, practicamente en toda la gama actual.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas listadas en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UI-Venus-1.5-2B-GGUF (este) | 2,03B (Hub) / 2,44B (card) | No disponible | Apache 2.0 | GGUF en Hub, 1.916 descargas | Cuantizacion K-quant, mmproj incluido |
| inclusionAI/UI-Venus-1.5-2B | No disponible | No disponible | Apache 2.0 | Hugging Face | Modelo base original en transformers |
| Qwen3-VL (tamano 2B) | No disponible | No disponible | No disponible | No disponible | Familia de la que deriva la arquitectura, pero sin datos en la fuente |
| Modelos GUI-agente comparables | No disponible | No disponible | No disponible | No disponible | No se proporcionan referencias en la informacion |

## Limitaciones y advertencias
- Riesgo de alucinacion en descripciones visuales y en generacion de tool calls: no se reportan tasas de error.
- Idiomas soportados no declarados; el rendimiento fuera de ingles y chino no esta garantizado por la fuente.
- La longitud de contexto del modelo base no se especifica en la informacion disponible, por lo que no puede asegurarse el manejo de dialogos largos.
- El despliegue requiere cargar el archivo mmproj para entrada de imagen y video; sin el, solo funciona como modelo de texto.
- Las cuantizaciones K-quants estaticas se calibraron con un corpus mixto (chat, codigo, GSM8K); no se dispone de mediciones de degradacion por cuantizacion.
- Licencia Apache 2.0 permite uso comercial y modificaciones con atribucion, pero conviene revisar la licencia del modelo base por si añade condiciones adicionales.
- No se han publicado benchmarks; la valoracion en produccion debe basarse en evaluaciones propias con capturas reales del dominio objetivo.

## Enlaces
- Repositorio cuantizado: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-1.5-2B
- Repositorio de iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.): https://huggingface.co/ggufvault/UI-Venus-1.5-2B-i1-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
