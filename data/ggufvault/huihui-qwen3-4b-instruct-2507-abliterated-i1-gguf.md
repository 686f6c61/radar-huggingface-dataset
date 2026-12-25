# ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF es una cuantizacion en formato GGUF (perfil IQ4_XS con imatrix) del modelo Huihui-Qwen3-4B-Instruct-2507-abliterated, una variante "abliterated" —con las capas de rechazo suprimidas— del Qwen3-4B-Instruct-2507 de Alibaba. El modelo original tiene 4.022.468.096 parametros y una arquitectura Qwen3ForCausalLM con una ventana de contexto declarada de hasta 262.144 tokens.

La cuantizacion la firma el usuario ggufvault, que emplea un corpus de calibracion mixto propio (GGUFVault v6 Hybrid: chat multi-turno, tool calling, CoT matematica y codigo) con proteccion de tensores de salida y embeddings en Q8_0, pensado para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia practica radica en que condensa un modelo de 4B con buenas cifras de razonamiento y codigo en un repositorio de 2,4 GB, apto para GPU de consumo, sin las restricciones de rechazo del modelo instruct original, y con la plantilla de chat ChatML integrada en el GGUF. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, base Qwen3) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_XS (imatrix, perfil kaggle_27b_q8 con proteccion Q8_0 en salida/embeddings); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se distribuyen en otro repositorio |
| Idiomas soportados | no disponibles en los metadatos; el modelo upstream Qwen3 es multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo upstream es Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3 con 4,02B parametros y 262.144 tokens de contexto maximo. Sobre esa base, huihui-ai publica la variante abliterated, que aplica tecnicas de ablation para eliminar direcciones de rechazo de los pesos, de modo que el modelo responde sin negativas a peticiones que el modelo instruct filtraria. No se dispone de informacion detallada sobre el procedimiento de ablation aplicado ni sobre los datos de entrenamiento originales del modelo Qwen3-4B-Instruct-2507 en la informacion proporcionada.

