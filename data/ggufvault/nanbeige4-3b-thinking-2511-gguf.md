# ggufvault/Nanbeige4-3B-Thinking-2511-GGUF

## Resumen

Nanbeige4-3B-Thinking-2511-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4-3B-Thinking-2511, un modelo de lenguaje de 3,93 mil millones de parametros desarrollado por Nanbeige (equipo vinculado a BOSS直聘, la plataforma de empleo china) y cuantizado por el usuario ggufvault. El modelo emplea una arquitectura LlamaForCausalLM clasica con una ventana de contexto de 65.536 tokens y esta disenado para generacion de texto conversacional con modo de razonamiento ("thinking"), orientado a tareas de cadena de pensamiento.

La relevancia de esta publicacion reside en que ofrece versiones cuantizadas estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) listas para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite ejecutar un modelo de 3,93B con contexto de 64K en hardware de consumo. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

El modelo base pertenece a la familia Nanbeige4 y soporta ingles y chino, con plantilla de chat ChatML compatible con el formato de Qwen y preparada para razonamiento y llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 3.933.637.120 (3,93B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM, un transformer decoder-only denso de 3,93B parametros. La model card del repo cuantizado no detalla la composicion del dataset de entrenamiento del modelo base ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada. Si se indica que el modelo base es Nanbeige/Nanbeige4-3B-Thinking-2511, derivado a su vez de Nanbeige/Nanbeige4-3B-Base.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp sobre un corpus de calibracion denominado "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)". La composicion del dataset de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multi-turno, llamadas a funciones/herramientas, razonamiento matematico y fragmentos de codigo. La plantilla de chat es ChatML (compatible con Qwen y "thinking-ready"), con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Modo de razonamiento ("thinking") orientado a cadena de pensamiento, segun la nomenclatura del modelo.
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>` en la plantilla de chat.
- Soporte de razonamiento multi-paso con llamadas encadenadas a herramientas (la plantilla Jinja2 incluye logica de `multi_step_tool`).
- Capacidades matematicas y de codigo inferidas del corpus de calibracion (GSM8K, instrucciones de codigo Python), aunque no se publican resultados especificos en la informacion disponible.
- Ventana de contexto de 65.536 tokens, adecuada para documentos largos y conversaciones extensas.
- Compatibilidad con ecosistemas de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada en chino e ingles: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener historial extenso de cliente y documentacion de producto en una sola ventana.
- Asistentes locales con tool calling: gracias a la plantilla ChatML con soporte de `<tools>` y `<tool_call>`, se puede integrar en agentes que consultan APIs, bases de datos o servicios externos desde un portatil o estacion de trabajo sin GPU dedicada de gran tamano.
- Generacion de codigo en pipelines de desarrollo: el modelo puede asistir en autocompletado, explicacion y generacion de fragmentos Python (su calibracion incluye instrucciones de codigo), desplegable via Ollama o llama.cpp en entornos de desarrollo.
- Razonamiento matematico asistido: el modo "thinking" y la calibracion con GSM8K lo hacen adecuado para resolver problemas aritmeticos paso a paso en herramientas educativas o de analisis.
- Despliegue en edge y entornos con privacidad de datos: al ser un modelo de 3,93B cuantizado a Q4_K_M, puede ejecutarse en CPU o GPU de consumo, lo que permite procesar datos sensibles sin salida a la nube.
- Chatbot embebido en aplicaciones de escritorio: la compatibilidad con LM Studio, Jan y Open WebUI facilita integrarlo como backend local en aplicaciones de productividad o asistentes personales.
- Evaluacion e investigacion de modelos "thinking" pequenos: util para investigadores que necesitan comparar el comportamiento de razonamiento de un modelo de 3,93B con ventana de 64K frente a alternativas mayores, sin requerir infraestructura de datacenter.

## Benchmarks y rendimiento

La model card del repo cuantizado incluye imagenes de rendimiento del modelo base (`nbg_performance.png`) pero no presenta cifras numericas en texto. No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada segun cuantizacion, solo pesos): Q8_0 ~4,2 GB; Q6_K ~3,3 GB; Q5_K_M ~2,8 GB; Q4_K_M ~2,4 GB. A estos valores hay que sumar la memoria del contexto KV, que crece con los 65.536 tokens de ventana.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M/Q5_K_M con contexto moderado; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores permiten contextos largos y mayor throughput. Para Q8_0 y contextos completos de 64K se recomienda 12 GB o mas.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070 y similares con cuantizaciones Q4_K_M o Q5_K_M; en CPU con llama.cpp tambien es viable aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2511-GGUF | 3,93B | 65.536 | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 (ampliable) | Apache 2.0 | HF, GGUF, Ollama |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 | Llama 3.2 Community | HF, GGUF, Ollama |
| Phi-3.5-mini-instruct | 3,82B | 131.072 | MIT | HF, GGUF, Ollama |

La comparativa se basa en datos publicos de esos modelos; no se dispone de resultados de benchmarks del Nanbeige4-3B en la informacion proporcionada para comparar rendimiento numerico. Destaca su contexto de 64K y su licencia Apache 2.0, en linea con Qwen2.5-3B y por encima de la licencia comunitaria de Llama 3.2.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente en ingles y chino, puede presentar sesgos culturales y linguisticos hacia esos idiomas.
- Riesgo de alucinacion: inherente a modelos de 3,93B; el modo "thinking" no garantiza correccion factual.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.
- Caveats para produccion: la cuantizacion K-Quant introduce perdida de precision frente al modelo base en safetensors; para tareas sensibles a precision conviene evaluar Q8_0 o el modelo original. El repo cuantizado no publica evaluaciones comparativas de calidad tras la cuantizacion.
- La plantilla de chat incluye instrucciones por defecto en chino cuando no se proporciona system prompt, lo que puede afectar el comportamiento en despliegues sin prompt de sistema explicito.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2511
- Modelo base upstream: https://huggingface.co/Nanbeige/Nanbeige4-3B-Base
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
