# infosave/Granite-4.2-cmf

## Resumen

Granite-4.2-cmf es un repositorio de cuantizaciones del formato CMF (Cortiq Model File) que empaqueta los tres modelos densos de razonamiento de la familia Granite 4.2 de IBM: 3B, 8B y 30B. Cada artefacto se convierte directamente desde el checkpoint original en bf16 a dos perfiles de precisión mixta: Q4TP (cuerpo en 4 bits con los bordes del vocabulario en 8 bits) y Q8_2F (8 bits con doble campo de escala). Lo publica el usuario infosave bajo licencia Apache 2.0.

El interés práctico del formato está en la distribución: un único archivo mapeado en memoria contiene los pesos, el tokenizador, la plantilla de chat exacta y los hashes de integridad, y se ejecuta en CPU, CUDA, Vulkan, DX12 y Metal sin necesidad de Python, PyTorch ni compilaciones específicas por GPU. La familia Granite 4.2 cubre 12 idiomas (incluido el castellano) y el modelo base de 30B tiene 64 capas y un vocabulario de 100.352 tokens.

La ficha describe el repositorio de cuantizaciones; los datos de arquitectura, entrenamiento y capacidades proceden del modelo base ibm-granite/granite-4.2-30b y de la información disponible en la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (GraniteForCausalLM): GQA, SwiGLU, RMSNorm, RoPE |
| Parametros totales | 3B, 8B y 30B (según variante) |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4TP (cuerpo 4 bits, bordes de vocabulario 8 bits, normas f16) y Q8_2F (8 bits con doble campo de escala, normas f16) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | CMF (Cortiq Model File), archivo único mapeado en memoria con pesos, tokenizador, plantilla de chat y hashes SHA-256 |

Variantes y tamaños de archivo:

| Modelo | Archivo | Perfil | Tamano |
|---|---|---|---:|
| Granite 4.2 3B | `granite-4.2-3b-q4tp.cmf` | q4tp + bordes q8_2f | 2,17 GB |
| Granite 4.2 3B | `granite-4.2-3b-q8_2f.cmf` | q8_2f completo | 3,68 GB |
| Granite 4.2 8B | `granite-4.2-8b-q4tp.cmf` | q4tp + bordes q8_2f | 4,98 GB |
| Granite 4.2 8B | `granite-4.2-8b-q8_2f.cmf` | q8_2f completo | 8,81 GB |
| Granite 4.2 30B | `granite-4.2-30b-q4tp.cmf` | q4tp + bordes q8_2f | 15,64 GB |
| Granite 4.2 30B | `granite-4.2-30b-q8_2f.cmf` | q8_2f completo | 29,31 GB |

## Arquitectura y entrenamiento

Los modelos base son transformers densos de la familia Granite 4.2 de IBM. El runtime Cortiq mapea explícitamente `GraniteForCausalLM` en lugar de tratarlo como una aproximación genérica tipo Llama: aplica exactamente el `attention_multiplier` del checkpoint (Granite usa `1 / head_dim`, no `1 / sqrt(head_dim)`), valida y traslada al cabecero CMF los multiplicadores `embedding_multiplier`, `residual_multiplier` y `logits_scaling`, y respeta la geometría GQA, SwiGLU, RMSNorm y RoPE theta. El vocabulario tiene 100.352 tokens y el modelo de 30B consta de 64 capas.

La cuantización es de precisión mixta deliberada. En Q4TP todas las proyecciones del transformer usan q4tp, mientras que el embedding de entrada y el `lm_head` sin atar usan q8_2f; las normas permanecen en f16. Los archivos Q4TP de 3B y 8B contienen 280 tensores q4tp, 2 q8_2f y 81 f16; las variantes Q8_2F mantienen todas las proyecciones y ambos bordes del vocabulario en el formato de 8 bits de dos campos (282 q8_2f y 81 f16). El segundo campo de escala de Q8_2F protege los canales de entrada además de la escala por fila de salida. No hay datos disponibles en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: la plantilla de chat embebida abre el bloque de razonamiento nativo con etiquetas think; la opción `--no-think` fuerza una respuesta directa.
- Razonamiento multi-paso en modo thinking, orientado a tareas de análisis y resolución de problemas.
- Generación de código y matemáticas (capacidad declarada en los tags del modelo base como "reasoning").
- Multilingüe en 12 idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Ejecución sin dependencias de Python ni PyTorch: el mismo artefacto corre en CPU, CUDA, Vulkan (NVIDIA/AMD/Intel), DX12 y Metal.
- Verificación de integridad del artefacto mediante `cortiq verify` y hashes SHA-256 publicados.
- No se indica soporte de tool calling, function calling, visión o audio en la información disponible.

