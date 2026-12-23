# ggufvault/Foundation-Sec-8B-Reasoning-GGUF

## Resumen

Foundation-Sec-8B-Reasoning es un modelo de lenguaje de 8.030 millones de parámetros especializado en ciberseguridad y razonamiento, desarrollado por Foundation AI (Cisco) y publicado bajo el nombre interno "Metis" dentro de la familia Minerva. Esta ficha corresponde a la versión cuantizada en formato GGUF elaborada por ggufvault a partir del modelo original `fdtn-ai/Foundation-Sec-8B-Reasoning`, pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo emplea una arquitectura LlamaForCausalLM con una ventana de contexto de 131.072 tokens y está orientado a tareas de análisis de seguridad, inteligencia de amenazas (CTI), razonamiento estratégico y verificación de configuraciones cloud. Su relevancia radica en combinar un tamaño manejable (8B) con un contexto muy largo y un ajuste específico para terminología de ciberseguridad (CVE, CWE, TTP, APT), lo que permite ejecutarlo en hardware de consumo o en servidores modestos sin renunciar a capacidades de razonamiento especializado.

La versión GGUF ofrecida por ggufvault incluye cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus híbrido de chat, tool calling, código y chain-of-thought. El modelo base está entrenado únicamente en inglés y se distribuye bajo licencia "other", por lo que conviene revisar los términos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.425.152 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); variantes iMatrix IQ en repo separado |
| Idiomas soportados | inglés (en) |
| Licencia | other |
| Formato de pesos | GGUF (repo cuantizado); el modelo base en safetensors |
| Modelo base | fdtn-ai/Foundation-Sec-8B-Reasoning |
| Linaje | fdtn-ai/Foundation-Sec-8B |
| Plantilla de chat | Phi (2.711 caracteres, compatible con --jinja) |
| Tokens de parada | `<|end|>`, `<|endoftext|>` |
| Sampling por defecto | temperature=0.6, top_p=0.95, repetition_penalty=1.1 |
| Tamano del repo | 26,9 GB |
| Runtime | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Llama (LlamaForCausalLM) con 8,03B parámetros densos, sin mezcla de expertos. La ventana de contexto de 131.072 tokens permite procesar documentos extensos, como informes de incidentes, logs o configuraciones cloud completas, en una sola pasada.

Los detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card del modelo base sí indica que se trata de un modelo de razonamiento de la familia Minerva, con un system prompt por defecto que lo describe como "Metis", un especialista senior en ciberseguridad con instrucciones explícitas de precisión en identificadores CVE, CWE, TTP y APT, y de rechazo ante consultas dañinas o fuera del dominio de ciberseguridad.

La cuantización GGUF se realizó mediante conversión estática K-Quant con llama.cpp. La calibración emplea el corpus "bartowski_v6" (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, function/tool calling, razonamiento matemático y fragmentos de código. Existe además un repositorio separado con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.).

## Capacidades

- Generación de texto y razonamiento especializado en ciberseguridad (análisis de amenazas, CTI, respuesta a incidentes).
- Razonamiento multi-paso y chain-of-thought, con benchmarks específicos de razonamiento CTI.
- Conocimiento y verificación de identificadores de seguridad: CVE, CWE, TTP y clasificaciones APT.
- Análisis y producción de configuraciones cloud en formatos JSON, Terraform, XML, etc., con énfasis en precisión.
- Soporte de conversaciones multi-turno mediante plantilla Phi.
- Capacidad de tool calling / function calling, reforzada por la calibración híbrida del corpus.
- Capacidad de generación de código, especialmente en contextos de seguridad y scripting (Python).
- Contexto largo (128K tokens) para análisis de documentos extensos.
- Modelo solo en inglés; no se declara soporte multilingüe.
- No se declaran capacidades de visión, audio ni modo "thinking" explícito con etiquetas think en la información disponible.

## Casos de uso

