# ggufvault/Qwen3-1.7B-Base-GGUF

## Resumen
`ggufvault/Qwen3-1.7B-Base-GGUF` es una cuantización en formato GGUF del modelo base `Qwen/Qwen3-1.7B-Base`, publicada por el usuario `ggufvault` (cuenta comunitaria de cuantizaciones) el 23 de diciembre de 2026. Resuelve un problema muy concreto: ofrecer el modelo original de 1,72B parámetros en ficheros K-Quant estáticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) listos para consumir desde `llama.cpp`, Ollama, LM Studio o Jan sin pasar por el pipeline de conversión.

El modelo subyacente es un transformer causal de la familia Qwen3 (`Qwen3ForCausalLM`), con 1.720.574.976 parámetros y una ventana de contexto máxima de 32.768 tokens. Al ser el checkpoint *Base* (no *Instruct*), está orientado a continuación de texto y a servir de base para ajuste fino, aunque el repositorio incluye la plantilla ChatML de Qwen con soporte de etiquetas think y de llamadas a herramientas.

Su relevancia práctica es la de un modelo pequeño ejecutable en portátiles: con pesos Q4_K_M ocupa menos de 1,5 GB y puede correr en CPU, lo que lo convierte en una opción para prototipado local, evaluación de pipelines y despliegue en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`Qwen3ForCausalLM`) |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos generados con llama.cpp) |
| Idiomas soportados | no disponible (la model card del autor no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 5,9 GB con las cuatro variantes); plantilla Jinja2 de chat embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only denso de la familia Qwen3 con 1,72B parámetros, sin mecanismos MoE. La model card de la cuantización no detalla la composición del dataset de preentrenamiento ni datos de RLHF/DPO: el checkpoint es `Base`, es decir, un modelo de continuación de texto sin post-entrenamiento de instrucciones documentado. El repositorio sí especifica un corpus de calibración para la conversión a K-Quants: `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, herramientas, código y razonamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`.

