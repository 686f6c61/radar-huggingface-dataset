# ggufvault/GameScaling-2B-S3-i1-GGUF

## Resumen

GameScaling-2B-S3-i1-GGUF es la version cuantizada en formato GGUF del modelo THUSI-Lab/GameScaling-2B-S3, un modelo de 2,72 mil millones de parametros orientado a agentes de videojuegos y agentes encarnados (embodied agents) que controlan teclado y raton. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp con el perfil i1-GGUF basado en iMatrix, lo que reduce el peso del repositorio a 1,9 GB y permite ejecutarlo en hardware de consumo. Su arquitectura declarada es `Qwen3_5ForConditionalGeneration`, heredera de la linea Qwen3.5-2B, y la plantilla de chat es ChatML compatible con etiquetas think.

La relevancia de esta ficha radica en que el modelo resuelve un problema concreto: la ejecucion local de un agente que interpreta observaciones de juego (incluida entrada de imagen) y produce acciones de teclado y raton en bucle cerrado, algo que habitualmente se delega a APIs en la nube. Al estar cuantizado en IQ4_XS con proteccion de tensores de embedding y salida en Q8_0, se puede desplegar en Ollama, llama.cpp o LM Studio sin infraestructura dedicada, con una licencia Apache 2.0 permisiva y un uso previsto claramente distinto del chatbot generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (familia Qwen3.5, transformer multimodal) |
| Parametros totales | 2,72B segun model card (2.390.384.448 segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF, iMatrix, con Q8_0 en tensores de embedding y salida); K-Quants Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo ggufvault/GameScaling-2B-S3-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer condicional con soporte de entrada de texto e imagen, tal como indican los tags `image-text-to-text`, `keyboard-mouse` y `qwen3_5`. El proceso de entrenamiento del modelo base se describe como continued pretraining sobre un perfil orientado a juego y agentes encarnados, documentado por THUSI-Lab en la linea GameScaling; no se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La plantilla escrita por el autor incluye un comentario que la describe como plantilla permissiva de ICLR27-GameScaling CPT.

Sobre la cuantizacion: ggufvault ha generado la variante i1-GGUF con quantizaciones IQ4_XS basadas en iMatrix, empleando el corpus de calibracion `bartowski_v6` (mezcla de chat, tool calling, codigo y cadena de pensamiento) compuesto por `calibration_datav5.txt`, OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca. Aplica proteccion Q8_0 en los tensores de embedding y de salida, y mantiene en GGUF la plantilla Jinja2 con soporte de tokens de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), video y tool calling, lista para usar con `--jinja`.

## Capacidades

- Generacion de texto y razonamiento conversacional con plantilla ChatML.
- Entrada de imagen e interaccion texto-imagen (pipeline `image-text-to-text` con tokens de vision).
- Soporte de tool calling y function calling mediante bloques `<tool_call>` con argumentos JSON.
- Capacidades de agente encarnado: prediccion de acciones de teclado y raton para entornos de juego.
- Modo pensamiento (thinking) habilitado en la plantilla, con etiquetas think y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Multilingue limitado al ingles (`en`), segun metadatos del autor.
- Soporte de video segun la plantilla Jinja2 embebida (el autor permite campos de tipo video); no se detalla si el modelo tiene capacidad real de video en inferencia.

## Casos de uso

- Bots de juego locales: el modelo consume capturas de pantalla y estado del juego, y emite pulsaciones de teclado y movimientos de raton para controlar personajes en entornos como OmniGameArena, sin necesidad de conexion a red.
- Prototipos de investigacion en agentes encarnados: permite ejecutar experimentos de control por lenguaje natural en maquinas sin GPU de datacenter gracias a los 1,9 GB del repo y al formato GGUF.
- Evaluacion reproducible de cuantizaciones: al estar separado en un repo i1-GGUF propio, sirve para medir el impacto de IQ4_XS frente a K-Quants en tareas de decision y tool calling.
- Agente de escritorio con tool calling: uso del soporte `<tool_call>` para orquestar acciones de sistema a partir de instrucciones en lengua natural en un bucle multi-paso.
- Automatizacion de pruebas de juegos o aplicaciones: el modelo puede generar secuencias de entradas para flujos repetitivos guiados por instrucciones.
- Asistente multimodal ligero en local: la combinacion de entrada de imagen y texto permite respuestas sobre imagenes en entornos sin internet, desplegando en Ollama, LM Studio o Jan.
- Docencia sobre cuantizaciones: la existencia de la variante K-Quants en paralelo permite comparar latencias y calidad en una misma maquina de desarrollo.

## Benchmarks y rendimiento

| Benchmark | GameScaling-2B-S3 (referencia base) | Comparativa |
|---|---|---|
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador copia figuras del modelo base (imagen de demo en OmniGameArena) sin metricas numericas; no se aportan valores de MMLU, HumanEval, GSM8K ni de evaluacion especifica de agentes de juego.

## Requisitos de hardware

- VRAM estimada para IQ4_XS: aproximadamente 1,3-1,6 GB para pesos, mas overhead de contexto KV; en la practica es viable con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con >= 6 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090 sobradamente); A100 o H100 no son necesarias.
- Cabe en consumer GPU: si, incluidas GPUs de 6-8 GB.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con la libreria transformers si se usan los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dada la cuantizacion IQ4_XS y el tamano de 2,72B, en GPUs consumer se espera ejecucion en tiempo real, pero no se ofrecen cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GameScaling-2B-S3-i1-GGUF | 2,72B | no disponible | Apache 2.0 | Hub (GGUF) |
| GameScaling-2B-S3 (base) | 2,72B | no disponible | Apache 2.0 | Hub |
| GameScaling-2B-S3-GGUF (K-Quants) | 2,72B | no disponible | Apache 2.0 | Hub |
| Qwen/Qwen3.5-2B | 2B (linea base) | no disponible | no disponible en la ficha | Hub |

## Limitaciones y advertencias

- Solo ingles: la tarjeta declara `language: en`, por lo que el uso en castellano o en idiomas no ingleses puede dar respuestas degradadas.
- Riesgo de alucinacion en tareas de agente: la generacion de acciones de teclado y raton puede ser fisicamente invalida o incoherente, y debe validarse en el entorno real.
- Es un modelo afinado para agentes de juego; en tareas generales de texto o codigo su comportamiento no esta garantizado.
- La cuantizacion IQ4_XS introduce perdida apreciable frente al modelo en precision completa; evaluese en la tarea concreta antes de produccion.
- No hay benchmark publico en la informacion disponible, por lo que no se puede comparar objetivamente la perdida de calidad tras la cuantizacion.
- El autor del GGUF es un cuantizador independiente (ggufvault); no hay garantia de soporte ni mantenimiento continuo.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene verificar la licencia y restricciones del modelo base THUSI-Lab/GameScaling-2B-S3 y de la linea Qwen3.5.
- Contexto maximo no especificado: no se puede planificar un uso con ventanas largas sin consultar la documentacion del modelo base.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/GameScaling-2B-S3-i1-GGUF
- Modelo base: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Repo K-Quants: https://huggingface.co/ggufvault/GameScaling-2B-S3-GGUF
- Organizacion del cuantizador: https://huggingface.co/ggufvault
- Linea Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GameScaling: https://github.com/THUSI-Lab/GameScaling
- Demo OmniGameArena: https://raw.githubusercontent.com/THUSI-Lab/GameScaling/d7b8c8299dc6af0af53ea51f525173f1c8265734/assets/demos/omnigamearena-monster-shoot.webp
- llama.cpp: https://github.com/ggml-org/llama.cpp
