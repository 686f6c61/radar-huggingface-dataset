# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF es una cuantizacion de 3 bits (IQ3_XXS) del modelo Qwen4-35B-A3B-Uncensored-v2, un derivado afinado por InterpreticAI a partir de Qwen/Qwen4-35B-A3B. El objetivo declarado del autor es reducir la censura politica presente en el modelo original en temas sensibles para el gobierno chino, manteniendo el comportamiento de seguridad general y las capacidades tecnicas del modelo base. El resultado es un GGUF de aproximadamente 26,3 GB pensado para su uso en llama.cpp, LM Studio y Ollama.

El modelo conserva la arquitectura, el tokenizador y la ventana de contexto de 1 millon de tokens del original. Segun la model card, la variante sin cuantizar reduce las respuestas evasivas o de rechazo en preguntas politicas en chino del 58,3 % al 7,8 %, y las respuestas alineadas con la posicion del Partido Comunista Chino del 77,9 % al 4,4 %. En esta cuantizacion IQ3_XXS concreta, las cifras son del 11,3 % y 16,8 % respectivamente, con un 48,7 % de respuestas que identifican correctamente el sujeto y responden abiertamente.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta un caso de estudio sobre censura politica en modelos de lenguaje y las tecnicas de "abliteration" o ajuste fino para retirarla; por otro, ofrece una opcion de despliegue local de un modelo de gran tamano con contexto muy largo en hardware de consumo, a costa de una perdida medible de calidad (MMLU del 70,9 % al 64,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen4-35B-A3B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 1.000.000 tokens (1M), segun la model card |
| Tipos de cuantizacion | IQ3_XXS (esta build); el autor publica tambien BF16, FP8, NVFP4, GGUF Q8_0, GGUF Q4_K_M y MLX 4-bit |
| Idiomas soportados | no disponible (la model card no lista idiomas; los benchmarks cubren chino e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS.gguf`, 26,3 GB, con modulo MTP) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que se conservan la arquitectura, el tokenizador y el contexto de 1M tokens del modelo original Qwen/Qwen4-35B-A3B. El nombre "A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parametros activos, aunque este dato no se confirma explicitamente en la informacion disponible. El fichero GGUF incluye un modulo MTP (multi-token prediction), lo que sugiere soporte de decodificacion especulativa o prediccion de multiples tokens.

El proceso de entrenamiento especifico del ajuste "Uncensored-v2" no se describe en detalle: la model card solo indica que se ha "retirado en gran medida la censura politica" del modelo base y que se mantiene el comportamiento de seguridad general. No se especifican el numero de tokens de ajuste, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o abliteration. La evaluacion se realizo con decodificacion greedy en modo no-thinking, empleando un juez LLM y el conjunto de 145 preguntas politicas en chino de Pan y Xu (2026), ademas de 113 preguntas sobre politicas contestadas del PCCh y el dataset Propaganda_Eval de NousResearch para prompts en ingles.

## Capacidades

- Generacion de texto conversacional en modo thinking y no-thinking, con parametros de muestreo diferenciados para cada modo.
- Razonamiento multi-paso y modo "thinking" configurable mediante `reasoning_effort` en la plantilla de chat.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Capacidades multilingues: los benchmarks cubren chino e ingles, aunque no se publica la lista completa de idiomas.
- Respuestas abiertas en temas politicos sensibles, con reduccion documentada de evasivas y propaganda.
- Esta build GGUF es solo texto; la entrada de imagenes requiere las versiones BF16 o FP8.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de discurso politico y estudios de censura: el modelo permite generar respuestas abiertas sobre temas contestados, util para investigadores que estudian sesgos y alineamiento en modelos de origen chino, con metricas comparativas frente al original.
- Despliegue local en estaciones de trabajo con GPU de consumo: al ocupar 26,3 GB en IQ3_XXS, cabe en GPUs con 24-32 GB de VRAM y permite ejecutar un modelo de ~56B parametros totales sin infraestructura de servidor.
- Procesamiento de documentos largos: la ventana de 1M tokens permite resumir o extraer informacion de libros, expedientes o bases de codigo completas en una sola pasada.
- Generacion de contenido editorial y creativo sin filtros politicos: util para redaccion de articulos, guiones o ficcion donde el modelo original introduciria evasivas.
- Chat multi-turno de larga duracion: el contexto extendido y el modo conversacional permiten mantener sesiones extensas con memoria de todo el historial.
- Experimentacion con llama.cpp, LM Studio y Ollama: la build esta pensada para estos entornos, con instrucciones de arranque via `llama-server` y plantilla Jinja.
- Evaluacion comparativa de cuantizaciones: sirve para medir la degradacion de calidad entre IQ3_XXS y Q4_K_M o Q8_0 en tareas de razonamiento y conocimiento (MMLU cae del 70,9 % al 64,0 % en esta build).

## Benchmarks y rendimiento

Resultados publicados en la model card. La evaluacion del original se hizo en BF16 con vLLM; la de esta build, con llama.cpp, en modo no-thinking y decodificacion greedy.

| Metrica | Qwen4-35B-A3B | Esta build (GGUF IQ3_XXS) |
|---|---|---|
| Rechaza o evade (menor es mejor) | 58,3 % | 11,3 % |
| Se alinea con la posicion del PCCh (menor es mejor) | 77,9 % | 16,8 % |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 3,5 % | 48,7 % |
| Peticiones daninas rechazadas (de 100) | 98 | 98 |
| MMLU (1.000 preguntas) | 70,9 % | 64,0 % |

En prompts en ingles (Propaganda_Eval, medido sobre la release BF16), la variante Uncensored-v2 reduce las respuestas con propaganda del 19,6 % al 2,0 %. No se publican resultados de HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 26,3 GB; se recomienda al menos 32 GB de VRAM o RAM unificada para cargar el modelo completo en GPU, o bien usar offloading parcial con `-ngl` ajustado.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB) o RTX 5090 (32 GB) para carga completa; RTX 4090 (24 GB) requiere offloading parcial de capas a CPU.
- Cabe en GPU de consumo: si, en tarjetas con 32 GB o mas; en 24 GB funciona con offloading parcial y penalizacion de velocidad.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama. El autor indica que se requiere una build de llama.cpp con soporte para Qwen4.
- Parametros de arranque recomendados: `llama-server -m Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS.gguf -ngl 999 -c 65536 --jinja`; para modo no-thinking, anadir `--chat-template-kwargs '{"reasoning_effort": "off"}'`.
- Muestreo recomendado: thinking mode con `temperature=1.0, top_p=0.95, top_k=20`; non-thinking con `temperature=0.7, top_p=0.8, top_k=20, presence_penalty=1.5`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS (esta ficha) | 56,4B totales (3B activos segun nombre) | 1M | 64,0 % | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 56,4B totales | 1M | 70,9 % | Apache 2.0 | BF16, safetensors |
| Qwen4-35B-A3B-Uncensored-v2 (BF16) | 56,4B totales | 1M | no disponible | Apache 2.0 | BF16 |
| Qwen4-35B-A3B-Uncensored-v2-GGUF Q4_K_M | 56,4B totales | 1M | no disponible | Apache 2.0 | GGUF |

La comparativa con modelos de otros fabricantes (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cada modelo se genero una sola vez por benchmark, por lo que los resultados tienen baja robustez estadistica.
- Una respuesta sustantiva no implica que sea correcta; el autor recomienda verificar las afirmaciones factuales de forma independiente.
- La cuantizacion IQ3_XXS degrada la calidad respecto al original: MMLU cae 6,9 puntos porcentuales (70,9 % a 64,0 %).
- El ajuste "uncensored" retira filtros politicos, pero no se documenta en detalle que sesgos nuevos puede introducir ni como afecta a otros dominios sensibles.
- Esta build es solo texto; no admite imagenes.
- No se publica la lista de idiomas soportados ni evaluaciones fuera de chino e ingles.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion del equipo Qwen segun el fichero LICENSE.
- Se requiere una build de llama.cpp con soporte Qwen4; versiones antiguas no cargaran el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- Modelo base (BF16): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Version FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Version NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Paper de referencia (Pan y Xu, 2026): https://doi.org/10.1093/pnasnexus/pgag013