## Casos de uso

- Despliegue de inferencia en estaciones de trabajo sin stack Python: el formato CMF permite ejecutar el 3B o el 8B en una RTX A5000 con CUDA a 176 y 99,5 tok/s respectivamente, sin instalar PyTorch ni compilar kernels específicos.
- Servicio de razonamiento en GPU de gama media: el 30B en Q4TP ocupa 15,64 GB y decodifica a 28,9 tok/s en una RTX A5000 de 24 GB, lo que permite ofrecer un modelo de 30B en una sola tarjeta consumer de gama alta.
- Procesamiento de prompts largos en CPU o GPU integrada: el 3B Q4TP lee un prompt de 4096 tokens en 0,9 s en una RTX A5000 (4672 tok/s de prefill), adecuado para resúmenes y clasificación de documentos.
- Asistentes multilingües para mercados europeos: el soporte de español, alemán, francés, italiano y neerlandés permite atender consultas en varios idiomas con un solo artefacto y su plantilla de chat embebida.
- Modo razonamiento controlable: activar o desactivar el bloque think permite usar el mismo modelo para respuestas rápidas de chat (`--no-think`) y para análisis complejos con cadena de razonamiento.
- Validación de integridad en entornos regulados: los hashes SHA-256 publicados y `cortiq verify` facilitan auditar que el artefacto desplegado coincide con el publicado.
- Inferencia de baja latencia en hardware heterogéneo: el backend Vulkan cubre NVIDIA, AMD e Intel con el mismo archivo; en una A40 el 3B Q4TP alcanza 89,5 tok/s y el 8B Q4TP 49,9 tok/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos publicados son de rendimiento de inferencia del runtime Cortiq:

| Modelo | Archivo | Hardware / backend | Decode | Prefill / primer token |
|---|---|---|---:|---|
| Granite 4.2 3B | q4tp | A40, Vulkan | 89,5 tok/s | 80,3 tok/s; 0,58 s |
| Granite 4.2 3B | q8_2f | A40, Vulkan | 60,6 tok/s | 47,5 tok/s; 0,93 s |
| Granite 4.2 8B | q4tp | A40, Vulkan | 49,9 tok/s | No disponible |
| Granite 4.2 8B | q8_2f | A40, Vulkan | 30,9 tok/s | No disponible |
| Granite 4.2 30B | q4tp | A40, Vulkan | 22,9 tok/s | No disponible |
| Granite 4.2 30B | q8_2f | A40, Vulkan (55/64 capas) | 5,28 tok/s | No disponible |
| Granite 4.2 3B | q4tp | RTX A5000, CUDA | 176,2–176,4 tok/s | 4672 tok/s; 0,87 s (prompt 4096) |
| Granite 4.2 8B | q4tp | RTX A5000, CUDA | 99,5–99,7 tok/s | 3007 tok/s; 1,36 s (prompt 4096) |
| Granite 4.2 30B | q4tp | RTX A5000, CUDA | 28,9 tok/s | No disponible |
| Granite 4.2 3B | q4tp | RTX A5000, Vulkan | 131–135 tok/s | No disponible |
| Granite 4.2 8B | q4tp | RTX A5000, Vulkan | 80–81 tok/s | No disponible |
| Granite 4.2 30B | q4tp | RTX A5000, Vulkan | 28,6–28,9 tok/s | No disponible |

