# ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF

## Resumen

Foundation-Sec-8B-Reasoning-i1-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo Foundation-Sec-8B-Reasoning, un modelo de lenguaje de 8,03 mil millones de parametros especializado en ciberseguridad y razonamiento sobre amenazas. Los pesos originales fueron desarrollados por Foundation AI (Cisco), dentro de la familia Minerva (nombre interno Metis), y esta version cuantizada la publica el usuario ggufvault bajo la denominacion i1-GGUF.

El problema que resuelve es doble: por un lado, ofrecer un modelo afinado especificamente para tareas de inteligencia de amenazas (identificadores CVE, CWE, TTP y clasificaciones APT), seguridad en la nube y razonamiento estrategico en contextos defensivos; por otro, permitir su ejecucion local en hardware de consumo mediante cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp e iMatrix.

Es relevante ahora porque los modelos de ciberseguridad de 8B con ventana de 131.072 tokens siguen siendo escasos, y esta version facilita su despliegue en Ollama, LM Studio, llama.cpp, Jan o Open WebUI sin depender de infraestructura en la nube, algo critico cuando se procesan datos sensibles de incidentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.425.152 (8,03B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion no lineal con proteccion de tensores de salida/embedding en Q8_0 via iMatrix, perfil sota_protect, corpus de referencia bartowski_v6). Los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (repo principal), transformers como library_name; repo de 10,1 GB |

## Arquitectura y entrenamiento

La arquitectura es LlamaForCausalLM, un transformer decoder-only denso de 8,03B parametros con atencion causal estandar, sin mezcla de expertos ni componentes hibridos SSM. La ventana de contexto maxima es de 131.072 tokens. La plantilla de chat embebida en `tokenizer.chat_template` es de tipo Phi, con tokens de parada `<|end|>` y `<|endoftext|>`, compatible con `--jinja`. Los valores por defecto de muestreo del `generation_config.json` original son temperature=0,6, top_p=0,95 y repetition_penalty=1,1.

