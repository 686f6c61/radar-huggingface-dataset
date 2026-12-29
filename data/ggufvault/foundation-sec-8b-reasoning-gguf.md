# ggufvault/Foundation-Sec-8B-Reasoning-GGUF

## Resumen

Foundation-Sec-8B-Reasoning-GGUF es la versión cuantizada en formato GGUF del modelo Foundation-Sec-8B-Reasoning, un modelo de lenguaje especializado en ciberseguridad desarrollado por Foundation AI (Cisco) y publicado originalmente bajo el identificador fdtn-ai/Foundation-Sec-8B-Reasoning. Esta conversión la firma el usuario ggufvault y está pensada para uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo parte de una arquitectura LlamaForCausalLM con 8.030.425.152 parámetros (~8,03B) y una ventana de contexto máxima de 131.072 tokens (128K). Su rasgo distintivo es la especialización para tareas de seguridad: análisis de inteligencia de amenazas (CTI), verificación de identificadores CVE, CWE, TTP y APT, razonamiento multi-paso en contexto de ciberseguridad y configuración segura de entornos cloud.

Es relevante ahora porque permite ejecutar localmente, y con cuantización de 4 bits, un modelo orientado a ciberseguridad cuyo rendimiento en pruebas CTI supera en varios benchmarks a Llama 3.1 8B y se aproxima o roza a GPT-5-Nano (por ejemplo, CTI-RCM 0,753 frente a 0,531 y 0,672, respectivamente). El repositorio ocupa 26,9 GB y suma 2.022 descargas en apenas una semana desde su publicación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM |
| Parametros totales | 8.030.425.152 (~8,03B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer autoregresivo de la familia Llama (LlamaForCausalLM) con ~8,03B parámetros y ventana de 128K tokens. Hereda la plantilla de chat de tipo Phi (con marcas `<|system|>`, `<|user|>` y `<|assistant|>`, tokens de parada `<|end|>` y `<|endoftext|>`) y un system prompt por defecto que define al asistente como "Metis", un modelo de razonamiento en ciberseguridad desarrollado por Foundation AI en Cisco y publicado en noviembre de 2025, con instrucciones explícitas de rechazo ante peticiones de malware o ransomware o preguntas fuera del dominio de ciberseguridad.

En cuanto a la conversión cuantizada, ggufvault emplea K-Quants estáticos generados con llama.cpp sobre el corpus de calibración "bartowski_v6 GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", que mezcla Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibración estratificada combina chat multi-turno, tool/function calling, razonamiento matemático chain-of-thought y fragmentos de código. Los detalles del preentrenamiento, número de tokens, composición exacta del dataset y procesos de RLHF/DPO del modelo original no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional con plantilla Phi, multi-turno y system prompt.
- Razonamiento especializado en ciberseguridad (CTI-Reasoning) con verificación de identificadores CVE, CWE, TTP y APT.
- Análisis de inteligencia de amenazas: clasificación y evaluación de candidatos en tareas CTI-MCQA, CTI-RCM y CTI-VSP.
- Respuestas técnicas sobre cloud security con énfasis en producir y verificar configuraciones (JSON, Terraform, XML).
- Razonamiento multi-paso (chain-of-thought) para problemas matemáticos y lógicos, calibrado con datos tipo GSM8K.
- Soporte de chat conversacional con contexto largo (hasta 128K tokens).
- Formato compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante GGUF y plantilla Jinja preparada para `--jinja`.
- Mecanismo de rechazo entrenado ante consultas sobre malware/ransomware y fuera de dominio.

## Casos de uso

- **Triage de vulnerabilidades:** dado un listado de CVEs y CWEs, el modelo verifica y clasifica los identificadores y prioriza el riesgo; la ventana de 128K permite introducir boletines extensos con su contexto completo.
- **Generación de reglas y configuraciones cloud seguras:** produce y valida fragmentos de Terraform, JSON o XML para IAM, buckets S3 o seguridad de red, explicando la lógica y citando documentación relevante del proveedor.
- **Análisis de informes de inteligencia de amenazas (CTI):** resume y extrae TTPs, APTs e indicadores de informes técnicos largos en una sola pasada, aprovechando el rendimiento CTI-RCM de 0,753 del modelo original.
- **Asistente interno de seguridad para SOC:** despliegue local en Ollama o llama.cpp sin envío de datos a la nube, adecuado para información sensible que no puede salir del perímetro.
- **Auxiliar de respuesta a incidentes:** permite conversaciones multi-turno sobre logs, hipótesis de intrusión y pasos siguientes, con el system prompt reforzando el rechazo ante contenido ofensivo.
- **Apoyo a auditorías de configuración:** revisión de infraestructura como código (IaC) y comparación con buenas prácticas de los principales proveedores cloud.
- **Evaluación de riesgos y cumplimiento:** generación de resúmenes técnicos de exposición para equipos de gobernanza tecnológica.

## Benchmarks y rendimiento

Resultados del modelo base (copiados de fdtn-ai/Foundation-Sec-8B-Reasoning, previos a la cuantización; no se han publicado resultados específicos de las cuantizaciones GGUF):

| Benchmark | Foundation-Sec-8B-Reasoning | Llama 3.1 8B | GPT-5-Nano |
|---|---|---|---|
| CTI-MCQA | 0,691 | 0,607 | 0,688 |
| CTI-RCM | 0,753 | 0,531 | 0,672 |
| CTI-VSP | 0,856 | 0,811 | 0,822 |
| CTI-Reasoning | 0,411 | 0,335 | 0,431 |

Los benchmarks generalistas (MMLU, HumanEval, GSM8K) no están disponibles en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia:** ~8,5-9 GB en Q8_0; ~6,7-7 GB en Q6_K; ~5,7-6 GB en Q5_K_M; ~4,9-5,5 GB en Q4_K_M. Con K=128K de contexto, la caché KV puede añadir varios GB adicionales.
- **GPU recomendadas:** modelos con ≥8-12 GB VRAM para Q4_K_M/Q5_K_M (RTX 3060 12GB, RTX 4070, RTX 4090); ≥16-24 GB para Q8_0 con contexto largo (RTX 4090, A5000, L40S, A100/H100 en despliegues paralelos).
- **Consumer GPU:** sí cabe en GPUs de consumo; Q4_K_M funciona en RTX 3060 12GB, RTX 4060 Ti 16GB y similares; Q8_0 puede requerir 16 GB o descarga parcial a CPU.
- **Opciones de despliegue:** llama.cpp, Ollama, LM Studio, Jan, Open WebUI; conversión GGUF por llama.cpp. La plantilla Jinja embebida requiere `--jinja` en llama.cpp. También es compatible con el pipeline `text-generation` de transformers sobre los ficheros GGUF mediante el runtime correspondiente.
- **Latencia y throughput:** no disponibles en la información proporcionada. Los parámetros de muestreo recomendados por el autor (`generation_config.json`) son temperature=0,6, top_p=0,95 y repetition_penalty=1,1.
- **Almacenamiento:** el repositorio completo ocupa 26,9 GB; cada fichero individual de cuantización ocupa entre ~4,7 GB (Q4_K_M) y ~8,5 GB (Q8_0) aproximadamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks CTI | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Foundation-Sec-8B-Reasoning (base) | 8,03B | 131.072 | CTI-MCQA 0,691 · CTI-RCM 0,753 · CTI-VSP 0,856 · CTI-Reasoning 0,411 | other | safetensors |
| Foundation-Sec-8B-Reasoning-GGUF (este) | 8,03B | 131.072 | Igual que el base (no publicados los de GGUF) | other | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Llama 3.1 8B | ~8B | 128K (según metadata) | CTI-MCQA 0,607 · CTI-RCM 0,531 · CTI-VSP 0,811 · CTI-Reasoning 0,335 | Llama 3.1 Community | safetensors, GGUF ampliamente disponible |
| GPT-5-Nano | no disponible | no disponible | CTI-MCQA 0,688 · CTI-RCM 0,672 · CTI-VSP 0,822 · CTI-Reasoning 0,431 | propietaria | API (no pesos) |

## Limitaciones y advertencias

- **Sesgo idioma:** solo soportado en inglés (`en`); peticiones o contexto en castellano pueden degradar la calidad.
- **Especialización estrecha:** el system prompt por defecto instruye al modelo a rechazar consultas fuera de ciberseguridad, lo que puede hacerlo reacio a responder tareas generales.
- **Riesgo de alucinación en identificadores:** aunque entrenado para verificar CVE, CWE, TTP y APT, sigue siendo un modelo generativo y puede inventar identificadores si no se contrastan.
- **Licencia "other":** no se especifican en la información proporcionada los términos comerciales; es imprescindible revisar la licencia del modelo base fdtn-ai/Foundation-Sec-8B-Reasoning antes de uso en producción.
- **Cuantización:** las métricas de benchmark mostradas corresponden al modelo en precisión original; el comportamiento con Q4_K_M u otras cuantizaciones agresivas puede diferir y no hay mediciones publicadas.
- **Contexto 128K:** aunque el modelo anuncia 131.072 tokens, no se han publicado pruebas específicas de recuperación en contextos muy largos; la memoria necesaria para la caché KV crece de forma notable.
- **Instrucciones de seguridad:** el propio system prompt modelado incluye mecanismos de rechazo; los usuarios que redirijan el system prompt deben considerar implicaciones de cumplimiento.
- **Fecha del modelo:** el system prompt menciona noviembre de 2025, por lo que su conocimiento del mundo puede no estar actualizado en fechas posteriores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-GGUF
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF
- Modelo base (Reasoning): https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
- Modelo precursor (Foundation-Sec-8B): https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- Assets de marca ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibración: Bartowski calibration_datav5.txt (referenciado, sin URL exacta en la información disponible)
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibración GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibración python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
