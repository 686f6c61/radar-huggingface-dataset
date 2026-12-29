# ggufvault/TwIL-8B-GGUF

## Resumen

TwIL-8B-GGUF es la version cuantizada en formato GGUF del modelo TwIL-8B de webAI-Official, un modelo de lenguaje de 8.791.592.960 parametros (8,79B) orientado a generacion de texto, razonamiento, matematicas, codigo y seguimiento de instrucciones. La cuantizacion ha sido realizada por ggufvault mediante llama.cpp con el metodo de cuantizacion estatica K-Quant, lo que permite ejecutar el modelo en local con herramientas como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo deriva de la familia IBM Granite (arquitectura GraniteForCausalLM, linaje ibm-granite/granite-4.2-8b) y cuenta con una ventana de contexto maxima de 131.072 tokens (128K). Su entrenamiento declarado incluye refuerzo por aprendizaje (etiquetas reinforcement-learning y grpo en la model card), y su plantilla de chat embebida es de tipo ChatML con soporte para modo de razonamiento (etiquetas think) y llamadas a herramientas.

Es relevante ahora porque ofrece un modelo de 8,8B con contexto de 128K y capacidades de razonamiento y tool calling en un unico repositorio de 5,7 GB cuantizado en Q4_K_M, listo para despliegue local en hardware de consumo o servidores modestos, sin necesidad de infraestructura de GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q4_K_M (generado en este repo); soporte de conversion con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

Datos adicionales: el modelo base es webAI-Official/TwIL-8B; el tamano del repositorio es de 5,7 GB; la libreria declarada es transformers; la pipeline es text-generation.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GraniteForCausalLM, un transformer causal decoder-only de la familia IBM Granite 4.2 (linaje ibm-granite/granite-4.2-8b), con 8,79B de parametros y ventana de contexto de 131.072 tokens. No se dispone de informacion detallada en la ficha sobre capas, dimensiones de atencion ni si utiliza atencion lineal, solo que la arquitectura base es GraniteForCausalLM.

La model card indica que el modelo base fue sometido a aprendizaje por refuerzo (etiquetas reinforcement-learning y grpo), orientado a razonamiento, matematicas, codigo y seguimiento de instrucciones. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

La cuantizacion a GGUF se realizo con llama.cpp usando cuantizacion estatica K-Quant. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, combinando chat, herramientas, codigo y cadena de pensamiento), compuesto por el `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion).

La plantilla de chat embebida (`tokenizer.chat_template`, de 9.013 caracteres) es de formato ChatML (Qwen / Thinking-Ready) y soporta parametros como `enable_thinking`, `reasoning_effort` y `truncate_history_thinking`, ademas de bloque de herramientas (`# Tools`) para function calling.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento con modo de pensamiento activable (etiquetas think) y control de esfuerzo (`reasoning_effort`, `low_effort`).
- Matematicas y resolucion de problemas modo cadena de pensamiento (mencionado en las etiquetas math y reinforcement-learning).
- Generacion y asistencia de codigo (etiqueta code).
- Seguimiento de instrucciones (instruction-following).
- Soporte de tool calling / function calling mediante bloque `<tools>` y formato `<tool_call>`.
- Capacidad de contexto largo: hasta 131.072 tokens.
- Compatible con `endpoints_compatible` y pipeline de text-generation.
- No se declara soporte de vision ni audio en la informacion disponible.
- Solo idioma ingles (`en`) declarado.

## Casos de uso

- Asistente de programacion en local: desplegado via Ollama o llama.cpp, el modelo puede generar y revisar codigo en ingles con soporte de tool calling, integrable en editores o scripts de CI sin coste de API.
- Razonamiento matematico asistido: con modo de pensamiento activado y 128K de contexto, puede resolver problemas paso a paso y mantener cadenas largas de derivaciones.
- Atencion al cliente en ingles con contexto largo: su ventana de 131.072 tokens permite gestionar historiales multi-turno extensos (transcripciones, tickets acumulados) en una sola pasada sin truncar.
- Agente local con herramientas: mediante la plantilla de tool calling, puede encadenar llamadas a funciones (busqueda, calculadora, acceso a bases de datos) en flujos multi-paso.
- Analisis de documentos largos en ingles: resumen, extraccion de entidades y preguntas y respuestas sobre contratos, informes o codigo fuente de decenas de miles de tokens sin division previa.
- Prototipado de aplicaciones de IA sin GPU de gama alta: con cuantizacion Q4_K_M y ~5,7 GB en disco, puede correr en un portatil o workstation para pruebas de concepto y benchmarks internos.
- Motor de generacion de codigo en pipelines privados: al poder ejecutarse offline con llama.cpp, es adecuado para entornos con requisitos de soberania de datos.
- Evaluacion comparativa de cuantizaciones: el repositorio permite validar el impacto del Q4_K_M frente a Q5_K_M/Q6_K/Q8_0 sobre el modelo base en tareas de codigo y matematicas.

