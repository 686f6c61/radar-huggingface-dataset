# ggufvault/Qwen3-4B-GGUF

## Resumen

Qwen3-4B-GGUF es la version cuantizada en formato GGUF de Qwen/Qwen3-4B, un modelo de lenguaje causal de 4.022 millones de parametros desarrollado por el equipo Qwen (Alibaba). Esta ficha concreta corresponde al repositorio ggufvault/Qwen3-4B-GGUF, publicado por ggufvault, que ofrece conversiones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su uso en entornos locales.

El modelo resuelve el problema de desplegar un LLM de ~4B en hardware de consumo o en servidores sin GPU de gama alta, manteniendo la ventana de contexto de 40.960 tokens del modelo original y su plantilla de chat ChatML con soporte de razonamiento y tool calling. Es relevante porque permite ejecutar un modelo conversacional moderno con capacidades de agente y cadena de pensamiento en Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de infraestructura de inferencia compleja.

La arquitectura subyacente es Qwen3ForCausalLM, con 4.02B de parametros totales y una ventana de contexto maxima de 40.960 tokens. La licencia Apache 2.0 facilita su adopcion tanto en proyectos personales como comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |
| Tamano del repositorio | 9,0 GB |
| Modelo base | Qwen/Qwen3-4B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 4.168 caracteres, compatible con --jinja |
| Tokens de parada | <\|im_end\|>, <\|im_start\|> |
| Sampling por defecto | temperature=0.6, top_p=0.95, top_k=20 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B es un transformer causal de la familia Qwen3, con 4.02B de parametros y una ventana de contexto de 40.960 tokens. La plantilla de chat ChatML incluye soporte para modo de razonamiento (etiquetas think) y para llamadas a herramientas mediante etiquetas XML `<tool_call>` y `<tools>`, lo que indica que el modelo fue entrenado para emitir trazas de razonamiento y para invocar funciones en formato JSON.

La cuantizacion de este repositorio se realizo con llama.cpp mediante K-Quant estaticos (Q8_0 como referencia, Q6_K, Q5_K_M y Q4_K_M). El corpus de calibracion empleado por ggufvault es `bartowski_v6` (GGUFVault v6 Hybrid), con una composicion estratificada que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla busca preservar calidad en chat multi-turno, tool calling, razonamiento matematico tipo chain-of-thought y generacion de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (etiquetas think) para tareas que requieren cadena de pensamiento.
- Soporte de tool calling y function calling mediante etiquetas `<tools>` y `<tool_call>` con argumentos en JSON.
- Capacidad de agente y razonamiento multi-paso, con plantilla que gestiona respuestas de herramientas (`<tool_response>`).
- Generacion de codigo, segun el corpus de calibracion que incluye instrucciones de Python.
- Razonamiento matematico, con datos de calibracion procedentes de GSM8K.
- Ventana de contexto larga de 40.960 tokens, adecuada para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con 40.960 tokens de contexto, ejecutandose en Ollama o LM Studio en un portatil con GPU de consumo, sin enviar datos a servicios externos.
- Agente con tool calling en automatizacion de tareas: la plantilla ChatML incluye soporte nativo de `<tool_call>` en JSON, por lo que puede integrarse en pipelines que invocan APIs, bases de datos o funciones internas desde un orquestador local.
- Generacion de codigo en entornos de desarrollo: el corpus de calibracion incluye instrucciones de Python, y el modelo puede asistir en autocompletado, explicacion o refactorizacion dentro de editores con backend llama.cpp.
- Razonamiento matematico asistido: el modo de razonamiento con etiquetas think permite resolver problemas de varios pasos, util en tutoria educativa o validacion de calculos.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos sin trocear el texto.
- Chatbot de atencion al cliente en infraestructura propia: al ser Apache 2.0 y ejecutarse en local, es apto para entornos con requisitos de privacidad y sin coste por token.
- Prototipado rapido de aplicaciones LLM: la disponibilidad de cuantizaciones Q4_K_M, Q5_K_M y Q6_K permite ajustar calidad frente a VRAM en funcion del hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio ggufvault no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para las versiones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B de parametros):
  - Q4_K_M: aproximadamente 2,5-3,0 GB de pesos mas overhead de contexto; cabe en GPUs de 6-8 GB.
  - Q5_K_M: aproximadamente 3,0-3,5 GB; cabe en GPUs de 8 GB.
  - Q6_K: aproximadamente 3,5-4,0 GB; cabe en GPUs de 8 GB con margen ajustado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput. Cualquier GPU consumer con 8 GB o mas es suficiente para las cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; en 6 GB solo con Q4_K_M y contextos moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio incluye plantilla Jinja2 embebida en `tokenizer.chat_template`, compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-GGUF (este) | 4,02B | 40.960 | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, Q6_K) | Cuantizacion K-Quant de ggufvault |
| Qwen/Qwen3-4B (original) | 4,02B | 40.960 | Apache 2.0 | safetensors | Pesos completos en BF16/FP16 |
| ggufvault/Qwen3-4B-i1-GGUF | 4,02B | 40.960 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Variantes iMatrix iQuants del mismo autor |

No se dispone de datos de benchmarks para comparar el rendimiento numerico frente a alternativas de la misma categoria (por ejemplo, Llama 3.2 3B o Gemma 2 2B). La comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo de 4B, es esperable una menor robustez que modelos mayores en tareas de razonamiento complejo.
- Riesgo de alucinacion: presente, como en cualquier LLM de este tamano; se recomienda validacion en tareas factuales o de codigo en produccion.
- Limitaciones de contexto o idioma: la ventana es de 40.960 tokens, pero no se especifican los idiomas soportados oficialmente en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se han identificado restricciones adicionales en la model card.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente al modelo original; para tareas sensibles conviene validar con Q6_K o con los pesos completos. El repositorio es una conversion de terceros (ggufvault), no oficial de Qwen, por lo que la trazabilidad de la calibracion depende del autor.
- La plantilla de chat incluye etiquetas think; si el runtime no las procesa correctamente, pueden aparecer en la salida del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