La innovación técnica de esta publicación no está en el modelo, sino en el empaquetado: cuantización mediante `llama.cpp` con plantilla ChatML de Qwen lista para `--jinja`, tokens de parada `<|im_start|>` y `<|im_end|>`, y soporte de un formato concreto de tool calling en el que las llamadas se emiten como objetos JSON dentro de etiquetas `<tool_call>`. Existe además una versión iQuant separada (`ggufvault/Qwen3-1.7B-Base-i1-GGUF`) con cuantizaciones ponderadas por iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`).

## Capacidades
- Generación de texto y continuación de secuencia (capacidad principal de un modelo Base).
- Razonamiento y matemáticas: el corpus de calibración incluye `gsm8k`, pero no hay evaluación de rendimiento publicada.
- Generación de código: el corpus de calibración incorpora instrucciones de Python de Alpaca.
- Tool calling / function calling: la plantilla ChatML soporta la convención `<tool_call>` con nombre de función y argumentos en JSON.
- Conversaciones multi-turno con bloques `system`, `user` y `assistant` mediante ChatML.
- Modo de razonamiento con etiquetas think: la plantilla Jinja2 separa el contenido de razonamiento del contenido final.
- Multilingüe: no disponible; no se declara lista de idiomas en la ficha del repositorio.
- Capacidades de visión y audio: no disponibles; el `pipeline_tag` es `text-generation`.

## Casos de uso
- **Prototipado local en portátiles**: con el fichero Q4_K_M (por debajo de 1,5 GB) el modelo se ejecuta en Ollama o LM Studio en equipos sin GPU dedicada, lo que permite iterar sobre prompts y plantillas sin coste de API.
- **Autocompletado y continuación de texto en aplicaciones**: al ser un checkpoint Base sin post-entrenamiento de instrucciones, encaja en tareas de completado en dominio, reescritura y generación de plantillas dentro de un editor o herramienta interna.
- **Generación de código asistida**: el modelo se puede integrar como backend de un clínico de código local mediante `llama.cpp` (`llama-server`) exponiendo una API compatible con OpenAI (`endpoints_compatible` aparece en los tags), usando la plantilla con soporte de `<tool_call>` para que el asistente invoque herramientas del IDE.
- **Base para ajuste fino específico de dominio**: parte del modelo original `Qwen/Qwen3-1.7B-Base` está disponible en safetensors (licencia Apache-2.0) y el GGUF sirve para inferir directamente el resultado del ajuste tras reconvertir con `llama.cpp`.
- **Agentes de varios pasos con herramientas**: la plantilla ChatML incluida gestiona la indexación de mensajes de usuario y las respuestas de herramienta (`<tool_response>`), lo que permite implementar bucles de llamada a herramienta con estado en la ventana de 32K tokens.
- **Cuantización y benchmarking en entornos restringidos**: el repositorio publica cuatro niveles de cuantización, lo que permite comparar calidad frente a tamaño y memoria en un pipeline de evaluación propio sin descargar decenas de gigabytes de pesos en FP16.
- **Generación de datos sintéticos**: un modelo Base de 1,72B con contexto de 32K puede usar prompts semilla para producir grandes volúmenes de texto con un coste computacional bajo en CPU o en GPU de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio describe el corpus de calibración, pero no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con medidas. Tampoco se reportan pérdidas de perplejidad por variante de cuantización.

## Requisitos de hardware
- **VRAM estimada para inferencia** (pesos + caché KV con contexto de 32K): aproximadamente 7 GB en FP16/BF16 (tamaño nominal de 1,72B parámetros); ~1,9 GB con Q8_0; ~1,4 GB con Q6_K; ~1,2 GB con Q5_K_M; ~1,1 GB con Q4_K_M, sin contar la caché KV, que a 32K tokens añade del orden de un gigabyte adicional según cabezas y precisión.
- **GPU recomendadas**: cualquier GPU con 8 GB de VRAM o más funciona con comodidad (RTX 3060 8 GB, RTX 4060 Ti, RTX 4090); en entornos de servidor, A100, H100 y L40S están ampliamente sobredimensionadas para los pesos, aunque aportan throughput.
- **Cabe en GPU de consumo**: sí, en prácticamente cualquier GPU dedicada moderna; con Q4_K_M o Q5_K_M incluso en GPUs de 6 GB. También es viable en CPU (Apple Silicon M1/M2/M3/M4, x86 con AVX2) con unos pocos GB de RAM libres.
- **Opciones de despliegue**: `llama.cpp` (CLI y `llama-server`), Ollama, LM Studio, Jan y Open WebUI, según declara el autor. Los tags incluyen `endpoints_compatible`, lo que sugiere compatibilidad con APIs tipo OpenAI a través del servidor de llama.cpp. No se mencionan vLLM ni TGI en la model card, aunque el repositorio también se etiqueta como `transformers`.
- **Latencia y throughput**: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-1.7B-Base-GGUF | 1,72B | 32.768 | Apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantización comunitaria del base Qwen3; incluye plantilla ChatML con tool calling |
| Qwen/Qwen3-1.7B-Base | 1,72B | 32.768 | Apache-2.0 | safetensors | Modelo original; sin cuantizaciones GGUF publicadas en el repo |
| ggufvault/Qwen3-1.7B-Base-i1-GGUF | 1,72B | 32.768 | Apache-2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantización ponderada iMatrix; útil para tamaños por debajo de Q4_K_M |
| Qwen/Qwen3-1.7B | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | safetensors | Variante Instruct de la familia Qwen3-1.7B; no está cuantizada en este repositorio |

No disponible el resto de comparaciones con otros modelos de ~1,7B, como Llama 3.2 1B o Gemma 3 1B, porque no hay datos de bitácora ni benchmarks en la información suministrada.

## Limitaciones y advertencias
- **Modelo Base, no instructivo**: al tratarse de `Qwen3-1.7B-Base`, la generación tiende a continuar texto más que a seguir instrucciones; para chat real conviene usar la variante Instruct de Qwen3-1.7B o aplicar ajuste fino.
- **Sin benchmarks publicados**: no hay evidencia empírica de calidad frente a cuantizaciones de terceros ni frente al modelo original; el corpus de calibración es una mezcla heurística y puede introducir sesgos en la representación de los pesos cuantizados.
- **Riesgo de alucinación**: inherente a un modelo de 1,72B con corpus de calibración y preentrenamiento no documentados en esta ficha; no apto para tareas de alta fiabilidad sin validación humana.
- **Idiomas no declarados**: la ficha no enumera los idiomas soportados, así que no se garantiza un rendimiento equilibrado fuera del inglés y de los idiomas habituales del preentrenamiento de Qwen.
- **Contexto**: aunque la ventana es de 32.768 tokens, la calidad de la atención más allá de longitudes medias no está verificada en esta publicación; el uso de Q4_K_M reduciría aún más la precisión en contextos largos.
- **Tool calling**: la plantilla admite `<tool_call>`, pero el modelo Base no ha sido entrenado específicamente para seguirlo; la tasa de llamadas correctamente formateadas no está medida.
- **Licencia**: Apache-2.0 permite uso comercial, distribución y modificación, siempre que se conserve aviso de licencia y avisos de atribución; verificar si los ficheros GGUF heredan obligaciones adicionales de atribución del modelo base.
- **Mantenimiento comunitario**: el repositorio lo mantiene un usuario externo (`ggufvault`) y no Qwen; la integridad y la fecha de los pesos cuantizados conviene verificarlos con checksums de fichero antes de emplear en producción.
- **Cuantizaciones dispersas**: el repo ocupa 5,9 GB, lo que implica que no se ofrece un rango continuo de bits; si se necesita un tamaño intermedio o menor hay que acudir a la variante `i1-GGUF`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Variante iQuant (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Qwen3-1.7B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibración `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibración `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
