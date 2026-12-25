# ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF

## Resumen

Foundation-Sec-8B-Reasoning-i1-GGUF es la versión cuantizada en formato GGUF del modelo fdtn-ai/Foundation-Sec-8B-Reasoning, un modelo de lenguaje de 8.030 millones de parámetros especializado en razonamiento de ciberseguridad (CTI, análisis de amenazas, configuración de nube). La cuantización la distribuye el usuario ggufvault mediante perfiles IQ4_NL e IQ4_XS generados con llama.cpp e iMatrix, con el objetivo de permitir el despliegue local en Ollama, LM Studio, Jan y Open WebUI.

El modelo base tiene arquitectura LlamaForCausalLM, 131.072 tokens de contexto y una plantilla de chat de tipo Phi. Está entrenado principalmente en inglés y orientado a perfiles de ciberseguridad. La disponibilidad en GGUF reduce significativamente el requisito de memoria frente al modelo original en safetensors, lo que permite ejecutarlo en GPU de consumo.

Su relevancia actual radica en que ofrece rendimiento de razonamiento en tareas CTI (CTI-Reasoning 0.411, CTI-MCQA 0.691) por encima de Llama 3.1 8B y cercano a GPT-5-Nano, con una licencia permisiva (other) y despliegue local sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM |
| Parametros totales | 8.030.425.152 (8,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); edición estática Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); plantilla Jinja2 embebida en metadatos `tokenizer.chat_template` |
| Plantilla de chat | Phi (copiada del modelo base, 2.711 caracteres, compatible con `--jinja`) |
| Tamaño del repositorio | 10,1 GB |
| Modelo base | fdtn-ai/Foundation-Sec-8B-Reasoning |
| Linaje | fdtn-ai/Foundation-Sec-8B → Foundation-Sec-8B-Reasoning |

## Arquitectura y entrenamiento

El modelo base es un transformer causal estándar (LlamaForCausalLM) de 8.030 millones de parámetros con una ventana de contexto máxima de 131.072 tokens. No se trata de una arquitectura MoE ni híbrida; es un decoder-only clásico.

No se dispone de información detallada sobre los datos de entrenamiento del modelo base (número de tokens, composición del conjunto, si se aplicó RLHF o DPO) en la información proporcionada. La model card sí indica que el modelo base es una evolución de fdtn-ai/Foundation-Sec-8B y que su nombre interno es "Metis", dentro de la familia "Minerva" de Foundation AI (Cisco), con lanzamiento en noviembre de 2025. La plantilla de chat muestra un prompt de sistema orientado a ciberseguridad con énfasis en identificadores CTI (CVEs, CWEs, TTPs, APTs) y configuración de nube.

