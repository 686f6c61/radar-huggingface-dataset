# BlivionIaG/Vektor-1-132M-HI2-v5-8bpw

## Resumen

Vektor-1-132M-HI2-v5-8bpw es un modelo de lenguaje de 132 millones de parámetros publicado por BlivionIaG, distribuido como export cuantizado en formato propietario HI2 v5.0 a 8 bits por peso (8 bpw / INT8). No se trata de un modelo entrenado desde cero para esta publicación, sino de una conversión calibrada del modelo base BlivionIaG/Vektor-1-132M, pensada específicamente para GPUs AMD de arquitectura RDNA2 (gfx1030, por ejemplo la Radeon RX 6000 series y la Vega 56), aprovechando las instrucciones `sdot4` de enteros de 8 bits de esa microarquitectura.

El modelo base pertenece a la familia `chipsterl`, entrenada con 2.430 millones de tokens en 102,32 horas sobre una única GPU Vega 56, y declara una ventana de contexto de 32k tokens extendida mediante YaRN. Esta variante cuantizada reduce el artefacto de 529,9 MB en FP32 a 184,6 MB en safetensors, manteniendo una fidelidad de logits muy alta respecto al maestro FP32 (KL de 1,16e-04 en modo A16 y 3,25e-04 en modo A8 por token).

Es relevante ahora porque demuestra un flujo de cuantización de bajo nivel (rotaciones FWHT, GPTQ con Hessiano en FP64, calibración de 65.536 tokens) orientado a hardware de consumo AMD, un nicho poco cubierto por las herramientas estándar de cuantización (GPTQ, AWQ, GGUF) que suelen priorizar CUDA y GPUs NVIDIA. La licencia Apache 2.0 facilita su reutilización comercial, aunque el formato HI2 v5.0 requiere herramientas específicas del autor para cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `chipsterl`), atención con YaRN para contexto extendido |
| Parametros totales | 132.471.389 (según model card); 71.340.329 según safetensors del repo cuantizado (pesos cuantizados + tensores no cuantizados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k tokens (YaRN) |
| Tipos de cuantizacion | HI2 v5.0, 8 bpw (`plain8`, INT8 con signo zero-unpack para `sdot4`), grupo R_GROUP = 64 (8,0448 bpw efectivos con metadatos en 48 matrices) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 184,6 MB), tensores `hi2v5_*`; `wte` en F16, normas/biases/`canon_*`/`attn_gate.w`/`residual_scalars` en F32 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 132M de parámetros con tokenizer de vocabulario 65.536 y dimensión oculta 768 (deducible del tensor `wte` de 65.536 × 768 declarado en la model card). Incorpora extensión de contexto mediante YaRN hasta 32k tokens. El export HI2 v5.0 aplica rotaciones 1D FWHT-256 a la entrada de las matrices `qkv`, `attn_out`, `fc` y `proj`, más una rotación FWHT-128 selectiva a la salida de `attn_out` y `proj`, técnica de rotación aleatoria que reduce outliers en las activaciones antes de cuantizar.

El proceso de cuantización usa GPTQ con Hessiano calculado en FP64, `act_order`, dos pasadas de refinamiento y un pulido final de `col_scale`, calibrado sobre 65.536 tokens (64 × 1024) del corpus de preentrenamiento. El modelo base se entrenó con 2,43B de tokens sobre una Vega 56 en 102,32 horas, con un corpus compuesto por FineWeb-Edu, FineWeb10B-GPT2, SmolLM-corpus, FineMath, OpenCoder fineweb-code, The Stack smol (xl y xs), Magicoder-Evol-Instruct-110K, Hermes function-calling, Glaive function-calling v2 y MetaMathQA. No se documenta en la información disponible si hubo fases de RLHF o DPO; la mezcla de datasets de instrucciones y function calling sugiere ajuste supervisado sobre esos conjuntos.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de contexto de hasta 32k tokens.
- Razonamiento básico y respuesta a preguntas de conocimiento general (nivel consistente con un modelo de 132M, ver benchmarks).
- Razonamiento matemático elemental, con entrenamiento declarado sobre MetaMathQA.
- Generación de código, con entrenamiento sobre OpenCoder, The Stack y Magicoder-Evol-Instruct.
- Soporte de tool calling / function calling, con datasets específicos (Hermes function-calling v1 y Glaive function-calling v2) en el corpus de entrenamiento.
- Capacidad multilingüe limitada: solo inglés declarado.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Autocompletado y generación de texto en local sobre GPU AMD RDNA2: el artefacto de 184,6 MB y el formato INT8 con `sdot4` permiten ejecutarlo en GPUs de consumo AMD con poca VRAM, integrándolo en editores o herramientas de escritorio.
- Clasificación y respuesta a preguntas de opción múltiple: el modelo ofrece resultados medidos en ARC, PIQA, WinoGrande y SciQ, por lo que puede usarse como clasificador zero-shot de preguntas en pipelines de evaluación o filtrado.
- Enrutamiento básico de function calling en agentes ligeros: al haber sido entrenado con datasets de function calling, puede emplearse para decidir qué herramienta invocar en flujos de automatización de bajo coste donde un modelo mayor sería sobredimensionado.
- Generación de código asistida en entornos con recursos limitados: útil para completar snippets cortos o sugerencias en IDE, no para tareas complejas de ingeniería de software.
- Prototipado e investigación de cuantización: sirve como banco de pruebas reproducible para estudiar el impacto de HI2 v5.0 frente a FP32, dado que la model card publica comparativas de fidelidad de logits y retención en benchmarks.
- Experimentación con contextos largos en hardware modesto: los 32k tokens de YaRN permiten probar tareas de resumen o extracción sobre documentos medianos en una GPU de gama media AMD.
- Educación y demos de modelos pequeños: por su tamaño reducido y licencia permisiva, es adecuado para talleres y demostraciones de entrenamiento y cuantización en hardware de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), comparando el export HI2 v5.0 con la referencia FP32 del modelo base:

