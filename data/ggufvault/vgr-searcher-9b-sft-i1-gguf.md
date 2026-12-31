# ggufvault/VGR-Searcher-9B-SFT-i1-GGUF

## Resumen

VGR-Searcher-9B-SFT-i1-GGUF es una cuantizacion en formato GGUF del modelo VGR-Searcher-9B-SFT, desarrollado por meituan-longcat y distribuido en version cuantizada por ggufvault. El modelo base esta orientado a busqueda y recuperacion de informacion (searcher) con capacidad multimodal texto-imagen, construido sobre la arquitectura Qwen3_5ForConditionalGeneration (linea Qwen3.5-9B). Con 8.953.803.264 parametros en los metadatos del Hub (la model card indica 9,41B), resuelve el problema de desplegar localmente un modelo de busqueda y generacion conversacional de casi 9B sin depender de servicios en la nube.

La relevancia de esta publicacion es practica: proporciona cuantizaciones no lineales IQ4_XS generadas con llama.cpp e imatrix, con proteccion de tensores de salida/embedding en Q8_0, listas para ejecutar en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El corpus de calibracion es un mix hibrido de chat multi-turno, tool calling, codigo y chain-of-thought, lo que busca preservar el comportamiento funcional del modelo original tras la cuantizacion. La licencia es Apache 2.0.

No se han publicado en la informacion disponible datos de longitud de contexto, idiomas soportados ni resultados de benchmarks propios del modelo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen, linea Qwen3.5) |
| Parametros totales | 8.953.803.264 segun metadatos del Hub; 9,41B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (cuantizacion no lineal con imatrix, proteccion de tensores de salida/embedding en Q8_0); la variante estandar K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuye en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de la familia Qwen3.5 capaz de procesar entradas de texto, imagen y video (la plantilla Jinja2 de chat incluye tokens de vision como `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`). El modelo esta marcado en el pipeline como text-generation con capacidad image-text-to-text, e incorpora tool calling mediante bloques `<tool_call>` con argumentos JSON, ademas de una plantilla de chat ChatML compatible con modo thinking.

Esta publicacion concreta no entrena el modelo: es una cuantizacion de meituan-longcat/VGR-Searcher-9B-SFT realizada con llama.cpp mediante imatrix. La calibracion usa el corpus GGUFVault v6 Hybrid (chat + tool + code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con un perfil protegido denominado kaggle_27b_q8 y corpus de referencia bartowski_v6. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y modo thinking.
- Soporte multimodal texto-imagen (y potencialmente video segun la plantilla de chat), orientado a tareas de busqueda y recuperacion visual.
- Tool calling / function calling con bloques JSON segun el formato de plantilla documentado.
- Razonamiento multi-paso y agentes (el modelo se denomina Searcher y la calibracion incluye CoT y datos de herramientas).
- Generacion de codigo y resolucion de problemas matematicos (datos de calibracion incluyen GSM8K e instrucciones de Python).
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Busqueda aumentada por generacion (RAG) sobre documentos y catalogos: usar el modelo como motor de consulta y sintesis con las herramientas de busqueda conectadas mediante tool calling, aprovechando el perfil Searcher del modelo base.
- Atencion al cliente con recuperacion de informacion: gestionar conversaciones multi-turno en ChatML donde el modelo consulta bases de conocimiento mediante function calling antes de responder.
- Analisis de imagenes de producto o documentos escaneados: la arquitectura Qwen3_5ForConditionalGeneration admite entrada texto-imagen, util para clasificar, describir o responder preguntas sobre imagenes en un catalogo o flujo de soporte.
- Despliegue local en estaciones de desarrollo: ejecutar con Ollama o LM Studio en una GPU de consumo con el archivo IQ4_XS de ~6 GB de repo, para prototipar agentes de busqueda sin infraestructura cloud.
- Asistente de codigo y matematicas: usar el modelo para resolver problemas de programacion o calculos, dado que la calibracion incluye instrucciones de Python y GSM8K que buscan preservar estas habilidades.
- Pipelines de agentes con herramientas en CI/CD o entornos internos: integrar el modelo via llama.cpp server o LM Studio exponiendo tool calling para tareas de recuperacion automatizada.
- Investigacion academica sobre cuantizacion: servir como referencia para evaluar el impacto de IQ4_XS con imatrix en modelos multimodales de ~9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios del modelo cuantizado en la informacion disponible. La model card incluye una imagen de resultados del modelo Qwen3.5-9B de referencia (figura alojada en qianwen-res.oss-accelerate-overseas.aliyuncs.com), pero los valores numericos no estan disponibles como texto.

## Requisitos de hardware

- El repositorio GGUF ocupa 6,1 GB, por lo que la inferencia IQ4_XS de un modelo de ~9B requiere aproximadamente 6-7 GB de VRAM mas la sobrecarga de contexto KV cache.
- Cabe en GPUs de consumo: RTX 4090 (24 GB), RTX 4080/4070 Ti (16 GB) y, con margen ajustado, RTX 3060/4060 de 12 GB para contextos moderados.
- GPUs profesionales recomendadas para mayor contexto o throughput: A100, H100 o GPUs de 24-80 GB segun volumen de peticiones.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidor llama.cpp compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| VGR-Searcher-9B-SFT-i1-GGUF | ~9B | no disponible | GGUF IQ4_XS | Apache 2.0 | Cuantizacion de VGR-Searcher-9B-SFT, multimodal texto-imagen |
| VGR-Searcher-9B-SFT-GGUF (misma autoria) | ~9B | no disponible | GGUF K-Quant (Q8_0 a Q4_K_M) | Apache 2.0 | Variante estandar K-Quant del mismo modelo |
| meituan-longcat/VGR-Searcher-9B-SFT (modelo base) | ~9B | no disponible | safetensors | Apache 2.0 | Original sin cuantizar |
| Qwen/Qwen3.5-9B | ~9B | no disponible | safetensors | no disponible en la informacion | Modelo ascendente de la arquitectura |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la version cuantizada; el modelo procede de Qwen3.5, cuya informacion de sesgos no se incluye.
- Riesgo de alucinacion: como todo modelo generativo en tareas de busqueda, puede generar respuestas plausibles pero incorrectas; se recomienda verificar con fuentes en el flujo RAG.
- La cuantizacion IQ4_XS introduce degradacion de calidad frente al modelo en precision completa; los benchmarks del modelo base no garantizan los del cuantizado.
- No hay datos de longitud de contexto ni de idiomas soportados; no se puede confirmar el comportamiento multilingue ni el manejo de contextos largos.
- Licencia Apache 2.0 permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- Etiquetas think: la plantilla es "Thinking-Ready"; la gestion de las etiquetas think en la inferencia debe verificarse con el modelo base.
- El modelo soporta contenido multimedia en la plantilla; asegurate de usar un runtime (llama.cpp/Ollama) con soporte vision para entradas de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-i1-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Variante K-Quant: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-GGUF
- Modelo ascendente Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Autoria ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
