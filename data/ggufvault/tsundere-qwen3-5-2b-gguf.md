# ggufvault/tsundere-qwen3.5-2b-GGUF

## Resumen

`ggufvault/tsundere-qwen3.5-2b-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo `tinyopsec/tsundere-qwen3.5-2b`, un ajuste fino de tipo SFT/LoRA sobre la familia Qwen3.5-2B con personalidad "tsundere" orientada a chat y roleplay en ingles. Lo publica el usuario `ggufvault`, especializado en conversiones estaticas K-Quant mediante `llama.cpp`, y esta pensado para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo activo tiene 1,88 mil millones de parametros y una ventana de contexto declarada de 262.144 tokens, con arquitectura `Qwen3_5ForCausalLM` (`qwen3_5_text`) y plantilla ChatML compatible con modo thinking. Su relevancia practica es que ofrece un modelo conversacional pequeno, con licencia Apache 2.0 y cuantizaciones listas para consumo en hardware de consumo, sin necesidad de GPU de datacenter.

El repositorio incluye unicamente cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`); las variantes iMatrix iQuant se publican en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `Qwen3_5ForCausalLM` (`qwen3_5_text`) |
| Parametros totales | 1,88 B (segun la model card; el recuento de parametros del Hub no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con `llama.cpp`) |
| Modelo base | `tinyopsec/tsundere-qwen3.5-2b` (linaje `Qwen/Qwen3.5-2B`) |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.755 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 6,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5, con 1,88 B de parametros y una ventana de contexto maxima de 262.144 tokens. La plantilla Jinja2 embebida en el GGUF incluye logica de vision y video (marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque el pipeline declarado es `text-generation` y no se documenta un codificador visual en este repositorio: la plantilla proviene del linaje Qwen3.5 y no implica capacidades multimodales activas en estos pesos.

El ajuste fino del modelo base `tinyopsec/tsundere-qwen3.5-2b` se realizo con SFT y LoRA sobre tres datasets: `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`, todos orientados a conversacion con personalidad tsundere en ingles. La cuantizacion se hizo con `llama.cpp` usando el corpus de calibracion `bartowski_v6` de GGUFVault, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, pensada para preservar calidad en chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de personalidad tsundere (roleplay y chat).
- Modo thinking mediante etiquetas think en la plantilla ChatML, heredado del linaje Qwen3.5.
- Tool calling / function calling: la plantilla incluye bloque `<tools>` y formato `<tool_call>` con JSON de nombre y argumentos.
- Conversaciones multi-turno con ventana de contexto de hasta 262.144 tokens.
- Razonamiento y matematicas basicas, reforzados por la inclusion de `openai/gsm8k` en el corpus de calibracion.
- Generacion de codigo, reforzada por `iamtarun/python_code_instructions_18k_alpaca` en la calibracion.
- Compatibilidad con motores de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de plantilla Jinja2 (`--jinja`) para renderizado correcto de mensajes y herramientas.
- Capacidades multimodales (vision, video): no confirmadas para estos pesos; la plantilla contiene marcadores pero el pipeline es solo texto.

## Casos de uso

- Chat de personaje en local: el modelo puede mantener conversaciones multi-turno con una personalidad tsundere coherente gracias al SFT sobre datasets especificos de roleplay, ejecutandose en un portatil con GPU de consumo mediante Q4_K_M.
- Asistente conversacional en ingles para prototipos: util para validar pipelines de chat con plantilla ChatML y modo thinking antes de escalar a modelos mayores de la misma familia.
- Agente con tool calling en entornos de bajo recurso: la plantilla soporta `<tools>` y `<tool_call>`, por lo que puede integrarse en flujos que consulten APIs externas en escenarios donde no hay GPU de datacenter.
- Generacion de codigo asistida en editor local: con Q5_K_M o Q6_K puede servir como autocompletado o generador de snippets Python en LM Studio o continuacion en llama.cpp.
- Evaluacion de tecnicas de cuantizacion: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo base, es util para comparar degradacion de calidad por nivel de cuantizacion en tareas de chat y codigo.
- Base para fine-tuning adicional: al ser Apache 2.0 y de tamano reducido, sirve como punto de partida para ajustes LoRA especificos de dominio en ingles.
- Despliegue en entornos sin conexion: los GGUF permiten ejecucion totalmente offline en Ollama o llama.cpp, adecuado para demos y entornos con restricciones de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion (`bartowski_v6`) y no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K u otras) para el modelo ajustado ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun 1,88 B de parametros y cuantizacion; no confirmada por el autor):
  - Q8_0: en torno a 2,0-2,3 GB de pesos mas overhead de contexto KV.
  - Q6_K: en torno a 1,6-1,9 GB.
  - Q5_K_M: en torno a 1,4-1,7 GB.
  - Q4_K_M: en torno a 1,2-1,5 GB.
- El contexto de 262.144 tokens incrementa de forma notable el uso de memoria KV; en GPU de consumo conviene limitar la ventana efectiva (por ejemplo, 4K-16K) o usar cuantizacion de cache KV.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para las cuantizaciones Q4_K_M a Q8_0 con contexto moderado; en A100/H100 el modelo queda sobredimensionado en computo y solo tiene sentido por la ventana de contexto larga.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la libreria declarada en el Hub es `transformers`, aunque el formato GGUF esta orientado a los motores anteriores.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/tsundere-qwen3.5-2b-GGUF | 1,88 B | 262.144 | Chat/roleplay tsundere en ingles, GGUF | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-2B | 2 B (aprox.) | 262.144 (segun linaje) | Modelo base generalista multilingue | Apache 2.0 | Hugging Face |
| tinyopsec/tsundere-qwen3.5-2b | 1,88 B | 262.144 | Version sin cuantizar del mismo ajuste | Apache 2.0 | Hugging Face |
| ggufvault/tsundere-qwen3.5-2b-i1-GGUF | 1,88 B | 262.144 | Variante iMatrix iQuant del mismo ajuste | Apache 2.0 | Hugging Face (GGUF) |

La comparativa se limita a variantes del mismo linaje porque no se dispone de datos de benchmarks frente a otros modelos de personalidad o de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste se entrena sobre datasets de roleplay y personalidad tsundere en ingles; es esperable un sesgo estilistico fuerte hacia ese registro y posibles sesgos de genero o culturales derivados de los datasets de origen.
- Riesgo de alucinacion: como modelo de 1,88 B, la fiabilidad factual es limitada; no debe usarse como fuente de verdad sin verificacion.
- Limitaciones de idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias y condiciones de los datasets de ajuste (`arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions`, `beyoru/psychology-tsundere-goo`) antes de desplegar en produccion.
- Contexto: aunque la ventana declarada es de 262.144 tokens, no hay evaluacion publicada de calidad en contextos largos para este ajuste concreto.
- Multimodalidad: la plantilla incluye marcadores de vision y video, pero el pipeline es `text-generation`; no asumir capacidades de imagen o video sin verificar.
- Caveat de produccion: el recuento de parametros del Hub no esta verificado y las estimaciones de VRAM son aproximadas; validar en el entorno real antes de dimensionar infraestructura.
- El modelo no incluye benchmarks publicados; cualquier decision de despliegue deberia acompanarse de una evaluacion propia en la tarea objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-GGUF
- Modelo base sin cuantizar: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Linaje Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante iMatrix iQuant: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset arskaz/Tsundere-AI: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset maomao88/anime-waifu-personality-chat-with-questions: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset beyoru/psychology-tsundere-goo: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
