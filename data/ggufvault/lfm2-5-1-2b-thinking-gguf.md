# ggufvault/LFM2.5-1.2B-Thinking-GGUF

## Resumen

LFM2.5-1.2B-Thinking-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-1.2B-Thinking, un modelo de lenguaje de 1.170.340.608 parametros (1,17B) con arquitectura LFM2 (clase `Lfm2ForCausalLM`) y una ventana de contexto de 128.000 tokens. La conversion a GGUF la realiza el usuario ggufvault mediante llama.cpp, con cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite ejecutarlo en entornos locales sobre Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

El modelo base pertenece a la familia LFM2.5 de LiquidAI, orientada a despliegue en el borde (edge) y en dispositivos con recursos limitados. La variante Thinking incorpora un modo de razonamiento con etiquetas think en la generacion, lo que mejora tareas de matematicas y de instrucciones complejas frente a la version Instruct del mismo tamano (por ejemplo, GSM8K pasa de 64,52 a 85,60 y MATH-500 de 63,20 a 87,96). Su relevancia actual radica en que combina un tamano muy reducido (1,17B) con un contexto de 128K y un rendimiento en razonamiento competitivo con modelos de hasta 1,7B (Qwen3-1.7B en modo thinking) y claramente superior a Gemma 3 1B o Llama 3.2 1B.

Al tratarse de una redistribucion cuantizada, este repositorio no anade entrenamiento propio: hereda las capacidades, el chat template ChatML con soporte de herramientas y la licencia del modelo original. El repositorio ocupa 3,9 GB y soporta ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (`Lfm2ForCausalLM`), transformer causal de LiquidAI |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | no disponible (no consta como modelo MoE) |
| Longitud de contexto | 128.000 tokens (125K segun badge de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); ademas, IQ4_NL, IQ4_XS, IQ3_M y similares en el repo i1-GGUF separado |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other (licencia del modelo base LiquidAI/LFM2.5-1.2B-Thinking) |
| Formato de pesos | GGUF (generado con llama.cpp a partir de safetensors del modelo base) |

Datos adicionales del repositorio: chat template ChatML con soporte de modo thinking, origen del modelo `LiquidAI/LFM2.5-1.2B-Thinking`, linaje `LiquidAI/LFM2.5-1.2B-Base`, tamano del repo 3,9 GB, etiquetas de pipeline `text-generation` y compatibilidad con endpoints.

## Arquitectura y entrenamiento

