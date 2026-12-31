# ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF

## Resumen

`ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF` es una redistribución cuantizada en formato GGUF del modelo `mistralai/Mistral-7B-Instruct-v0.2`, publicada por el usuario ggufvault. No es un modelo nuevo: es un empaquetado de pesos ya existentes en cuantizaciones de tipo iMatrix (`IQ4_NL`, `IQ4_XS`) generadas con llama.cpp, orientadas a la ejecución local en CPU y GPU de gama media con herramientas como Ollama, LM Studio, Jan o Open WebUI.

El modelo base es un transformer denso de 7.241.732.096 parámetros (~7,24 B) con una ventana de contexto máxima de 32.768 tokens, plantilla de chat Mistral y licencia Apache 2.0. La cuantización i1 aplica protección de tensores de salida e embeddings en Q8_0 y calibración con un corpus híbrido (chat, tool calling, código y chain-of-thought) de aproximadamente 20.480 tokens de muestra.

Su relevancia práctica es de infraestructura más que de investigación: permite ejecutar un modelo instructivo de 7 B con 32 K de contexto en hardware de consumo a ~4-5 bits por peso, manteniendo la plantilla de chat oficial y el formato de tool calling de v0.2. El repositorio ocupa 8,3 GB y acumula 1.191 descargas, sin likes ni resultados de evaluación publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only denso) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, protección de tensores Q8_0 en output/embeddings) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio también etiquetado con pytorch y library_name transformers) |

Datos adicionales del repositorio: tamaño de 8,3 GB, creado el 14 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, pipeline `text-generation`, plantilla de chat Mistral embebida en `tokenizer.chat_template` con 9.320 caracteres y compatible con `--jinja`.

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `mistralai/Mistral-7B-Instruct-v0.2`: un transformer decoder-only denso de 7,24 B parámetros con atención de ventana deslizante y RoPE, diseñado para 32.768 tokens de contexto. La plantilla de chat es la estándar de Mistral con rol de sistema, usando `</INST>` y `</s>` como tokens de parada, y define además una variante con `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` para function calling.

El proceso de cuantización es el que documenta el autor. Se aplica cuantización no lineal compacta iMatrix (perfil `sota_protect`, corpus de referencia `bartowski_v6`) con protección en Q8_0 de los tensores de salida y de embeddings. La calibración emplea una mezcla estratificada denominada GGUFVault v6 Hybrid, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientada a cubrir chat multi-turno, función/tool calling, matemáticas con chain-of-thought y fragmentos de código. Los parámetros de calibración indicados son `--chunks 40`, `--chunk 512`, es decir, unos 20.480 tokens de muestra. No se documenta entrenamiento adicional, RLHF, DPO ni ajuste fino por parte del publicador; la relación con el modelo base es `quantized`.

Las cuantizaciones K estáticas estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en un repositorio separado: `ggufvault/Mistral-7B-Instruct-v0.2-GGUF`.

## Capacidades

- Generación de texto conversacional multi-turno con rol de sistema, en la ventana de 32.768 tokens del modelo base.
- Razonamiento, matemáticas y resolución de problemas de estilo cadena de pensamiento, reforzados en la calibración con GSM8K.
- Generación y explicación de código, con presencia de instrucciones de código Python en la mezcla de calibración.
- Tool calling / function calling mediante los bloques `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` de la plantilla Mistral.
- Integración en agentes de varios pasos en la medida en que la plantilla y el formato de herramientas lo permiten.
- Capacidades multilingües: no disponibles en los metadatos de esta ficha (el autor no las declara).
- Sin capacidades de visión, audio ni thinking mode declaradas en la información disponible.

## Casos de uso

