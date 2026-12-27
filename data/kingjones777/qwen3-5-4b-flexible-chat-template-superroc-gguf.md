# kingjones777/Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo distil-labs/Qwen3.5-4B-flexible-chat-template, publicada por kingjones777 para su uso en Super Roc, un motor de inferencia local optimizado para AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151). El modelo base es un transformer de 4B parámetros, empaquetado aquí en una mezcla de 4 y 6 bits con un promedio de 4,61 bits por peso y un tamaño de 2,49 GB.

El interés de esta release radica en que combina una cuantización de baja precisión con una precisión de perplejidad casi idéntica al Q4_K_M estándar (9,50 frente a 9,46 en un documento técnico en inglés de 11K tokens con contexto 4096), ofreciendo un rendimiento medido de 2440,9 tok/s en prompt processing, 74,23 tok/s en generación y 107,0 tok/s en generación de código sobre hardware Strix Halo. Adicionalmente, la build incluye un draft head MTP para decodificación especulativa, lo que reduce la latencia de generación en el hardware objetivo.

El modelo está pensado para despliegue local y conversacional en GPUs AMD RDNA 3/3.5/4, y no debe confundirse con una versión oficial de Qwen: es una cuantización de la comunidad sobre un modelo derivado de la familia Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base: distil-labs/Qwen3.5-4B-flexible-chat-template) |
| Parametros totales | 4B (según el nombre del modelo base); no confirmado en la model card |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 131072 tokens (contexto cargado en la medición del autor) |
| Tipos de cuantizacion | Mezcla ROCm-FP4 (4,25 bpw) en capas feed-forward, atención y recurrentes; Q6_K (6,56 bpw) en embeddings; Q8_0 (8,5 bpw) en draft head y capas recurrentes; FP32 en normas y escalas. Promedio: 4,61 bpw |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo único: Qwen3.5-4B-Flexible-Chat-Template-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf, 2,49 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B parámetros derivado de la familia Qwen3.5, con una plantilla de chat flexible que permite configuración del modo de razonamiento por petición (la model card indica que el thinking se activa con chat_template_kwargs.enable_thinking, y que por defecto en el comando de ejemplo está desactivado). La build incluye un draft head MTP (multi-token prediction) empleado por Super Roc para decodificación especulativa con hasta 2 tokens de draft por paso.

En cuanto al entrenamiento del modelo base, la información disponible no detalla el número de tokens, la composición del dataset ni la presencia de etapas de RLHF o DPO. La cuantización se realizó con una mezcla calibrada (imatrix) denominada ROCm-FP4, generada por el equipo ROCmFPX, que empaqueta escalas cada 32 pesos en un formato de 4 bits optimizado para GPUs AMD. El archivo resultante mantiene capas recurrentes con cuantización mixta Q8_0/FP32 y los embeddings en Q6_K para preservar calidad.

## Capacidades

- Generación de texto y conversación multi-turno.
- Modo thinking opcional por petición mediante el parámetro chat_template_kwargs.enable_thinking.
- Soporte de tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en automáticas.
- Decodificación especulativa vía draft head MTP integrado, con min-draft-tokens configurable a 1 y 2 tokens de draft por defecto.
- Prompt cache y prompt lookup (el ejemplo reporta 6961 tokens cacheados de 6986 en el turno 2).
- Contexto largo: el ejemplo se carga con 131072 tokens.
- Compatible con API de tipo endpoints_compatible y uso desde Lemonade.
- Generación de código (medida a 107 tok/s en dos prompts de código).
- Multilingüe: no se ha especificado la lista de idiomas soportados.

## Casos de uso

