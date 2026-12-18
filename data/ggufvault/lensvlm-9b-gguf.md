# ggufvault/LensVLM-9B-GGUF

## Resumen

LensVLM-9B es un modelo vision-language (VLM) desarrollado por Apple, construido sobre la arquitectura Qwen3.5 y publicado bajo licencia apple-amlr. El modelo original `apple/LensVLM-9B` cuenta con 9.410 millones de parametros y esta disenado para tareas de image-text-to-text, con soporte para contexto largo y compresion visual de texto. Esta ficha cubre la version cuantizada en GGUF publicada por ggufvault, que facilita su despliegue local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio y otras herramientas compatibles.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) listas para usar con el proyector multimodal (mmproj), lo que permite ejecutar un VLM de casi 9.000 millones de parametros en hardware de consumo. El modelo hereda la arquitectura Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML compatible con modo thinking y tool calling.

El repositorio ocupa 30,9 GB e incluye los archivos GGUF junto con el proyector multimodal necesario para el procesamiento de imagenes y video. La licencia apple-amlr impone restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

LensVLM-9B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un backbone de lenguaje con un codificador visual y un proyector (mmproj) que alinea representaciones de imagen y video con el espacio de tokens del modelo de lenguaje. La plantilla de chat es ChatML con soporte para modo thinking y tool calling, con tokens de parada `<|im_end|>` y `<|im_start|>`. El modelo base es `apple/LensVLM-9B`, cuya linea de linaje upstream es `Qwen/Qwen3.5-9B`.

Las cuantizaciones de ggufvault se generaron con llama.cpp usando cuantizacion estatica y un corpus de calibracion hibrido denominado `bartowski_v6` (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parametros de calibracion `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Procesamiento de imagen y video (pipeline image-text-to-text, con tokens `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>`).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con parametros estructurados.
- Modo thinking (la plantilla se describe como "Thinking-Ready").
- Contexto largo y compresion visual de texto (etiquetas long-context y visual-text-compression).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Razonamiento matematico y generacion de codigo inferidos del corpus de calibracion y los tags del modelo.

## Casos de uso

- **Analisis de documentos escaneados con OCR asistido**: el modelo puede recibir imagenes de paginas y extraer texto estructurado, aprovechando su capacidad de compresion visual de texto y contexto largo para procesar documentos extensos en una sola pasada.
- **Asistente de soporte con imagenes**: integrado en un chatbot de atencion al cliente, el usuario puede enviar capturas de pantalla de errores o productos y el modelo responde con diagnostico y pasos de resolucion, usando tool calling para consultar bases de conocimiento.
- **Generacion de codigo a partir de diagramas**: un desarrollador puede subir un diagrama de arquitectura o un mockup de UI y pedir al modelo que genere el codigo correspondiente, con soporte de function calling para invocar herramientas de CI/CD.
- **Automatizacion de revision de imagenes en pipelines**: el modelo puede clasificar y describir imagenes en lote dentro de un flujo de trabajo (por ejemplo, moderacion de contenido o catalogacion de productos) ejecutandose localmente con llama.cpp.
- **Analisis de video para resumenes**: gracias a los tokens de video en la plantilla, puede resumir clips cortos o extraer eventos clave en aplicaciones de vigilancia o analisis de contenido.
- **Agente multimodal multi-paso**: combinando modo thinking y tool calling, el modelo puede planificar y ejecutar tareas que requieran alternar entre observacion visual, razonamiento y llamadas a funciones (por ejemplo, navegacion asistida o automatizacion de escritorio).
- **Prototipado rapido en local**: investigadores pueden desplegar el modelo en un portatil con GPU consumer usando Q4_K_M y Ollama para experimentar con VLM sin depender de APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende de la cuantizacion. Para un modelo de 9,41B, Q8_0 requiere aproximadamente 10-11 GB, Q6_K unos 8-9 GB, Q5_K_M unos 7-8 GB y Q4_K_M unos 6-7 GB, mas el proyector multimodal (mmproj) y el overhead de contexto.
- **GPU recomendadas**: A100 40GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para cualquier cuantizacion con margen amplio; RTX 3090 (24 GB) equivalente.
- **Consumer GPU**: cabe en GPUs de 8 GB con Q4_K_M (con contexto moderado) y en GPUs de 12-16 GB con Q5_K_M o Q6_K.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye mmproj para vision y plantilla Jinja con `--jinja`.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LensVLM-9B-GGUF (este) | 9,41B | no disponible (long-context) | apple-amlr | GGUF + mmproj | Vision-language, tool calling, thinking-ready |
| apple/LensVLM-9B | 9,41B | no disponible | apple-amlr | safetensors (original) | Modelo base sin cuantizar |
| Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Linea upstream del backbone de lenguaje |
| ggufvault/LensVLM-9B-i1-GGUF | 9,41B | no disponible | apple-amlr | GGUF (iQuants) | Variante con cuantizaciones ponderadas IQ4_NL, IQ4_XS, IQ3_M |

## Limitaciones y advertencias

- La licencia apple-amlr impone restricciones que deben revisarse antes de uso comercial; no se detallan los terminos exactos en la informacion disponible.
- No se especifican los idiomas soportados; el rendimiento multilingue no esta garantizado.
- Riesgo de alucinacion inherente a modelos de lenguaje y vision-language, especialmente en tareas de OCR o descripcion de imagenes ambiguas.
- Las cuantizaciones K-Quants de baja precision (Q4_K_M) pueden degradar la calidad en tareas de razonamiento visual y matematicas.
- El modelo no acepta imagenes en mensajes de sistema (la plantilla lanza excepcion).
- La longitud exacta de contexto no esta documentada; el etiquetado "long-context" no especifica el limite numerico.
- El tamano del repo (30,9 GB) implica que descargar todas las cuantizaciones requiere espacio considerable; conviene descargar solo el archivo necesario.
- No hay resultados de benchmarks publicados que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones iQuants: https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
