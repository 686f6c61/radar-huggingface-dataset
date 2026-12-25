# ggufvault/Lumine2-GGUF

## Resumen

Lumine2-GGUF es la version cuantizada en formato GGUF de Lumine2, un modelo multimodal texto-imagen desarrollado por LumineResearch a partir de Qwen/Qwen3.5-9B. El repositorio lo publica ggufvault con cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp y proyector multimodal (mmproj), pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo tiene 9.650 millones de parametros segun la model card (9.197.093.888 en los metadatos del Hub) y una arquitectura Qwen3_5ForConditionalGeneration. Esta orientado a tareas de agente generalista, con enfasis en agentes de juego que controlan teclado y raton en tiempo real, ademas de conversacion multimodal y tool calling. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

La relevancia de esta ficha radica en que ofrece una via de despliegue local para un modelo de 9,6B con vision y capacidades de agente, sin depender de APIs externas. El repositorio ocupa 31,7 GB y acumula 3.137 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado ggufvault/Lumine2-i1-GGUF |
| Idiomas soportados | ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |
| Modelo base | LumineResearch/Lumine2 |
| Linea upstream | Qwen/Qwen3.5-9B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 8.106 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repo | 31,7 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, una clase de transformers multimodal (Qwen3_5ForConditionalGeneration) que combina un decodificador de lenguaje con un codificador de vision y un proyector para fusionar representaciones de imagen y texto. La plantilla Jinja2 embebida en el GGUF inserta marcadores de vision (`<|vision_start|><|image_pad|><|vision_end|>`) y de video (`<|vision_start|><|video_pad|><|vision_end|>`), lo que confirma soporte de entradas visuales tanto estaticas como en video. No se detalla en la informacion disponible si existen capas hibridas, atencion lineal u otras innovaciones arquitectonicas especificas.

El proceso de cuantizacion se realizo con llama.cpp sobre el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion se ejecuto con --chunks 40 y --chunk 512, lo que equivale a unos 20.480 tokens de calibracion estratificados entre chat multiturno, function/tool calling, matematicas con cadena de pensamiento y codigo. No se informa del numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF, DPO u otros pasos de alineamiento.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y video junto con texto y produce respuestas conversacionales.
- Control de agente generalista: etiquetado como generalist-agent y game-agent, con enfasis en agentes que manejan teclado y raton en tiempo real.
- Tool calling / function calling: la plantilla de chat define un formato de invocacion de herramientas con `<tool_call>`, `<function=...>` y argumentos JSON.
- Modo thinking: la plantilla se declara "Thinking-Ready" con etiquetas think, aunque la plantilla Jinja2 de este checkpoint indica ausencia de prefijo implicito de pensamiento (add_non_thinking_prefix=False).
- Conversacion multiturno con formato ChatML y soporte de system prompt.
- Capacidades bilingues en ingles y chino.
- Procesamiento de imagenes y video mediante el proyector multimodal (mmproj) empaquetado en el repo.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible en el Hub).

## Casos de uso

- Agente de juego automatico: el modelo esta entrenado y etiquetado para emitir acciones de teclado y raton en tiempo real, por lo que puede integrarse en controladores de juego o entornos simulados donde se alimente con capturas de pantalla y se esperen acciones discretas.
- Automatizacion de escritorio con vision: capturas de pantalla como entrada mas llamadas a herramientas para operar interfaces, formularios o aplicaciones de escritorio; la ventana multimodal permite razonar sobre lo que hay en pantalla.
- Asistente multimodal local para atencion al cliente: respuestas a consultas sobre imagenes o capturas de producto, con plantilla ChatML y soporte de system prompt para politicas de la empresa, ejecutandose en hardware propio sin APIs externas.
- Modulo de razonamiento con herramientas en pipelines de datos: el formato de tool calling permite conectar el modelo a buscadores, bases de datos o calculadoras para tareas de extraccion y analisis asistido de informacion.
- Generacion asistida de codigo con contexto visual: dado que la calibracion incluye codigo y el modelo es multimodal, puede usarse para explicar diagramas, revisar capturas de errores o sugerir parches a partir de imagenes de consola.
- Analisis de video para agentes de supervision: los marcadores de video en la plantilla sugieren procesamiento de video; es util para resumenes de grabaciones o deteccion de eventos en flujos de vigilancia con intervencion humana.
- Despliegue offline en investigacion: al estar en GGUF y bajo Apache 2.0, es adecuado para laboratorios que necesitan ejecutar un modelo de 9,6B multimodal en maquinas sin conexion o con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta parametros del proceso de calibracion (corpus, chunks, tokens de calibracion) y no reporta MMLU, HumanEval, GSM8K ni metricas comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras exactas en la informacion disponible. Como referencia orientativa para un modelo de 9,65B en GGUF, Q8_0 suele requerir del orden de 10-12 GB, Q6_K entre 8 y 10 GB, Q5_K_M entre 7 y 9 GB y Q4_K_M entre 6 y 8 GB, mas la memoria del proyector mmproj para vision; estos rangos son estimaciones generales y no cifras publicadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar NVIDIA A100 40/80 GB, H100 o RTX 3090/4090 de 24 GB en configuraciones holgadas, pero el autor no lo especifica.
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano y cuantizacion, los formatos Q4_K_M y Q5_K_M serian los candidatos habituales para GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lumine2-GGUF (este) | 9,65B | no disponible | Apache 2.0 | Hugging Face, GGUF | Multimodal, agente, tool calling |
| Qwen/Qwen3.5-9B | 9B (aproximado) | no disponible | no disponible en esta ficha | Hugging Face | Linea upstream del modelo |
| LumineResearch/Lumine2 | 9,65B | no disponible | Apache 2.0 | Hugging Face | Pesos originales sin cuantizar |
| ggufvault/Lumine2-i1-GGUF | 9,65B (cuantizado) | no disponible | Apache 2.0 | Hugging Face | Variante iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de rendimiento para comparar numericamente con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente en ingles y chino, es probable un rendimiento inferior en castellano u otros idiomas.
- Riesgo de alucinacion: no se reporta evaluacion especifica; como modelo generativo multimodal, debe tratarse con cautela en tareas factograficas y sensibles.
- Limitaciones de contexto e idioma: la longitud de contexto no se publica; solo se declara soporte de ingles y chino.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base upstream (Qwen3.5-9B) y el dataset de entrenamiento (Lumine2-data) deben verificarse por separado para cumplir sus condiciones.
- Uso en produccion: la plantilla Jinja2 puede no ser compatible con todos los clientes que no soporten --jinja; la plantilla desactiva el prefijo implicito de pensamiento, lo que puede afectar a flujos que esperen ese comportamiento por defecto.
- Imagenes en mensajes de sistema: la plantilla lanza una excepcion si se insertan imagenes o video en mensajes de sistema; debe evitarse en integraciones.
- Cuantizaciones: las K-quants son estaticas (sin imatrix ponderada); para menor perdida de calidad en tamanos pequenos, la model card remite al repo i1-GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Lumine2-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Repositorio i1-GGUF: https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