| Benchmark | Split (N) | FP32 referencia | HI2 v5.0 (8 bpw) |
|---|---|---:|---:|
| ARC-Easy (acc / acc_norm) | test (2.376) | 46,51% / 42,97% | 46,72% / 43,01% |
| ARC-Challenge (acc / acc_norm) | test (1.172) | 20,22% / 24,40% | 20,05% / 24,23% |
| PIQA (acc / acc_norm) | validation (1.838) | 62,84% / 61,59% | 62,79% / 61,64% |
| WinoGrande (acc) | xl/validation (1.267) | 51,54% | 51,78% |
| SciQ (acc / acc_norm) | test (1.000) | 75,20% / 69,50% | 75,10% / 69,40% |
| LAMBADA OpenAI (acc / ppl) | test (5.153) | 24,74% (146,26) | 24,72% (145,83) |

Fidelidad de logits frente al maestro FP32 sobre 2.048 tokens reservados:

| Modo de ejecución | Max diff | Mean diff | KL divergence | Top-1 match |
|---|---:|---:|---:|---:|
| A16 (pesos dequantizados FP16/FP32) | 0,4818 | 0,02388 | 1,16e-04 | 99,17% |
| A8 pertok (`sdot4`, activaciones INT8 por token) | 0,8423 | 0,03968 | 3,25e-04 | 98,54% |

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 184,6 MB, por lo que en modo A16 o A8 cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre, incluyendo iGPUs recientes.
- GPU recomendadas: AMD RDNA2 (gfx1030, RX 6000 series) y Vega 56, que son el objetivo del formato por las instrucciones `sdot4`; también puede ejecutarse en otras GPUs mediante dequantización a FP16/FP32.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (NVIDIA GTX 1060 en adelante, AMD RX 5000/6000/7000, Apple Silicon vía CPU) siempre que se use la ruta de dequantización del repositorio `hi2`.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama o TGI; la carga requiere `chipsterl` (`scripts/reference_model.py`) y `hi2` (`hi2.format_v5`) con safetensors y tokenizers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Vektor-1-132M-HI2-v5-8bpw | 132M (71,3M en safetensors cuantizado) | 32k (YaRN) | Apache 2.0 | safetensors HI2 v5.0, herramientas propias | Optimizado para RDNA2; benchmarks zero-shot modestos |
| SmolLM-135M | 135M | 2k-8k según variante | Apache 2.0 | safetensors, GGUF, integrable en transformers/llama.cpp | Referencia habitual en el segmento de 100-150M; ecosistema estándar |
| Qwen2.5-0.5B | 494M | 32k | Apache 2.0 | safetensors, GGUF, vLLM, Ollama | Mayor tamaño y rendimiento, pero más VRAM y latencia |
| TinyLlama-1.1B | 1,1B | 2k-32k según versión | Apache 2.0 | safetensors, GGUF, vLLM | Claramente superior en benchmarks, requiere más recursos |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación numérica directa no está disponible.

## Limitaciones y advertencias

- Modelo de 132M de parámetros: su rendimiento en razonamiento, matemáticas y código es limitado; los benchmarks muestran valores cercanos al azar en ARC-Challenge (20,05%) y WinoGrande (51,78%).
- Riesgo alto de alucinación en preguntas factuales y generación abierta, inherente al tamaño y a la mezcla de datos de instrucciones.
- Solo soporta inglés; no se declara ni evalúa capacidad multilingüe.
- El formato HI2 v5.0 es propietario y requiere las librerías `chipsterl` e `hi2` del autor; no es compatible directamente con transformers, llama.cpp, vLLM ni Ollama, lo que limita su adopción en producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre la calidad de la cuantización en hardware distinto de RDNA2.
- Los benchmarks publicados son declarados por el autor y no están verificados (`verified: false`); deben tomarse como orientativos.
- El modelo base se entrenó en una única Vega 56 con 2,43B de tokens, un presupuesto muy inferior al de modelos pequeños de referencia, lo que se refleja en los resultados.
- No se documentan sesgos específicos ni evaluaciones de seguridad; se recomienda auditoría antes de cualquier despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/Vektor-1-132M-HI2-v5-8bpw
- Modelo base: https://huggingface.co/BlivionIaG/Vektor-1-132M
- Repositorio `hi2` (formato de cuantización): https://github.com/BlivionIaG/hi2
- Repositorio `chipsterl` (runtime de referencia): https://github.com/BlivionIaG/chipsterl
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset OpenCoder fineweb-code: https://huggingface.co/datasets/OpenCoder-LLM/opc-fineweb-code-corpus
- Dataset Magicoder-Evol-Instruct-110K: https://huggingface.co/datasets/ise-uiuc/Magicoder-Evol-Instruct-110K
- Dataset Hermes function-calling v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Glaive function-calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
