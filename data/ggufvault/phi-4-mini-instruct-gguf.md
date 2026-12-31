# ggufvault/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 3.836.021.856 parametros (3,84B) con arquitectura Phi3ForCausalLM, pensado para generacion de texto conversacional y tareas de codigo y razonamiento, con una ventana de contexto de 131.072 tokens.

El modelo base fue desarrollado por Microsoft como parte de la familia Phi-4, orientada a modelos compactos de alto rendimiento por parametro. Esta version GGUF traduce los pesos a cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

Su relevancia actual radica en que ofrece un modelo de 3,84B con contexto de 128K y licencia MIT en un rango de 2,64 a 4,08 GB de peso en disco, lo que lo hace desplegable en equipos de consumo. La model card documenta calibracion multi-dominio (chat, tool calling, CoT y codigo) y plantilla de chat Phi con soporte de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.836.021.856 (3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | Multilingue: arabe (ar), chino (zh), checo (cs), danes (da), neerlandes (nl), ingles (en), finlandes (fi) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); repo base en safetensors |
| Tamano del repo | 13,0 GB |
| Plantilla de chat | Phi (heredada de microsoft/Phi-4-mini-instruct), compatible con --jinja |
| Tokens de parada | `<|end|>`, `<|endoftext|>` |

## Arquitectura y entrenamiento

La arquitectura es Phi3ForCausalLM, un transformer decoder-only de 3,84B parametros, sin mezcla de expertos. La model card del repo cuantizado no detalla la composicion del dataset de entrenamiento original de Microsoft ni si se aplico RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

Lo que si documenta esta ficha es el proceso de cuantizacion: conversion estatica K-Quant mediante llama.cpp con corpus de calibracion "bartowski_v6" (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y CoT). La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de preservar precision en conversacion multi-turno, llamadas a funciones, matematicas con cadena de pensamiento y fragmentos de codigo. La plantilla Jinja2 embebida en el GGUF soporta el bloque de herramientas (`<|tool|>...<|/tool|>`) dentro del mensaje de sistema.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Phi.
- Razonamiento y matematicas, con calibracion especifica sobre gsm8k (cadena de pensamiento).
- Generacion de codigo, con calibracion sobre python_code_instructions_18k_alpaca.
- Tool calling / function calling: la plantilla Jinja2 incluye manejo explicito del campo `tools` en el mensaje de sistema.
- Soporte multilingue en los idiomas listados (ar, zh, cs, da, nl, en, fi).
- Contexto largo de hasta 131.072 tokens.
- Compatibilidad con endpoints y servidores OpenAI (etiqueta endpoints_compatible; llama.cpp OpenAI Server).
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historiales largos o documentos extensos en memoria sin truncar, ejecutandose en un portatil con la cuantizacion Q4_K_M (2,64 GB).
- Generacion de codigo en local: la calibracion incluye instrucciones de Python, y el formato GGUF permite integrarlo en editores y asistentes de codigo via Ollama o LM Studio sin enviar codigo a la nube.
- Agentes con tool calling: la plantilla Phi soporta el bloque de herramientas en el mensaje de sistema, lo que habilita agentes que invocan funciones externas (APIs, busquedas, calculadoras) en flujos multi-paso.
- Razonamiento matematico asistido: la calibracion sobre gsm8k favorece respuestas con cadena de pensamiento para problemas aritmeticos y de varios pasos, util en tutoria o validacion de calculos.
- Procesamiento de documentos largos en local: con 128K de contexto se pueden resumir o extraer informacion de contratos, informes o articulos completos en una sola pasada, con la ventaja de privacidad al no salir los datos del equipo.
- Atencion al cliente automatizada en varios idiomas: el soporte multilingue (ar, zh, cs, da, nl, en, fi) permite desplegar un chatbot de soporte en Ollama o Open WebUI para consultas en esos idiomas, con coste de inferencia nulo en la nube.
- Prototipado rapido de pipelines de IA: al ser un modelo de 3,84B con licencia MIT y formato GGUF, sirve para validar prompts, plantillas de herramientas y flujos de agentes antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion y las notas cualitativas por cuantizacion (Q8_0 "practicamente indistinguible de BF16", Q6_K "retencion casi perfecta de razonamiento y codigo", Q4_K_M "mejor equilibrio velocidad-calidad"), sin cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM/RAM minima estimada segun cuantizacion: Q8_0 ~5,0 GB; Q6_K ~4,0 GB; Q5_K_M ~3,7 GB; Q4_K_M ~3,2 GB.
- Cabe en GPU de consumo: cualquier GPU con 6 GB o mas de VRAM (por ejemplo, RTX 3060 6GB, RTX 4060 8GB, RTX 4070, RTX 4090) puede ejecutar Q4_K_M y Q5_K_M con capas en GPU; Q8_0 requiere entorno a 5 GB.
- GPU de datacenter (A100, H100) no son necesarias para un modelo de este tamano; el modelo esta pensado para ejecucion local.
- Opciones de despliegue: llama.cpp (CLI y servidor OpenAI), Ollama (`ollama run hf.co/ggufvault/Phi-4-mini-instruct-GGUF:Q4_K_M`), LM Studio, Jan, Open WebUI. El repo base es compatible con transformers.
- Descarga recomendada: Q4_K_M (2,64 GB), descrito como el equilibrio velocidad-calidad de uso diario (~4,85 bpw).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-GGUF (esta ficha) | 3,84B | 131.072 | MIT | GGUF (Q8_0 a Q4_K_M) | Cuantizacion K-Quants con calibracion multi-dominio |
| microsoft/Phi-4-mini-instruct | 3,84B | 131.072 | MIT | safetensors (BF16) | Modelo base oficial; requiere transformers o conversion a GGUF |
| ggufvault/Phi-4-mini-instruct-i1-GGUF | 3,84B | 131.072 | MIT | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Variante iMatrix iQuants, pesos mas agresivos para VRAM limitada |

No se dispone en la informacion proporcionada de comparativas numericas de rendimiento frente a otros modelos de la misma categoria (por ejemplo, Qwen o Llama de 3-4B); por tanto, la comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo entrenado principalmente en ingles, el rendimiento en los demas idiomas listados puede ser inferior.
- Riesgo de alucinacion: inherente a los modelos de 3,84B; la calibracion sobre CoT y codigo no elimina errores factuales, por lo que conviene validar salidas en produccion.
- Limitaciones de contexto: aunque la ventana es de 131.072 tokens, el rendimiento efectivo en contextos muy largos no esta verificado con benchmarks en esta ficha.
- Restricciones de licencia: MIT permite uso comercial sin restricciones significativas, pero se recomienda revisar los terminos del modelo base de Microsoft y las licencias de los datasets de calibracion (OpenHermes-2.5, gsm8k, python_code_instructions_18k_alpaca) si se redistribuye.
- Caveat de produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente a BF16; para tareas criticas de razonamiento o codigo se recomienda Q6_K o Q8_0.
- El repo ocupa 13,0 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- La model card no detalla el dataset de entrenamiento original ni si hubo RLHF/DPO; esa informacion debe consultarse en el repo base de Microsoft.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante iQuants: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
