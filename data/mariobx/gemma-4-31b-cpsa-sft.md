# mariobx/Gemma-4-31B-CPSA-SFT

## Resumen

Gemma-4-31B-CPSA-SFT es un adaptador PEFT (LoRA/QLoRA) de tipo SFT entrenado sobre el modelo base google/gemma-4-31B-it. Lo desarrolla el usuario independiente mariobx y su objetivo es muy específico: generar especificaciones de protocolos criptográficos en el lenguaje Scheme del estándar MITRE CPSA (versiones 4.4.8 y 4.4.9) a partir de especificaciones de protocolos e IETF RFC, además de trazas de razonamiento de strand space delimitadas por etiquetas think. El modelo no es de propósito general: es una especialización vertical para análisis formal de seguridad.

El adaptador se entrenó con Unsloth mediante QLoRA de 4 bits (r=32, alpha=64, 266,96 millones de parámetros entrenables) sobre todas las proyecciones de atención y MLP, con 721 ejemplos de entrenamiento y 37 de validación de hasta 16.384 tokens. El repositorio pesa 1,1 GB y contiene únicamente los pesos del adaptador, no el modelo base, que debe descargarse por separado.

Su relevancia radica en el salto de rendimiento documentado: el modelo base sin ajustar no generó ni un solo AST de CPSA válido en 29 protocolos, mientras que tras una época de SFT el adaptador produce AST válidos en 22 de 24 estándares no vistos (91,7%) y cierra correctamente las trazas think en 29 de 29 protocolos. Es, por tanto, una herramienta de asistencia a analistas de protocolos criptográficos, no un generador de texto generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con adaptador LoRA/QLoRA sobre modelo base multimodal; el adaptador modifica proyecciones q, k, v, o, gate, up y down |
| Parametros totales | No disponible para el adaptador (266,96 M entrenables); el modelo base google/gemma-4-31B-it tiene 31B según su nombre |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con ejemplos de hasta 16.384 tokens; la evaluación usa slot_ctx=49152; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Entrenamiento en 4 bits (QLoRA); evaluación con Vulkan Q8_0 + BF16 LoRA; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-31B-it, un transformer multimodal (el código de carga usa AutoModelForImageTextToText). El ajuste es un QLoRA de 4 bits con r=32, alpha=64, dropout=0.0 y actualización de todas las proyecciones de atención y MLP (q, k, v, o, gate, up, down), lo que supone 266,96 M parámetros entrenables. El entrenamiento se ejecutó en 2x NVIDIA RTX A5000 de 24 GB con device_map=balanced y optimizador adamw_8bit, durante 1 época (91 pasos, batch efectivo 8, lr=1e-4 con schedule coseno) y pérdida solo sobre la completación del asistente. El tiempo total fue de 6,46 horas (23.254 s).

Los datos provienen de RFC-LLM (github.com/mariobx/RFC-LLM). Las especificaciones de entrada son estándares públicos (IETF RFC, Internet Drafts, 3GPP, ITU-T y Noise Protocol Framework). Los modelos .scm compilados de MITRE CPSA 4.4.9 fueron generados principalmente por Claude Haiku 5.5 y publicados en el dataset mariobx/cpsa-verified-models. Las trazas de razonamiento think, los splits SFT y los pares DPO de mariobx/synthetic-cpsa-thinking fueron generados por Kimi K3.1 Pro, Mistral Large 4.0 y DeepSeek V4 Pro, y verificados mecánicamente contra las herramientas MITRE cpsa4 y cpsa4roletran. La pérdida final fue de 0,7669 en entrenamiento y 0,6092 en validación retenida (split de 16K).

## Capacidades

- Generación de especificaciones MITRE CPSA 4.4.8 y 4.4.9 en Scheme (.scm) a partir de descripciones de protocolos criptográficos e IETF RFC.
- Producción de trazas de razonamiento de strand space delimitadas por etiquetas think, que se cierran de forma limpia (29 de 29 protocolos sin bucles de repetición en modo greedy).
- Generación de AST de CPSA válidos y no triviales (91,7% en protocolos no vistos).
- Traducción de protocolos a representaciones roletran (pasa cpsa4roletran en varios RFC).
- Capacidad de razonamiento multi-paso orientada a análisis formal de seguridad.
- Especialización en protocolos de seguridad: GSAKMP, GDOI, NEMO, MSRP, TCP Cookie Transactions, Needham-Schroeder-Lowe, entre otros.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o agentes generales: no documentadas para este adaptador.

