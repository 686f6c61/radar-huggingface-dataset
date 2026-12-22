# ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-14B-i1-GGUF es una version cuantizada en formato GGUF del modelo DeepSeek-R1-Distill-Qwen-14B, un modelo de lenguaje de 14.770 millones de parametros desarrollado originalmente por DeepSeek y destilado a partir de DeepSeek-R1 sobre la base de Qwen2. La cuantizacion la publica el usuario ggufvault bajo la etiqueta "i1-GGUF (iMatrix)", empleando el metodo IQ4_NL de llama.cpp con proteccion de tensores de salida y embedding en Q8_0.

El modelo resuelve el problema de desplegar un modelo de razonamiento de 14B en hardware local o de gama media: al reducir los pesos a ~4 bits mediante cuantizacion no lineal calibrada con un corpus mixto (chat, tool calling, codigo y chain-of-thought), el repositorio ocupa 9,3 GB y puede ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Mantiene la ventana de contexto de 131.072 tokens del modelo base y la plantilla de chat ChatML con soporte de etiquetas think, lo que lo hace relevante para quien necesita razonamiento multi-paso sin depender de APIs externas.

La licencia es MIT, lo que permite uso comercial sin restricciones significativas, y el modelo conserva las capacidades de matematicas, codigo y razonamiento que caracterizan a la familia R1 destilada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.770.033.664 (~14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (iMatrix, perfil sota_protect, salida/embedding en Q8_0) |
| Idiomas soportados | no disponible (el modelo base Qwen2 es multilingue, pero no se detalla en la informacion proporcionada) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 9,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con 14,77B de parametros, destilado por DeepSeek a partir de DeepSeek-R1. La destilacion transfiere las capacidades de razonamiento del modelo R1 (originalmente MoE de 671B con 37B activos) a una arquitectura densa mas pequena, de modo que el modelo resultante conserva buena parte del comportamiento de razonamiento paso a paso, incluyendo la generacion de cadenas de pensamiento mediante etiquetas think, pero con un coste computacional mucho menor.

La cuantizacion i1-GGUF de ggufvault se ha calibrado con el corpus "bartowski_v6", una mezcla hibrida de chat multi-turno, tool calling, codigo y chain-of-thought compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplearon `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion) con proteccion de tensores de salida y embedding en Q8_0. Cada archivo GGUF incluye la plantilla de chat ChatML embebida (2.090 caracteres, copiada del modelo base). Los valores de muestreo por defecto del modelo base son `temperature=0.6` y `top_p=0.95`.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de modo razonamiento (etiquetas think).
- Razonamiento multi-paso y cadenas de pensamiento, heredadas de la destilacion de DeepSeek-R1.
- Matematicas competitivas y resolucion de problemas numericos (referencias del modelo base en AIME y MATH-500).
- Generacion y comprension de codigo, incluyendo tareas de programacion competitiva y edicion de codigo.
- Soporte de tool calling / function calling segun la calibracion empleada (el corpus incluye ejemplos de herramientas).
- Capacidades multilingues heredadas de Qwen2 (no detalladas en la informacion proporcionada).
- Ventana de contexto de hasta 131.072 tokens para documentos largos y conversaciones extensas.
- Compatible con endpoints de inferencia y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de algebra, calculo y estadistica generando una cadena de pensamiento antes de la respuesta, adecuado para entornos educativos o de investigacion donde no se quiere enviar datos a una API externa.
- Generacion de codigo en pipelines de desarrollo: con soporte de tool calling y contexto de 128K, puede integrarse en asistentes de IDE o scripts de revision que analicen repositorios completos y propongan parches.
- Atencion al cliente automatizada: la ventana de 131.072 tokens permite mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta, manteniendo coherencia en sesiones largas.
- Analisis de documentos largos: informes, contratos o articulos de decenas de miles de tokens pueden procesarse en una sola pasada para extraer resumenes, entidades o respuestas concretas.
- Agentes autonomos de varios pasos: el modelo puede planificar, invocar herramientas y revisar resultados intermedios, util en tareas de automatizacion de escritorio o web scraping asistido.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al ocupar 9,3 GB en IQ4_NL, puede ejecutarse en portatiles con 16 GB de RAM o GPUs consumer, sirviendo como asistente personal de programacion o estudio.
- Prototipado de investigacion en NLP: permite experimentar con tecnicas de prompting, evaluacion de razonamiento o comparativas de cuantizacion sin coste de API.

## Benchmarks y rendimiento

La model card incluye las cifras del modelo base (DeepSeek-R1-Distill-Qwen-14B) antes de la cuantizacion, copiadas de la ficha oficial de DeepSeek. No se han publicado resultados de benchmarks especificos para esta version cuantizada IQ4_NL en la informacion disponible.

| Benchmark | GPT-4o-0513 | DeepSeek-R1 (671B) | DeepSeek-R1-Distill-Qwen-14B |
|---|---|---|---|
| AIME 2024 pass@1 | 9,3 | 79,8 | no disponible en el extracto |
| MATH-500 pass@1 | 74,6 | 97,3 | no disponible en el extracto |
| GPQA Diamond pass@1 | 49,9 | 71,5 | no disponible en el extracto |
| LiveCodeBench pass@1 | 32 | 65,9 | no disponible en el extracto |
| Codeforces rating | 759 | 2029 | no disponible en el extracto |

Nota: la tabla comparativa de la model card muestra cifras de modelos de referencia (Claude-3.5-Sonnet, GPT-4o, DeepSeek V3, o1-mini, o1-1217, DeepSeek R1) pero el extracto disponible no incluye la fila concreta del modelo destilado de 14B. No se inventan valores.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,3 GB de pesos en IQ4_NL mas overhead de contexto KV; con 8K de contexto se puede operar en torno a 10-11 GB, y con 32K o mas el consumo crece proporcionalmente.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto largo y buena velocidad; A100/H100 solo si se necesita throughput alto o contexto de 128K completo.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090); en 8 GB puede funcionar con cuantizaciones mas agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es compatible con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-i1-GGUF (este) | 14,77B | 131.072 | MIT | GGUF IQ4_NL | Cuantizacion iMatrix, ~9,3 GB |
| DeepSeek-R1-Distill-Qwen-14B (original) | 14,77B | 131.072 | MIT | safetensors | Pesos completos en BF16/FP16 |
| DeepSeek-R1-Distill-Qwen-7B | ~7B | 131.072 | MIT | safetensors/GGUF | Menor coste, menor rendimiento en razonamiento |
| DeepSeek-R1-Distill-Llama-8B | ~8B | 131.072 | MIT | safetensors/GGUF | Base Llama, alternativa de tamano similar |

No se dispone de datos comparativos de rendimiento especificos de esta cuantizacion frente a otras variantes GGUF (Q4_K_M, Q5_K_M, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ4_NL introduce perdida de precision respecto al modelo base en BF16; el impacto exacto en benchmarks no esta documentado en la informacion disponible.
- El modelo base es una destilacion de DeepSeek-R1, por lo que hereda sesgos y posibles alucinaciones del modelo original, especialmente en tareas de conocimiento factual.
- No se detallan los idiomas soportados en la ficha; aunque Qwen2 es multilingue, el rendimiento fuera de ingles y chino no esta garantizado.
- La generacion de cadenas de pensamiento mediante etiquetas think puede aumentar la latencia y el consumo de tokens; conviene configurar el modo de razonamiento segun el caso de uso.
- Aunque la licencia MIT permite uso comercial, el modelo base puede tener condiciones adicionales que conviene revisar en la ficha oficial de DeepSeek.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento de esta cuantizacion concreta.
- El contexto maximo de 131.072 tokens es teorico; en la practica, la calidad puede degradarse en ventanas muy largas y el coste de KV cache es elevado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- DeepSeek-V2 (figuras y logo referenciados): https://github.com/deepseek-ai/DeepSeek-V2
- Dataset de calibracion bartowski: no disponible como enlace directo en la informacion proporcionada
- Paper de DeepSeek-R1: no disponible en la informacion proporcionada
