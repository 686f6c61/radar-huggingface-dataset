# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw es una versión cuantizada del modelo Qwen/Qwen2.5-3B, publicada por el usuario ahrazzle bajo la organización Moissanite Labs / Foundation-0. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint de pesos comprimidos mediante la técnica propietaria SiliQuant (`siliquant-hf-v1`), que combina retículos Extended Hamming `[16, 11, 4]`, rotación Hadamard por bloques de 4 elementos (`Block-H4`) y una asignación fraccionaria de columnas basada en ley de potencias (`QuadLPT`, `p=0.375`). El objetivo es reducir el peso del checkpoint manteniendo la fidelidad de la distribución de salida respecto al modelo BF16 original.

El resultado es un checkpoint de 2,27 GiB (frente a los aproximadamente 6,2 GB en BF16) con un bitwidth efectivo de 5,2388 bpw y una compresión total de 2,5294x. El autor reporta una divergencia KL de 0,018248 y una perplejidad de 3,162256 en su conjunto de evaluación CPython, frente a 3,111936 del modelo BF16 de referencia, con un 95,18% de acuerdo top-1. La relevancia de esta ficha radica en que documenta un formato de cuantización no estándar (requiere `custom_code` y `trust_remote_code`) que se desvía de las rutas convencionales (GGUF, AWQ, GPTQ) y que hereda la licencia Qwen Research, con implicaciones directas para uso comercial.

