# ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF

## Resumen

Foundation-Sec-8B-Reasoning-i1-GGUF es la version cuantizada en formato GGUF del modelo fdtn-ai/Foundation-Sec-8B-Reasoning, un modelo especializado en ciberseguridad desarrollado por Foundation AI en Cisco, conocido internamente como Metis dentro de la familia Minerva. Esta variante concreta la publica el usuario ggufvault bajo la edicion i1-GGUF, con cuantizaciones no lineales IQ4_NL e IQ4_XS generadas mediante llama.cpp con iMatrix y proteccion de tensores de embeddings y salida en Q8_0.

El modelo parte de una arquitectura LlamaForCausalLM con 8.030.425.152 parametros totales (8,03B) y una longitud de contexto de 131.072 tokens. Su proposito es asistir a profesionales de ciberseguridad en tareas de inteligencia de amenazas (CTI), analisis de vulnerabilidades, configuracion de seguridad en la nube y razonamiento estrategico. La relevancia de estos cuantizados GGUF radica en que permiten ejecutar localmente un modelo de 8B especializado en seguridad con herramientas de uso masivo como Ollama, llama.cpp y LM Studio, reduciendo el consumo de VRAM frente al modelo original.

El repositorio base acumula 2.418 descargas y un tamano total de 10,1 GB. Se distribuye bajo licencia "other" y soporta unicamente el idioma ingles. Destaca por su plantilla de chat en formato Phi con modo conversacional y un system prompt por defecto que orienta el rol del modelo hacia la ciberseguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decodificador) |
| Parametros totales | 8.030.425.152 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); disponibles por separado Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio alternativo |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); libreria declarada como transformers |
| Tamano del repositorio | 10,1 GB |
| Plantilla de chat | Phi (2.711 caracteres, compatible con --jinja) |
| Ajustes por defecto | temperature=0.6, top_p=0.95, repetition_penalty=1.1 |

## Arquitectura y entrenamiento

El modelo subyacente emplea una arquitectura transformer decodificadora de tipo LlamaForCausalLM con 8,03B de parametros y ventana de contexto de 131.072 tokens. La version i1-GGUF no modifica la arquitectura: aplica cuantizacion no lineal IQ4_NL e IQ4_XS con generacion via iMatrix (imatrix) de llama.cpp, protegiendo tensores de salida y de embeddings en Q8_0 mediante el perfil "sota_protect". El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought), compuesto por calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca.

La informacion disponible no detalla el numero de tokens de entrenamiento ni si se empleo RLHF o DPO en el modelo original. El system prompt embebido en la plantilla de chat indica que el modelo se presenta como Metis, modelo de razonamiento en ciberseguridad de la familia Minerva desarrollado por Foundation AI en Cisco y publicado en noviembre de 2025. La plantilla Phi define tokens de parada `<|end|>` y `<|endoftext|>` y activa un comportamiento reusante frente a consultas fuera de dominio o maliciosas (por ejemplo, generacion de malware).

## Capacidades

- Generacion de texto y razonamiento especializado en ciberseguridad (CTI, analisis de vulnerabilidades, TTPs, clasificacion APT).
- Razonamiento multi-paso orientado a tareas analiticas (etiquetas think en la model card del autor; el modelo base es de tipo reasoning).
- Identificacion precisa de identificadores de seguridad: CVEs, CWEs y TTPs.
- Analisis y generacion de configuraciones de seguridad en la nube en formatos como JSON, Terraform o XML.
- Soporte conversacional multi-turno con plantilla Phi compatible con --jinja.
- Tool calling / function calling: la model card cita el formato de chat con function/tool calling dentro del corpus de calibracion, aunque no se documenta un protocolo especifico de herramientas.
- Capacidad multilingue limitada: unicamente ingles.
- Modo de rechazo controlado ante consultas fuera de dominio o maliciosas (generacion de malware/ransomware), segun el system prompt por defecto.

## Casos de uso

- Analisis de inteligencia de amenazas (CTI): el modelo puede validar y referenciar identificadores CVE, CWE y TTPs en informes, reduciendo errores de identificacion que son criticos en este dominio, con una ventana de 128K tokens para ingerir informes extensos.
- Triaje de alertas SOC: integrado via Ollama o llama.cpp, el modelo puede resumir alertas y proponer acciones de contencion en flujos multi-turno, aprovechando su especializacion en seguridad y su bajo coste de inferencia local con cuantizacion IQ4.
- Generacion y revision de configuraciones cloud: el modelo produce y verifica configuraciones en JSON, Terraform o XML, un caso soportado explicitamente en su system prompt, para revisiones de seguridad previas a despliegues.
- Asistente conversacional de seguridad en local: desplegado con LM Studio u Open WebUI en estaciones de trabajo aisladas, permite consultar buenas practicas y analisis sin enviar datos sensibles a APIs externas.
- Analisis de informes y documentacion tecnica extensa: con 131.072 tokens de contexto puede procesar informes largos, advisories y documentacion de proveedores en una sola pasada.
- Componente en pipelines de analisis de vulnerabilidades: el modelo puede integrarse como paso de enriquecimiento y clasificacion en herramientas propias, invocando el runtime de llama.cpp o via API compatible con endpoints.
- Soporte a formacion y documentacion de seguridad: generacion de explicaciones tecnicas de configuraciones y de conceptos de seguridad a partir de prompts conversacionales.

