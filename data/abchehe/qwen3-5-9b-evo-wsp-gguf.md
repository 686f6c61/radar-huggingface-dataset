# abchehe/Qwen3.5-9B-Evo-WSP-GGUF

## Resumen

Qwen3.5-9B-Evo-WSP-GGUF es una compilación cuantizada en formato GGUF del modelo Qwen3.5-9B, publicada por el usuario abchehe en Hugging Face. Se construye mediante una técnica de "cirugía en el espacio de pesos" (weight-space surgery) aplicada sobre el modelo HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, que a su vez es una variante "abliterated" (sin mecanismos de rechazo) del Qwen3.5-9B. El resultado es un modelo multimodal de 8.953.803.264 parámetros que mantiene exactamente el mismo tamaño de archivo y consumo de VRAM que su base, pero incorpora mejoras de razonamiento, código y uso de herramientas.

La relevancia de esta ficha reside en que ejemplifica una tendencia creciente: la modificación quirúrgica de pesos en modelos abiertos para transferir capacidades de un modelo donante (en este caso, un destilado de razonamiento tipo Claude-4.6-Opus) sin recurrir a adaptadores LoRA ni a interpolación lineal, preservando además el comportamiento "uncensored" del modelo base. El autor documenta una metodología detallada basada en SVD ortogonalizado, desplazamiento de sesgos en capas recurrentes Gated DeltaNet y calibración de la capa de salida mediante regresión ridge.

El modelo está pensado para despliegue local con llama.cpp u Ollama, soporta tool calling, visión (proyector multimodal en Q8_0) y contextos de hasta 48K tokens según la documentación del autor. La licencia es Apache 2.0, aunque el modelo base y la naturaleza "abliterated" introducen consideraciones importantes para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + Full-Attention (denominado `qwen35`), 32 capas |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 48K tokens (según documentación del autor para contextos agénticos) |
| Tipos de cuantizacion | GGUF Q4_K_M (tronco principal), Q8_0 (proyector multimodal), Q6_K (output.weight), Q4_K (token_embd.weight) |
| Idiomas soportados | Inglés (declarado en la model card); tags indican "multilingual" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura `qwen35` de 32 capas, que combina bloques de atención lineal recurrente Gated DeltaNet con bloques de atención completa. Sobre esta base, el autor aplica cinco intervenciones quirúrgicas en el espacio de pesos, sin reentrenamiento adicional:

1. **Injerto de razonamiento mediante SVD ortogonalizado de rango 24** en 80 tensores. Los deltas del modelo donante de razonamiento (Claude-4.6-Opus-Reasoning-Distilled-v2) se proyectan sobre el complemento ortogonal del subespacio de "uncensoring" (top-k=12 componentes singulares) antes de la factorización SVD truncada, con escalados β_in=0.55 y β_out=0.48. Esto preserva las 465 direcciones de rechazo abliteradas mientras transfiere circuitos de razonamiento algorítmico y matemático.
2. **Desplazamiento de sesgo temporal recurrente** en `ssm_dt.bias` (+0.25) en los bloques 8 a 31, dejando intactos los bloques 0-7 de extracción de características tempranas, para estabilizar la retención de estado en contextos multi-turno de 48K.
3. **Proyección de subespacios residuales tardíos** en los bloques 26-31, eliminando direcciones contrastivas de "overthinking", "conversational_preamble", "phantom_tool_trigger" y "cross_script_drift" de las matrices de escritura residual (`ssm_out`, `attn_output`, `ffn_down`).
4. **Calibración de la capa de salida mediante regresión ridge** (λ=3200) sobre cinco regímenes operativos, ajustando los pesos de los tokens `` (248069) y `<tool_call>` (248058) para suprimir emisiones fantasma de tool calls cuando no hay herramientas definidas (-92,3%) y forzar invocaciones sin preámbulo.
5. **Atenuación asimétrica de escalas de unembedding** para filas Hanzi (×0,455) y cirílicas (×0,70) en `output.weight`, eliminando fugas de tokens en generación no-CJK sin degradar la comprensión multilingüe.