## Benchmarks y rendimiento

La model card referencia una imagen de benchmarks del modelo base (webAI-Official/TwIL-8B) con comparativas frente a Qwen3.5-9B, Gemma 4 12B y Gemma 4 31B en matematicas, conocimiento, seguimiento de instrucciones y codigo. Sin embargo, los valores numericos no están escritos en el texto de la informacion disponible (solo la imagen enlazada), por lo que no se pueden transcribir cifras concretas.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 5-6 GB (repo de 5,7 GB mas overhead de contexto KV).
- VRAM segun cuantizacion: Q4_K_M ~5-6 GB; Q5_K_M ~6-7 GB; Q6_K ~7-8 GB; Q8_0 ~9-10 GB (estimaciones orientativas por tamano del modelo, no publicadas en la ficha).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3070/4060 Ti 8GB puede ejecutar Q4_K_M con contexto moderado); con contexto de 128K completo se necesita mas VRAM por la cache KV.
- GPU recomendadas: RTX 4090 (24 GB), A100 o H100 para contexto largo y alto throughput; RTX 4070/4080 y similares para Q4_K_M en contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la ficha); tambien compatible con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponible (no hay cifras en la informacion proporcionada).
- Configuracion por defecto de muestreo del modelo base: `temperature=1.0`, `top_p=0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| TwIL-8B-GGUF (este repo) | 8,79B | 128K | en | other | Hugging Face, GGUF | Cuantizacion Q4_K_M, reasoning y tool calling |
| webAI-Official/TwIL-8B (base) | 8,79B | 128K | en | other | Hugging Face | Pesos completos en safetensors, sin cuantizar |
| ibm-granite/granite-4.2-8b | no disponible en la info | no disponible en la info | no disponible en la info | no disponible en la info | Hugging Face | Linaje declarado del modelo |
| Qwen3.5-9B | no disponible en la info | no disponible en la info | no disponible en la info | no disponible en la info | no disponible en la info | Mencionado como referencia en benchmark del autor |
| Gemma 4 12B | no disponible en la info | no disponible en la info | no disponible en la info | no disponible en la info | no disponible en la info | Mencionado como referencia en benchmark del autor |

No se dispone de datos numericos suficientes en la informacion proporcionada para una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue verificado.
- Licencia "other": las condiciones no estan detalladas en la informacion disponible, por lo que es necesario revisar el termino de licencia del modelo base antes de cualquier uso comercial.
- Riesgo de alucinacion: como todo modelo de lenguaje de 8,8B, puede inventar hechos; en tareas criticas conviene validacion humana o grounding con herramientas.
- Cuantizacion Q4_K_M: introduce degradacion respecto al modelo base en FP/BF16, especialmente en tareas de razonamiento y codigo; para evaluaciones sensibles deberian probarse Q6_K o Q8_0.
- Contexto de 128K: la ventana completa exige una cache KV muy grande, lo que puede exceder VRAM en GPUs de consumo; es recomendable limitar la longitud efectiva o usar cuantizacion de cache KV.
- Sin datos de sesgos publicados en la informacion disponible.
- Las fechas de creacion y actualizacion del repo (2026-12-29) corresponden a la ficha del Hub; no hay historial de versiones documentado.
- El modelo base no ha sido desarrollado por ggufvault; los problemas de calidad, sesgos o seguridad provienen del modelo webAI-Official/TwIL-8B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/TwIL-8B-GGUF
- Modelo base: https://huggingface.co/webAI-Official/TwIL-8B
- Linaje IBM Granite: https://huggingface.co/ibm-granite/granite-4.2-8b
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del modelo base: https://huggingface.co/webAI-Official/TwIL-8B/resolve/main/benchmarks.png
- Logo/assets de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
