# ggufvault/Qwen3-0.6B-GGUF

## Resumen

Qwen3-0.6B-GGUF es un repositorio de pesos cuantizados en formato GGUF publicado por ggufvault a partir del modelo base Qwen/Qwen3-0.6B de Alibaba Qwen. El modelo original es un transformer causal (Qwen3ForCausalLM) de 752 millones de parametros con una ventana de contexto maxima de 40.960 tokens, disenado para generacion de texto conversacional y razonamiento ligero. Esta version empaqueta conversiones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para ejecucion local.

La relevancia de esta ficha radica en que el empaquetado GGUF permite ejecutar el modelo en CPU y GPU de gama baja sin infraestructura de servidor, usando herramientas como Ollama, LM Studio, Jan o llama.cpp. El repositorio ocupa 1,9 GB en total e incluye la plantilla de chat ChatML con soporte de "thinking" y de llamadas a herramientas (tool calling) mediante etiquetas XML, lo que cubre casos de uso conversacionales y de agentes simples en entornos con pocos recursos.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el autor publica ademas una variante con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) en un repositorio separado. El modelo acumula 619 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM) |
| Parametros totales | 751.632.384 (752M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (los iQuants IQ4_NL, IQ4_XS e IQ3_M se publican en ggufvault/Qwen3-0.6B-i1-GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (via llama.cpp); el modelo base original usa safetensors |
| Tamano del repositorio | 1,9 GB |
| Metodo de cuantizacion | Conversion estatica K-Quant con llama.cpp |
| Corpus de calibracion | bartowski_v6 (Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca) |
| Plantilla de chat | ChatML (Qwen / por defecto compatible con razonamiento; 4.168 caracteres, lista para --jinja) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Valores de muestreo por defecto | temperature=0.6, top_p=0.95, top_k=20 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer causal de 752 millones de parametros con ventana de contexto de 40.960 tokens. ggufvault no reentrena el modelo: realiza una conversion y cuantizacion estatica de pesos con llama.cpp, generando variantes K-Quant (Q6_K, Q5_K_M, Q4_K_M) calibradas con un corpus hibrido multi-dominio denominado bartowski_v6. Ese corpus combina datos de chat multi-turno, llamadas a funciones y herramientas, cadenas de razonamiento matematico (gsm8k) e instrucciones de codigo en Python (python_code_instructions_18k_alpaca).

La plantilla de chat embebida en el GGUF (tokenizer.chat_template) implementa el formato ChatML de Qwen con soporte de razonamiento en etiquetas think y de llamadas a herramientas mediante bloques `<tool_call>` dentro de `<tools>`. El corpus de calibracion busca reducir el error de cuantizacion en tareas de codigo, matematicas y tool calling, no solo en texto general. Nada indica que el proceso de cuantizacion haya incluido etapas adicionales de ajuste fino o RLHF; los datos de entrenamiento originales del modelo Qwen3-0.6B (numero de tokens y composicion detallada del dataset) no estan disponibles en esta ficha.

## Capacidades

- Generacion de texto libre y conversacion multi-turno en formato ChatML.
- Razonamiento con soporte de etiquetas think en la plantilla de chat (modo de razonamiento intercambiable).
- Llamada a funciones y herramientas (tool calling) mediante JSON dentro de etiquetas XML `<tool_call>` y `<tools>`.
- Soporte de multiples pasos de tool calling en una conversacion, segun la plantilla Jinja embebida.
- Generacion de codigo y resolucion de tareas matematicas basicas, incentivadas por el corpus de calibracion.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo atiende conversaciones multi-turno con hasta 40.960 tokens de contexto en Ollama o LM Studio, adecuado para un asistente en portatil o equipo de escritorio sin GPU dedicada.
- Atencion al cliente automatizada en entornos con recursos limitados: la plantilla ChatML y el contexto de 40.960 tokens permiten mantener historiales largos de conversacion y respuestas coherentes en despliegues autoalojados.
- Agentes sencillos con herramientas: la plantilla soporta tool calling con bloques `<tool_call>`, lo que permite conectar el modelo a APIs locales de calendario, ficheros o bases de datos en pipelines de agentes ligeros.
- Generacion y autocompletado de codigo en IDE: las cuantizaciones Q6_K y Q5_K_M ofrecen buena calidad para tareas de autocompletado y sintesis de funciones de Python en entornos de desarrollo locales.
- Clasificacion y extraccion de informacion estructurada: el modelo puede usarse con prompts cortos y salidas JSON controladas para tareas de extraccion de entidades o etiquetado en lotes.
- Razonamiento matematico elemental: el calibrado con gsm8k y el modo de razonamiento en etiquetas think lo hacen adecuado para problemas aritmeticos cortos en aplicaciones educativas.
- Prototipado rapido de chatbots y demos: el tamano de 752M y el formato GGUF permiten iterar en minutos con Ollama o llama.cpp, validando prompts y plantillas antes de pasar a modelos mayores.
- Evaluacion de cuantizaciones: el repositorio y su variante iMatrix sirven para medir el impacto de Q4_K_M frente a Q6_K en tareas de codigo y matematicas en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el corpus de calibracion (bartowski_v6) pero no reporta puntuaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6-0,7 GB con Q4_K_M, 0,7-0,8 GB con Q5_K_M y 0,8-0,9 GB con Q6_K, incluyendo margen para la cache KV moderada.
- El repositorio completo ocupa 1,9 GB en disco por incluir las tres cuantizaciones.
- GPU recomendadas: practicamente cualquier GPU consumer con 2 GB o mas de VRAM, por ejemplo GTX 1650, RTX 3060, RTX 4090 o Apple Silicon con Metal. Para maximo contexto de 40.960 tokens conviene 4-6 GB de VRAM por la cache KV.
- Cabe ampliamente en GPU de consumo y tambien en CPU con AVX2 o superior; el modelo es viable en Raspberry Pi de gama alta o equipos ARM con pocos recursos.
- Opciones de despliegue: llama.cpp (binario o servidor), Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; la plantilla Jinja requiere la opcion --jinja en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-GGUF (esta ficha) | 752M | 40.960 tokens | Apache 2.0 | GGUF K-Quant | Cuantizacion de Qwen3-0.6B por ggufvault |
| Qwen/Qwen3-0.6B (modelo base) | 752M | 40.960 tokens | Apache 2.0 | safetensors | Pesos originales en fp16/bf16, requiere transformers o vLLM |
| ggufvault/Qwen3-0.6B-i1-GGUF | 752M | 40.960 tokens | Apache 2.0 | GGUF iQuant | Mismas variantes con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de alternativas comparables en la informacion disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion alto por el tamano reducido (752M parametros): conviene validar salidas en tareas facticas y matematicas.
- La cuantizacion K-Quant introduce perdida de precision frente a los pesos originales en safetensors; Q4_K_M degrada mas que Q6_K, especialmente en codigo y razonamiento.
- La plantilla de chat incluye etiquetas think para razonamiento, pero el modelo puede no emitirlas de forma consistente; los consumidores deben manejar ambos casos.
- idiomas soportados no disponibles en la informacion proporcionada; no se garantiza cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B en el repositorio original por si se anaden terminos adicionales.
- El contexto de 40.960 tokens no implica que el modelo use la ventana completa con calidad uniforme; en modelos de este tamano el rendimiento decae en contextos muy largos.
- El repositorio pertenece a ggufvault, no a Alibaba Qwen; conviene verificar integridad y reproducir la cuantizacion si se usa en produccion.
- No hay benchmarks publicados que respalden el rendimiento tras la cuantizacion en tareas concretas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-0.6B-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base pre-entrenado Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Variante con cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3-0.6B-i1-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