El modelo base Qwen2.5-3B es un transformer decoder-only de la familia Qwen2.5, con 3.000 millones de parámetros nominales (el safetensors real reporta 2.050.963.558 parámetros, coherente con el uso de `tie_word_embeddings=True`), contexto nativo de 32.768 tokens y soporte multilingüe. Esta versión cuantizada conserva la arquitectura y el tokenizador, pero sustituye las capas lineales por representaciones en retículo con empaquetado de bits y decodificación por código de corrección de errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen2`) con capas lineales cuantizadas en retículo Extended Hamming `[16, 11, 4]` |
| Parametros totales | 2.050.963.558 (safetensors reales; nominal 3B con embeddings atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-3B) |
| Tipos de cuantizacion | SiliQuant `A_16` + `Block-H4` + QuadLPT `p=0.375`, group size `g=128`, target `4.5 bpw`, efectivo `5.2388 bpw`; `k_bits in {2, 3, 4}` |
| Idiomas soportados | Inglés declarado en la model card; el modelo base Qwen2.5-3B soporta además chino, español, francés, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe y otros |
| Licencia | `qwen-research` (heredada de Qwen/Qwen2.5-3B) |
| Formato de pesos | `safetensors` con `custom_code` (`siliquant-hf-v1`), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B: un transformer decoder-only con atención de causalidad completa, RMSNorm pre-normalización, activación SwiGLU en el MLP, RoPE para codificación posicional y embeddings atados entre entrada y `lm_head`. No hay cambios arquitectónicos respecto al modelo base; lo que cambia es la representación numérica de los pesos de 252 capas lineales (2.774.532.096 pesos en total), que pasan de bfloat16 a un esquema de retículo con empaquetado de bits.

Cada vector de pesos cuantizado se codifica algebraicamente como un punto del retículo `A_16 = 2Z^16 + C_[16,11,4]`. Los 11 bits sistemáticos del código Extended Hamming reconstruyen las 5 coordenadas de paridad `{0, 1, 2, 4, 8}`, lo que permite detectar y corregir errores de empaquetado (SECDED) sin coste adicional de almacenamiento. Los cocientes se empaquetan en el mínimo número de bytes (`qquot`, `k_bits` de 2, 3 o 4 bits según la capa), y los desbordamientos se almacenan en formato CSR disperso (`qov_rowptr`, `qov_col`, `qov_val`). Las escalas de bloque y de columna se guardan como patrones de bits IEEE-754 exactos (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar la truncación de mantisa que introduciría BF16.

La innovación técnica principal es la combinación de rotación Hadamard de 4 puntos (`Block-H4`) con una permutación de columnas ponderada por ley de potencias (`QuadLPT`, `p=0.375`) y un reescalado de columnas (`use_colscale=True`, `g=128`). Esta combinación equilibra la sensibilidad de las subunidades de 4 elementos dentro de cada bloque, reduciendo la divergencia KL frente a variantes anteriores (`Block-H2` y `Sqrt p=0.50`). La calibración se realizó con 6.144 tokens disjuntos de validación de WikiText-2 (12 fragmentos de 512 tokens). No se realizó ningún entrenamiento adicional, RLHF ni DPO: es una compresión post-entrenamiento puramente determinista, verificada con 0 errores de síndrome sobre 173.408.256 bloques `A_16` y `max_abs_roundtrip_diff=0.0`.

## Capacidades

- Generación de texto conversacional y continuaciones de documento, heredadas del modelo base Qwen2.5-3B.
- Razonamiento de varios pasos y matemáticas básicas a nivel de un modelo de 3B, con la degradación esperada por la cuantización (95,18% de acuerdo top-1 en CPython, 91,85% en WikiText-2).
- Generación de código: el autor reporta que esta variante preserva especialmente bien la distribución de código (conjunto CPython), lo que la hace adecuada para tareas de programación.
- Soporte de `tool calling` y `function calling` heredado de Qwen2.5-3B (el modelo base incluye plantillas de chat y soporte de herramientas en su tokenizador).
- Capacidades multilingües del modelo base (inglés, chino, español, francés, etc.), aunque la model card solo declara inglés.
- Capacidad de agentes y razonamiento multi-paso, limitada por el tamaño de 3B y por la ventana de contexto de 32.768 tokens.
- No incluye visión, audio ni modo "thinking" explícito; no es un modelo multimodal ni razonador extendido.
- Inferencia estándar con `transformers` (`AutoModelForCausalLM.from_pretrained`) sin necesidad de compilación CUDA/C++ adicional, gracias al módulo `custom_code` incluido.

## Casos de uso

- Generación de código en producción con presupuesto de VRAM ajustado: el checkpoint de 2,27 GiB permite cargar el modelo en GPUs de 8 GiB o incluso en CPU con suficiente RAM, integrándolo en pipelines de CI/CD para autocompletado, generación de tests o revisión de parches donde no se dispone de GPUs de gama alta.
- Asistente conversacional multi-turno en el borde: con 32.768 tokens de contexto y 2,27 GiB de pesos, se puede desplegar en portátiles con RTX 3080 Laptop (8 GiB) o en servidores modestos, manteniendo conversaciones largas con historial extenso.
- Herramientas de `function calling` en agentes ligeros: el soporte de plantillas de herramientas del modelo base permite construir agentes que consulten APIs o bases de datos, con un coste de memoria muy inferior al BF16.
- Procesamiento por lotes de documentación técnica: la preservación de la distribución de código (95,18% top-1 en CPython) lo hace útil para resumir, traducir o documentar repositorios donde el vocabulario técnico es dominante.
- Evaluación comparativa de técnicas de cuantización: investigadores que estudien formatos de retículo pueden usar este checkpoint como referencia reproducible (SHA-256 publicado, 0 errores de síndrome) frente a GGUF, AWQ o GPTQ.
- Prototipado rápido en entornos con poca VRAM: al requerir solo `torch`, `transformers`, `safetensors` y `accelerate`, se puede levantar un servidor de inferencia en una sola GPU consumer sin dependencias exóticas.
- Fine-tuning ligero con LoRA sobre la representación cuantizada: aunque no es el caso de uso principal, permite adaptar el modelo a dominios concretos manteniendo el ahorro de memoria del checkpoint base.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la versión cuantizada contra el Qwen2.5-3B BF16 de referencia en dos conjuntos de evaluación:

| Metrica | BF16 referencia | Esta version | Comparacion |
|---|---|---|---|
| Perplejidad CPython (held-out) | 3,111936 | 3,162256 | KL 0,018248; -20,58% vs Block-H2; -6,51% vs Sqrt p=0.50 |
| Acuerdo top-1 CPython | 100,0% | 95,1810% | Mejor de la familia en preservacion de codigo |
| Perplejidad WikiText-2 (validacion) | 10,970193 | 11,131778 | KL media 0,024678 |
| Acuerdo top-1 WikiText-2 | 100,0% | 91,8542% | Compresion 3,0541x (5,2388 bpw) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas de energía y potencia del autor (RTX 3080 Laptop, 8 GiB; media de 13,27 W a 20,70 W en barrido de cuantización) no constituyen benchmarks de rendimiento del modelo y el propio autor advierte que no son reproducibles de forma fiable.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3-2,5 GiB para los pesos en el formato nativo `siliquant-hf-v1`; hay que sumar la caché KV para el contexto (con 32.768 tokens y configuración típica de Qwen2.5-3B, varios GiB adicionales según batch y longitud).
- GPU recomendadas: RTX 3080 Laptop (8 GiB) validada por el autor para el barrido de cuantización; RTX 3060 12 GiB, RTX 4060 Ti 16 GiB, RTX 4090, A100 y H100 son sobradas para los pesos, pero la caché KV escala con el contexto.
- Cabe en GPUs consumer: sí, en cualquier GPU con 6-8 GiB o más para contextos cortos; para contextos largos se recomienda 12-16 GiB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ruta oficial documentada); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `siliquant-hf-v1` no es estándar y requiere el módulo `custom_code` del repositorio.
- Latencia y throughput: no disponibles. El autor no publica métricas de tokens por segundo ni latencia de inferencia; solo telemetría de potencia agregada del barrido de cuantización, que no es extrapolable al serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant A16 BlockH4 (este) | 2,05B (nominal 3B) | 32.768 | `siliquant-hf-v1`, 2,27 GiB, 5,2388 bpw | `qwen-research` | Hugging Face, `custom_code` |
| Qwen/Qwen2.5-3B (BF16) | 3B nominales | 32.768 | `safetensors` BF16, ~6,2 GB | `qwen-research` | Hugging Face, transformers estándar |
| Qwen2.5-3B-Instruct (BF16) | 3B nominales | 32.768 | `safetensors` BF16 | `qwen-research` | Hugging Face, transformers estándar |
| Variantes GGUF/AWQ/GPTQ de Qwen2.5-3B | 3B nominales | 32.768 | GGUF, AWQ, GPTQ (4-5 bpw) | `qwen-research` | Hugging Face, llama.cpp / vLLM / TGI |

La comparativa directa con cuantizaciones estándar (GGUF Q4_K_M, AWQ 4-bit) no está disponible en la información proporcionada: el autor solo compara contra sus propias variantes `Block-H2` y `Sqrt p=0.50`. La principal diferencia frente a esas alternativas es el ecosistema de despliegue: GGUF y AWQ funcionan en llama.cpp, Ollama y vLLM sin código personalizado, mientras que este checkpoint exige `transformers` con `trust_remote_code`.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso comercial. Cualquier despliegue en producto requiere revisar los términos de la licencia de Qwen2.5-3B y, probablemente, obtener permiso del titular.
- Requiere `trust_remote_code=True`: el módulo `custom_code` del repositorio se ejecuta en el proceso de carga, lo que introduce un riesgo de seguridad si no se audita el código.
- Ecosistema limitado: no hay soporte publicado para vLLM, llama.cpp, Ollama, TGI ni TensorRT-LLM; el despliegue en producción exige integrar el formato `siliquant-hf-v1` a mano.
- Degradación medible: 95,18% de acuerdo top-1 en CPython y 91,85% en WikiText-2 implican que aproximadamente 1 de cada 20 tokens generados difiere del BF16; en tareas de código o matemáticas sensibles esto puede acumular errores.
- Riesgo de alucinación: inherente a un modelo de 3B, no mitigado por la cuantización; el checkpoint no incluye ajuste de instrucciones ni RLHF, por lo que su comportamiento conversacional depende de las plantillas del modelo base.
- Idiomas: la model card solo declara inglés; el resto de idiomas del modelo base no está verificado en esta variante y puede degradarse de forma no uniforme.
- Contexto: aunque el modelo base soporta 32.768 tokens, no se han publicado evaluaciones de esta variante con contextos largos; la caché KV puede dominar el consumo de VRAM.
- Reproducibilidad de las métricas de energía: el propio autor advierte que las lecturas de potencia y energía no son fiables por variables térmicas y de límites dinámicos.
- Sin benchmarks estándar: no hay MMLU, HumanEval ni GSM8K publicados para esta variante, por lo que la comparación con otras cuantizaciones se limita a perplejidad y acuerdo top-1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw
- Colección SiliQuant Stratified Lattice Quantized LLMs: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub de SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