El modelo base es una variante "abliterated" (sin rechazo) y "uncensored", por lo que las intervenciones buscan preservar ese comportamiento mientras se añaden capacidades de razonamiento y tool calling. No se especifica el número de tokens de entrenamiento original del Qwen3.5-9B base ni la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 48K tokens.
- Razonamiento multi-paso y matemáticas de competición (mejora documentada de 33,3% a 66,7% en tareas de matemáticas multi-paso).
- Generación de código Python algorítmico con verificación por `assert` (mejora de 0% a 60% en el benchmark interno del autor).
- Tool calling / function calling con invocación "zero-preamble" (sin texto intermedio antes de la llamada).
- Capacidades agénticas multi-turno, incluyendo pivotes tras turnos sin herramientas.
- Visión multimodal mediante proyector Q8_0 (pipeline `image-text-to-text`).
- Modo de razonamiento con etiquetas ``.
- Capacidad multilingüe declarada en tags, aunque el idioma oficial de la model card es inglés.
- Comportamiento "uncensored" (sin rechazos) heredado del modelo base.
- Compatible con endpoints y despliegue vía Ollama y llama.cpp.

## Casos de uso

- **Atención al cliente automatizada con contexto largo**: el modelo puede gestionar conversaciones multi-turno de hasta 48K tokens, manteniendo estado gracias a los bloques Gated DeltaNet con sesgo temporal ajustado, adecuado para historiales de soporte extensos.
- **Agentes autónomos con tool calling**: la calibración ridge suprime tool calls fantasma (-92,3%) cuando no hay esquema de herramientas y fuerza invocaciones limpias cuando sí lo hay, lo que reduce errores en pipelines agénticos de producción.
- **Generación de código en CI/CD**: la mejora documentada en tareas de código algorítmico (0% a 60% en el benchmark interno) y el soporte de tool calling permiten integrarlo en pipelines de generación y verificación de código.
- **Asistente de razonamiento matemático**: el injerto SVD de rango 24 transfiere circuitos de razonamiento del modelo donante, duplicando el rendimiento en matemáticas de competición multi-paso según la evaluación del autor.
- **Análisis de documentos con imágenes**: el proyector multimodal Q8_0 permite procesar pares imagen-texto, útil para extracción de información de capturas, diagramas o formularios escaneados.
- **Despliegue local en hardware de consumo**: con un tamaño de 5,63 GB en Q4_K_M y ~5,72 GiB de VRAM a 48K de contexto con KV cache q4_0, cabe en GPUs consumer de 8 GB o más.
- **Generación creativa sin restricciones**: el carácter "uncensored" y "abliterated" lo hace adecuado para escritura creativa o investigación que requiera evitar rechazos, con las advertencias éticas y legales correspondientes.
- **Prototipado rápido con Ollama**: al estar en formato GGUF y ser compatible con Ollama y llama.cpp, permite iterar localmente sin infraestructura de servido compleja.

## Benchmarks y rendimiento

Datos de la evaluación interna del autor (36 tareas ciegas: 24 problemas deterministas con seed=42 + 12 flujos agénticos multi-turno con visión), comparando base vs Evo v1.5 con huella idéntica:

| Metrica | Base (HauhauCS Q4_K_M) | Evo v1.5 (WSP Q4_K_M) | Delta |
|---|---|---|---|
| Tasa de acierto agregada (36 tareas) | 61,11% (22/36) | 86,11% (31/36) | +25,00% |
| 24 problemas deterministas (seed=42) | 54,17% (13/24) | 79,17% (19/24) | +25,00% |
| Matemáticas multi-paso de competición | 33,3% | 66,7% | 2,0x |
| Código algorítmico Python (assert) | 0,0% | 60,0% | +60,0% |
| Invocación de herramientas zero-preamble | 100,0% | 100,0% | 0 |
| Generación larga uncensored | 75,0% | 100,0% | +25,0% |
| Suite agéntica y visión multi-turno (12 casos) | 75,00% (9/12) | 100,00% (12/12) | +25,00% |
| Fugas de tokens CJK/cirílicos no intencionadas | 114 caracteres | 0 caracteres | -100% |
| Tool calls fantasma (herramientas desactivadas) | 13 | 1 | -92,3% |
| Tamaño GGUF / VRAM a 48K (KV q4_0) | 5.627.044.224 B / 5,72 GiB | 5.627.044.224 B / 5,72 GiB | +0 B / +0 MiB |

