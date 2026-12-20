# ggufvault/tsundere-qwen3.5-2b-i1-GGUF

## Resumen

`ggufvault/tsundere-qwen3.5-2b-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por ggufvault a partir del modelo afinado `tinyopsec/tsundere-qwen3.5-2b`, que a su vez deriva de `Qwen/Qwen3.5-2B`. El modelo base es un transformer causal de 1,88 mil millones de parametros (`Qwen3_5ForCausalLM`, variante `qwen3_5_text`) con una ventana de contexto maxima declarada de 262.144 tokens y licencia Apache 2.0.

El ajuste fino esta orientado a conversacion con personalidad "tsundere" y roleplay en ingles, entrenado mediante SFT y LoRA sobre tres datasets de chat de personaje (`arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`). Este repositorio concreto no contiene los pesos originales en safetensors, sino ficheros GGUF cuantizados con el metodo `i1` de ggufvault, basado en matrices de importancia (imatrix) y cuantizaciones no lineales `IQ4_NL`, `IQ4_XS` e `IQ3_M`, con proteccion de tensores de salida y embeddings en `Q8_0`.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo de chat de 1,88B con contexto muy largo en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de GPU de datacenter. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño total del repo es de 4,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Qwen3_5ForCausalLM`, variante `qwen3_5_text`) |
| Parametros totales | 1,88B (segun la model card; el recuento de parametros del Hub no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (edicion i1-GGUF con imatrix); los K-quants estaticos `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` estan en otro repo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer causal decoder-only de la familia Qwen3.5, identificado en la model card como `Qwen3_5ForCausalLM` con variante de texto `qwen3_5_text`. El modelo tiene 1,88B de parametros y una ventana de contexto declarada de 262.144 tokens. La plantilla de chat es ChatML con soporte de modo "thinking" (etiquetas think) y de llamadas a herramientas, copiada del modelo base `tinyopsec/tsundere-qwen3.5-2b` con 7.755 caracteres y compatible con `--jinja` en llama.cpp. Los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`.

El ajuste fino del modelo original se realizo con SFT y LoRA sobre tres datasets de conversacion de personaje en ingles: `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de este repositorio se genero con llama.cpp usando un perfil de proteccion de tensores (`sota_protect`) y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus de calibracion mezcla chat multi-turno, tool calling, razonamiento matematico y codigo, lo que busca preservar capacidades generales al cuantizar.

## Capacidades

- Generacion de texto conversacional en ingles con personalidad "tsundere" y orientacion a roleplay.
- Soporte de plantilla ChatML con modo "thinking" (etiquetas think) heredado de Qwen3.5.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con JSON de argumentos, segun la plantilla incluida en la model card.
- Capacidad de conversacion multi-turno con contexto muy largo (hasta 262.144 tokens declarados).
- Capacidades generales de razonamiento, matematicas y codigo potencialmente preservadas por el corpus de calibracion `bartowski_v6` (que incluye GSM8K y codigo Python), aunque no hay evaluacion publicada que lo confirme.
- La plantilla Jinja embebida incluye manejo de contenido multimodal (imagenes y video con `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), pero el modelo es de texto (`qwen3_5_text`) y no se declara soporte de vision en la model card.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Chat de personaje y roleplay en local: el modelo esta afinado especificamente para conversacion con personalidad tsundere en ingles, por lo que puede usarse como chatbot de personaje en aplicaciones de entretenimiento o demos interactivas ejecutadas en un portatil con llama.cpp u Ollama.
- Asistente conversacional con memoria larga: gracias a la ventana declarada de 262.144 tokens, puede mantener el historial de una conversacion extensa o procesar documentos largos en ingles sin truncar el contexto, siempre que el hardware permita la KV cache resultante.
- Integracion en pipelines de agentes con tool calling: la plantilla ChatML incluye soporte de `<tool_call>` con JSON, lo que permite conectar el modelo a funciones externas (busqueda, calculo, APIs) en frameworks compatibles con el formato Qwen.
- Prototipado de aplicaciones de chat en LM Studio, Jan u Open WebUI: al ser un GGUF con plantilla Jinja embebida y compatible con `--jinja`, se puede cargar directamente en estas herramientas sin configuracion adicional de chat template.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece tres niveles (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) con imatrix y proteccion de tensores, lo que permite comparar calidad y tamaño en un modelo pequeno antes de aplicar la misma receta a modelos mayores.
- Generacion de codigo y matematicas basicas en entornos sin GPU: el corpus de calibracion incluye codigo Python y GSM8K, por lo que el modelo puede usarse para tareas ligeras de generacion de codigo o resolucion de problemas aritmeticos en CPU, aunque sin garantias de calidad publicadas.
- Educacion e investigacion sobre ajuste fino de modelos pequenos: sirve como caso de estudio de un pipeline completo (base Qwen3.5-2B, SFT+LoRA sobre datasets de personaje, cuantizacion GGUF con imatrix) reproducible en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion (`bartowski_v6`) y su proposito, pero no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K u otras) para el modelo afinado ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia orientativa basada en el tamaño del repo (4,0 GB para el conjunto de ficheros GGUF) y en los 1,88B de parametros, las cuantizaciones `IQ4_NL` e `IQ4_XS` deberian ocupar del orden de 1,1-1,3 GB por fichero y `IQ3_M` algo menos de 1 GB, a lo que hay que sumar la KV cache, que crece linealmente con el contexto y puede ser muy grande si se usan los 262.144 tokens completos.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB con contexto moderado; para contexto muy largo seria necesario hardware con mas VRAM (A100 40/80 GB, H100) o tecnicas de offload.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 6 GB o mas para contexto corto, y en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. El repositorio tambien declara compatibilidad con `transformers` en los metadatos del Hub, aunque el formato principal es GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ggufvault/tsundere-qwen3.5-2b-i1-GGUF` (este) | 1,88B | 262.144 tokens | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Afinado para roleplay tsundere en ingles; cuantizacion con imatrix |
| `ggufvault/tsundere-qwen3.5-2b-GGUF` | 1,88B | 262.144 tokens | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base con K-quants estaticos |
| `tinyopsec/tsundere-qwen3.5-2b` | 1,88B | 262.144 tokens | Apache 2.0 | Safetensors (modelo base del afinado) | Pesos originales sin cuantizar |
| `Qwen/Qwen3.5-2B` | 2B (aprox.) | 262.144 tokens | Apache 2.0 | Safetensors | Modelo base upstream sin ajuste de personaje |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste fino sobre datasets de personaje "tsundere" y anime waifu puede introducir sesgos de genero y estereotipos en las respuestas; no se documenta ninguna mitigacion.
- Riesgo de alucinacion: como todo modelo de 1,88B, el riesgo de alucinacion es alto, especialmente en tareas factuales o de razonamiento complejo; el ajuste a roleplay puede agravarlo en contextos fuera de personaje.
- Limitaciones de contexto o idioma: solo se declara ingles; no hay soporte multilingue verificado. El contexto de 262.144 tokens es una capacidad declarada del modelo base, pero su uso efectivo depende de la memoria disponible y de la calidad de la atencion en contextos muy largos, no evaluada en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de ajuste fino (`arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions`, `beyoru/psychology-tsundere-goo`), que no se detallan en la informacion disponible.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (20 de diciembre de 2026), por lo que no hay validacion comunitaria. El recuento de parametros del Hub no esta verificado. No hay benchmarks publicados que respalden la calidad de las cuantizaciones `IQ4_NL`, `IQ4_XS` o `IQ3_M` frente a los K-quants estaticos. La plantilla Jinja incluye manejo de imagenes y video, pero el modelo es de texto, por lo que ese codigo no implica capacidades multimodales reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-i1-GGUF
- Modelo base del afinado: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset `arskaz/Tsundere-AI`: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset `maomao88/anime-waifu-personality-chat-with-questions`: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset `beyoru/psychology-tsundere-goo`: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