El repositorio objeto de esta ficha es una cuantizacion de terceros: ggufvault genera los ficheros GGUF con llama.cpp usando cuantizacion no lineal IQ* con imatrix calibrada sobre el corpus bartowski_v6 (composicion: calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). Esta mezcla estratificada busca preservar calidad en chat multi-turno, function calling, cadena de pensamiento matematica y fragmentos de codigo. La plantilla de chat ChatML (Qwen, preparada para modo thinking) viene embebida en el GGUF y es compatible con `--jinja`; los tokens de parada son `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo del modelo fuente son temperature=0.7, top_p=0.8 y top_k=20.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de system prompt.
- Razonamiento y cadena de pensamiento, con plantilla preparada para el modo thinking de Qwen3 (etiquetas think).
- Matematicas y problemas de competicion (AIME25, HMMT25 en las cifras del modelo base).
- Generacion de codigo en multiples lenguajes (MultiPL-E, LiveCodeBench v6 en las cifras del modelo base).
- Tool calling / function calling con formato XML `<tool_call>` y definiciones en `<tools>`, segun la plantilla Jinja embebida.
- Soporte de agentes y flujos multi-paso (BFCL-v3, TAU1 y TAU2 en las cifras del modelo base).
- Instrucciones complejas y escritura creativa (IFEval, Arena-Hard v2, Creative Writing v3, WritingBench).
- Comportamiento sin filtros de rechazo por la ablation aplicada.
- Sin capacidades de vision ni audio declaradas.
- Contexto extensible hasta 262.144 tokens segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 262.144 tokens, lo que permite cargar historial extenso, politicas de la empresa y bases de conocimiento en el prompt sin truncar.
- Generacion de codigo en produccion: soporta tool calling con formato `<tool_call>` y puede integrarse en pipelines de CI/CD o asistentes de IDE para completar, refactorizar y explicar codigo; las cifras de MultiPL-E (76,8) y LiveCodeBench v6 (35,1) del modelo base respaldan un uso de asistencia diaria.
- Agentes locales con function calling: la plantilla ChatML con bloque `<tools>` permite conectar el modelo a APIs y herramientas mediante llamadas estructuradas; su tamano de 4B lo hace viable en un portatil con GPU de consumo.
- Analisis de documentos largos: con 256K de contexto se pueden resumir, extraer datos o responder preguntas sobre contratos, informes o logs extensos en local sin enviar datos a terceros.
- Prototipado de aplicaciones sensibles a contenido: la variante abliterated permite experimentar con guiones, ficcion o contenido que modelos con filtros rechazarian, en un entorno controlado y con licencia permisiva.
- Educacion y tutoria matematica: el razonamiento del modelo base (AIME25 47,4, ZebraLogic 80,2) y la calibracion con GSM8K permiten montar un tutor paso a paso con bajo coste de inferencia.
- Despliegue en entornos sin conexion: al estar en GGUF con arquitectura compatible con llama.cpp, Ollama y LM Studio, funciona en equipos aislados de Internet con un fichero de pocos GB.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base Qwen3-4B-Instruct-2507, copiados en la model card del repositorio como referencia previa a la cuantizacion. No hay benchmarks medidos sobre la version cuantizada IQ4_XS.

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | no disponible | 31,6 | 28,1 | 40,4 |

Caveat: la ablation de huihui-ai y la cuantizacion IQ4_XS pueden degradar estas cifras, especialmente en alineacion y en el seguimiento de instrucciones (IFEval).

## Requisitos de hardware

- VRAM estimada: los pesos en IQ4_XS ocupan aproximadamente 2,4 GB (tamano total del repositorio); con el KV cache se recomienda entre 3,5 y 6 GB de VRAM para contexto moderado, y bastante mas para ventanas cercanas a 256K.
- GPU recomendadas: cualquier GPU con 6 GB o mas (RTX 3060, RTX 4060 Ti) funciona holgadamente; A100, H100 o RTX 4090 permiten contexto largo y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizacion IQ4_XS; tambien es viable en CPU con llama.cpp dado el tamano de 4B.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la model card indica compatibilidad con la plantilla Jinja usando `--jinja` en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF (esta ficha) | 4,02B | 262.144 | base Instruct-2507: MMLU-Pro 69,6, BFCL-v3 61,9 | Apache 2.0 | GGUF local |
| Qwen3-4B-Instruct-2507 (oficial) | 4,02B | 262.144 | cifras de la tabla de benchmarks | Apache 2.0 | safetensors y GGUF oficial |
| gpt-4.1-nano-2025-04-14 | no disponible | no disponible | MMLU-Pro 62,8, IFEval 74,5 | propietaria | API |
| Qwen3-30B-A3B Non-Thinking | 30B totales (MoE) | no disponible | MMLU-Pro 69,1, Aider-Polyglot 24,4 | Apache 2.0 | safetensors y GGUF |

La variante cuantizada comparte arquitectura y cifras de referencia con el Qwen3-4B-Instruct-2507 oficial; la diferencia practica es la ablation (sin filtros de rechazo) y el formato GGUF IQ4_XS optimizado para consumo local.

## Limitaciones y advertencias

- La ablation elimina los mecanismos de rechazo: el modelo puede generar contenido sensible, inseguro o inapropiado; no debe exponerse sin moderacion en productos orientados al publico general.
- Riesgo de alucinacion inherente a un modelo de 4B; las cifras de conocimiento (MMLU-Pro 69,6, GPQA 62,0) son buenas para su tamano pero no equiparables a modelos de mayor escala.
- Los benchmarks publicados son del modelo base sin cuantizar; la cuantizacion IQ4_XS y la ablation pueden reducir la calidad real, sobre todo en IFEval y en tareas de alineacion.
- La model card no detalla los idiomas soportados; el modelo upstream es multilingue, pero el rendimiento fuera de ingles y chino no esta verificado.
- Las ventanas de contexto muy largas (cientos de miles de tokens) multiplican el uso de KV cache y degradan la precision; el contexto de 262.144 tokens es el maximo declarado, no el optimo.
- Aunque la licencia declarada es Apache 2.0, el usuario debe verificar las condiciones de la licencia del modelo base Qwen3 y del derivado abliterated antes de un uso comercial.
- La cuantizacion es un artefacto de terceros (ggufvault), sin garantia formal de reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo upstream Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante K-quants estaticos: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