Las cifras son de decodificación en flujo único (`cortiq bench --tokens 100 --core --ignore-eos`), sin carga del modelo ni prefill. En la prueba del 30B Q8_2F en A40, Cortiq mantuvo 55 de las 64 capas en Vulkan y ejecutó las 9 restantes en CPU, con un pico de 43.036 MiB sobre los 46.068 MiB de la tarjeta.

## Requisitos de hardware

- VRAM mínima según artefacto: 2,17 GB (3B Q4TP), 3,68 GB (3B Q8_2F), 4,98 GB (8B Q4TP), 8,81 GB (8B Q8_2F), 15,64 GB (30B Q4TP) y 29,31 GB (30B Q8_2F), sin contar la memoria de trabajo del contexto.
- Cabe en GPU consumer: el 3B y el 8B en ambos perfiles caben en tarjetas de 8–24 GB; el 30B Q4TP cabe en una RTX A5000 de 24 GB (medido a 28,9 tok/s). El 30B Q8_2F requiere más de 29 GB y en una A40 de 48 GB se ejecutó con descarga parcial de capas a CPU.
- GPU recomendadas: RTX A5000 (24 GB) para 3B, 8B y 30B Q4TP; NVIDIA A40 (48 GB) para el 30B Q8_2F; el backend Vulkan da soporte a NVIDIA, AMD e Intel, y DX12 y Metal están disponibles para otras plataformas.
- Opciones de despliegue: Cortiq (`cargo install cortiq-cli`, con `--features cuda` para el backend CUDA) y descarga vía `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: primer token en 0,58 s (3B Q4TP, prompt 4096 en A5000 CUDA: 0,87 s); prefill de 4672 tok/s en 3B y 3007 tok/s en 8B sobre A5000 CUDA; decode de 176,2 tok/s (3B Q4TP) y 28,9 tok/s (30B Q4TP) en A5000 CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Granite-4.2-cmf (3B/8B/30B) | 3B, 8B, 30B | No disponible | CMF (Q4TP, Q8_2F) | Apache 2.0 | Solo inferencia (ver tabla anterior) |
| ibm-granite/granite-4.2-30b (base) | 30B | No disponible | bf16 (safetensors) | Apache 2.0 | No disponible en esta información |
| ibm-granite/granite-4.2-8b (base) | 8B | No disponible | bf16 (safetensors) | Apache 2.0 | No disponible en esta información |
| ibm-granite/granite-4.2-3b (base) | 3B | No disponible | bf16 (safetensors) | Apache 2.0 | No disponible en esta información |

La comparativa se limita a los checkpoints originales de los que derivan estas cuantizaciones, ya que no hay datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4TP introduce pérdida de precisión en las proyecciones del transformer; el propio autor recomienda Q8_2F como artefacto de control de alta calidad cuando la memoria lo permite.
- El 30B Q8_2F supera el conjunto de trabajo seguro de una A40 (48 GB) y requiere descarga dinámica de capas a CPU, con una caída de rendimiento a 5,28 tok/s.
- No hay datos publicados de benchmarks de calidad, por lo que no se puede cuantificar la degradación frente al checkpoint bf16 original.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; son riesgos propios de los modelos de lenguaje del modelo base.
- La longitud de contexto no está especificada en la información proporcionada.
- El ecosistema de ejecución está ligado a Cortiq (Rust) y al formato CMF; no se documenta compatibilidad con vLLM, llama.cpp u otros runtimes.
- El backend CUDA es una característica de compilación (`--features cuda`) que requiere driver NVIDIA y bibliotecas CUDA 12.x.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Granite-4.2-cmf
- Modelo base 30B: https://huggingface.co/ibm-granite/granite-4.2-30b
- Modelo base 8B: https://huggingface.co/ibm-granite/granite-4.2-8b
- Modelo base 3B: https://huggingface.co/ibm-granite/granite-4.2-3b
- Blog de la familia Granite 4.2: https://huggingface.co/blog/ibm-granite/granite-4-2
- Perfil del autor: https://huggingface.co/infosave
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Repositorio CMF en GitHub: https://github.com/infosave2007/cmf
