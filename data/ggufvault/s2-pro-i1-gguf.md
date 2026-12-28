# ggufvault/s2-pro-i1-GGUF

## Resumen
`s2-pro-i1-GGUF` es la version cuantizada en formato GGUF del modelo `fishaudio/s2-pro`, publicada por el usuario ggufvault. Se presenta como un modelo de generacion de texto con arquitectura `fish_qwen3_omni`, около 4,56 mil millones de parametros demostrados en la model card (los metadatos del Hub indican 4.032.298.496), y una ventana multilingue de ocho idiomas: chino, ingles, japones, coreano, espanol, portugues, arabe y ruso. La ficha tecnica del modelo convive con una etiqueta de pipeline `text-to-speech`, lo que sugiere que el modelo base procede de la familia de modelos omnicanal de Fish Audio.

Su relevancia practica radica en que permite usar el modelo en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante cuantizaciones no lineales IQ3_M, IQ4_XS e IQ4_NL. Estas variantes reducen el peso de los pesos por debajo de los 7 GB del repositorio y estan protegidas con tensores de embedding y salida en Q8_0. El modelo esta pensado para conversacion, tool calling y razonamiento con formato ChatML y etiquetas think.

Al ser una cuantizacion comunitaria de un modelo con licencia `other`, conviene revisar los terminos de uso del modelo base antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fish_qwen3_omni |
| Parametros totales | 4.032.298.496 (metadatos del Hub); 4,56B segun la model card |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (proteccion Q8_0 en embeddings y salida) |
| Idiomas soportados | zh, en, ja, ko, es, pt, ar, ru |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es `fishaudio/s2-pro`, con arquitectura identificada como `fish_qwen3_omni`. El repositorio cuantizado no documenta detalles internos como capas, mecanismos de atencion o si existe mezcla de expertos, de modo que esos datos no estan disponibles. La plantilla de chat copiada del modelo base es ChatML con soporte para razonamiento mediante etiquetas think y para llamadas a funciones en bloques XML `tool_call`.

