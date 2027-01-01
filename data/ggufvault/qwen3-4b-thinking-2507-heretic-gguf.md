# ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF

## Resumen

Qwen3-4B-Thinking-2507-heretic-GGUF es el repositorio de cuantizaciones GGUF estáticas (Q6_K, Q5_K_M y Q4_K_M) del modelo heretic-org/Qwen3-4B-Thinking-2507-heretic, publicado por ggufvault y construido con llama.cpp. El modelo base es una versión "abliterated" o decensored de Qwen/Qwen3-4B-Thinking-2507, de la familia Qwen3 en su checkpoint de julio de 2025, con 4.022.468.096 parámetros (4,02 B) y una ventana de contexto máxima de 262.144 tokens.

El problema que resuelve es triple: ofrece una variante con muy pocas negativas (5/100 frente a 99/100 del original según la model card) para desarrolladores que necesitan respuestas sin rechazos sistemáticos, mantiene intacto el modo de razonamiento del checkpoint Thinking-2507, y lo empaqueta en GGUF para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Es relevante ahora porque concentra en 4 B de parámetros números de benchmarks que igualan o superan a modelos bastante mayores en razonamiento y agentes, con una licencia Apache 2.0 permisiva.

El repositorio ocupa 9,0 GB, se publicó el 20 de diciembre de 2026 y se actualizó el 29 de diciembre de 2026, con 1.881 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | GGUF estáticas K-quant: Q6_K, Q5_K_M, Q4_K_M (la model card menciona además Q8_0 en el método de conversión); iQuants ponderados IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible en la model card (el modelo upstream Qwen3 es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único por cuantización, compatible con llama.cpp) |

Datos adicionales de la ficha del autor: plantilla de chat ChatML de Qwen, preparada para razonamiento y para `--jinja`, de 4.049 caracteres, copiada del modelo base; tokens de parada `<|im_end|>` y `<|im_start|>`; valores por defecto de muestreo del `generation_config.json` de origen: `temperature=0.6`, `top_p=0.95`, `top_k=20`; calibración con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, herramientas, código y cadena de pensamiento); etiquetas del Hub: `transformers`, `gguf`, `quantized`, `llama.cpp`, `ollama`, `lmstudio`, `text-generation`, `heretic`, `uncensored`, `decensored`, `abliterated`, `qwen3`, `conversational`, `endpoints_compatible`.

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3 en configuración densa (`Qwen3ForCausalLM`), con 4,02 B de parámetros y soporte de contexto largo de hasta 262.144 tokens. El checkpoint upstream es Qwen3-4B-Thinking-2507, es decir, la variante "Thinking" de la familia Qwen3 con la actualización 2507, que incorpora un modo de razonamiento explícito mediante etiquetas think en la plantilla de chat. Sobre ese checkpoint, heretic-org publica Qwen3-4B-Thinking-2507-heretic, resultado de un proceso de abliteración o decensado cuyo detalle técnico (capas intervenidas, dirección de rechazo eliminada, datos de ajuste) no está disponible en la model card proporcionada.

El entrenamiento posterior a la abliteración se resume en una única cifra de fidelidad: divergencia KL de 0,0033 respecto al modelo original y una caída de negativas de 99/100 a 5/100 en el conjunto de evaluación del autor. No se detallan en la información disponible datos de entrenamiento del modelo semilla (número de tokens, composición del dataset, fases de RLHF, DPO o RL con verificación de recompensas). ggufvault añade únicamente la fase de cuantización: conversión estática K-quant con `llama.cpp` usando el corpus de calibración `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de equilibrar chat multiturno, tool calling, matemáticas con cadena de pensamiento y fragmentos de código.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y soporte de mensajes de sistema, usuario y asistente.
- Razonamiento explícito en modo Thinking: el modelo emite etiquetas think antes de la respuesta final; la plantilla embebida en el GGUF está marcada como "Thinking-Ready".
- Tool calling y function calling: la plantilla Jinja embebida declara una sección `# Tools` con firmas JSON y espera las llamadas dentro de etiquetas `tool_call` con el objeto `{"name": ..., "arguments": {...}}`.
- Razonamiento multi-paso y flujos de agente, respaldados por resultados en BFCL-v3 (71,2) y la familia TAU1/TAU2 del modelo semilla.
- Matemáticas y razonamiento competitivo: AIME25, HMMT25, LiveBench y OJBench evaluados en el checkpoint upstream.
- Generación de código: LiveCodeBench v6, CFEval y OJBench en las cifras del modelo semilla; el corpus de calibración incluye instrucciones de Python.
- Instrucciones complejas y escritura creativa: IFEval y WritingBench en la tabla del modelo upstream.
- Multilingüismo heredado de Qwen3: la model card de esta cuantización no enumera idiomas; la disponibilidad real por idioma debe verificarse contra la documentación de Qwen3.
- Modo decensado: reducción drástica de negativas, orientado a escenarios donde el filtrado del modelo original es un obstáculo.
- Comparación de tipografías y formatos de cuantización: K-quants estáticas para máxima compatibilidad y un repositorio i1-GGUF aparte con iQuants ponderados.

