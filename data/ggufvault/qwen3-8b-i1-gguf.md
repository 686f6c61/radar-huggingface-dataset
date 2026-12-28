# ggufvault/Qwen3-8B-i1-GGUF

## Resumen

Qwen3-8B-i1-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen3-8B, publicada por ggufvault bajo el perfil de cuantización i1 (basada en matrices de importancia, imatrix) con el tipo IQ4_XS. El modelo original lo desarrolla Alibaba (equipo Qwen) y pertenece a la familia Qwen3, con 8.190.735.360 parámetros totales y una ventana de contexto máxima de 40.960 tokens. Esta versión está pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El problema que resuelve esta variante es el de la inferencia local en hardware limitado: la cuantización IQ4_XS reduce el peso a un repositorio de 5,1 GB, manteniendo tensores sensibles (embeddings y capa de salida) en Q8_0 para limitar la degradación. Como modelo Qwen3-8B es un modelo denso de propósito general para generación de texto y conversación con razonamiento (etiquetas think), soporte de tool calling mediante plantilla ChatML y contexto largo, lo que lo hace relevante para aplicaciones de agentes y chat en máquinas de consumo.

La ficha describe la variante cuantizada, por lo que los detalles de entrenamiento y datos de benchmark son los del modelo base Qwen/Qwen3-8B y su modelo upstream Qwen/Qwen3-8B-Base; la model card de esta variante no publica resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (edicion i1-GGUF con imatrix); los K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en ggufvault/Qwen3-8B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y LM Studio); el repositorio declara tambien libreria transformers |

## Arquitectura y entrenamiento

La arquitectura es Qwen3ForCausalLM, un transformer causal denso de 8,19 B parámetros. La variante cuantizada conserva la plantilla de chat ChatML de Qwen/Qwen3-8B, que admite modo de razonamiento con etiquetas think y llamadas a funciones mediante bloques `<tools>` y `<tool_call>`. La cuantización IQ4_XS se ha generado con llama.cpp usando un perfil i1 con matrices de importancia, con protección de tensores de embedding y salida en Q8_0 y una referencia de corpus de calibración `bartowski_v6`.

El corpus de calibración declarado por ggufvault es GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Este conjunto estratifica conversación multi-turno, function calling, razonamiento matemático y código, con el objetivo de preservar esas capacidades tras la cuantización. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. Los valores por defecto de muestreo declarados son temperature=0,6, top_p=0,95 y top_k=20.

## Capacidades

- Generación de texto conversacional en formato ChatML con soporte de system prompt.
- Modo de razonamiento (thinking) mediante etiquetas think antes de la respuesta final.
- Razonamiento multi-paso orientado a tareas de matemáticas (el corpus de calibración incluye gsm8k).
- Generación y edición de código (el corpus incluye instrucciones de Python).
- Tool calling y function calling con definiciones JSON y bloques `<tool_call>`, con soporte de multi-step tool use en la plantilla Jinja2.
- Integración con agentes mediante la plantilla de conversación y el formato de respuesta de herramientas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Contexto largo de hasta 40.960 tokens para documentos extensos y conversaciones largas.
- Capacidades de visión o audio: no disponibles (modelo de solo texto).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, manteniendo historial y datos de cliente en una sola ventana, y usar tool calling para consultar sistemas externos.
- Asistentes de código en local: al ser un GGUF IQ4_XS de 5,1 GB, se puede ejecutar en portátil con llama.cpp u Ollama para autocompletar y explicar código sin enviar datos a la nube.
- Agentes de automatización con herramientas: la plantilla ChatML incluye soporte de `<tools>` y `<tool_call>`, lo que permite encadenar llamadas a APIs y ejecutar flujos multi-paso.
- Tutoriales y resolución de problemas matemáticos con razonamiento explícito: el modo think permite mostrar el razonamiento antes de la respuesta en aplicaciones educativas.
- Integración en editores y entornos de desarrollo: disponibilidad en formato GGUF permite usar el modelo en LM Studio o Jan como backend local de extensiones de chat y autocompletado.
- Procesamiento de documentos largos: con 40.960 tokens se pueden resumir o extraer información de contratos, informes y artículos en una pasada, desplegando con llama.cpp en un servidor pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta variante no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas; los metadatos del Hub indican la etiqueta `eval-results`, pero no se proporcionan valores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para el archivo IQ4_XS de 5,1 GB, más overhead de contexto; con ventana completa de 40.960 tokens el consumo de KV cache puede añadir varios GB según la cuantización de caché.
- GPU recomendadas: para inferencia cómoda en local, GPUs de 8-12 GB (RTX 3060, RTX 4070, RTX 4090); en servidor, A100 o H100 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o superiores con cuantización IQ4_XS; en 6 GB es posible pero ajustando la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con GGUF; la model card indica `--jinja` listo para la plantilla de chat.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-i1-GGUF (esta ficha) | 8,19 B | 40.960 | Apache 2.0 | GGUF IQ4_XS | Cuantización iMatrix de Qwen3-8B |
| Qwen/Qwen3-8B (original) | 8,19 B | 40.960 | Apache 2.0 | safetensors | Pesos completos, requiere ~16 GB en BF16 |
| ggufvault/Qwen3-8B-GGUF | 8,19 B | 40.960 | Apache 2.0 | GGUF K-quants | Q8_0, Q6_K, Q5_K_M, Q4_K_M estándar |
| Otros modelos de 7-9 B (no especificados) | no disponible | no disponible | no disponible | no disponible | no disponible |

Las alternativas de otros fabricantes en el rango de 7-9 B no se detallan en la información proporcionada, por lo que la comparativa se limita a las variantes del propio Qwen3-8B.

## Limitaciones y advertencias

- Alucinación: como todo LLM de 8 B, puede generar hechos incorrectos, especialmente fuera de los dominios presentes en el corpus de calibración.
- Degradación por cuantización: IQ4_XS introduce pérdida de precisión respecto al modelo original; la calidad puede bajar en tareas de razonamiento largo o código complejo.
- Idiomas: la model card no detalla los idiomas soportados; no se garantiza cobertura multilingüe más allá de lo que ofrezca Qwen3-8B.
- Licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia y verificar la licencia del modelo base Qwen/Qwen3-8B.
- Plantilla de chat: el formato ChatML con etiquetas think y bloques de herramientas es específico; usar una plantilla distinta puede degradar el comportamiento de tool calling.
- Valores de muestreo: los defaults (temperature 0,6, top_p 0,95, top_k 20) están tomados del modelo base; fuera de ellos la calidad puede variar.
- Contexto largo: aunque soporta 40.960 tokens, el consumo de memoria de la KV cache crece con la longitud y puede limitar el despliegue en GPUs pequeñas.
- Repositorio reciente: creado el 22 de diciembre de 2026 y actualizado el 28 de diciembre de 2026, con 675 descargas y 1 like; la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3-8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante K-quants: https://huggingface.co/ggufvault/Qwen3-8B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