- Asistente local en escritorio: despliegue en Ollama o LM Studio para conversaciones multi-turno con 32.768 tokens de contexto, sin salida a la nube, aprovechando el perfil de ~4 bits por peso para caber en VRAM de consumo.
- Generación de código en entornos aislados: autocompletado y explicación de fragmentos Python usando el formato de prompt Mistral y la calibración con instrucciones de código y GSM8K.
- Tool calling en automatizaciones domésticas: el formato `[AVAILABLE_TOOLS]`/`[TOOL_CALLS]` permite emitir llamadas JSON a funciones y encadenar respuestas en clientes compatibles con `--jinja`.
- Sustrato para prototipos de agentes: iteración rápida sobre flujos multi-paso en una máquina única antes de migrar a modelos mayores, gracias a la ventana de 32 K y la plantilla de chat ya embebida en el GGUF.
- Inferencia en hardware sin GPU dedicada: cuantizaciones IQ4_XS/IQ4_NL sobre llama.cpp con descarga parcial de capas a GPU (`n-gpu-layers`) en portátiles con poca VRAM.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir la degradación de IQ4 frente a K-quants estándar del repositorio hermano sobre el mismo modelo base, con corpus de calibración documentado.
- Backend en servidores de bajo coste: atención a usuarios con peticiones cortas y contexto moderado mediante Open WebUI o un servidor llama.cpp compatible con la API de endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita la etiqueta `eval-results`, pero no incluye tablas ni cifras de MMLU, HumanEval, GSM8K ni de perplejidad para las cuantizaciones IQ4_NL e IQ4_XS.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1-4,3 GB para IQ4_NL e IQ4_XS, más overhead de contexto KV; con 32.768 tokens de contexto el consumo adicional de caché KV puede crecer varios GB, por lo que conviene reducir la ventana o usar cuantización de KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para contexto largo; A100/H100 solo si se busca throughput alto o servir múltiples secuencias.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB con contexto moderado, y en 12 GB con holgura para contexto extendido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y el repositorio hermano de K-quants para calidad máxima; el repositorio está declarado como compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de compatibilidad: el repositorio declara `library_name: transformers`, aunque el artefacto es GGUF; para transformers conviene usar el modelo base o un backend GGUF compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF | 7,24 B | 32.768 | IQ4_NL, IQ4_XS (iMatrix) | apache-2.0 | Objeto de esta ficha; 1.191 descargas |
| ggufvault/Mistral-7B-Instruct-v0.2-GGUF | 7,24 B | 32.768 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | apache-2.0 | Mismo autor, K-quants estáticas |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Pesos completos (safetensors) | apache-2.0 | Modelo base original; sin cuantizar, ~14,5 GB en bf16 |
| Mistral-7B-Instruct-v0.3 | no disponible | no disponible | no disponible | apache-2.0 | Evolución posterior del base; datos no recogidos en esta búsqueda |

La comparación directa con alternativas de la misma categoría (por ejemplo, Qwen2-7B-Instruct o Llama-3-8B-Instruct) no está disponible con datos verificados en esta información.

## Limitaciones y advertencias

- Riesgo de alucinación propio de un modelo de 7 B instructivo; no hay evaluaciones publicadas para esta cuantización que acoten su fiabilidad.
- La cuantización IQ4_XS e IQ4_NL introduce pérdida de precisión respecto a bf16; el impacto real sobre tareas concretas no está medido en la documentación del repositorio.
- La model card indica que solo se admiten bloques de texto en los mensajes de sistema; el contenido multimodal no está soportado por la plantilla.
- Idiomas soportados no declarados: el rendimiento en castellano y otras lenguas distintas del inglés no está cuantificado.
- En conversaciones de una sola entrada, la plantilla lanza excepción si el rol no es `user`, `system` o `developer`; los pipelines deben respetar ese contrato.
- Licencia Apache 2.0: permisiva para uso comercial, con obligación de conservar avisos de licencia y atribución; conviene revisar también los términos del modelo base y del corpus de calibración.
- El repositorio usa `library_name: transformers` pese a contener GGUF; cargarlo con transformers estándar puede requerir el modelo base o backends específicos.
- Sin likes y con un autor de cuantización de terceros: conviene validar los ficheros y el hash antes de usarlos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Repositorio hermano de K-quants: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