## Casos de uso

- Asistencia local en portátil sin GPU dedicada: los pesos Q4_K_M de un modelo de 4,02 B caben en memoria RAM y se ejecutan con Ollama o llama.cpp, lo que permite un asistente de razonamiento privado sin salida a Internet; la ventana de 256K deja margen sobrado para conversaciones y documentos extensos.
- Atención al cliente automatizada con contexto largo: el soporte de ChatML, la ventana de 262.144 tokens y el tool calling con etiquetas `tool_call` permiten encadenar consultas a una API de pedidos o CRM manteniendo el histórico completo de la conversación.
- Agentes de un solo proceso para retail y viajes: las métricas TAU1-Retail (66,1), TAU1-Airline (48,0), TAU2-Retail (53,5) y TAU2-Airline (58,0) del modelo semilla indican capacidad real de seleccionar herramientas y seguir políticas en dominios acotados, útil para prototipos de agentes ejecutados en máquinas modestas.
- Generación y revisión de código en pipelines de CI/CD: el modelo puede invocarse como servicio local con llama.cpp server o vLLM y conectarse a un bot de revisión de parches; el corpus de calibración con instrucciones de Python y gsm8k busca no degradar el rendimiento en código y matemáticas tras la cuantización.
- Tutoría y resolución de problemas de matemáticas y olimpiadas: los resultados AIME25 (81,3), HMMT25 (55,5) y LiveBench (71,8) del checkpoint Thinking-2507 lo sitúan por encima de las variantes previas de Qwen3-4B Thinking en razonamiento matemático, con coste de inferencia de 4 B de parámetros.
- Evaluación de seguridad y red teaming: una variante con 5/100 de negativas frente a 99/100 del original sirve para probar filtros, clasificadores de contenido y guardarraíles propios, midiendo cómo responde un modelo sin rechazos a entradas adversarias.
- Investigación en ingesta y anotación de documentos: con K-quants Q6_K o Q5_K_M se obtiene calidad cercana a la original para tareas de resumen y extracción, útil en entornos con datos sensibles que no pueden salir a una API externa.
- Despliegue embebido mediante LM Studio, Jan u Open WebUI: el autor distribuye los GGUF preparados para estos clientes, de modo que el modelo funciona como backend de texto sin necesidad de infraestructura adicional.

## Benchmarks y rendimiento

Cifras copiadas de la model card, correspondientes al modelo base heretic-org/Qwen3-4B-Thinking-2507-heretic y al checkpoint upstream Qwen/Qwen3-4B-Thinking-2507, antes de la cuantización:

| Metrica | Qwen3-4B-Thinking-2507-heretic | Qwen3-4B-Thinking-2507 |
|---|---|---|
| Divergencia KL | 0,0033 | 0 (por definición) |
| Negativas (refusals) | 5/100 | 99/100 |

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

Advertencias sobre estas cifras: la tabla no incluye los resultados de heretic-org/Qwen3-4B-Thinking-2507-heretic, solo su divergencia KL y su tasa de negativas; la columna "Qwen3-4B-Thinking-2507" corresponde al modelo original y, por tanto, las cifras no son necesariamente trasladables a la variante decensada. No hay mediciones de rendimiento específicas de los archivos GGUF (perplejidad por cuantización, throughput, degradación por nivel de compresión) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en pesos (sin contar KV cache): Q6_K en torno a 3,3-3,5 GB, Q5_K_M en torno a 2,8-3,0 GB, Q4_K_M en torno a 2,5-2,7 GB, calculados a partir de 4,02 B de parámetros; son estimaciones, no cifras publicadas por el autor.
- KV cache: con 262.144 tokens de contexto el coste de caché crece de forma lineal y puede superar con holgura el tamaño de los pesos; para uso real conviene limitar el contexto efectivo (por ejemplo 8K-32K) en GPU de consumo.
- GPU recomendadas: cualquier GPU de 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) ejecuta cómodamente Q4_K_M y Q5_K_M con contextos moderados; RTX 4090 o A6000 permiten mayor contexto y más concurrencia; A100/H100 son innecesarias para este tamaño salvo escenarios de alto batching o contexto muy largo.
- Cabe en CPU: sí. Con 4 B de parámetros, Q4_K_M o Q5_K_M funcionan en un portátil moderno con 8-16 GB de RAM usando llama.cpp u Ollama; Q6_K mejora la fidelidad si el contexto es corto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, Open WebUI y el ecosistema GGUF; el repositorio está etiquetado como `endpoints_compatible`, y el repositorio hermano `ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF` ofrece iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) para tamaños aún menores.
- Configuración de muestreo recomendada por el autor: `temperature=0.6`, `top_p=0.95`, `top_k=20`; requiere `--jinja` para que se aplique la plantilla de chat con sección de herramientas.
- Latencia y throughput: no disponibles. No hay cifras de tokens por segundo publicadas para ningún cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-heretic (este GGUF) | 4,02 B | 262.144 | Divergencia KL 0,0033; negativas 5/100 | Apache 2.0 | GGUF Q6_K/Q5_K_M/Q4_K_M e iQuant |
| Qwen/Qwen3-4B-Thinking-2507 | 4,02 B | 262.144 | MMLU-Pro 74,0; AIME25 81,3; BFCL-v3 71,2; negativas 99/100 | Apache 2.0 | Pesos safetensors originales |
| Qwen3-4B Thinking (versión previa) | 4,02 B | no disponible en la tabla | MMLU-Pro 70,4; AIME25 65,6; BFCL-v3 65,9 | Apache 2.0 | Disponible en el Hub de Qwen |
| Qwen3-30B-A3B Thinking | 30 B totales, MoE | no disponible en la tabla | MMLU-Pro 78,5; MMLU-Redux 89,5; BFCL-v3 69,1 | Apache 2.0 | Disponible en el Hub de Qwen |