## Benchmarks y rendimiento

Los resultados estan copiados del modelo base (fdtn-ai/Foundation-Sec-8B-Reasoning), por lo que corresponden a cifras de referencia previas a la cuantizacion.

| Benchmark | Foundation-Sec-8B-Reasoning | Llama 3.1 8B | GPT-5-Nano |
|---|---|---|---|
| CTI-MCQA | 0.691 | 0.607 | 0.688 |
| CTI-RCM | 0.753 | 0.531 | 0.672 |
| CTI-VSP | 0.856 | 0.811 | 0.822 |
| CTI-Reasoning | 0.411 | 0.335 | 0.431 |

No se han publicado en la informacion disponible resultados propios de las cuantizaciones IQ4_NL o IQ4_XS de este repositorio.

## Requisitos de hardware

- VRAM estimada: con cuantizacion IQ4 (aprox. 4-5 bits por peso) el modelo de 8,03B ocupa aproximadamente 4,5-5,5 GB de VRAM para los pesos, mas overhead de contexto KV; con 131K tokens de contexto el consumo de KV cache puede ser elevado y conviene limitar la ventana practica segun la GPU.
- GPU de datacenter recomendadas: A100, H100 o similares para aprovechar la ventana completa de 128K tokens.
- GPU de consumo: cabe en GPUs con 8-12 GB de VRAM (RTX 4070, RTX 4080, RTX 4090) con cuantizaciones IQ4 y contextos moderados; en RTX 4090 (24 GB) se puede ampliar notablemente el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, con plantilla Phi y soporte --jinja. No se documenta soporte especifico de vLLM para estos archivos GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajustes de generacion recomendados por el autor: temperature=0.6, top_p=0.95, repetition_penalty=1.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-Sec-8B-Reasoning-i1-GGUF (este) | 8,03B | 131.072 | Razonamiento en ciberseguridad, cuantizado GGUF | other | Hugging Face (ggufvault) |
| Foundation-Sec-8B-Reasoning (base) | 8B | no disponible en esta ficha; la cuantizacion declara 131.072 | Razonamiento en ciberseguridad | other | Hugging Face (fdtn-ai) |
| Llama 3.1 8B | 8B | no disponible | Generalista | Licencia Llama 3.1 | Hugging Face / Meta |
| GPT-5-Nano | no disponible | no disponible | Generalista propietario | Propietaria | API cerrada |

En benchmarks CTI (CTI-MCQA, CTI-RCM, CTI-VSP, CTI-Reasoning) el modelo base supera a Llama 3.1 8B en las cuatro metricas y se situa cerca de GPT-5-Nano, por encima en CTI-VSP (0.856 frente a 0.822) y por debajo en CTI-Reasoning (0.411 frente a 0.431). No se dispone de comparativas con otros modelos GGUF cuantizados.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas no se detallan en la model card del cuantizado; es necesario revisar la licencia del modelo base fdtn-ai/Foundation-Sec-8B-Reasoning antes de cualquier uso comercial.
- Solo ingles: no se garantiza soporte de otros idiomas.
- Riesgo de alucinacion en identificadores tecnicos: CVEs, CWEs y TTPs pueden generarse de forma incorrecta; el propio system prompt advierte de la importancia de su validacion, pero conviene verificar todo identificador en produccion.
- Ambito restringido: el modelo esta disenado para ciberseguridad y rechaza consultas fuera de dominio; no es adecuado como modelo generalista.
- Comportamiento de rechazo: el system prompt por defecto instruye rechazar consultas maliciosas o fuera de dominio, lo que puede afectar a casos de uso legitimos si se modifica la plantilla.
- Cuantizacion IQ4: las perdidas de precision respecto al modelo original no estan cuantificadas en los benchmarks publicados en esta ficha.
- Ventana de contexto: aunque se declaran 131.072 tokens, el uso practico en GPU de consumo dependera de la VRAM disponible para la KV cache.
- Sin informacion de entrenamiento: no se documentan composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
- Linea upstream (Foundation-Sec-8B): https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Repositorio de cuantizaciones K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
