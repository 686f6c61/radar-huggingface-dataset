# ggufvault/VGR-Searcher-9B-GGUF

## Resumen

VGR-Searcher-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal VGR-Searcher-9B, desarrollado originalmente por Meituan LongCat y redistribuido por el usuario ggufvault. El modelo resuelve tareas de comprension y generacion de texto a partir de imagenes y texto (pipeline `image-text-to-text`), con capacidad conversacional y soporte de llamada a herramientas. La cuantizacion permite ejecutarlo en equipos locales mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

El modelo base cuenta con 8.953.803.264 parametros segun los metadatos del Hub (la model card indica 9,41B) y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, lo que lo situa en la familia de modelos Qwen 3.5 con capacidad de vision. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos propietarios.

El repositorio ofrece cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus hibrido de chat, herramientas, codigo y razonamiento. Es relevante ahora porque permite desplegar un modelo multimodal de casi 9.000 millones de parametros en hardware consumer sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con modulo de vision) |
| Parametros totales | 8.953.803.264 (metadatos Hub); 9,41B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para el proyector de vision); plantilla ChatML embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que combina un backbone de lenguaje con un proyector de vision (`mmproj`) para procesar imagenes y videos junto con texto. La plantilla Jinja2 embebida en el GGUF contempla tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) y no permite imagenes ni videos en mensajes de sistema.

El repositorio es una cuantizacion estatica realizada con llama.cpp a partir del modelo base `meituan-longcat/VGR-Searcher-9B`, cuya linea upstream pasa por `meituan-longcat/VGR-Searcher-9B-SFT`. La calibracion se hizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, cubriendo chat multiturno, llamada a funciones, matematicas con cadena de pensamiento y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multiturno.
- Comprension de imagenes y videos mediante entradas multimodales (`image-text-to-text`).
- Llamada a funciones y herramientas mediante el formato `<tool_call>` con parametros estructurados.
- Plantilla ChatML de Qwen con soporte para modo de razonamiento (etiquetas think).
- Compatibilidad con flujos de agentes multipaso a traves de tool calling y contexto conversacional.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI gracias al formato GGUF.

## Casos de uso

- **Asistente local con vision para escritorio**: ejecutar el modelo en LM Studio u Ollama para analizar capturas de pantalla, diagramas o fotos junto con preguntas de texto, sin enviar datos a la nube.
- **Atencion al cliente con soporte de imagenes**: gestionar conversaciones multiturno donde el usuario adjunta fotos de productos o tickets y el modelo responde con llamada a herramientas para consultar sistemas internos mediante `<tool_call>`.
- **Automatizacion de extraccion de informacion de documentos**: procesar imagenes de facturas, formularios o etiquetas y generar salidas estructuradas invocando funciones de extraccion.
- **Agentes con acceso a herramientas en local**: integrar el modelo como cerebro de un agente que decide cuando llamar a funciones (busqueda, calculos, APIs) usando el formato de tool calling incluido en la plantilla ChatML.
- **Analisis de imagenes en entornos sin conectividad**: desplegar el GGUF en infraestructura aislada para clasificar o describir imagenes en sectores con requisitos de privacidad (sanidad, defensa, industria).
- **Prototipado de aplicaciones multimodales**: usar el modelo cuantizado como banco de pruebas para validar prompts, plantillas y flujos de vision antes de pasar a servir el modelo en produccion con mayor precision.
- **Resolucion de problemas matematicos y de codigo asistida por imagen**: interpretar capturas de enunciados o diagramas y generar explicaciones paso a paso, aprovechando la calibracion con gsm8k y datos de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 22,0 GB e incluye varias cuantizaciones (Q6_K, Q5_K_M y Q4_K_M), por lo que cada fichero individual sera sustancialmente menor que ese total.
- GPU recomendadas: no disponible; por tamano (≈9B parametros) las cuantizaciones Q4_K_M y Q5_K_M son aptas para GPUs consumer con 8-12 GB de VRAM, mientras que Q6_K requiere mas memoria.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 8 GB o mas para Q4_K_M; la model card no ofrece cifras concretas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| ggufvault/VGR-Searcher-9B-GGUF | ~8,95B (Hub) / 9,41B (card) | image-text-to-text | no disponible | Apache 2.0 | GGUF |
| meituan-longcat/VGR-Searcher-9B | ~9B | image-text-to-text | no disponible | Apache 2.0 | safetensors (upstream) |
| ggufvault/VGR-Searcher-9B-i1-GGUF | ~9B | image-text-to-text | no disponible | Apache 2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para evaluar diferencias de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan en la model card.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas en la informacion disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; la plantilla prohibe imagenes y videos en mensajes de sistema.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Meituan LongCat.
- Al ser una cuantizacion estatica, puede haber perdida de precision frente al modelo original en tareas sensibles (matematicas complejas, vision fina).
- La plantilla embebida requiere `--jinja` en llama.cpp y el fichero `mmproj` debe cargarse junto al GGUF para habilitar vision.
- Discrepancia en el recuento de parametros entre los metadatos del Hub (8.953.803.264) y la model card (9,41B); conviene verificarlo antes de dimensionar el despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VGR-Searcher-9B-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B
- Linea upstream SFT: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Variantes iQuant: https://huggingface.co/ggufvault/VGR-Searcher-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
