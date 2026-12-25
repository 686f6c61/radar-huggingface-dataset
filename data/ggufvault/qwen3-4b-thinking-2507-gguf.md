# ggufvault/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Qwen3-4B-Thinking-2507-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-4B-Thinking-2507, desarrollado originalmente por Alibaba Qwen y convertida a cuantizacion estatica K-Quant por el usuario ggufvault. Se trata de un modelo de lenguaje de 4.022 millones de parametros con arquitectura Qwen3ForCausalLM (transformer causal), disenado especificamente para razonamiento con modo "thinking" y con una ventana de contexto de 262.144 tokens.

El modelo resuelve el problema de desplegar un LLM de razonamiento de ~4B en hardware de consumo: al ofrecer cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M en GGUF, permite ejecutarlo en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPUs de datacenter. La relevancia actual radica en que la version 2507 mejora notablemente a la Qwen3-4B Thinking original en razonamiento matematico (AIME25 pasa de 65,6 a 81,3) y en tareas de agente (TAU2-Retail de 38,6 a 53,5), acercandose a modelos mucho mayores como Qwen3-30B-A3B Thinking.

La licencia Apache 2.0 y el formato GGUF lo hacen especialmente adecuado para integracion local en aplicaciones de produccion con requisitos de privacidad o sin acceso a API en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 emplea la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only con 4.022 millones de parametros. La variante "Thinking" incorpora un modo de razonamiento extendido mediante etiquetas think en la plantilla de chat ChatML, que permite al modelo generar cadenas de razonamiento antes de la respuesta final. La ventana de contexto alcanza 262.144 tokens, lo que habilita tareas de contexto muy largo como analisis de documentos extensos o conversaciones multi-turno prolongadas.

La cuantizacion GGUF se realizo mediante llama.cpp con metodo K-Quant estatico. El corpus de calibracion empleado por ggufvault es "bartowski_v6" (GGUFVault v6 Hybrid, combinando chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada busca preservar el rendimiento en dominios diversos tras la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML (Qwen / Thinking-Ready).
- Razonamiento extendido en modo thinking mediante etiquetas think.
- Razonamiento matematico y de competicion (AIME25: 81,3; HMMT25: 55,5).
- Generacion de codigo (LiveCodeBench v6: 55,2; CFEval: 1852).
- Tool calling y function calling con formato XML estandarizado (`<tool_call>`).
- Soporte de agentes y razonamiento multi-paso (BFCL-v3: 71,2; TAU1 y TAU2 en Retail y Airline).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ajuste a instrucciones (IFEval: 87,4) y escritura creativa (WritingBench: 83,3).
- Compatibilidad con endpoints compatibles con la API de transformers/OpenAI.

## Casos de uso

- Asistente de razonamiento local en portatil: ejecutado en Ollama o LM Studio con cuantizacion Q4_K_M, cabe en una GPU de 8 GB de VRAM y permite razonamiento extendido sin conexion a internet, ideal para entornos con requisitos de privacidad.
- Generacion de codigo asistida en IDE: el modelo soporta tool calling con `<tool_call>` y puede integrarse en flujos de autocompletado o revision de codigo via llama.cpp o el servidor de Ollama con la plantilla Jinja correcta.
- Agentes autonomos multi-paso: su buen rendimiento en BFCL-v3 (71,2) y TAU1/TAU2 lo hace apto para agentes que invocan funciones, consultan APIs y encadenan pasos con hasta 262.144 tokens de contexto.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite procesar informes largos, codigo de repositorios completos o contratos extensos sin trocear, con razonamiento previo a la conclusion.
- Tutoria matematica interactiva: los resultados en AIME25 (81,3) y HMMT25 (55,5) lo hacen util para explicar problemas de competicion paso a paso en modo thinking.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo, combinado con tool calling para consultar sistemas de ticketing o bases de conocimiento.

## Benchmarks y rendimiento

Los resultados proceden del modelo base Qwen/Qwen3-4B-Thinking-2507 (cifras de referencia previas a la cuantizacion):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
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

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (4,02B parametros): Q8_0 ronda los 4,5-5 GB; Q6_K los 3,5-4 GB; Q5_K_M los 3-3,5 GB; Q4_K_M los 2,5-3 GB (sin contar cache KV, que aumenta con la longitud de contexto).
- La cache KV para 262.144 tokens puede requerir VRAM adicional significativa; en la practica conviene reducir el contexto efectivo o usar cuantizacion de cache KV.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM es suficiente para Q4_K_M o Q5_K_M; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB permiten cuantizaciones altas y contextos largos. En datacenter, A100, H100 o L40S permiten Q8_0 con contexto extendido.
- Cabe en GPUs de consumo: si, incluso en tarjetas de 8 GB con Q4_K_M; en equipos sin GPU funciona en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el autor indica compatibilidad con endpoints compatibles y --jinja para la plantilla.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (este, GGUF) | 4,02B | 262.144 | AIME25 81,3; IFEval 87,4; BFCL-v3 71,2 | Apache 2.0 | GGUF en HF, runner via llama.cpp/Ollama |
| Qwen3-4B Thinking (version previa) | ~4B | no disponible | AIME25 65,6; IFEval 81,9; BFCL-v3 65,9 | Apache 2.0 | safetensors y GGUF |
| Qwen3-30B-A3B Thinking | 30B (MoE, ~3B activos) | no disponible | MMLU-Pro 78,5; AIME25 70,9; IFEval 86,5 | Apache 2.0 | safetensors y GGUF |

La version 2507 mejora de forma consistente a la Qwen3-4B Thinking original en todas las categorias y se acerca, y en algunos benchmarks supera (AIME25, HMMT25, IFEval, WritingBench, BFCL-v3, TAU1/TAU2), a la variante MoE de 30B con solo 3B activos. La licencia Apache 2.0 es comun a toda la familia Qwen3, lo que facilita el uso comercial.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de razonamiento: las cadenas de pensamiento extensas pueden reforzar errores con aparente coherencia interna.
- Idiomas soportados no especificados en la informacion proporcionada; no asumir multilingue sin validar.
- El modo thinking incrementa el coste de tokens generados y la latencia; en tareas simples puede ser contraproducente.
- La cuantizacion introducira degradacion respecto al modelo base; los benchmarks tabulados son del modelo sin cuantizar, no de los GGUF.
- La plantilla de chat debe usarse correctamente (ChatML con etiquetas think y `<tool_call>`); usarla mal degrada el rendimiento.
- La ventana de 262.144 tokens requiere gestion cuidadosa de VRAM; contextos largos pueden provocar OOM en GPUs de consumo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso de licencia del modelo base.
- Calibration corpus del cuantizador es una mezcla externa (bartowski_v6); la calidad de la cuantizacion depende de su representatividad respecto a los casos de uso reales.
- Fecha de creacion del repo (diciembre de 2026) y autor ggufvault: conviene verificar actualizaciones recientes antes de desplegar en produccion.

## Enlaces

- Repo GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repo i-Quants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Brand assets del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