El modelo base fue afinado por Foundation AI (Cisco) para razonamiento en ciberseguridad, con un prompt de sistema que instruye al modelo a actuar como un especialista senior en seguridad, verificar la exactitud de identificadores CVE/CWE/TTP/APT y rechazar consultas fuera de dominio o potencialmente daninas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La cuantizacion i1-GGUF se genero con llama.cpp e iMatrix usando como corpus de calibracion bartowski_v6 (mezcla hibrida de chat, tool calling, codigo y chain-of-thought: `calibration_datav5.txt` de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso orientado a ciberseguridad.
- Analisis de inteligencia de amenazas (CTI) con verificacion de identificadores CVE, CWE, TTP y clasificaciones APT.
- Razonamiento estrategico sobre incidentes y evaluacion de riesgos en contextos defensivos.
- Manejo de configuraciones de seguridad en la nube en formatos JSON, Terraform o XML.
- Generacion y analisis de codigo, segun el perfil de calibracion del cuantizado.
- Soporte de tool calling / function calling implicito en la plantilla Phi y en el corpus de calibracion.
- Modo de razonamiento integrado (modelo *Reasoning* de la familia Minerva de Cisco), con etiquetas think en determinados formatos de salida.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Triage de alertas SOC: clasificar y priorizar alertas usando la ventana de 128K tokens para cargar logs extensos y el razonamiento del modelo para correlacionar indicadores.
- Investigacion de vulnerabilidades: dado un CVE y su contexto, el modelo puede generar analisis de impacto, vectores de ataque y mitigaciones recomendadas, beneficiandose de la especializacion en identificadores CVE/CWE.
- Revision de configuraciones en la nube: evaluar ficheros Terraform, JSON IAM o manifiestos para detectar configuraciones inseguras, gracias al entrenamiento especifico en formatos de proveedores cloud.
- Generacion de reglas de deteccion: redactar y revisar reglas Sigma, YARA o consultas SIEM a partir de descripciones textuales de TTPs.
- Analisis de malware con LLM local: al ejecutarse en Ollama o llama.cpp, permite procesar muestras y metadatos sin enviar informacion sensible fuera de la organizacion.
- Extraccion de inteligencia de informes: resumir informes extensos de CTI y extraer identificadores estructurados con coherencia en un contexto de 131.072 tokens.
- Asistente interno para equipos de seguridad: servir como copiloto conversacional en LM Studio u Open WebUI para consultas operativas.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base sin cuantizar (Foundation-Sec-8B-Reasoning), no a esta version IQ.

| Benchmark | Foundation-Sec-8B-Reasoning | Llama 3.1 8B | GPT-5-Nano |
|---|---|---|---|
| CTI-MCQA | 0,691 | 0,607 | 0,688 |
| CTI-RCM | 0,753 | 0,531 | 0,672 |
| CTI-VSP | 0,856 | 0,811 | 0,822 |
| CTI-Reasoning | 0,411 | 0,335 | 0,431 |

No hay datos de benchmarks especificos para las cuantizaciones IQ4_NL o IQ4_XS.

## Requisitos de hardware

- Con 8,03B parametros, en IQ4_XS o IQ4_NL el peso ocupa aproximadamente 4,3-4,6 GB; con overhead de KV cache para 128K tokens el consumo de VRAM puede superar los 16-20 GB si se usa la ventana completa.
- Cabe en GPU de consumo: RTX 4090 (24 GB) para contexto largo, RTX 4070/4080 (12-16 GB) para contexto moderado, y GPUs con 8-12 GB si se limita el contexto.
- Recomendado para inferencia robusta: RTX 4090, L40S, A100 40/80 GB o H100 para contexto completo de 128.072 tokens y throughput alto.
- Despliegue via llama.cpp, Ollama, LM Studio, Jan y Open WebUI; los K-quants estaticos Q8_0/Q6_K/Q5_K_M/Q4_K_M estan en un repositorio hermano.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Foundation-Sec-8B-Reasoning (base, fdtn-ai) | 8,03B | 128K | Ciberseguridad + reasoning | other |
| Foundation-Sec-8B-Reasoning-i1-GGUF (este) | 8,03B | 128K | Ciberseguridad + reasoning, GGUF IQ | other |
| Llama 3.1 8B | 8B | 128K | Generalista | Llama 3.1 Community |
| GPT-5-Nano | no disponible | no disponible | Generalista propietario | propietaria |

En los benchmarks CTI publicados por fdtn-ai, Foundation-Sec-8B-Reasoning supera a Llama 3.1 8B en las cuatro metricas y rivaliza o supera a GPT-5-Nano en CTI-RCM, CTI-VSP y CTI-MCQA.

## Limitaciones y advertencias

- Sesgos: no hay informes de evaluacion de sesgos para este modelo; es un modelo especializado en el dominio de ciberseguridad y su uso general puede degradarse.
- Riesgo de alucinacion: aunque el prompt de sistema exige exactitud en identificadores CVE/CWE/TTP, debe considerarse que puede generar identificadores inexistentes o mitigaciones erroneas; conviene validar en produccion.
- Idioma: solo ingles; el soporte de castellano no esta garantizado.
- Licencia "other": no se detallan los terminos exactos en la informacion disponible; verificar los terminos de uso comercial de la licencia del modelo base fdtn-ai/Foundation-Sec-8B-Reasoning antes de desplegar.
- Dominio restringido: el prompt de sistema indica rechazar consultas no relacionadas con ciberseguridad, lo que puede limitar su uso como asistente general.
- Cuantizacion: la perdida de precision de las cuantizaciones IQ4 puede afectar tareas que requieran exactitud fina en tokens o identificadores; se recomienda validar frente a la version original.
- Longitud de contexto: usar 128K tokens completos incrementa sustancialmente la memoria y puede provocar degradacion en modelos de 8B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
- Lineage upstream: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
