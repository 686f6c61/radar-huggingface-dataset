# ggufvault/granite-4.2-8b-GGUF

## Resumen

`ggufvault/granite-4.2-8b-GGUF` es la version cuantizada en formato GGUF del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 8,79 mil millones de parametros con arquitectura `GraniteForCausalLM`, una ventana de contexto de 131.072 tokens y licencia Apache 2.0, orientado a generacion de texto conversacional, razonamiento con modo thinking y llamada a herramientas (tool calling).

La relevancia de esta publicacion reside en que empaqueta el modelo base en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite desplegarlo en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPU de centro de datos. El modelo cubre ocho idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe y checo), lo que lo hace util para aplicaciones multilingues en entornos con recursos limitados.

El repositorio incluye la plantilla de chat ChatML con soporte de etiquetas think y de tool calling, copiada del modelo base, ademas de una configuracion de muestreo por defecto (temperature 1.0, top_p 0.95). El calibrado de las cuantizaciones se realizo con un corpus hibrido propio (bartowski_v6) que mezcla chat multi-turno, tool calling, codigo y razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-4.2-8b`, derivado de la linea `granite-4.1-8b-base` de IBM, con arquitectura `GraniteForCausalLM`, un transformer causal denso de 8,79B parametros. La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion principal de esta publicacion es el proceso de cuantizacion: conversion estatica K-Quant mediante llama.cpp sobre un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este calibrado estratificado busca preservar el rendimiento en cuatro dominios: chat multi-turno, function calling, razonamiento matematico (chain-of-thought) y fragmentos de codigo. La plantilla de chat embebida en el GGUF es ChatML con soporte de etiquetas think y de bloques `<tool_call>`, compatible con `--jinja` en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Modo de razonamiento (thinking) con control de esfuerzo mediante los parametros `enable_thinking`, `low_effort` y `reasoning_effort`, y truncado configurable del historial de razonamiento.
- Tool calling / function calling con formato JSON estructurado (`<tool_call>{"name": ..., "arguments": {...}}</tool_call>`).
- Razonamiento matematico y de cadena de pensamiento (el corpus de calibracion incluye GSM8K).
- Generacion de codigo (calibrado con instrucciones de Python).
- Capacidades multilingues en ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo.
- Compatibilidad con ecosistemas de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatible con endpoints de tipo OpenAI (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente multilingue en local: el modelo puede gestionar conversaciones multi-turno en ocho idiomas con hasta 128K tokens de contexto, lo que permite incluir historial extenso y documentacion de producto sin recortar, y desplegarse en infraestructura propia con Ollama.
- Asistente de codigo en estaciones de trabajo sin GPU de gama alta: la cuantizacion Q4_K_M permite ejecutar el modelo en una GPU consumer con VRAM moderada mediante LM Studio o llama.cpp, ofreciendo generacion de codigo y explicaciones tecnicas.
- Agente con tool calling en pipelines internos: el soporte nativo de `<tool_call>` con argumentos JSON permite integrar el modelo en flujos que invocan APIs, bases de datos o herramientas de automatizacion, con el modo thinking activado para tareas de varios pasos.
- Analisis de documentos largos: la ventana de 131.072 tokens admite resumen, extraccion de entidades y preguntas sobre contratos, informes o expedientes extensos sin fragmentacion agresiva.
- Razonamiento matematico asistido: el calibrado con GSM8K y el modo thinking lo hacen adecuado para tutoria o resolucion paso a paso de problemas aritmeticos y algebraicos en entornos educativos.
- Clasificacion y enrutado de tickets en soporte: con prompts de sistema y salida estructurada, el modelo puede categorizar incidencias y extraer campos clave en un servidor sin conexion a Internet.
- Prototipado rapido de chatbots en Open WebUI: al estar disponible en GGUF con plantilla ChatML embebida, se integra directamente como backend de Open WebUI para pruebas internas de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (8,79B parametros): aproximadamente 9-10 GB para Q8_0, 7-8 GB para Q6_K, 6-7 GB para Q5_K_M y 5-6 GB para Q4_K_M, mas overhead de contexto KV cache que crece con la longitud de contexto (hasta 128K tokens).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 128K y mayor throughput; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q5_K_M y Q4_K_M con contexto medio.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con Q4_K_M y contextos moderados; en 16-24 GB con cuantizaciones superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien declara compatibilidad con endpoints de tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.2-8b-GGUF (este) | 8,79B | 131.072 | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Tool calling, thinking, 8 idiomas |
| ibm-granite/granite-4.2-8b (base) | 8,79B | 131.072 | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| ggufvault/granite-4.2-8b-i1-GGUF | 8,79B | 131.072 | Apache 2.0 | GGUF (iQuant IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantizacion iMatrix |
| Alternativas de ~8B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles, el rendimiento en idiomas como arabe o checo puede ser inferior.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el modo thinking no elimina la posibilidad de generar contenido incorrecto, especialmente en contextos largos.
- Limitaciones de contexto: aunque la ventana es de 131.072 tokens, el uso intensivo de contexto incrementa la memoria KV cache y puede degradar la calidad en los extremos de la ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar las condiciones del modelo base de IBM.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente a los pesos originales en safetensors; para tareas sensibles a exactitud conviene validar con Q8_0 o con el modelo base.
- El repositorio es una cuantizacion de terceros (ggufvault), no una publicacion oficial de IBM; la responsabilidad de validacion recae en el usuario.
- El calibrado se realizo con un corpus propio (bartowski_v6) que puede no representar dominios especializados como medicina, derecho o finanzas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Linea base upstream: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Variante iQuant: https://huggingface.co/ggufvault/granite-4.2-8b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