La cuantizacion se ha realizado con llama.cpp mediante cuantizaciones no lineales IQ y un perfil de proteccion de tensores denominado `sota_protect`. La calibracion usa el corpus `bartowski_v6`, que combina el archivo `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. No se documentan fases de RLHF, DPO ni datos de pretraining del modelo original.

## Capacidades
- Generacion de texto conversacional multilingue en chino, ingles, japones, coreano, espanol, portugues, arabe y ruso.
- Instrucciones y seguimiento de formato segun la plantilla ChatML (Qwen), con tokens de parada `<|im_start|>` e `<|im_end|>`.
- Soporte de razonamiento en modo escalonado con etiquetas think, reflejado en la plantilla Jinja2 del GGUF.
- Soporte de tool calling y function calling con bloques `<tool_call>` y respuestas `<tool_response>`, incluyendo encadenamiento multi-turno.
- Capacidad de conversacion multi-step y de agente, segun el diseno de la plantilla.
- La model card incluye la etiqueta `text-to-speech` y la arquitectura `fish_qwen3_omni`, lo que apunta a capacidades de sintesis de voz en el modelo base, aunque el repositorio GGUF solo publica pipeline de generacion de texto y no documenta el uso de TTS.
- Caracteristicas de cuantizacion orientadas a instrucciones, codigo y CADENA DE RAZONAMIENTO segun la mezcla de calibracion.

## Casos de uso
- Chat local en escritorio con Ollama o LM Studio: el modelo se puede cargar en un equipo con GPU de consumo o en CPU usando las versiones IQ3_M o IQ4_XS, y mantiene conversacion multi-turno con plantilla ChatML.
- Asistente de atencion al cliente multilingue: con soporte para ocho idiomas y formato de system prompt, permite atender consultas en espanol, portugues, arabe, ruso, chino, japones, coreano e ingles desde una sola instancia.
- Agente con herramientas dentro de llama.cpp u Ollama: la plantilla incluye protocolo XML de `tool_call` y `tool_response`, adecuado para APIs internas, consulta de datos o acciones sobre CRMs en flujos multi-paso.
- Generacion de codigo asistida: la calibracion incluye ejemplos de Python (`python_code_instructions_18k_alpaca`), lo que favorece respuestas en tareas de programacion; util como copiloto local en IDE o scripts de CI.
- Razonamiento matematico y CADENA DE RAZONAMIENTO: la mezcla de calibracion con GSM8K y el modo con etiquetas think permiten usarlo en ejercicios guiados paso a paso, en cuadernos de investigacion o en prototipos de tutoria.
- Prototipado de agentes de voz: el modelo base pertenece a la familia omnicanal de Fish Audio; aunque el GGUF es de texto, sirve como capa de razonamiento previa a un componente TTS en una arquitectura de asistente hablado.
- Despliegue offline en entornos con restricciones de red: los cuantizados GGUF permiten ejecucion local sin dependencias en la nube, util en investigacion o entornos industriales aislados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion y los parametros usados (`--chunks 40`, `--chunk 512`), sin cifras de MMLU, HumanEval, GSM8K ni comparativas medidas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; como referencia, el repositorio ocupa 7,0 GB en total y las cuantizaciones IQ4 rondan los 2,5-3 GB por archivo, mientras IQ3_M es aun menor. Con KV cache y contexto largo, el consumo efectivo puede superar el tamano del archivo.
- GPU recomendadas: no disponible; por tamano de disco, caben en GPU de consumo con 4-8 GB de VRAM para IQ3_M e IQ4_XS, y en tarjetas de 8-16 GB para IQ4_NL con contexto amplio.
- Uso en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090 y tarjetas Apple Silicon de 8 GB en adelante, siempre segun el tamano real del archivo IQ elegido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cualquier entorno compatible con el formato GGUF.
- Latencia y throughput estimados: no disponible.
- Nota sobre cuantizaciones: el repositorio hermano `ggufvault/s2-pro-GGUF` ofrece K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) si se necesita mas precision a cambio de mas memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/s2-pro-i1-GGUF | 4,03B (metadatos) / 4,56B (card) | no disponible | other | GGUF en Hugging Face |
| ggufvault/s2-pro-GGUF | ~4,5B | no disponible | other | GGUF estandar K-quants |
| fishaudio/s2-pro (modelo base) | no disponible | no disponible | other | pesos originales en Hugging Face |
| Alternativas de la misma familia | no disponible | no disponible | - | - |

## Limitaciones y advertencias
- Licencia `other` sin terminos especificados en la ficha: es obligatorio revisar la licencia del modelo base `fishaudio/s2-pro` antes de uso comercial o distribucion.
- La cuantizacion IQ3_M e IQ4_XS pueden degradar la precision en tareas de razonamiento y codigo respecto a los pesos originales; para tareas sensibles se recomienda IQ4_NL o las K-quants de `ggufvault/s2-pro-GGUF`.
- Longitud de contexto no documentada en el repositorio; el comportamiento con ventanas muy largas no esta verificado por el autor del GGUF.
- Riesgo de alucinacion propio de los modelos de ~4,5B: las respuestas pueden ser incorrectas en dominios especializados y necesitan verificacion.
- El repositorio mezcla etiquetas de `text-generation` y `text-to-speech`, sin documentar como se invoca TTS en el GGUF; el uso seguro es solo como modelo de texto con plantilla ChatML.
- La plantilla Jinja2 contiene logica para etiquetas think y `tool_response`; usarla en runtimes que no soporten la plantilla puede romper el formato de respuesta.
- No hay resultados de benchmarks publicados por el cuantizador ni comparativa medida frente al modelo base.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/s2-pro-i1-GGUF
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/s2-pro-GGUF
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (runtime mencionado): https://github.com/ggml-org/llama.cpp
- Pero del cuantizador (solo referencia): https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