## Casos de uso

- Auditoría de protocolos criptográficos: dado un RFC o Internet Draft, el modelo genera una especificación CPSA en .scm que el analista puede pasar por cpsa4 y cpsa4roletran para detectar fallos de autenticación y confidencialidad; el adaptador está entrenado precisamente sobre ese formato y esas herramientas.
- Revisión de borradores IETF: un equipo de seguridad puede introducir el texto de un draft y obtener un modelo formal preliminar antes de su publicación, acelerando la detección de debilidades en fases tempranas.
- Docencia e investigación en métodos formales: el modelo genera trazas think de strand space que sirven como material didáctico para explicar cómo se construye un modelo CPSA paso a paso.
- Integración en pipelines de verificación automatizada: el adaptador puede encadenarse con cpsa4 y cpsa4roletran en un flujo CI que rechace especificaciones que no compilen o que no realicen las formas esperadas, usando el modelo como generador de candidatos.
- Análisis de protocolos de telecomunicaciones: al haber sido entrenado con 3GPP e ITU-T, puede aplicarse a especificaciones de redes móviles y protocolos de grupo (GDOI, GSAKMP).
- Generación de pares de entrenamiento y datos sintéticos: el modelo puede producir especificaciones y trazas que, tras verificación mecánica, alimenten datasets para ajustar modelos más pequeños o para DPO.
- Asistencia a analistas en la traducción de prosa normativa a Scheme: reduce el trabajo manual de codificar a mano cada protocolo en el lenguaje de CPSA.

## Benchmarks y rendimiento

Evaluación zero shot (pass@1, temperature=0.0, max_new_tokens=8192, slot_ctx=49152, sin máscara de gramática ni reintento de compilador) contra MITRE cpsa4 y cpsa4roletran:

| Etapa | Show-5 think | Show-5 AST | Show-5 cpsa4 | Show-5 roletran | Unseen-24 think | Unseen-24 AST | Unseen-24 cpsa4 | Unseen-24 roletran |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base sin ajustar (control_base) | 0,0% | 0,0% | 0,0% | 0,0% | 16,7% | 0,0% | 0,0% | 0,0% |
| Gemma-4-31B-CPSA-SFT (post_sft) | 100,0% (5/5) | 100,0% (5/5) | 0,0% (0/5) | 20,0% (1/5) | 100,0% (24/24) | 91,7% (22/24) | 12,5% (3/24) | 16,7% (4/24) |

El autor indica que este adaptador logra las mejores métricas de Unseen-24 de su cartera de cuatro modelos. En zero shot sobre Unseen-24 supera tanto cpsa4 como cpsa4roletran en RFC 4535 (GSAKMP, 3 formas realizadas) y RFC 8263 (GDOI Groupkey Push Acknowledgement, 2 formas), supera cpsa4 en RFC 3963 (NEMO Basic Support, 2 formas) y supera cpsa4roletran en RFC 4976 (MSRP Relay Extensions), RFC 6013 (TCP Cookie Transactions) y Needham-Schroeder-Lowe canónico.

## Requisitos de hardware

