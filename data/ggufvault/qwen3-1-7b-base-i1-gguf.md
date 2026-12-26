# ggufvault/Qwen3-1.7B-Base-i1-GGUF

## Resumen

Qwen3-1.7B-Base-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo base Qwen3-1.7B-Base de Alibaba Qwen, publicado por el usuario ggufvault. No se trata de un modelo nuevo, sino de una reedición cuantizada del modelo de 1,72 mil millones de parámetros de la familia Qwen3, pensada para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un language model de tamaño pequeño pero con ventana de contexto larga (32.768 tokens) en hardware de consumo. Las cuantizaciones disponibles son de tipo IQ4_NL, IQ4_XS e IQ3_M, calibradas con el corpus bartowski_v6 (mezcla de chat, tool calling, código y chain-of-thought) y con protección de tensores de salida/embeddings en Q8_0.

Su relevancia actual reside en que permite desplegar en local un modelo base con arquitectura Qwen3ForCausalLM, plantilla ChatML compatible con tool calling y etiquetas think, bajo licencia Apache 2.0, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 1.720.574.976 (~1,72B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizacion imatrix no lineal compacta con proteccion Q8_0 en output/embedding); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B-Base de Alibaba Qwen, con arquitectura Qwen3ForCausalLM: un transformer causal decoder-only con ventana de contexto maxima de 32.768 tokens. No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

La cuantizacion se realizo con llama.cpp mediante el metodo imatrix i1-GGUF de ggufvault. El perfil de proteccion de tensores (sota_protect, corpus de referencia bartowski_v6) combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de preservar calidad en chat multi-turno, function calling, matematicas y codigo. La plantilla de chat ChatML se copia del modelo base, con soporte de `--jinja` y tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto autoregresiva en modo completion y chat (formato ChatML).
- Tool calling / function calling mediante bloques `<tool_call>` con JSON de nombre y argumentos.
- Compatibilidad con plantillas que incluyen etiquetas think (reasoning_content) en la plantilla Jinja embebida.
- Razonamiento multi-paso en modo conversacional con historial de mensajes.
- Capacidad de generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Capacidad matematica (corpus de calibracion con GSM8K).
- Multilingue: no disponible; no se aporta lista de idiomas soportados.

## Casos de uso

- Asistente local en portatil o estacion de trabajo: el modelo cabe en memoria con cuantizacion IQ3_M o IQ4_XS y puede ejecutarse con Ollama o llama.cpp sin GPU dedicada, sirviendo como chat de proposito general con 32.768 tokens de contexto.
- Generacion de codigo asistida offline: util en entornos air-gapped donde no se permite enviar codigo a la nube; con 1,72B y cuantizacion IQ4_NL el modelo produce completions razonables en lenguajes comunes, aunque con menor precision que modelos mayores.
- Automatizacion de agentes con function calling: la plantilla Jinja embebida expone ya el formato `<tool_call>` con argumentos JSON, lo que permite conectarlo a frameworks como LangChain o LlamaIndex para tareas de consulta a APIs y orquestacion simple de herramientas.
- Resumen y extraccion de informacion sobre documentos largos: aprovechando los 32.768 tokens de ventana, se pueden procesar contratos, informes o articulos completos en una sola pasada con cuantizacion IQ4_XS (menor huella de memoria, mayor contexto util).
- Prototipado de pipelines de razonamiento con etiquetas think: la plantilla reproduce el comportamiento de chat con bloques de razonamiento; util para experimentar con decodificacion que separa razonamiento y respuesta en un modelo pequeño.
- Educacion y evaluacion de infraestructura: al ser un modelo de 1,72B con licencia Apache 2.0, es adecuado para pruebas comparativas de cuantizaciones (IQ4_NL frente a IQ4_XS frente a IQ3_M) y para medir latencia y calidad en hardware modesto.
- Despliegue en borde (edge) con LM Studio o Jan: para aplicaciones de escritorio que necesitan un modelo de chat local sin conexion, con la ventaja de que el formato GGUF es directamente compatible con estas herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de perplejidad para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para IQ3_M (~2 GB en tamaño de archivo con overhead), ~1,2-1,5 GB para IQ4_XS y ~1,5-2 GB para IQ4_NL, considerando pesos mas cache KV para 32.768 tokens.
- GPU recomendadas: cualquier GPU con >= 2-4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 3060 Ti/4070 o superiores sobran para IQ4; una GTX 1650 de 4 GB puede funcionar con IQ3_M.
- Cabe en consumer GPU: si, incluidos portatiles con GPU integrada de 4 GB o incluso en CPU pura con RAM >= 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la propia model card; la plantilla ChatML permite `--jinja` para tool calling.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-1.7B-Base-i1-GGUF (este) | 1,72B | 32.768 tokens | apache-2.0 | Hugging Face, ggufvault |
| Qwen/Qwen3-1.7B-Base | 1,72B | 32.768 tokens | apache-2.0 | Pesos originales en safetensors, Hugging Face |
| ggufvault/Qwen3-1.7B-Base-GGUF | 1,72B | 32.768 tokens | apache-2.0 | K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo autor |
| Otros modelos base de ~1-2B | no disponible | no disponible | no disponible | no disponible |

El unico comparativo directamente documentado es frente al modelo base original (mismos parametros y contexto, sin cuantizar) y frente a la variante K-quant del mismo autor, que emplea cuantizaciones estaticas en lugar de imatrix IQ.

## Limitaciones y advertencias

- Es un modelo base (no instruct) cuantizado: para uso conversacional conviene aplicar la plantilla ChatML y, en su caso, ajuste fino; el comportamiento de chat y tool calling depende de la plantilla embebida.
- Riesgo de alucinacion propio de un modelo de 1,72B: el tamaño limita la fiabilidad en tareas de razonamiento complejo y en datos factuales.
- Idiomas soportados no disponibles: no se proporciona lista; el comportamiento multilingue puede variar y no esta documentado para esta edicion.
- Cuantizacion IQ3_M conlleva perdida de calidad apreciable frente a IQ4_XS/IQ4_NL; se recomienda validar tareas concretas antes de usar IQ3_M en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial siempre que se mantenga el aviso de licencia y la atribucion; no hay clausula no comercial.
- La model card no documenta la ventana efectiva tras cuantizacion ni si existen metricas de regresion tras el proceso imatrix.
- Conviene verificar que los tokens de parada `<|im_end|>` e `<|im_start|>` esten correctamente configurados en el runtime para evitar generaciones truncadas o desbordadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
