# ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-GGUF es la version cuantizada en formato GGUF del modelo DeepSeek-R1-Distill-Qwen-1.5B de DeepSeek, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 1,78 mil millones de parametros, resultado de destilar el razonamiento del modelo DeepSeek-R1 sobre la arquitectura base de Qwen2 (Qwen2ForCausalLM).

El modelo resuelve el problema de ejecutar localmente una capacidad de razonamiento cercana a los modelos de "thinking" de gran tamano, pero en un formato ligero y cuantizado que puede correr en hardware de consumo. Su ventana de contexto de 131.072 tokens y la plantilla de chat ChatML heredada del modelo base permiten usarlo en conversacion multi-turno y razonamiento paso a paso.

Es relevante ahora porque ggufvault ofrece cuantizaciones K-quant estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con calibracion multi-dominio (chat, tool calling, codigo y chain-of-thought), y con licencia MIT. Esto lo hace adecuado para despliegue en entornos locales, prototipado rapido y pipelines de inferencia sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (~1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quant estaticos via llama.cpp) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (generados con llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2ForCausalLM, un transformer decoder-only con 1,78B de parametros, y proviene de la destilacion de DeepSeek-R1 sobre la base Qwen2-1.5B. La model card de esta repositorio no detalla el numero de tokens de entrenamiento ni la composicion del dataset de destilacion; esos datos corresponden al modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B y no se han reproducido aqui. La plantilla de chat copiada del base es ChatML (Qwen / Thinking-Ready), de 2.090 caracteres y lista para `--jinja`.

La cuantizacion se realizo con llama.cpp en modo K-quant estatico. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, disenado para mezclar chat multi-turno, function/tool calling, chain-of-thought matematico y fragmentos de codigo. Los defaults de muestreo del modelo base son temperature=0.6 y top_p=0.95. El modelo base soporta un modo de razonamiento explicito mediante etiquetas think en la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla ChatML.
- Razonamiento paso a paso y chain-of-thought (heredado de la destilacion de DeepSeek-R1), con etiquetas think en la plantilla de chat.
- Resolucion de problemas matematicos y tareas de logica, segun las cifras de referencia del base.
- Generacion de codigo y tareas de programacion.
- Soporte de function/tool calling gracias a la calibracion hibrida con datos de herramientas.
- Ventana de contexto larga de 131.072 tokens para documentos extensos.
- Capacidades multilingues: la model card no declara la lista de idiomas; el modelo base tiene datos en ingles y chino, pero para este repositorio figura como "no disponibles".
- Compatible con runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Prototipado local de razonamiento: ejecutar un modelo de 1,78B en portatil mediante Ollama o llama.cpp para probar prompts de chain-of-thought sin depender de API, gracias a la cuantizacion Q4_K_M que reduce el peso del repo.
- Asistente de codigo en editor: usar la variante Q5_K_M o Q6_K integrada en LM Studio o Open WebUI para autocompletar y explicar fragmentos de codigo, aprovechando la calibracion con python_code_instructions.
- Atencion al cliente o chatbot conversacional: gestionar conversaciones multi-turno con contexto largo (hasta 128K tokens) sobre documentacion de producto, con la plantilla ChatML lista para integrarse en servidores compatibles con la API de OpenAI.
- Razonamiento matematico asistido en educacion: explicar paso a paso problemas de aritmetica y algebra en un entorno sin conexion, usando el modo de razonamiento explicito de la plantilla.
- Agentes simples con tool calling: encadenar llamadas a funciones y APIs en flujos de automatizacion ligeros, aprovechando la calibracion con datos de herramienta y chat.
- Extraccion y resumen de documentos largos: procesar contratos o informes de hasta 128K tokens en local para resumen o preguntas y respuestas, sin enviar datos a servicios externos.
- Despliegue en edge y entornos con recursos limitados: servir el modelo con llama.cpp en mini-PC o Raspberry Pi con GPU integrada para tareas de clasificacion, generacion y reescritura de texto.

## Benchmarks y rendimiento

La model card del repositorio GGUF incluye las cifras de referencia del modelo base (pre-cuantizacion) publicadas por DeepSeek, pero la tabla visible en la informacion proporcionada corresponde a DeepSeek-R1, DeepSeek V3, OpenAI o1, GPT-4o y Claude-3.5-Sonnet, no a la variante 1.5B. La tabla de la comparativa de modelos destilados (GPT-4o-0513, AIME 2024, MATH-500, GPQA Diamond, LiveCodeBench) aparece truncada.

No se han publicado resultados de benchmarks especificos del modelo cuantizado Qwen-1.5B en la informacion disponible. Las cifras del base 1.5B pueden consultarse en la model card original de deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, pero no se reproducen aqui porque no estan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en Q8_0, 1,5 GB en Q6_K, 1,2 GB en Q5_K_M y 1,0 GB en Q4_K_M (estimacion a partir de los 1,78B de parametros; el repo completo ocupa 6,2 GB por incluir todas las variantes).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, como RTX 3050, RTX 4060, RTX 4090, A100 o H100; el modelo es pequeno y no requiere hardware de datacenter.
- Cabe en GPU de consumo: si, en tarjetas integradas con 4-8 GB de memoria unificada o dedicada; tambien puede ejecutarse solo en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-GGUF (este) | 1,78B | 131.072 | MIT | Cuantizaciones K-quant estaticas, calibracion hibrida chat/tool/code/CoT |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | 131.072 | MIT | Modelo base original, pesos en safetensors |
| ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF | 1,78B | 131.072 | MIT | Variante alternativa con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |
| Otros modelos 1.5B-2B de razonamiento | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo es una destilacion de 1,78B parametros; su capacidad de razonamiento y conocimiento factual es inferior a la de modelos de decenas o cientos de miles de millones de parametros.
- Riesgo de alucinacion: los modelos pequenos de razonamiento pueden generar cadenas de pensamiento plausibles pero incorrectas, especialmente en matematicas y datos factuales.
- La model card no declara los idiomas soportados; el rendimiento fuera de ingles puede degradarse.
- La cuantizacion introduce perdida de precision respecto a los pesos originales en safetensors; se recomienda Q6_K o Q8_0 para tareas sensibles.
- Restricciones de licencia: MIT permite uso comercial sin condiciones relevantes, pero el usuario debe verificar la licencia del modelo base (tambien MIT).
- El repositorio incluye todas las variantes en un solo repo de 6,2 GB; en despliegue conviene descargar solo el archivo GGUF de la cuantizacion elegida.
- La calibracion puede introducir sesgos derivados de los datasets de calibracion (OpenHermes, gsm8k, python_code_instructions), que no estan documentados en profundidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Variante con iQuants: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
