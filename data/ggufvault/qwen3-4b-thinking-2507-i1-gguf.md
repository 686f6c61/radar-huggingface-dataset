# ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF

## Resumen

Qwen3-4B-Thinking-2507-i1-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo Qwen3-4B-Thinking-2507 de Alibaba (familia Qwen3), publicada por el usuario ggufvault. Se trata de una version cuantizada con el metodo i1-GGUF basado en iMatrix, orientada a inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, no de un modelo entrenado desde cero.

El modelo base es un transformer causal de 4.022 millones de parametros con una ventana de contexto declarada de 262.144 tokens (256K) y modo "thinking", es decir, genera cadenas de razonamiento antes de la respuesta final. La cuantizacion reduce el peso en disco a un repositorio de 7,0 GB con los perfiles IQ4_NL, IQ4_XS e IQ3_M, lo que permite ejecutar un modelo de 4B con razonamiento avanzado en GPU de consumo.

Su relevancia ahora es practica: la model card publica resultados del modelo base que igualan o superan a Qwen3-30B-A3B Thinking en varias tareas de razonamiento (AIME25: 81,3 frente a 70,9; GPQA: 65,8 en ambos), de modo que un modelo de 4B cuantizado a 4 bits se convierte en una opcion viable para despliegue local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil i1-GGUF con iMatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); metadatos de libreria: transformers |

Otros datos tecnicos: plantilla de chat ChatML (Qwen / Thinking-Ready) copiada del modelo base, con `--jinja` listo; tokens de parada `<|im_end|>` y `<|im_start|>`; valores de muestreo por defecto en `generation_config.json`: temperature=0.6, top_p=0.95, top_k=20; tamano del repositorio 7,0 GB.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3, identificado en los metadatos como `Qwen3ForCausalLM`, con 4,02B de parametros y 256K tokens de contexto. La variante "Thinking" esta disenada para producir razonamiento explicito antes de responder, usando etiquetas think en la plantilla de chat. La cuantizacion i1-GGUF aplica un esquema no lineal compacto (IQ) con proteccion de tensores de salida y de embedding en Q8_0, calibrado con el corpus `bartowski_v6`.

El corpus de calibracion de la cuantizacion es el "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas adicionales, ya que la model card no los detalla.

## Capacidades

- Generacion de texto conversacional en formato ChatML con soporte de modo thinking (razonamiento previo a la respuesta).
- Razonamiento matematico y de logica: los benchmarks del modelo base incluyen AIME25, HMMT25, GPQA y SuperGPQA.
- Generacion y evaluacion de codigo: LiveCodeBench v6, CFEval y OJBench en el modelo base.
- Tool calling y function calling mediante bloques XML `<tool_call>` con JSON de nombre y argumentos, y firma de herramientas en `<tools>`.
- Soporte de agentes y razonamiento multi-paso: la plantilla Jinja2 gestiona `multi_step_tool` y respuestas de herramienta con `<tool_response>`.
- Seguimiento de instrucciones y calidad de escritura: IFEval, Arena-Hard v2, Creative Writing v3 y WritingBench en el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: cuantizacion con proteccion de tensores sensibles (salida y embedding en Q8_0) y perfil IQ con iMatrix.

## Casos de uso

- Asistente conversacional local: el modelo mantiene conversaciones multi-turno con plantilla ChatML y hasta 256K tokens de contexto, adecuado para escritorio o servidor personal con llama.cpp, Ollama o LM Studio.
- Automatizacion de agentes con herramientas: la plantilla incluye soporte nativo de `<tools>` y `<tool_call>`, e incluso de respuestas `<tool_response>` para flujos multi-paso, por lo que puede actuar en pipelines de agentes que consultan APIs externas.
- Resolucion de problemas matematicos y de logica paso a paso: el modo thinking y los resultados de AIME25 (81,3) del modelo base le hacen apto para tutoria o verificacion de ejercicios en entornos sin conexion.
- Generacion de codigo en local: con IQ4_NL o IQ4_XS cabe en GPU de consumo, lo que permite asistencia de codigo en entornos air-gapped o con requisitos de privacidad.
- Integracion en pipelines de evaluacion y CI: los IQ-quants permiten ejecutar un modelo de 4B como juez o generador en tests automatizados sin coste de API, aunque la latencia y el throughput no estan documentados.
- Prototipado rapido en entornos de desarrollo: soporte directo en vLLM (tag `endpoints_compatible`), Ollama, LM Studio y Jan permite cambiar entre cuantizaciones IQ3_M, IQ4_XS e IQ4_NL segun memoria disponible.

## Benchmarks y rendimiento

Resultados publicados en la model card, copiados del modelo base antes de cuantizar:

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

No hay benchmarks propios de la cuantizacion i1-GGUF en la informacion disponible; las cifras corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 7,0 GB en total, con perfiles IQ4_NL, IQ4_XS e IQ3_M; cada archivo individual ocupara aproximadamente entre 2,5 y 2,8 GB (estos valores no estan documentados de forma explicita).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano de 4,02B con cuantizacion 3-4 bits, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 (estimacion, no dato verificado).
- Entorno CPU: llama.cpp permite ejecucion en CPU, aunque la model card no da cifras de RAM ni de rendimiento.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-i1-GGUF (este) | 4,02B | 256K | Apache 2.0 | Cuantizado IQ4_NL, IQ4_XS, IQ3_M; modo thinking; tool calling |
| Qwen3-4B-Thinking-2507 (base) | 4,02B | 256K | Apache 2.0 | Pesos completos en safetensors; benchmark de referencia |
| Qwen3-4B-Thinking (version anterior) | 4,02B | no disponible | Apache 2.0 | Resultados inferiores en AIME25 (65,6), IFEval (81,9) y BFCL-v3 (65,9) |
| Qwen3-30B-A3B Thinking | 30B totales, MoE | no disponible | Apache 2.0 | Mejor en conocimiento y codigo (MMLU-Pro 78,5; LiveCodeBench 57,4), peor en AIME25 (70,9) y HMMT25 (49,8) |
| ggufvault/Qwen3-4B-Thinking-2507-GGUF | 4,02B | 256K | Apache 2.0 | K-quants estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M |

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier LLM, el modo thinking genera razonamiento verboso que puede incluir errores intermedios; no hay validacion automatica en la model card.
- Cuantizacion a 3-4 bits: las perdidas de calidad frente al modelo base no se cuantifican en la model card; IQ3_M es el perfil mas agresivo y el mas expuesto a degradacion.
- Idiomas soportados no documentados en esta ficha; consultar la model card del modelo base para cobertura multilingue.
- Contexto: aunque se declara 256K, el rendimiento en ventanas muy largas depende de la implementacion (llama.cpp, vLLM) y no hay mediciones publicadas.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse en el modelo base Qwen/Qwen3-4B-Thinking-2507 cualquier condicion adicional.
- Datos incompletos: no hay cifras de latencia, throughput ni benchmarks de la version cuantizada; la comparacion de calidad con el modelo base es una estimacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
