# ggufvault/Qwen3-1.7B-Base-GGUF

## Resumen

Qwen3-1.7B-Base-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-1.7B-Base, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 1,72 mil millones de parametros con arquitectura Qwen3ForCausalLM y una ventana de contexto maxima de 32.768 tokens, distribuido bajo licencia Apache 2.0. La cuantizacion se ha realizado con llama.cpp en variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M).

El interes practico de esta publicacion reside en que permite ejecutar un modelo Qwen3 de tamano pequeno en hardware de consumo mediante runtimes como llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de GPU de datacenter. Al estar construido sobre la variante Base (no instruct), el modelo esta orientado a continuacion de texto y a servir como punto de partida para fine-tuning, aunque la plantilla de chat ChatML incluida y el soporte de tool calling en la plantilla Jinja permiten tambien uso conversacional.

El repositorio ocupa 5,9 GB e incluye los cuatro niveles de cuantizacion mencionados, con una plantilla de chat Jinja2 embebida en el tokenizer del GGUF que contempla etiquetas think, llamadas a herramientas y respuestas multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 1.720.574.976 (1,72 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); libreria declarada transformers |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), con soporte --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 5,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B-Base, un transformer causal de 1,72 B de parametros con ventana de contexto de 32.768 tokens. Esta publicacion no reentrena el modelo: aplica una conversion a GGUF mediante llama.cpp con cuantizacion K-Quant estatica en cuatro niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M). La model card no detalla la composicion del dataset de preentrenamiento del modelo base ni si hubo fases de RLHF o DPO; esos datos corresponden a la ficha del modelo original Qwen/Qwen3-1.7B-Base, no a este repositorio de cuantizacion.

La informacion especifica de este repositorio se centra en el corpus de calibracion empleado para generar los cuants: la mezcla "bartowski_v6 / GGUFVault v6 Hybrid", compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio que cubre chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. La plantilla Jinja2 embebida gestiona razonamiento con etiquetas think, tool calling en XML `<tool_call>` y conversaciones multi-paso con `<tool_response>`.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (modelo Base), adecuada para completar prompts y para fine-tuning posterior.
- Razonamiento y matematicas: el corpus de calibracion incluye GSM8K y la plantilla contempla cadenas de pensamiento mediante etiquetas think.
- Generacion de codigo: el corpus de calibracion incorpora instrucciones de Python, y la plantilla admite bloques de codigo en las respuestas.
- Tool calling / function calling: la plantilla Jinja2 define el formato `<tools>` y `<tool_call>` con argumentos JSON, compatible con `--jinja` en llama.cpp.
- Soporte de agentes y razonamiento multi-paso: la plantilla distingue mensajes de usuario de respuestas de herramienta (`<tool_response>`) y reconstruye el historial de llamadas.
- Capacidades multilingues: no disponible; la model card no declara la lista de idiomas.
- Modo thinking: la plantilla reconoce y separa `reasoning_content` de la respuesta final mediante etiquetas think.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente local en escritorio: ejecutado con Ollama o LM Studio, el modelo puede mantener conversaciones multi-turno con hasta 32.768 tokens de contexto en un portatil con GPU de consumo, usando la cuantizacion Q4_K_M para minimizar huella de memoria.
- Prototipado de agentes con tool calling: la plantilla Jinja incluida en el GGUF permite exponer funciones al modelo en formato `<tool_call>` JSON, de modo que un agente local puede encadenar llamadas a herramientas y procesar `<tool_response>` sin escribir un parser propio.
- Generacion y autocompletado de codigo en entornos sin conexion: con Q5_K_M o Q6_K y el corpus de calibracion que incluye instrucciones de Python, el modelo sirve para completar funciones y snippets en IDE locales o pipelines de revision.
- Fine-tuning como base: al ser la variante Base, es un punto de partida para ajuste supervisado o LoRA en tareas especificas (clasificacion, extraccion, resumen) con requisitos de VRAM reducidos.
- Razonamiento matematico de apoyo: la inclusion de GSM8K en la calibracion y el soporte de etiquetas think permiten usarlo en cuadernos de resolucion paso a paso de problemas aritmeticos.
- Servicio de inferencia ligero en CPU: con llama.cpp o vLLM en configuracion CPU-only, el modelo puede atender tareas de generacion de texto de baja concurrencia en servidores sin GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo base, lo que permite medir la degradacion de calidad frente al ahorro de memoria en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun 1,72 B de parametros y cuantizacion K-Quant): Q8_0 en torno a 1,8-2,0 GB; Q6_K en torno a 1,4-1,6 GB; Q5_K_M en torno a 1,2-1,4 GB; Q4_K_M en torno a 1,0-1,2 GB. A esas cifras hay que sumar la memoria del contexto KV, que crece con los 32.768 tokens de ventana.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente, aunque para este tamano las GPU de consumo son el objetivo realista.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y, para el formato original, transformers; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Base-GGUF (este) | 1,72 B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion de Qwen3-1.7B-Base por ggufvault |
| Qwen/Qwen3-1.7B-Base | 1,72 B | 32.768 | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| ggufvault/Qwen3-1.7B-Base-i1-GGUF | 1,72 B | 32.768 | Apache 2.0 | GGUF (iMatrix iQuant: IQ4_NL, IQ4_XS, IQ3_M) | Mismo modelo con cuantizacion iQuant ponderada |
| Otros modelos de ~1-2 B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos especificos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,72 B; el tamano reducido limita la fiabilidad en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto o idioma: la ventana es de 32.768 tokens, pero el uso intensivo de contexto largo incrementa la memoria KV; no se declara la lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; conviene revisar las condiciones del modelo base Qwen/Qwen3-1.7B-Base.
- Es un modelo Base, no instruct: sin fine-tuning adicional puede no seguir instrucciones de forma fiable; la plantilla ChatML incluida ayuda pero no garantiza comportamiento de asistente.
- La cuantizacion introduce perdida de precision frente al modelo original; Q4_K_M es la variante mas agresiva incluida y puede degradar tareas sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del resultado de la cuantizacion.
- La plantilla Jinja2 embebida es extensa y requiere un runtime con soporte `--jinja` (llama.cpp reciente) para funcionar correctamente con tool calling y etiquetas think.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Variante iQuant: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions 18k Alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
