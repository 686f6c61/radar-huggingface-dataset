# ggufvault/Qwen3.5-0.8B-GGUF

## Resumen

Qwen3.5-0.8B-GGUF es la version cuantizada a formato GGUF del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario ggufvault el 15 de diciembre de 2026. El modelo base pertenece a la familia Qwen3.5 de Alibaba y esta orientado a tareas de imagen-texto-a-texto (capacidades multimodales de vision) con un tamano muy reducido de unos 772,8 millones de parametros segun los metadatos del Hub, o 873M segun la model card del cuantizador.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de la familia Qwen3.5 en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, gracias a las cuantizaciones estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M, junto con el proyector multimodal mmproj. El repositorio ocupa aproximadamente 3,0 GB e incluye la plantilla de chat ChatML lista para usar con `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 772.845.888 (metadatos del Hub); 873M segun la model card del cuantizador |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas, K-Quants); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj para la torre de vision |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-0.8B, derivado a su vez de Qwen/Qwen3.5-0.8B-Base. La arquitectura declarada en la model card es `Qwen3_5ForConditionalGeneration`, un modelo multimodal de tipo imagen-texto-a-texto con plantilla de chat ChatML compatible con modo thinking y con marcadores especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`). La model card no detalla el numero de capas, dimensiones ocultas ni la composicion del corpus de preentrenamiento, por lo que esos datos se consideran no disponibles.

El proceso de cuantizacion es responsabilidad de ggufvault y no del autor original. Se emplea el metodo Static GGUF de llama.cpp junto con un proyector mmproj para la parte de vision. La calibracion se realizo con el corpus `bartowski_v6` en su variante v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibracion. La plantilla de chat se copio tal cual del modelo base (7.755 caracteres) y es compatible con `--jinja`.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision y el archivo mmproj.
- Entrada de video como marcador de contenido multimodal, segun la plantilla Jinja embebida.
- Llamada a herramientas y funciones (tool calling) con el formato `<tool_call>` y `<function=...>` documentado en la model card.
- Compatibilidad con modo thinking listo para usar en la plantilla de chat (etiquetas think).
- Razonamiento matematico y generacion de codigo, evidenciados en la composicion del corpus de calibracion (GSM8K, codigo Python).
- Ejecucion local en cuantizacion reducida mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idiomas y otras capacidades especificas: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio para descripcion de imagenes: el modelo puede recibir capturas de pantalla o fotos y responder con texto generado, con un peso tan reducido que cabe en un portatil sin GPU dedicada en Q4_K_M.
- Automatizacion de flujos de llamadas a herramientas: con el formato `<tool_call>` y plantilla ChatML compatible con `--jinja`, se puede integrar en agentes que invocan APIs locales o remotas en un entorno controlado.
- Resolucion de problemas matematicos y generacion de codigo en una herramienta CLI: la calibracion incluye GSM8K y codigo Python, lo que lo hace util para asistentes de programacion ligeros.
- Pruebas rapidas de prototipos multimodales en entornos de investigacion sin presupuesto de GPU: la combinacion de cuantizaciones Q4_K_M y mmproj permite iterar con llama.cpp en un Apple Silicon o en una RTX 3060.
- Chat de soporte con preguntas frecuentes e imagenes adjuntas en una aplicacion web local: el formato GGUF se integra con Open WebUI o Jan para desplegar un asistente privado sin conexion.
- Analisis de video o imagenes en pipelines de laboratorio: la plantilla admite marcadores de imagen y video, util para experimentos de vision con modelos muy pequenos.
- Evaluacion comparativa de cuantizaciones: los diferentes niveles Q8_0 a Q4_K_M permiten medir la perdida de calidad frente al modelo base en un caso de uso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB con Q4_K_M y en torno a 1,1-1,2 GB con Q8_0, considerando los pesos del modelo (772,8 M-873 M parametros) mas el proyector mmproj y la cache de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (RTX 3050, RTX 3060, GTX 1660) es suficiente para Q4_K_M; RTX 4090 o A100/H100 no son necesarias y el modelo quedo limitado por el ancho de banda de memoria, no por computo.
- Cabe en GPU consumer ampliamente, incluidas GPUs integradas recientes y Apple Silicon M1 o superior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, ademas de la libreria transformers para cargar el modelo base con la torre de vision.
- Latencia y throughput estimados: no disponibles. Dado el tamano reducido, deberia alcanzar decenas o cientos de tokens por segundo en GPU consumer, pero no se ha publicado una medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-GGUF (este) | 772,8 M (Hub) / 873M (card) | no disponible | apache-2.0 | GGUF + mmproj | Multimodal, thinking, tool calling |
| Qwen/Qwen3.5-0.8B (base) | 772,8 M | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar, requiere transformers |
| Qwen3.5-0.8B-i1-GGUF | no disponible | no disponible | apache-2.0 | GGUF iQuant | Variante iQuant del mismo cuantizador (IQ4_NL, IQ4_XS, IQ3_M) |
| Modelos de ~1B en formato GGUF de otras familias de Qwen | no disponible | no disponible | no disponible | GGUF | Comparativa no fundamentada; no se dispone de datos |

No se dispone de informacion detallada sobre los modelos base ni sobre otros cuantizadores alternativos, por lo que la comparativa cuantitativa queda limitada a las variantes del propio modelo.

## Limitaciones y advertencias

- El modelo tiene un tamano muy reducido (menos de 1.000 millones de parametros), por lo que su razonamiento, conocimiento del mundo y calidad de codigo seran propios de un modelo pequeno y propensos a errores.
- Riesgo de alucinacion: inherente a modelos de este tamano; conviene validar las respuestas en aplicaciones de produccion.
- La model card no documenta sesgos, composicion de idiomas ni contexto maximo, por lo que no se pueden estimar estas limitaciones con rigor.
- La cuantizacion Q4_K_M introduce perdida adicional de calidad respecto al modelo base; las cuantizaciones iQuant viven en un repositorio separado (ggufvault/Qwen3.5-0.8B-i1-GGUF).
- La licencia apache-2.0 permite uso comercial, pero debe respetarse la atribucion y las condiciones de la licencia del modelo base (Qwen/Qwen3.5-0.8B).
- La inclusion de video en la plantilla Jinja no garantiza que la torre de vision del checkpoint publicada en este repositorio soporte video; la model card solo declara vision y mmproj.
- Los metadatos del Hub indican 772.845.888 parametros mientras la model card afirma 873M; existe una discrepancia sin resolver.
- El cuantizador (ggufvault) no es el autor original del modelo; detalles de entrenamiento y datos de preentrenamiento son no disponibles.
- Recomendado usar la plantilla ChatML y los tokens de parada `<|im_end|>` y `<|im_start|>` tal cual se documentan para evitar respuestas truncadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Variante iQuant: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
