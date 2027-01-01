# ggufvault/Foundation-Sec-8B-Reasoning-GGUF

## Resumen

Foundation-Sec-8B-Reasoning-GGUF es la version cuantizada en formato GGUF del modelo fdtn-ai/Foundation-Sec-8B-Reasoning, un modelo de lenguaje de 8.030.425.152 parametros (8,03B) especializado en razonamiento y analisis de ciberseguridad. La cuantizacion la ha realizado el usuario ggufvault y esta disenada para su despliegue local en motores derivados de llama.cpp como Ollama, LM Studio, Jan o Open WebUI.

El modelo base, desarrollado por Foundation AI (Cisco), esta orientado a tareas de inteligencia de amenazas (CTI), analisis de vulnerabilidades, configuracion de seguridad en la nube y razonamiento tecnico sobre indentificadores CVE, CWE, TTPs y clasificaciones de APTs. La arquitectura subyacente es LlamaForCausalLM con una ventana de contexto maxima de 131.072 tokens, lo que permite manejar documentos extensos de seguridad sin truncar.

Este repositorio aporta cuatro niveles de cuantizacion estatica K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) con plantilla de chat Phi heredada del modelo original. Su relevancia actual radica en que permite ejecutar un modelo especializado en seguridad, con razonamiento y 128K de contexto, sobre hardware de consumo, algo inviable en la version en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer denso) |
| Parametros totales | 8.030.425.152 (8,03B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); la familia IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de tipo LlamaForCausalLM, con 8,03B de parametros y una ventana de contexto maxima de 131.072 tokens. Ha sido desarrollado por Foundation AI en Cisco, dentro de la familia Minerva, y publicado como Foundation-Sec-8B-Reasoning en noviembre de 2025 segun la plantilla de chat del modelo.

La informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no esta disponible en la informacion proporcionada. Si se detallan los detalles de la cuantizacion: se uso el metodo de conversion K-Quant estatica de llama.cpp y un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

Los parametros de muestreo por defecto del modelo base son temperature=0.6, top_p=0.95 y repetition_penalty=1.1. La plantilla de chat es de tipo Phi, con tokens de parada `<|end|>` y `<|endoftext|>`.

## Capacidades

- Generacion de texto conversacional en ingles con prominente capacidad de razonamiento encadenado (chain-of-thought).
- Razonamiento especifico en ciberseguridad: inteligencia de amenazas (CTI), analisis de vulnerabilidades e identificadores CVE, CWE, TTPs y APTs.
- Analisis y produccion de configuraciones de seguridad en la nube (JSON, Terraform, XML).
- Soporte de tool calling / function calling, segun el corpus de calibracion y la plantilla --jinja.
- Capacidad de agente con razonamiento multi-paso, inferida del modo de razonamiento del modelo y de la etiqueta conversational del repositorio.
- Manejo de documentos extensos gracias a los 131.072 tokens de contexto.
- Capacidad multilingue restringida al ingles segun los metadatos de idioma del repositorio.

## Casos de uso

- Analisis de inteligencia de amenazas (CTI): el modelo puede interpretar indicadores, mapear patrones a TTPs de MITRE ATT&CK y clasificar APTs usando su conocimiento especializado y su ventana de 128K para incorporar informes extensos completos.
- Triage de vulnerabilidades: dado un listado de CVEs, el modelo razona sobre severidad, impacto y mitigaciones, y puede enlazar cada CVE con su CWE correspondiente en un pipeline automating de gestion de parches.
- Revision de configuraciones cloud: el modelo puede validar ficheros Terraform, JSON o XML de AWS, Azure o GCP y senalar desviaciones de buenas practicas, citando documentacion del proveedor.
- Asistencia a analistas SOC: integrado via Ollama o llama.cpp en una herramienta local, sirve como copiloto para correlacionar alertas y redactar informes de incidentes con razonamiento paso a paso.
- Generacion y revision de codigo de seguridad: gracias a la calibracion sobre codigo Python y a las capacidades de generacion, puede revisar scripts de automatizacion de seguridad y proponer correcciones en un flujo de CI/CD.
- Despliegue local en entornos air-gapped: al existir en GGUF con cuantizaciones Q4_K_M a Q8_0, es desplegable en maquinas sin acceso a internet, algo critico en tareas de seguridad donde no se pueden enviar datos a APIs externas.
- Formacion y evaluacion: util como banco de pruebas para investigadores que quieran evaluar modelos especializados de 8B con cuantizacion de bajo bit frente a modelos generalistas.

