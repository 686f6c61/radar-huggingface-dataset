# ggufvault/SingVL_S1_4B-GGUF

## Resumen

SingVL_S1_4B-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/SingVL_S1_4B, publicada por ggufvault el 27 de diciembre de 2026. El modelo original es un modelo vision-lenguaje de 4,54 mil millones de parametros construido sobre la arquitectura Qwen3_5ForConditionalGeneration, orientado a tareas de image-text-to-text y etiquetado por el autor como "decision model" con "typed decisions". Esta version GGUF permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter.

La relevancia de esta ficha radica en que traduce un modelo multimodal de ~4,5 B a cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) con plantilla de chat ChatML de Qwen lista para modo thinking y para tool calling. El repositorio ocupa 10,1 GB e incluye el proyector multimodal (mmproj), lo que habilita el procesamiento de imagenes y videos en entornos de consumo. En el momento de la consulta acumula 711 descargas y 0 likes.

No se dispone de informacion publica sobre la longitud de contexto, los idiomas soportados ni los resultados de benchmarks del modelo base en la informacion proporcionada, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 4,54 B segun model card; 4.205.751.296 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico); variantes iQuant ponderadas IQ4_NL, IQ4_XS, IQ3_M en el repo ggufvault/SingVL_S1_4B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-lenguaje que procesa imagenes y videos mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). La plantilla de chat Jinja2 embebida en el GGUF gestiona contenido multimodal en mensajes de usuario y asistente, con recuento explicito de imagenes y videos y prohibicion de contenido visual en mensajes de sistema. El modelo admite modo thinking (etiquetas think) segun la plantilla ChatML "Thinking-Ready" copiada del modelo base.

La cuantizacion la realiza ggufvault mediante conversion K-Quant estatica con llama.cpp. El corpus de calibracion es "bartowski_v6" (GGUFVault v6 Hybrid, combinacion de chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto e interpretacion de imagenes y videos (pipeline image-text-to-text).
- Razonamiento multimodal con modo thinking mediante etiquetas think en la plantilla ChatML.
- Soporte de tool calling y function calling con el formato `<tool_call>` y parametros tipados.
- Capacidad de "decision model" con "typed decisions" segun las etiquetas del autor, orientada a producir decisiones estructuradas y tipadas.
- Conversacion multi-turno con plantilla ChatML de Qwen.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI gracias al formato GGUF y al proyector mmproj incluido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion y enrutado de tickets con imagenes: el modelo recibe una captura de pantalla o foto del problema del usuario y emite una decision tipada (categoria, prioridad, accion) gracias a su orientacion a "typed decisions", integrable en un backend de soporte.
- Analisis de documentos escaneados en local: extraccion de campos estructurados de facturas, formularios o albaranes sin enviar datos a la nube, usando Q4_K_M en una GPU de consumo.
- Asistente de escritorio con vision: integracion en LM Studio u Open WebUI para consultas sobre imagenes con tool calling, por ejemplo invocar una API de calendario tras interpretar una foto de una nota manuscrita.
- Agentes multi-paso con herramientas: la plantilla ChatML con `<tool_call>` y parametros permite construir agentes que alternan lectura de imagenes y llamadas a funciones en pipelines locales.
- Moderacion de contenido visual: clasificacion de imagenes o fotogramas de video en categorias tipadas dentro de un pipeline de revision previa a publicacion.
- Prototipado de investigacion en vision-lenguaje: evaluacion rapida de un modelo de 4,5 B en tareas image-text-to-text con cuantizaciones intercambiables (Q8_0 para fidelidad, Q4_K_M para recursos limitados).
- Automatizacion de codigo asistida por capturas: el modelo puede interpretar diagramas o capturas de errores y generar codigo o llamadas a herramientas en un flujo de desarrollo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion empleado para las cuantizaciones, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_K_M, 3-4 GB con Q5_K_M y 3,5-4,5 GB con Q6_K, sumando el proyector mmproj y el contexto KV.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, A100 y H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores con cuantizacion Q4_K_M o Q5_K_M; en CPU con llama.cpp tambien es viable con Q4_K_M.
- Opciones de despliegue: llama.cpp (con `--jinja` para la plantilla embebida), Ollama, LM Studio, Jan, Open WebUI; tambien transformers con los pesos del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingVL_S1_4B-GGUF | 4,54 B | no disponible | si (imagen y video) | other | Hugging Face (GGUF, 711 descargas) |
| inclusionAI/SingVL_S1_4B (base) | 4,54 B | no disponible | si (imagen y video) | other | Hugging Face |
| ggufvault/SingVL_S1_4B-i1-GGUF | 4,54 B | no disponible | si (imagen y video) | other | Hugging Face (iQuants IQ4_NL, IQ4_XS, IQ3_M) |
| Otros modelos de ~4 B con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de modelos alternativos concretos documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other": es imprescindible revisar los terminos del modelo base inclusionAI/SingVL_S1_4B antes de cualquier uso comercial.
- No hay datos publicados de benchmarks, por lo que el rendimiento real frente a alternativas es desconocido.
- El modelo puede alucinar en tareas de vision, especialmente con imagenes de baja resolucion o texto manuscrito.
- La plantilla de chat prohibe imagenes y videos en mensajes de sistema; los mensajes con contenido visual deben ir en turnos de usuario o asistente.
- Los stop tokens son `<|im_end|>` y `<|im_start|>`; configurarlos correctamente es obligatorio para evitar generaciones truncadas.
- Las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la precision en tareas de razonamiento multimodal y de tool calling respecto a Q8_0 o a los pesos safetensors.
- La plantilla ChatML incluye soporte de modo thinking; conviene verificar el comportamiento del modelo con y sin thinking antes de desplegarlo en produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues con requisitos de contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SingVL_S1_4B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_4B
- Variantes iQuant: https://huggingface.co/ggufvault/SingVL_S1_4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
