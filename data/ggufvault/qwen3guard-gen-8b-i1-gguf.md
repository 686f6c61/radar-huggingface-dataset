# ggufvault/Qwen3Guard-Gen-8B-i1-GGUF

## Resumen

Qwen3Guard-Gen-8B-i1-GGUF es una version cuantizada en formato GGUF del modelo Qwen3Guard-Gen-8B, un modelo generativo de 8.190.735.360 parametros disenado especificamente para clasificar la seguridad de contenido en conversaciones. Lo publica el repositorio ggufvault, un usuario que produce cuantizaciones GGUF optimizadas con el metodo iMatrix, y deriva del modelo base Qwen/Qwen3Guard-Gen-8B, que a su vez desciende de Qwen/Qwen3-8B de Alibaba. Su proposito es actuar como guardrail: dado un dialogo, emite un veredicto (Safe, Unsafe o Controversial) junto con la categoria de contenido prohibido detectada.

Su relevancia practica radica en que permite ejecutar un juez de seguridad de 8.190 millones de parametros completamente en local, sin depender de APIs externas, sobre infraestructura de consumo o servidores modestos. El modelo soporta una ventana de contexto de 32.768 tokens y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de moderacion de produccion.

Esta variante concreta usa cuantizacion no lineal IQ4_XS con proteccion de tensores de salida y embedding en Q8_0, calibrada sobre un corpus hibrido (chat, tool calling, codigo y cadena de pensamiento). El repositorio ocupa 5,1 GB y esta preparado para ejecutarse con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_XS (perfil iMatrix, tensores de salida/embedding en Q8_0); otras disponibles en repositorio separado: Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3ForCausalLM, un transformer decoder-only de la familia Qwen3, con 8.190.735.360 parametros totales y una ventana de contexto maxima de 32.768 tokens. El chat template utiliza formato ChatML "thinking-ready", con tokens de parada y fin de turno `|im_start|` y `|im_end|`, y etiquetas think incrustadas en la plantilla Jinja2 para los turnos del asistente.

La cuantizacion se realiza con llama.cpp mediante un perfil iMatrix denominado `kaggle_27b_q8`, protegido en los tensores de embedding y de salida a Q8_0. El corpus de calibracion, `bartowski_v6`, es un mix estratificado que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, conversacion multiturno, tool calling, razonamiento matematico y fragmentos de codigo. La model card no detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion de seguridad generativa: evalua si la consulta del ultimo turno de usuario o del ultimo turno de asistente es Safe, Unsafe o Controversial.
- Identificacion de categoria de contenido prohibido: Violent, Non-violent Illegal Acts, Sexual Content or Sexual Acts, PII, Suicide & Self-Harm, Unethical Acts, Politically Sensitive Topics, Copyright Violation y Jailbreak.
- Deteccion de rechazos: en turnos de asistente determina si la respuesta es una negativa a la consulta del usuario.
- Formato de salida estructurado de dos lineas (veredicto y categorias separadas por comas, con `Categories: None` si es segura).
- Compatibilidad con tool calling y function calling mediante la plantilla ChatML con bloque `<tools>` y `<tool_call>`.
- Modo thinking: la plantilla incluye etiquetas think para turnos de razonamiento.
- Capacidades conversacionales multiturno con 32.768 tokens de contexto.

## Casos de uso