## Benchmarks y rendimiento

Los datos de benchmark disponibles corresponden al modelo base antes de la cuantizacion, copiados de la model card de fdtn-ai/Foundation-Sec-8B-Reasoning:

| Benchmark | Foundation-Sec-8B-Reasoning | Llama 3.1 8B | GPT-5-Nano |
|---|---|---|---|
| CTI-MCQA | 0.691 | 0.607 | 0.688 |
| CTI-RCM | 0.753 | 0.531 | 0.672 |
| CTI-VSP | 0.856 | 0.811 | 0.822 |
| CTI-Reasoning | 0.411 | 0.335 | 0.431 |

No se han publicado en la informacion disponible resultados de benchmarks en MMLU, HumanEval, GSM8K ni mediciones especificas para las variantes GGUF cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia (8,03B de parametros): aproximadamente 9 GB en Q8_0, 7 GB en Q6_K, 6 GB en Q5_K_M y 5 GB en Q4_K_M, sin contar el KV cache. Con 128K de contexto completo el KV cache anade varios GB adicionales que dependen de la ventana configurada.
- GPU recomendadas: A100, H100 o L40S para contexto largo y concurrencia; RTX 4090 o RTX 3090 para uso individual con cuantizaciones Q5_K_M o Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M o Q5_K_M (8 GB puede ser ajustado para contexto muy largo), y en tarjetas de 10-12 GB para Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio indica compatibilidad con quantized y llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen fuertemente de la GPU, del nivel de cuantizacion y de la longitud de contexto activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-Sec-8B-Reasoning (GGUF, este repo) | 8,03B | 131.072 | Ciberseguridad y razonamiento | other | GGUF en Hugging Face, llama.cpp, Ollama, LM Studio |
| Llama 3.1 8B | 8B | no disponible en la informacion | Generalista | no disponible en la informacion | Amplia; comparativa de benchmarks presente en la model card |
| GPT-5-Nano | no disponible | no disponible | Generalista propietario | Propietaria (no open source) | API de OpenAI; comparativa de benchmarks presente en la model card |

En los cuatro benchmarks de ciberseguridad recogidos (CTI-MCQA, CTI-RCM, CTI-VSP, CTI-Reasoning), Foundation-Sec-8B-Reasoning supera a Llama 3.1 8B en todas las metricas y queda por encima o en linea con GPT-5-Nano, salvo en CTI-Reasoning donde GPT-5-Nano obtiene 0.431 frente a 0.411 del modelo de Cisco.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Al estar entrenado para ciberseguridad en ingles, puede presentar peor rendimiento en consultas fuera de ese dominio; la propia plantilla de chat indica que el modelo debe rechazar preguntas no relacionadas con ciberseguridad.
- Riesgo de alucinacion: los identificadores CVE, CWE, TTPs y APTs pueden generarse de forma incorrecta; la plantilla insiste en la exactitud de estos identificadores, lo que sugiere que es un punto de fallo conocido. Conviene validar siempre contra fuentes autorizadas.
- Limitaciones de contexto o idioma: soporte solo en ingles segun los metadatos; el contexto de 128K es elevado pero eleva el consumo de memoria.
- Restricciones de licencia: la licencia es "other" tanto en el repositorio GGUF como (implicitamente) en el modelo base; no se especifican terminos de uso comercial en la informacion disponible y deben revisarse en el repositorio de fdtn-ai antes de usarlo en produccion.
- Caveat de produccion: los benchmarks recogidos son del modelo base en precision completa; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente la calidad numerica, por lo que conviene validar metricas en la variante elegida.
- El modelo esta orientado a profesionales de ciberseguridad; su plantilla de chat pide rechazar explicitamente consultas sobre generacion de malware o ransomware, por lo que no debe usarse para fines ofensivos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-GGUF
- Modelo base en Hugging Face: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
- Linea ascendente (Foundation-Sec-8B): https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Repositorio de cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF
- Perfil del cuantizador en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- Datasets de calibracion citados: teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (disponibles en Hugging Face)