La cuantización i1-GGUF está generada con llama.cpp mediante iMatrix y perfiles `IQ4_NL` e `IQ4_XS`, con protección de los tensores de entrada/salida (embedding y output) en Q8_0. El corpus de calibración es `bartowski_v6` (mezcla híbrida de chat, tool calling, código y chain-of-thought): `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Este perfil busca preservar la precisión en múltiples dominios frente a una cuantización uniforme.

## Capacidades

- Generación de texto con razonamiento (chain-of-thought) en inglés.
- Razonamiento especializado en ciberseguridad: CTI (CTI-MCQA, CTI-RCM, CTI-VSP, CTI-Reasoning).
- Análisis de identificadores CTI (CVEs, CWEs, TTPs, clasificaciones APT) según el prompt de sistema.
- Configuración de nube: generación y verificación de configuraciones JSON, Terraform, XML.
- Conocimiento de código Python (presente en corpus de calibración).
- Conversación multi-turno con la plantilla Phi.
- Contexto largo de 131.072 tokens para análisis de documentos extensos.
- Tool calling: no confirmado explícitamente en la model card, aunque el corpus de calibración incluye llamadas a herramientas. No disponible como feature declarada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento: el nombre "Reasoning" y las benchmarks CTI-Reasoning sugieren comportamiento de razonamiento, pero no se detalla si existe modo thinking explícito. No disponible.
- Instrucción de rechazo para preguntas dañinas (malware, ransomware) y fuera de ciberseguridad, según el prompt de sistema.

## Casos de uso

- Triaje de alertas CTI: el modelo puede clasificar y priorizar alertas de inteligencia de amenazas usando sus 131.072 tokens de contexto para procesar históricos de incidentes o feeds completos y razonar sobre TTPs, APTs y CWEs con identificadores precisos.
- Asistente de analista SOC: integrado en Ollama o LM Studio, puede atender consultas en inglés sobre CVEs, explicar vectores de ataque y proponer mitigaciones, apoyándose en su entrenamiento específico de seguridad.
- Revisión de configuraciones en la nube: el modelo está orientado a verificar y generar configuración JSON, Terraform y XML, por lo que puede validar configuraciones de IAM, buckets S3 o redes virtuales en pipelines de revisión.
- Generación de informes de amenazas: con contexto de 128K tokens, puede resumir informes largos o cadenas de correos y producir resúmenes técnicos en inglés con referencias a identificadores CTI.
- Despliegue local en entornos aislados: al ser GGUF con cuantización IQ4, puede ejecutarse en una estación de trabajo con GPU de consumo sin enviar datos confidenciales de seguridad a la nube.
- Automatización de análisis en CI/CD de IaC: el modelo puede generar y revisar configuraciones de infraestructura, aunque debe validarse la salida (ver limitaciones).
- Educación y simulación en ciberseguridad: como modelo conversacional basado en plantilla Phi, sirve para escenarios de capacitación sobre CWE y mitigaciones, con supervisión humana.

## Benchmarks y rendimiento

Los datos proceden del modelo base (pre-cuantización). No hay benchmarks específicos de la versión GGUF publicados en la información disponible.

| Benchmark | Foundation-Sec-8B-Reasoning | Llama 3.1 8B | GPT-5-Nano |
|---|---|---|---|
| CTI-MCQA | 0,691 | 0,607 | 0,688 |
| CTI-RCM | 0,753 | 0,531 | 0,672 |
| CTI-VSP | 0,856 | 0,811 | 0,822 |
| CTI-Reasoning | 0,411 | 0,335 | 0,431 |

Interpretación: supera a Llama 3.1 8B en las cuatro métricas CTI; iguala a GPT-5-Nano en CTI-MCQA (0,691 frente a 0,688) y queda por debajo en CTI-Reasoning (0,411 frente a 0,431). No hay datos de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para IQ4_NL/IQ4_XS: aproximadamente 4,5–5,5 GB de pesos (8,03 B × ~4,5 bits) más overhead de contexto. Con contexto de 128K tokens, el consumo de KV cache puede ser notable; se recomienda reducir el contexto (`--ctx-size`) para GPU de consumo.
- GPU recomendadas: Adecuado para RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4080/4090; también A100, H100 o L40S para mayor contexto y throughput.
- Caben en GPU de consumo: sí, con IQ4_NL o IQ4_XS y contexto moderado (4K–32K). Para 128K tokens completos se recomienda 24 GB o más, o usar técnicas de KV cache cuantizada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repo: 10,1 GB, incluyendo todos los archivos GGUF (IQ4_NL, IQ4_XS) y metadatos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento CTI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-Sec-8B-Reasoning (con GGUF i1) | 8,03 B | 131.072 | CTI-MCQA 0,691; CTI-Reasoning 0,411 | other | Hugging Face; varios formatos |
| Llama 3.1 8B | 8 B | 128K | CTI-MCQA 0,607; CTI-Reasoning 0,335 | Llama 3.1 Community License | Hugging Face; GGUF oficial |
| GPT-5-Nano | no disponible | no disponible | CTI-MCQA 0,688; CTI-Reasoning 0,431 | propietaria | API |
| Foundation-Sec-8B (sin Reasoning) | 8,03 B | no disponible | no disponible | other | Hugging Face (repo base) |

El modelo destaca frente a Llama 3.1 8B en cuatro métricas CTI; la comparación con GPT-5-Nano es de orden de magnitud similar (y ligeramente inferior en CTI-Reasoning) pese a la diferencia de tamaño y disponibilidad local.

## Limitaciones y advertencias

- Idiomas: solo inglés (`language: en`); no se garantiza rendimiento en español ni en otros idiomas.
- Riesgo de alucinación: pese a que el prompt de sistema insiste en la precisión de identificadores CVE, CWE, TTP y APT, como cualquier LLM puede generar identificadores falsos o configuraciones incorrectas. Verificar siempre.
- Sesgos: no se ha documentado análisis de sesgos en la información disponible.
- Licencia: `other`; no se explicitan condiciones de uso comercial en la model card. Revisar la licencia del modelo base (fdtn-ai/Foundation-Sec-8B-Reasoning) antes de uso en producción o redistribución.
- Uso fuera de ciberseguridad: el prompt de sistema instruye al modelo a rechazar consultas no relacionadas con ciberseguridad; esto limita su uso como modelo generalista.
- Contexto largo: los 131.072 tokens son el límite nominal; el rendimiento efectivo a contextos muy largos y la cuantización IQ4 pueden degradar la precisión.
- Cuantización: IQ4_NL/IQ4_XS introduce pérdida de precisión frente a los pesos originales en safetensors; para tareas críticas se recomienda usar Q8_0 o el modelo base en f16/bf16.
- Contenido sensible: aunque el modelo rechaza malware o ransomware por diseño, no debe considerarse un filtro de seguridad absoluto; implementar controles adicionales.
- Benchmarks: no hay resultados de la versión cuantizada; los publicados corresponden al modelo base.
- Plantilla de chat: requiere usar la plantilla Phi exacta (embebida en GGUF) con `--jinja`; usar otra plantilla puede degradar el comportamiento.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF
- Repositorio GGUF estático (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
- Modelo de linaje: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibración `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Corpus `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Corpus `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
