# ggufvault/Shieldstral-1.0-3B-i1-GGUF

## Resumen

Shieldstral-1.0-3B-i1-GGUF es una distribucion de cuantizaciones GGUF del modelo base mistralai/Shieldstral-1.0-3B, preparada por el usuario ggufvault mediante llama.cpp. El paquete ofrece los perfiles no lineales IQ4_NL, IQ4_XS e IQ3_M con proteccion de tensores de salida y embeddings en Q8_0, pensados para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base procede de la linea mistralai/Ministral-3-3B-Base-2512 y usa la arquitectura Mistral3ForConditionalGeneration.

El repositorio ocupa 6,1 GB e incluye plantilla de chat Mistral lista para `--jinja`, con soporte de tool calling mediante bloques [AVAILABLE_TOOLS] y [TOOL_CALLS]. Los metadatos del Hub declaran 3.429.006.336 parametros de pesos, mientras que la model card indica 3,85B, por lo que conviene considerar ese desajuste al dimensionar recursos.

Su relevancia practica es alta para desarrolladores que quieran desplegar un modelo conversacional de 3B en hardware de consumo con cuantizacion agresiva (IQ3_M e IQ4_XS) y licencia Apache 2.0, sin depender de servicios en la nube. La calibracion iMatrix se ha realizado con un corpus hibrido de chat, tool calling, CoT y codigo (bartowski_v6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (mistral3) |
| Parametros totales | 3.429.006.336 segun metadatos del Hub; 3,85B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M; Q8_0 en tensores de salida y embeddings; Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano ggufvault/Shieldstral-1.0-3B-GGUF |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 6,1 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Mistral3ForConditionalGeneration, etiquetada como `mistral3` y compatible con `mistral-common` y vllm. La distribucion GGUF se ha generado con llama.cpp aplicando cuantizacion no lineal IQ* y un perfil de proteccion de tensores denominado `sota_protect`, que mantiene en Q8_0 los tensores de salida y de embeddings para reducir la degradacion de calidad. La plantilla de chat Mistral (13.222 caracteres, compatible con `--jinja`) esta incrustada en el GGUF mediante `tokenizer.chat_template` y contempla mensajes de sistema, herramientas y bloques de razonamiento (etiquetas think) y de imagen.

La calibracion iMatrix usa el corpus bartowski_v6 (GGUFVault v6 Hybrid: chat, tool, codigo y CoT), compuesto por `Bartowski calibration_datav5.txt`, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada busca preservar el rendimiento en conversacion multiturno, llamadas a funciones, matematicas con cadena de pensamiento y fragmentos de codigo tras la cuantizacion. No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla Mistral.
- Tool calling y function calling mediante los bloques [AVAILABLE_TOOLS] y [TOOL_CALLS] en el formato de chat.
- Razonamiento con cadena de pensamiento: la plantilla soporta bloques de tipo thinking (etiquetas think).
- Soporte de contenido multimodal en la plantilla (bloques de imagen e image_url), aunque la distribucion GGUF se etiqueta como text-generation y no se documentan pesos de vision.
- Multilingue en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Compatible con motores de inferencia locales: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y con vllm segun los tags del Hub.
- Tokens de parada definidos: `[/INST]` y `</s>`.

## Casos de uso

- Asistente conversacional local: con una ventana de contexto no publicada pero plantilla preparada para historial multiturno, el modelo puede atender chats en escritorio sin conexion a la nube usando la cuantizacion IQ4_XS.
- Agentes con herramientas en local: la plantilla admite [AVAILABLE_TOOLS] y [TOOL_CALLS], de modo que puede invocar funciones definidas en JSON en flujos de automatizacion personal o prototipos.
- Generacion y revision de codigo en el editor: la calibracion incluye python_code_instructions_18k_alpaca, lo que ayuda a mantener la calidad en tareas de codigo tras cuantizar; se integra en extensiones tipo continuacion de codigo.
- Razonamiento matematico basico: la calibracion con gsm8k y CoT favorece problemas aritmeticos de varios pasos, util como tutor o validador en entornos educativos.
- Soporte en varios idiomas europeos y chino: los ocho idiomas declarados permiten atencion al cliente o resumenes en espanol, frances, italiano, portugues y neerlandes con un unico modelo local.
- Despliegue en estaciones de trabajo sin GPU dedicada: la variante IQ3_M reduce la huella para CPU con llama.cpp u Ollama en portatiles y equipos de oficina.
- Prototipado rapido con LM Studio o Open WebUI: el paquete GGUF y la plantilla `--jinja` permiten levantar una interfaz de chat funcional en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publican cifras por archivo, pero con 3,43B a 3,85B parametros y cuantizacion de 4 bits se esperan del orden de 2 a 2,5 GB para IQ4_XS/IQ4_NL y menos de 2 GB para IQ3_M; el repositorio completo ocupa 6,1 GB.
- GPU recomendadas: no disponibles en la documentacion; por tamano, encaja en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, y en GPUs profesionales A100/H100 si se despliega con vllm para mayor concurrencia.
- Cabe en GPU de consumo: si, previsiblemente en cualquier tarjeta con 4 GB o mas de VRAM en las cuantizaciones IQ.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vllm (segun tags).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shieldstral-1.0-3B-i1-GGUF | 3,43B (3,85B segun model card) | no disponible | Apache 2.0 | GGUF en Hugging Face | Cuantizaciones IQ4_NL, IQ4_XS, IQ3_M con iMatrix |
| ggufvault/Shieldstral-1.0-3B-GGUF | mismo modelo base | no disponible | Apache 2.0 | GGUF en Hugging Face | Cuantizaciones estaticas K-quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| mistralai/Shieldstral-1.0-3B | no disponible en esta ficha | no disponible | Apache 2.0 | Pesos originales en Hugging Face | Modelo base sin cuantizar |
| mistralai/Ministral-3-3B-Base-2512 | 3B (familia Ministral-3) | no disponible | no disponible | Hugging Face | Linea base upstream declarada |

## Limitaciones y advertencias

- Inconsistencia en el recuento de parametros: el Hub declara 3.429.006.336 y la model card 3,85B; conviene verificar el archivo concreto antes de planificar memoria.
- No se publica la longitud de contexto, dato critico para disenos de aplicaciones con contexto largo.
- La cuantizacion IQ3_M puede degradar tareas sensibles a precision (matematicas, tool calling complejo); se recomienda IQ4_XS o superior para produccion.
- Aunque la plantilla soporta bloques de imagen, la distribucion se etiqueta como text-generation y no se documentan pesos de vision; no asumir capacidades multimodales.
- Riesgo de alucinacion y sesgos propio de un modelo de 3B: no hay evaluaciones de seguridad ni de sesgo en la documentacion.
- El soporte multilingue no esta cuantificado por idioma; los datos de calibracion estan mayoritariamente en ingles, lo que puede penalizar espanol, portugues o chino.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base mistralai/Shieldstral-1.0-3B por si anaden clausulas adicionales.
- El repositorio es una cuantizacion de terceros (ggufvault), no oficial de Mistral AI; la calidad de inferencia depende del script de conversion y del corpus iMatrix.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Linea upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5
