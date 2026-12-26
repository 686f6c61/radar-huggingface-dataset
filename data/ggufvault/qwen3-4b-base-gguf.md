# ggufvault/Qwen3-4B-Base-GGUF

## Resumen

Qwen3-4B-Base-GGUF es la version cuantizada en formato GGUF del modelo base Qwen/Qwen3-4B-Base, publicada por el usuario ggufvault. Se trata de un transformer de tipo causal LM (arquitectura Qwen3ForCausalLM) con 4.022.468.096 parametros (aproximadamente 4,02 B) y una ventana de contexto maxima de 32.768 tokens. El modelo original lo desarrolla el equipo Qwen, mientras que esta distribucion se limita a realizar la conversion y cuantizacion estatica con llama.cpp.

El paquete resuelve el problema de desplegar un modelo de 4 B en entornos locales sin GPU de gran capacidad: ofrece cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M listas para usar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Es relevante ahora porque las cuantizaciones K-quant mantienen buena parte de la precision del modelo en pesos de 4 a 8 bits, lo que permite ejecutar un modelo de 4 B y 32 K de contexto en GPUs consumer. El repositorio suma 1920 descargas y ocupa 13,3 GB en total, lo que corresponde a la suma de las cuatro variantes publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de la familia Qwen3, con 4,02 B de parametros y una ventana de contexto de 32.768 tokens. Esta ficha no modifica la arquitectura: aplica una conversion estatica a K-quants con llama.cpp, generando cuatro niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M y Q4_K_M). La plantilla de chat empleada es ChatML con soporte de etiquetas think, copiada de Qwen/Qwen3-4B-Base (4.116 caracteres, compatible con `--jinja`), lo que implica que el formato de prompt incluye `<|im_start|>` y `<|im_end|>` como tokens de parada.

Para el proceso de cuantizacion se utiliza un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid, con mezcla de chat, herramientas, codigo y cadena de pensamiento). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, combinando conversacion multi-turno, function calling, matematicas con razonamiento y fragmentos de codigo. No se dispone de informacion sobre el entrenamiento del modelo base en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto autoregresiva en el formato ChatML de Qwen, con soporte de system prompt y turnos multi-turno.
- Soporte de function calling / tool calling mediante etiquetas XML `<tool_call>` y `<tools>`, con plantilla Jinja que serializa las herramientas a JSON.
- Soporte de razonamiento paso a paso mediante etiquetas think, gestionado por la plantilla de chat (campos `reasoning_content` y extraccion del contenido previo y posterior a las etiquetas think).
- Razonamiento matematico y de sentido comun potenciado por la calibracion sobre GSM8K.
- Generacion de codigo, reforzada por la calibracion sobre instrucciones de Python.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Compatibilidad con endpoints compatibles (marcado en los tags como `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para incluir un historial prolongado o una base de conocimiento extensa en el prompt de sistema; la plantilla ChatML permite integrar instrucciones de tono y politicas.
- Asistentes de programacion locales: la calibracion sobre instrucciones de Python y codigo hace adecuado el modelo para autocompletado, generacion de funciones y explicacion de fragmentos, ejecutandose con llama.cpp o Ollama sin salir de la maquina del desarrollador.
- Agentes con function calling: la plantilla Jinja incluye soporte de `<tools>` y `<tool_call>`, por lo que puede integrarse en pipelines de agente que llamen a APIs o scripts externos y encadenen varios pasos, con la limitacion de la ventana de 32.768 tokens.
- Resolucion de problemas matematicos en local: la calibracion sobre GSM8K y el soporte de etiquetas think permiten obtener cadenas de razonamiento antes de la respuesta final, util en entornos docentes o de analisis sin conexion.
- Generacion de resumenes y extraccion de informacion en documentos de hasta 32 K tokens, por ejemplo contratos o informes, aprovechando la variante Q4_K_M para no exigir mucha VRAM.
- Prototipado rapido en LM Studio, Jan u Open WebUI: al ser GGUF con chat template embebida, se puede cargar el archivo Q4_K_M en un portatil con GPU consumer y obtener un chat interactivo sin escribir codigo.
- Servicio self-hosted con Ollama: el modelo se descarga y ejecuta con una linea de comando, lo que sirve para pruebas internas de RAG o de evaluacion de prompts antes de pasar a modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02 B de parametros): aproximadamente 4,5-5 GB en Q8_0, 3,5-4 GB en Q6_K, 3-3,5 GB en Q5_K_M y 2,5-3 GB en Q4_K_M, asumiendo pesos mas overhead de contexto y KV cache; con 32.768 tokens de contexto la KV cache puede anadir varios GB segun la cuantizacion.
- GPUs recomendadas: RTX 4090 o superior (capacidad sobrada para Q8_0 con contexto completo), RTX 3080/4070 para Q6_K y Q5_K_M, RTX 3060 12 GB o RTX 4060 8 GB para Q4_K_M.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas para las variantes Q4_K_M y Q5_K_M; las variantes Q6_K y Q8_0 requieren 8-12 GB para evitar offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y, por los tags, endpoints compatibles. El repositorio esta pensado para runtimes que consumen GGUF y la plantilla ChatML embebida con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Base-GGUF (esta ficha) | 4,02 B | 32.768 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Base | 4,02 B | 32.768 | pesos completos (safetensors) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base i1-GGUF (ggufvault) | 4,02 B | 32.768 | IQ4_NL, IQ4_XS, IQ3_M y otras imatrix | Apache 2.0 | GGUF en Hugging Face |
| Modelos comparables genericos (Llama, Mistral 4 B) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La alternativa mas directa de la misma guia es la variante i1-GGUF del mismo autor, que ofrece cuantizaciones imatrix con peso ponderado para comprimir mas alla de Q4_K_M. No se dispone de datos de benchmark que permitan comparar el rendimiento entre cuantizaciones o frente a otros modelos.

## Limitaciones y advertencias

- Es un modelo base: aunque incluye plantilla ChatML y soporte de etiquetas think, no se ha verificado en la informacion disponible un ajuste conversacional especifico; la calidad de las respuestas dependera del prompt y puede degradarse en tareas alineadas.
- La calibracion K-quant introduce perdida de precision frente al modelo original, mas acusada en Q4_K_M que en Q8_0; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de 4 B, especialmente en contexto largo cercano a los 32.768 tokens.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue fuera del ingles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene conservar los avisos de atribucion del modelo base.
- El aviso de la model card indica que las cuantizaciones iQuants (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) se publican en un repositorio separado y no estan incluidas aqui.
- La plantilla Jinja muestra soporte de `<tool_call>` y etiquetas think; conviene validar con el runtime concreto (Ollama, LM Studio) que la plantilla se aplica correctamente, ya que requiere `--jinja`.
- No hay datos sobre latencia, throughput ni benchmarks; las estimaciones de hardware son aproximadas y deben validarse en el despliegue real.

## Enlaces

- [Hugging Face: ggufvault/Qwen3-4B-Base-GGUF](https://huggingface.co/ggufvault/Qwen3-4B-Base-GGUF)
- [Modelo base: Qwen/Qwen3-4B-Base](https://huggingface.co/Qwen/Qwen3-4B-Base)
- [Variante iQuant: ggufvault/Qwen3-4B-Base-i1-GGUF](https://huggingface.co/ggufvault/Qwen3-4B-Base-i1-GGUF)
- [Perfil de ggufvault](https://huggingface.co/ggufvault)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