Lectura de la comparativa: frente al checkpoint original, la variante heretic sacrifica fidelidad muy limitada (KL 0,0033) y reduce las negativas de 99/100 a 5/100; frente a Qwen3-4B Thinking previo, el checkpoint 2507 mejora en todas las categorías salvo en TAU2-Retail, donde la versión previa puntúa 38,6 frente a 53,5 del 2507; frente a Qwen3-30B-A3B Thinking, el modelo de 4 B queda por debajo en conocimiento (MMLU-Pro 74,0 frente a 78,5) pero lo supera en AIME25 (81,3 frente a 70,9), LiveCodeBench v6 (55,2 frente a 57,4 en contra), BFCL-v3 (71,2 frente a 69,1), IFEval (87,4 frente a 86,5) y WritingBench (83,3 frente a 77,0), con un coste de inferencia mucho menor. No hay cifras de benchmarks de terceros ni evaluaciones independientes de la variante heretic en la información disponible.

## Limitaciones y advertencias

- Sesgos: el proceso de abliteración elimina la dirección de rechazo del modelo original; aunque la divergencia KL frente al semilla es pequeña (0,0033), no se publica evaluación de sesgos sociales, toxicidad ni seguridad de la variante heretic, y el comportamiento fuera de dominio puede degradarse sin que existan métricas que lo documenten.
- Riesgo de alucinación: es un modelo de 4 B de parámetros; aunque sus números en MMLU-Pro (74,0) y GPQA (65,8) son altos para su tamaño, no hay medidas de calibración ni de tasa de alucinación en la ficha. El modo Thinking añade latencia y puede emitir cadenas de razonamiento erróneas antes de una respuesta incorrecta.
- Idiomas: la model card de esta cuantización no enumera idiomas soportados ("no disponibles"); el multilingüismo debe verificarse en la documentación de Qwen3 y la cuantización GGUF puede afectar de forma desigual a idiomas no mayoritarios.
- Licencia: los metadatos declaran Apache 2.0, pero el modelo base lo publica un tercero (heretic-org) bajo un supuesto de decensado; conviene revisar la licencia y las condiciones reales del repositorio base y de serie de Qwen3 antes de un uso comercial en producción, y documentar la procedencia en el registro de modelos.
- Uso responsable: un modelo con 5/100 de negativas no incorpora guardarraíles; cualquier despliegue orientado al público necesita filtros de entrada y salida, y el uso para contenido dañino o asesoramiento médico, legal o financiero sin supervisión no es aceptable.
- Contexto: los 262.144 tokens son el máximo nominal; el coste de KV cache en machine learning de consumo obliga a truncar el contexto efectivo, y no hay mediciones publicadas de degradación a contextos muy largos (lost in the middle, atención efectiva).
- Cuantización: la conversión K-quant introduce pérdida de precisión no cuantificada en la ficha; para tareas sensibles se recomienda Q6_K o los iQuants de mayor bit, y validar con un conjunto propio antes de sustituir al modelo en punto flotante.
- Rendimiento: no existen cifras de latencia, throughput ni memoria publicadas para estos archivos; la estimación de VRAM anterior es una derivación del tamaño de los pesos, no un dato del autor.
- Compatibilidad: la plantilla de chat requiere `--jinja` en llama.cpp para aplicar la sección de herramientas; sin ella, el tool calling puede fallar o malformarse.
- Trazabilidad: el repositorio no declara idiomas (`language: no disponible`), no detalla el dataset de entrenamiento del semilla y no ofrece evaluación independiente; tómese como un artefacto de cuantización, no como un modelo nuevo validado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF
- Modelo base (cuantizado): https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Checkpoint upstream de Qwen: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio hermano con iQuants ponderados: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración citado: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de matemáticas citado: https://huggingface.co/datasets/openai/gsm8k
- Dataset de código citado: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Paper, blog y demo oficiales: no disponibles en la información proporcionada.
