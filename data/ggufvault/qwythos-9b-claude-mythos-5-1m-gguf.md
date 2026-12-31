# ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M-GGUF es la version cuantizada en formato GGUF del modelo empero-ai/Qwythos-9B-Claude-Mythos-5-1M, una adaptacion afinada mediante SFT sobre la base Qwen/Qwen3.5-9B. La publica el usuario ggufvault y esta pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo declara capacidades de razonamiento, function calling, tool use y contexto largo de hasta 1M de tokens, con un enfoque "uncensored" y orientado a conversacion.

El modelo tiene 8.953.803.264 parametros en los metadatos del Hub (la model card indica 9.41B) y una arquitectura Qwen3_5ForConditionalGeneration. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines propios. Su relevancia actual radica en que ofrece un modelo de ~9B con ventana de contexto declarada de 1M y soporte de herramientas, empaquetado en cuantizaciones K-quant estaticas listas para consumir en hardware de consumo.

Esta ficha se centra en la version GGUF; los datos de entrenamiento y capacidades del modelo base se infieren de la model card del repositorio cuantizado y de los tags asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parametros totales | 8.953.803.264 (metadatos Hub); 9.41B segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M tokens (segun tags y nombre del modelo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticas); IQ4_NL, IQ4_XS, IQ3_M en repo i1 separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, es decir, un transformer decoder-only de la familia Qwen 3.5. El modelo base empero-ai/Qwythos-9B-Claude-Mythos-5-1M se ha afinado mediante SFT (supervised fine-tuning) sobre Qwen/Qwen3.5-9B, segun los tags del repositorio. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset de SFT ni si hubo fases de RLHF o DPO.

La cuantizacion se ha realizado con llama.cpp mediante K-quants estaticas. El corpus de calibracion es "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se usaron 40 chunks de 512 tokens (~20.480 tokens de calibracion), una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico y codigo. La plantilla de chat es ChatML (Qwen / Thinking-Ready) copiada del modelo base, con 7.950 caracteres y compatible con `--jinja`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento y modo "thinking" (etiquetas think) segun los tags reasoning y Thinking-Ready de la plantilla.
- Soporte de function calling y tool use mediante bloques `<tool_call>` con argumentos JSON.
- Capacidades de agente y razonamiento multi-paso derivadas del soporte de herramientas.
- Contexto largo declarado de hasta 1M tokens (tag 1M-context y long-context).
- Generacion de codigo y resolucion de problemas matematicos (por el calibrado con gsm8k y code instructions).
- Modelo marcado como "uncensored", con menor rechazo en dominios sensibles.
- Capacidades de vision y video potenciales segun la plantilla Jinja2 (menciona `<|vision_start|>` y `<|video_pad|>`), aunque no se confirma en la model card.
- Multilingue: solo ingles declarado; no se garantiza soporte de otros idiomas.

## Casos de uso

- Asistente local en ingles para desarrollo: el modelo puede ejecutarse con Ollama o llama.cpp en un portatil o estacion de trabajo y servir como copiloto de chat para consultas tecnicas y generacion de codigo, aprovechando su soporte de tool calling para integrarse con herramientas locales.
- Agente con function calling en pipelines internos: gracias a la plantilla ChatML con bloque `<tool_call>` y argumentos JSON, puede orquestar llamadas a APIs (busqueda, calculo, acceso a bases de datos) en flujos multi-paso.
- Analisis de documentos largos: el contexto declarado de 1M tokens permite cargar manuales, contratos o repositorios completos y hacer preguntas sobre ellos sin trocear, siempre que el hardware soporte la ventana completa.
- Generacion y revision de codigo en CI/CD: el modelo puede integrarse en scripts que revisen diffs o generen tests, usando la cuantizacion Q4_K_M o Q5_K_M para reducir requisitos de VRAM en runners con GPU limitada.
- Razonamiento matematico asistido: su calibracion con gsm8k y el modo thinking permiten resolver problemas paso a paso en entornos educativos o de analisis, siempre con verificacion humana.
- Chat sin filtros en entornos controlados: la etiqueta "uncensored" lo hace adecuado para investigacion sobre seguridad, red teaming o generacion de contenido que otros modelos rechazan, bajo responsabilidad del operador.
- Despliegue en LM Studio o Jan para pruebas de concepto: la disponibilidad de Q4_K_M y Q5_K_M permite ejecutarlo en GPUs de consumo para evaluar su comportamiento antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto): Q8_0 ~10-11 GB, Q6_K ~8-9 GB, Q5_K_M ~7-8 GB, Q4_K_M ~6-7 GB. El contexto de 1M tokens anade una huella de KV cache muy significativa que puede superar la de los propios pesos.
- GPU recomendadas: para Q8_0, RTX 4090 (24 GB) o A100/H100 para contextos largos; para Q4_K_M, RTX 4070 Ti / 4080 (12-16 GB) son suficientes en contexto corto.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4_K_M o Q5_K_M y contextos moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-GGUF | ~9B | 1M (declarado) | apache-2.0 | GGUF K-quants, uncensored, tool use |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Modelo base oficial de la familia Qwen 3.5 |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | ~9B | 1M (declarado) | apache-2.0 | Version sin cuantizar del mismo modelo |
| ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF | ~9B | 1M (declarado) | apache-2.0 | Variante con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado.
- El contexto de 1M tokens es una declaracion del modelo; su calidad efectiva en ventanas muy largas no esta verificada con benchmarks publicados.
- La etiqueta "uncensored" implica menor rechazo en contenidos sensibles; el operador debe aplicar sus propias politicas de moderacion en produccion.
- Riesgo de alucinacion inherente a modelos de ~9B; conviene validar salidas en dominios criticos.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de derivacion deben verificarse por el usuario.
- La cuantizacion Q4_K_M y Q5_K_M introduce perdida de precision; para tareas sensibles se recomienda Q8_0 o el modelo sin cuantizar.
- La plantilla Jinja2 menciona vision y video, pero no hay confirmacion de que el modelo tenga capacidades multimodales reales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Modelo upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iQuants: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