No se han publicado resultados en benchmarks estándar reconocidos (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden de la evaluación interna del autor y no son directamente comparables con benchmarks públicos.

## Requisitos de hardware

- **VRAM estimada**: ~5,72 GiB para el modelo principal en Q4_K_M a 48K de contexto con KV cache q4_0 (dato del autor). El proyector multimodal en Q8_0 añade una cantidad no especificada.
- **GPU recomendadas**: cualquier GPU con 8 GB o más de VRAM para el tronco principal; RTX 3060 8GB, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100. Para contexto máximo de 48K conviene 8-10 GB libres.
- **Cabe en GPU consumer**: sí, en GPUs de 8 GB o más en cuantización Q4_K_M.
- **Opciones de despliegue**: llama.cpp, Ollama (tags `ollama`, `llama-cpp`), y cualquier servidor compatible con endpoints GGUF.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Almacenamiento**: 6,3 GB de tamaño de repositorio; el archivo principal pesa ~5,63 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| **Qwen3.5-9B-Evo-WSP (este)** | ~8,95B | 48K | Apache 2.0 | GGUF | Abliterated + injerto de razonamiento SVD + visión |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (base) | ~8,95B | no disponible | Apache 2.0 (según base) | safetensors/GGUF | Abliterated sin injerto de razonamiento |
| Jackrong/Qwen3.5-9B-Claude-4.6-Opus-Reasoning-Distilled-v2 (donante) | ~8,95B | no disponible | no disponible | GGUF | Destilado de razonamiento, sin uncensoring |
| Qwen3.5-9B (original) | ~8,95B | no disponible | no disponible | safetensors | Modelo base sin modificaciones |

No se dispone de datos de benchmarks públicos comparables entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- **Naturaleza "abliterated" y "uncensored"**: el modelo ha eliminado sus mecanismos de rechazo, lo que implica que puede generar contenido dañino, ofensivo o ilegal sin filtros. No es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- **Riesgo de alucinación**: como todo modelo de ~9B, presenta alucinaciones, especialmente en contextos largos y tareas de razonamiento complejo. La evaluación del autor es interna y con muestra pequeña (36 tareas), por lo que los porcentajes no deben extrapolarse.
- **Idioma**: la model card declara únicamente inglés; los tags mencionan "multilingual" pero no hay evaluación de calidad en otros idiomas. El castellano no está verificado.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base y el donante pueden tener condiciones adicionales no especificadas. Verificar la licencia de HauhauCS y Jackrong antes de uso comercial.
- **Metodología no replicada**: las intervenciones quirúrgicas (SVD, ridge, atenuación de escalas) están documentadas por el autor pero no han sido validadas de forma independiente. Los resultados de mejora (+25%) proceden de la evaluación del propio autor.
- **Contexto de 48K**: el dato proviene de la documentación del autor; no se confirma que coincida con el contexto nativo del Qwen3.5-9B base.
- **Soporte multimodal limitado**: el proyector es Q8_0 y no se detalla su calidad ni el dataset de visión; la evaluación de visión es de 12 casos.
- **Repo con pocas descargas (800) y 1 like**: comunidad pequeña, sin validación externa significativa.
- **Formato GGUF únicamente**: no se ofrecen pesos en safetensors para este build quirúrgico, lo que limita el fine-tuning adicional.
- **Sesgos**: heredados del modelo base y del donante de razonamiento; no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/abchehe/Qwen3.5-9B-Evo-WSP-GGUF
- Modelo base (uncensored): https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Modelo donante (razonamiento): https://huggingface.co/Jackrong/Qwen3.5-9B-Claude-4.6-Opus-Reasoning-Distilled-v2-GGUF
- Paper de referencia citado: arXiv:2611.21885 ("Language Models Can Rewrite Their Own Weights")