- Despliegue local en Strix Halo: uso directo en equipos con Ryzen AI Max+ 395 (gfx1151) con el motor Super Roc, aprovechando la cuantización ROCm-FP4 para cargar el modelo en 2,49 GB y obtener 74 tok/s de generación.
- Asistente de código en editor local: con 107 tok/s de generación de código medidos y soporte de tool calling, el modelo puede integrarse en un IDE mediante API local (endpoints compatibles tipo OpenAI) para autocompletado y refactorización.
- Agente conversacional con memoria extendida: la ventana de 131072 tokens cargada permite mantener conversaciones largas y RAG con documentos extensos en un solo contexto.
- Chatbot de atención al cliente: multi-turno con plantilla flexible y modo thinking configurable por petición, útil para alternar respuestas rápidas y respuestas razonadas según la consulta.
- Filtración y resumen de documentos técnicos: el benchmark de perplejidad (9,50) se realizó sobre un documento técnico en inglés de 11K tokens, indicando comportamiento razonable en este tipo de contenido.
- Integración en pipelines de agentes mediante function calling: la ratio 7/8 de llamadas correctas valida su uso en flujos con llamadas a herramientas, aunque no es perfecto y requiere manejo de errores.
- Experimentación con cuantizaciones ROCm-FP4 en GPUs AMD RDNA 3/3.5/4: la build de preview permite evaluar el formato en gfx1100-1103, gfx1150/1152 y gfx1200/1201 (sin velocidades publicadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos medidos que publica el autor son de rendimiento y perplejidad:

| Metrica | Valor |
|---|---|
| Perplejidad (documento técnico inglés 11K tokens, ctx 4096) | 9,50 (Q4_K_M del mismo modelo: 9,46) |
| Prompt processing p1k | 2440,9 tok/s |
| Prompt processing p8k | 2321,3 tok/s |
| Generación p1k | 74,23 tok/s |
| Generación p8k | 57,82 tok/s |
| Generación de código | 107,0 tok/s (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (cacheado / prompt) | 6961 / 6986 tokens |
| Tiempo de carga | 2 s |
| Contexto cargado | 131072 tokens |

Mediciones realizadas en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.3, una petición a la vez, el 2026-11-24. No se han publicado velocidades para otras GPUs AMD (preview).

## Requisitos de hardware

- VRAM/espacio de pesos: 2,49 GB para el archivo GGUF. No se ha especificado un presupuesto total de VRAM en la información disponible.
- Hardware objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria.
- GPUs AMD soportadas en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Fallback: GPUs con menos memoria que el modelo pueden mantener capas en memoria del sistema, con menor velocidad.
- Motores de despliegue: Super Roc (motor propio del autor) y Lemonade vía configuración llamacpp.rocm_bin=/opt/superroc/lemonade. La model card no menciona soporte explícito de vLLM, TGI, llama.cpp estándar ni Ollama; el formato ROCm-FP4 no es reconocido aún por Hugging Face ni por builds estándar de llama.cpp.
- Compatibilidad con GPUs NVIDIA o Apple Silicon: no disponible en la información proporcionada.
- Latencia / throughput: ver tabla de benchmarks. Prompt cache reportado de 6961/6986 tokens en el turno 2, con un tiempo de carga de 2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF | 4B | 131072 | GGUF ROCm-FP4 4,61 bpw | apache-2.0 | PPL 9,50; 74,23 tok/s gen en Strix Halo | HF, Super Roc, Lemonade |
| distil-labs/Qwen3.5-4B-flexible-chat-template | 4B | no disponible | safetensors (base) | no disponible en la información | no disponible | HF |
| Q4_K_M estándar del mismo modelo | 4B | no disponible | GGUF Q4_K_M | no disponible | PPL 9,46 (referencia del autor) | no disponible |
| Otros modelos 4B de la familia Qwen3/3.5 | 4B | no disponible | GGUF, safetensors | apache-2.0 (según información pública de Qwen) | no disponible en la información | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la competencia (Llama 3B/4B, Phi-4-mini, Gemma 3 4B) dentro de la información proporcionada.

## Limitaciones y advertencias

- El archivo usa tipos de tensor ROCm-FP4 que Hugging Face no reconoce: la etiqueta de tamaño/precisión que muestra la plataforma puede no coincidir con el contenido real (4,61 bpw según la tabla del autor).
- La build está optimizada para Strix Halo (gfx1151); en otras GPUs AMD el soporte es "preview" y sin velocidades publicadas.
- El rendimiento medido es con una única petición concurrente; no hay datos de throughput bajo carga paralela.
- La ratio de tool calling (7/8) no es perfecta: en producción es necesario validar los argumentos y manejar fallos.
- No hay información sobre idiomas soportados, sesgos, ni riesgo de alucinación medido; la perplejidad reportada es sobre un documento técnico en inglés, no sobre dominios generales.
- El modelo base está derivado de Qwen3.5 por distil-labs; no es una versión oficial de Qwen. La model card base no detalla dataset ni tokens de entrenamiento.
- Licencia apache-2.0 declarada en la model card, pero no se detallan restricciones adicionales del modelo base; conviene verificar la licencia del base antes de uso comercial en producción.
- El modo thinking está desactivado por defecto en el comando de ejemplo; debe activarse explícitamente por petición.
- La cuantización ROCm-FP4 es experimental y su madurez en herramientas estándar de despliegue (vLLM, TGI, Ollama) no está confirmada.

## Enlaces

- [Hugging Face: Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF](https://huggingface.co/kingjones777/Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF)
- [Modelo base: distil-labs/Qwen3.5-4B-flexible-chat-template](https://huggingface.co/distil-labs/Qwen3.5-4B-flexible-chat-template)
- [Repositorio Super Roc](https://github.com/kingjones30/superroc)
- [Release AMD Preview 1](https://github.com/kingjones30/superroc/releases/tag/amd-preview-1)
- [Issue #4: reportes de compatibilidad en GPUs AMD](https://github.com/kingjones30/superroc/issues/4)
- [Documentación de Lemonade para Super Roc](https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md)
- [ROCmFPX](https://github.com/charlie12345/ROCmFPX)