- Análisis de inteligencia de amenazas (CTI): el modelo puede resumir y correlacionar informes de incidentes, extraer indicadores y verificar la validez de CVE, CWE y TTP citados, gracias a su ajuste específico y a su contexto de 128K tokens para procesar informes largos.
- Triaje de alertas de seguridad: integrado en un pipeline SOC, el modelo clasifica alertas, sugiere hipótesis de ataque y prioriza acciones de respuesta, apoyándose en su capacidad de razonamiento multi-paso.
- Revisión de configuraciones cloud: el modelo puede analizar ficheros Terraform, JSON o XML de AWS, Azure o GCP y señalar configuraciones inseguras, una tarea para la que el system prompt exige precisión y cita de documentación del proveedor.
- Asistente de scripting de seguridad: generación y revisión de scripts Python para automatización de tareas defensivas (parseo de logs, consultas a APIs de threat intelligence), aprovechando su entrenamiento en código.
- Análisis de logs y documentos extensos: con 128K tokens de contexto, puede procesar volcados de logs, informes de pentest o políticas de seguridad completas en una sola consulta.
- Formación y concienciación en ciberseguridad: como chatbot conversacional en inglés para explicar conceptos, técnicas y mitigaciones a perfiles junior, con la plantilla Phi y el system prompt de rechazo de consultas dañinas.
- Despliegue local en entornos air-gapped: al estar cuantizado en GGUF y ejecutarse con llama.cpp u Ollama, es adecuado para equipos de seguridad que no pueden enviar datos sensibles a APIs externas.

## Benchmarks y rendimiento

Los benchmarks disponibles provienen del modelo base (cifras previas a la cuantización) y se copian de la model card de `fdtn-ai/Foundation-Sec-8B-Reasoning`:

| Benchmark | Foundation-Sec-8B-Reasoning | Llama 3.1 8B | GPT-5-Nano |
|---|---|---|---|
| CTI-MCQA | 0,691 | 0,607 | 0,688 |
| CTI-RCM | 0,753 | 0,531 | 0,672 |
| CTI-VSP | 0,856 | 0,811 | 0,822 |
| CTI-Reasoning | 0,411 | 0,335 | 0,431 |

No se han publicado resultados de benchmarks específicos para las versiones cuantizadas GGUF en la información disponible. Las cifras anteriores corresponden al modelo base sin cuantizar y deben interpretarse como referencia; la cuantización Q4_K_M y Q5_K_M puede introducir degradaciones moderadas en tareas de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de pesos y overhead de contexto):
  - Q8_0: ~9-10 GB de VRAM para pesos, más KV cache.
  - Q6_K: ~7-8 GB.
  - Q5_K_M: ~6-7 GB.
  - Q4_K_M: ~5-6 GB.
  - El KV cache crece con la longitud de contexto; con 128K tokens puede requerir varios GB adicionales, por lo que conviene limitar el contexto efectivo en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB, H100, L40S para contexto completo y producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto largo con holgura; RTX 4080/4070 Ti (16 GB) para Q5/Q6 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q8_0 o Q6_K, y en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es compatible con endpoints tipo OpenAI según los tags del repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-Sec-8B-Reasoning (GGUF) | 8,03B | 128K | Ciberseguridad y razonamiento CTI | other | Hugging Face (ggufvault) |
| Llama 3.1 8B | 8B | 128K | Propósito general | Llama 3.1 Community | Hugging Face (Meta) |
| GPT-5-Nano | no disponible | no disponible | Propósito general (propietario) | propietaria | API (OpenAI) |

En los benchmarks CTI de la model card, Foundation-Sec-8B-Reasoning supera a Llama 3.1 8B en las cuatro métricas (por ejemplo, CTI-RCM 0,753 frente a 0,531) y se sitúa cerca de GPT-5-Nano, superándolo en CTI-VSP (0,856 frente a 0,822) y quedando por debajo en CTI-Reasoning (0,411 frente a 0,431). Frente a Llama 3.1 8B, la principal diferencia es la especialización en seguridad y el ajuste de razonamiento, a cambio de un soporte de idiomas limitado al inglés y una licencia "other" menos permisiva. No se dispone de comparativas con otros modelos especializados en ciberseguridad en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo especializado en ciberseguridad, puede rechazar consultas fuera de ese dominio por diseño del system prompt.
- Riesgo de alucinación: el propio system prompt advierte de la importancia de la precisión en identificadores CVE, CWE, TTP y APT, lo que sugiere que el modelo puede generar identificadores incorrectos; conviene verificar siempre las referencias.
- Limitaciones de idioma: solo inglés; no se declara soporte de español ni de otros idiomas.
- Limitaciones de contexto: aunque la ventana es de 128K tokens, el uso de contexto muy largo incrementa el consumo de VRAM y puede degradar la calidad en tareas de razonamiento.
- Restricciones de licencia: licencia "other"; es imprescindible revisar los términos del modelo base antes de cualquier uso comercial.
- Caveats para producción: la cuantización GGUF puede reducir la precisión respecto al modelo base, especialmente en Q4_K_M; los benchmarks publicados corresponden al modelo sin cuantizar. El system prompt por defecto restringe las respuestas al dominio de ciberseguridad, lo que puede no ser deseable en despliegues generalistas. El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validación comunitaria es escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
- Linaje upstream: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Cuantizaciones iMatrix (repo separado): https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