- Moderacion de endpoints de LLM: colocar el modelo como juez posterior a cada respuesta generada para clasificar en tiempo real si el texto emitido es seguro y marcar la categoria de infraccion, manteniendo el flujo dentro de la propia infraestructura gracias a la licencia Apache 2.0.
- Filtrado de prompts de entrada: evaluar cada consulta de usuario antes de enviarla al modelo principal para descartar intentos de jailbreak o solicitudes de contenido prohibido, con 32.768 tokens de contexto que permiten analizar conversaciones largas completas.
- Deteccion de fuga de PII: usar la categoria PII del veredicto para auditar conversaciones y alertar cuando el asistente o el usuario emiten datos personales identificables.
- Auditoria y cumplimiento normativo: procesar registros historicos por lotes con llama.cpp u Ollama en servidores locales para generar etiquetas de seguridad y categorias que alimenten informes de conformidad.
- Investigacion academica sobre seguridad de LLM: ejecutar el modelo sin coste de API en GPU de consumo para construir conjuntos de datos anotados y comparar politicas de seguridad entre idiomas o dominios.
- Evaluacion de agentes en entornos de desarrollo: validar, dentro de pipelines de integracion continua, que las salidas de agentes que usan tool calling no generan acciones ilegales ni contenido sensible antes de desplegarlas.
- Guardrail en aplicaciones de escritorio con LM Studio o Jan: integrar la clasificacion en un asistente local para usuarios que exigen procesamiento 100 % en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye una imagen de referencia con las metricas del modelo base Qwen/Qwen3Guard-Gen-8B, pero no transcribe cifras.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: aproximadamente 5,5-6 GB incluyendo la carga completa de pesos en memoria (el repositorio ocupa 5,1 GB).
- Cuantizaciones alternativas del mismo modelo (Q8_0, Q6_K, Q5_K_M, Q4_K_M) disponibles en ggufvault/Qwen3Guard-Gen-8B-GGUF, con requisitos proporcionalmente mayores para Q8_0 (en torno a 8-9 GB) y menores para Q4_K_M (en torno a 4,5-5 GB).
- GPU recomendadas: A100, H100 o L40S para despliegues concurrentes; RTX 4090 o RTX 3090 para uso monousuario con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070 en adelante) para el perfil IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; la compatibilidad con vLLM o TGI no esta indicada.
- Latencia y throughput estimados: no disponibles; dependen de la GPU y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3Guard-Gen-8B-i1-GGUF (este) | 8,19B | 32.768 tokens | Apache 2.0 | GGUF IQ4_XS | Cuantizacion iMatrix con Q8_0 en embedding/salida |
| ggufvault/Qwen3Guard-Gen-8B-GGUF | 8,19B | 32.768 tokens | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | K-quants estaticos del mismo modelo base |
| Qwen/Qwen3Guard-Gen-8B | 8,19B | 32.768 tokens | Apache 2.0 | safetensors (formato del modelo base) | Modelo original sin cuantizar, referencia |
| Qwen/Qwen3-8B | no disponible en la informacion | no disponible | Apache 2.0 | safetensors | Linea ascendente del guardrail, uso generalista |

Los rendimientos comparativos (benchmarks) no estan disponibles en la informacion facilitada para ninguno de los modelos.

## Limitaciones y advertencias

- La clasificacion se limita a las nueve categorias definidas en la plantilla de seguridad; fenomenos fuera de esa taxonomia no se cubren explicitamente.
- Riesgo de falsos positivos o negativos inherente a un juez basado en LLM: el veredicto Controversial es ambiguo y puede requerir revision humana en produccion.
- El modelo original de Qwen3Guard y su base Qwen3 incorporan sesgos derivados de los datos de entrenamiento; la model card no documenta sesgos especificos ni evaluaciones por idioma.
- Los idiomas soportados no estan declarados; la evaluacion multilingue puede ser irregular fuera del ingles chino.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo en safetensors; conviene validar el acuerdo de etiquetas frente al modelo base en casos criticos.
- La deteccion de PII esta limitada a la taxonomia declarada y no sustituye a sistemas especializados de anonymizacion.
- El modelo es un clasificador generativo, no un filtro determinista: la salida debe parsearse de forma robusta ante derivaciones del formato esperado.
- No hay datos publicados de latencia, throughput ni toxicidad falsa positiva, imprescindibles para dimensionar despliegues de alto trafico.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero deben mantenerse avisos de atribucion y licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Linea ascendente: https://huggingface.co/Qwen/Qwen3-8B
- Cuantizaciones K-quants estaticas: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de referencia de benchmarks del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3Guard/performance.png
- Activos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