- El adaptador en sí ocupa 1,1 GB, pero requiere cargar el modelo base google/gemma-4-31B-it completo en memoria.
- Inferencia en BF16 del modelo base de 31B: aproximadamente 62 GB de VRAM solo para pesos, más overhead de activaciones y KV cache; se recomienda A100 80 GB, H100 80 GB o varias GPU con device_map.
- Inferencia cuantizada: en 4 bits el modelo base ronda los 16-18 GB de VRAM, lo que permite ejecutarlo en una RTX 4090 de 24 GB o en una A5000 de 24 GB; en Q8_0 se acerca a los 32 GB y requiere GPU de 40 GB o más.
- El autor entrenó con 2x RTX A5000 de 24 GB, lo que confirma que el ajuste es viable en hardware de gama profesional media.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 4 bits; en tarjetas de 16 GB probablemente no con contexto largo.
- Opciones de despliegue: transformers + peft (carga documentada), Unsloth para entrenamiento; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información disponible, aunque al ser un adaptador PEFT se puede fusionar con el base para su uso en esos motores.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo requirió 6,46 horas en 2x A5000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento CPSA (Unseen-24 AST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-CPSA-SFT (este) | 31B base + 266,96 M adaptador | 16K entrenamiento, 49K evaluación | 91,7% | Apache 2.0 | Adaptador PEFT en HF |
| Qwen3-32B-CPSA-SFT (mariobx) | 32B base + adaptador | No disponible | No disponible (val_loss 0,6481) | No disponible | Adaptador en HF |
| Qwen3-14B-CPSA-DPO (mariobx) | 14B | No disponible | No disponible | No disponible | BF16 fusionado y GGUF |
| Qwen3-14B-CPSA-SFT (mariobx) | 14B | No disponible | No disponible | No disponible | BF16 fusionado y GGUF |
| Gemma-4-12B-CPSA-DPO (mariobx) | 12B | No disponible | No disponible | No disponible | Adaptador en HF |

La comparativa se limita a la cartera del mismo autor, ya que no se han identificado modelos públicos comparables especializados en generación de especificaciones MITRE CPSA. El autor afirma que este adaptador obtiene las mejores métricas de Unseen-24 de los cuatro modelos de su cartera, aunque no publica los números del resto.

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado para CPSA y RFC criptográficos; su utilidad como modelo de propósito general es limitada y puede degradar el comportamiento conversacional del base.
- Tasa de éxito formal baja: en Unseen-24 solo el 12,5% pasa cpsa4 y el 16,7% pasa cpsa4roletran; la mayoría de los AST generados son sintácticamente válidos pero no se realizan en las herramientas. No debe usarse como sustituto de la verificación formal.
- Requiere verificación humana y mecánica: el propio autor advierte de que hay que validar siempre las especificaciones con cpsa4 y cpsa4roletran y que un analista humano debe revisarlas antes de hacer afirmaciones de seguridad.
- Riesgo de alucinación: puede generar protocolos o pasos plausibles pero incorrectos; los datos de entrenamiento son sintéticos y generados por otros LLM (Claude Haiku 5.5, Kimi K3.1 Pro, Mistral Large 4.0, DeepSeek V4 Pro), con el sesgo que ello conlleva.
- Idioma: solo inglés; no se ha entrenado para castellano ni otros idiomas.
- Contexto: los ejemplos de entrenamiento llegan a 16.384 tokens; protocolos o RFC muy largos pueden exceder la ventana útil aunque la evaluación use 49.152.
- Licencia: Apache 2.0 para el adaptador, pero el uso comercial está sujeto además a los términos de google/gemma-4-31B-it, que deben revisarse por separado.
- Madurez: 35 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente (diciembre de 2026) sin validación independiente.
- Sin datos de sesgos demográficos ni de robustez frente a entradas malformadas o adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mariobx/Gemma-4-31B-CPSA-SFT
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de trazas y pares DPO: https://huggingface.co/datasets/mariobx/synthetic-cpsa-thinking
- Dataset de modelos CPSA verificados: https://huggingface.co/datasets/mariobx/cpsa-verified-models
- Repositorio RFC-LLM: https://github.com/mariobx/RFC-LLM
- Perfil del autor en GitHub: https://github.com/mariobx
- Adaptador Qwen3-32B SFT: https://huggingface.co/mariobx/Qwen3-32B-CPSA-SFT
- Qwen3-14B DPO: https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO
- Qwen3-14B DPO GGUF: https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO-GGUF
- Qwen3-14B SFT: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Qwen3-14B SFT GGUF: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF
- Gemma-4-12B DPO: https://huggingface.co/mariobx/Gemma-4-12B-CPSA-DPO