La arquitectura es LFM2 (`Lfm2ForCausalLM`), la familia de modelos de LiquidAI disenada para inferencia eficiente en dispositivos de borde. El modelo tiene 1,17B de parametros en un transformer causal de 128.000 tokens de contexto y usa un chat template ChatML (Qwen/thinking-ready) con tokens de parada `<|im_start|>` y `<|im_end|>`. La variante Thinking produce razonamiento interno mediante etiquetas think antes de la respuesta final, lo que explica la mejora sustancial en tareas matematicas y de seguimiento de instrucciones frente a la variante Instruct.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion: ggufvault convierte los pesos a GGUF mediante llama.cpp con K-quants estaticos, calibrados sobre la coleccion `bartowski_v6` (corpus hibrido v6 de chat, herramientas, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Una version aparte con cuantizaciones iMatrix ponderadas (IQ) se distribuye en `ggufvault/LFM2.5-1.2B-Thinking-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional multi-turno y seguimiento de instrucciones complejas (IFEval 88,42 en el modelo base).
- Modo de razonamiento (thinking) integrado mediante etiquetas think, orientado a matematicas, logica y problemas de varios pasos.
- Razonamiento matematico: GSM8K 85,60, MATH-500 87,96 y AIME25 31,73 en el modelo base.
- Codigo: tolera y genera fragmentos de codigo; la model card no publica benchmarks de codigo para este tamano.
- Tool calling / function calling: soportado mediante el formato de prompt con bloque de herramientas (`<tools>` JSON) y BFCLv3 de 56,97.
- Soporte de agentes y razonamiento multi-paso, con Multi-IF de 69,33 y IFBench de 44,85.
- Multilingue en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Compatible con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y con `--jinja` para plantillas.

## Casos de uso

- Asistente local en portatiles y dispositivos de borde: con 1,17B de parametros y cuantizacion Q4_K_M el modelo cabe en menos de 1 GB de memoria y se ejecuta en CPU o en GPU integradas, lo que permite un asistente conversacional privado sin conexion.
- Razonamiento matematico asistido: el modo thinking y los resultados de MATH-500 (87,96) y GSM8K (85,60) lo hacen adecuado para tutoria paso a paso y resolucion de problemas aritmeticos y algebraicos en aplicaciones educativas.
- Agentes ligeros con tool calling: el chat template admite un bloque `<tools>` con JSON, por lo que puede integrarse en flujos de automatizacion que invoquen funciones locales (calendario, ficheros, APIs internas) en un entorno controlado.
- Procesamiento de documentos largos: los 128K tokens de contexto permiten resumir, extraer datos o responder preguntas sobre informes extensos en una sola pasada, sin trocear.
- Generacion y revision de codigo en editores locales: por su tamano puede actuar como autocompletado o revisor en extensiones de IDE que corren en llama.cpp u Ollama, con baja latencia y sin enviar codigo a la nube.
- Atencion al cliente multilingue en entornos con recursos escasos: cubre ocho idiomas (incluido espanol y arabe) en un unico modelo pequeno, util para desplegar en quioscos o routers sin GPU dedicada.
- Clasificacion y etiquetado de texto por lotes: su bajo coste de computo permite procesar grandes volumenes de textos en CPU con cuantizaciones Q4_K_M o Q5_K_M, clasificando, resumiendo o normalizando contenido.

## Benchmarks y rendimiento

Resultados copiados del modelo base LiquidAI/LFM2.5-1.2B-Thinking (referencia previa a la cuantizacion; la cuantizacion puede introducir variaciones no medidas en la model card):

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF | GSM8K | MATH-500 | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking | 37,86 (±0,83) | 49,65 (±0,18) | 88,42 (±0,35) | 44,85 (±0,73) | 69,33 (±0,09) | 85,60 (±0,00) | 87,96 (±0,72) | 31,73 (±1,81) | 56,97 (±0,30) |
| Qwen3-1.7B (thinking) | 36,93 (±2,07) | 56,68 (±1,29) | 71,65 (±0,13) | 25,88 (±0,30) | 60,33 (±0,02) | 85,60 (±1,13) | 81,92 (±2,99) | 36,27 (±1,24) | 55,41 (±0,04) |
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 64,52 | 63,20 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 33,66 | 70,40 | 9,33 | 46,30 |
| Granite-4.0-H-1B | 24,34 | 27,64 | 80,08 | 24,93 | 47,56 | 69,60 | 47,20 | 1 | 50,69 |
| Granite-4.0-1B | 24,24 | 33,53 | 79,61 | 21 | 43,65 | 73,42 | 44,80 | 3,33 | 52,43 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 42,15 | 45,20 | 1 | 16,64 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 39,04 | 23,40 | 0,33 | 21,44 |

No se han publicado resultados de benchmarks propios del repositorio GGUF (es decir, tras la cuantizacion) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en torno a 1,2-1,4 GB para Q8_0, 1,1 GB para Q6_K, 0,9-1,0 GB para Q5_K_M y 0,8 GB para Q4_K_M, sin contar la cache KV (que crece con la longitud de contexto; con 128K tokens puede ser el factor dominante, por lo que se recomienda cuantizar la cache o reducir el contexto en equipos pequenos).
- GPU recomendadas: al ser un modelo de 1,17B, cualquier GPU consumer reciente (RTX 3060/4060/4090, incluso integradas) lo ejecuta sobradamente. En GPUs de datacenter (A100, H100) no tiene sentido por debajo de la capacidad, pero es valido para despliegues masivos de muchos procesos.
- Cabe en GPU consumer: si, en practicamente todas; tambien en CPU (x86 con AVX2/AVX-512 o ARM) con velocidades usables.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y, para servicios HTTP, servidores basados en llama.cpp; el repositorio declara compatibilidad con endpoints. vLLM y TGI no se mencionan en la model card para este repo GGUF.
- Latencia y throughput: la model card del modelo base incluye una imagen de rendimiento de inferencia, pero no se muestran cifras numericas en el texto proporcionado; por tanto, no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento (GSM8K / MATH-500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking (GGUF) | 1,17B | 128K | 85,60 / 87,96 | other | GGUF en este repo; safetensors en LiquidAI |
| Qwen3-1.7B (thinking) | 1,7B | no disponible en la informacion | 85,60 / 81,92 | no disponible en la informacion | Hugging Face |
| LFM2.5-1.2B-Instruct | 1,17B | 128K (misma familia) | 64,52 / 63,20 | other | Hugging Face |
| Granite-4.0-1B | ~1B | no disponible en la informacion | 73,42 / 44,80 | no disponible en la informacion | Hugging Face |
| Gemma 3 1B IT | ~1B | no disponible en la informacion | 42,15 / 45,20 | no disponible en la informacion | Hugging Face |
| Llama 3.2 1B Instruct | ~1B | no disponible en la informacion | 39,04 / 23,40 | no disponible en la informacion | Hugging Face |

Frente a Qwen3-1.7B en modo thinking, LFM2.5-1.2B-Thinking gana claramente en IFEval (88,42 vs 71,65), IFBench (44,85 vs 25,88), Multi-IF (69,33 vs 60,33) y MATH-500 (87,96 vs 81,92), empata en GSM8K (85,60), y pierde en MMLU-Pro (49,65 vs 56,68) y AIME25 (31,73 vs 36,27), todo ello siendo un 31 % mas pequeno en parametros.

## Limitaciones y advertencias

- Alucinaciones: como todo modelo de 1,17B, tiende a inventar hechos, citas y datos con mas frecuencia que modelos mayores; conviene validar sus salidas en contextos sensibles.
- Cuantizacion: los benchmarks publicados corresponden al modelo base sin cuantizar; las versiones Q4_K_M y Q5_K_M pueden degradar algo el rendimiento, especialmente en tareas de razonamiento y codigo. Q8_0 es la opcion mas fiel.
- Contexto: aunque la ventana es de 128K tokens, con un modelo tan pequeno la calidad en posiciones muy lejanas del contexto y el coste de memoria de la cache KV pueden degradar la experiencia practica; se recomienda limitar el contexto efectivo segun el hardware.
- Idioma: se declaran ocho idiomas, pero la distribucion de datos de entrenamiento por idioma no se detalla; el rendimiento en espanol y otros idiomas distintos del ingles puede ser desigual.
- Licencia: la licencia es "other" y no se especifican sus terminos en la informacion proporcionada; es imprescindible revisar la licencia del modelo base LiquidAI/LFM2.5-1.2B-Thinking antes de cualquier uso comercial.
- Modo thinking: genera cadenas de razonamiento internas mediante etiquetas think, lo que aumenta la longitud de salida y la latencia; en aplicaciones sensibles a latencia puede requerirse desactivarlo o limitar su presupuesto.
- Repositorio de terceros: la cuantizacion la realiza ggufvault, no LiquidAI; no hay garantias de soporte ni de resultados reproducidos tras la cuantizacion.
- Tool calling: el formato de herramientas esta documentado, pero requiere usar el chat template correcto con `--jinja`; un parseo incorrecto del bloque `<tools>` produce fallos silenciosos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-1.2B-Thinking-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Version i1-GGUF (cuantizaciones iMatrix IQ): https://huggingface.co/ggufvault/LFM2.5-1.2B-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Linaje del modelo: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
