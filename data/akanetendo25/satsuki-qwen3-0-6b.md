# AkaneTendo25/satsuki-qwen3-0.6b

## Resumen

Satsuki Qwen3-0.6B es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-0.6B realizado por el usuario AkaneTendo25 para un propósito muy concreto: traducir peticiones de interfaz de usuario en lenguaje natural a un DSL estructurado denominado `satsuki-compact-plan/1`, que alimenta la generación local de UI en el navegador dentro del proyecto Satsuki. No es un modelo conversacional de propósito general, sino un modelo especializado en una tarea de compilación de intenciones a un formato declarativo.

El modelo parte de la arquitectura transformer de Qwen3 con 596.049.920 parámetros totales (aproximadamente 0,6 mil millones) y hereda la ventana de contexto de su base, no documentada de forma explícita en la información disponible. Su relevancia radica en el pipeline de entrenamiento: un SFT BF16 como profesor seguido de una fase de Quantization-Aware Training (QAT) por destilación KL que produce pesos INT4 exportables a ONNX y ejecutables en WebGPU vía transformers.js, lo que permite inferencia 100% local en el navegador sin servidor.

El repositorio incluye toda la cadena de checkpoints (profesor BF16, QAT BF16 y export ONNX INT4), lo que lo convierte en un ejemplo reproducible de cómo llevar un modelo pequeño a producción en el cliente con pérdida de calidad mínima según las métricas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no documentada en la model card) |
| Tipos de cuantizacion | INT4 asimétrico (block_size=32) en 140 capas lineales; INT8 en 56 capas sensibles, lm_head y embed_tokens; BF16 para profesor y checkpoint QAT |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), ONNX (q4f16, con `model_q4f16.onnx_data` compartido) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3-0.6B. El entrenamiento se estructura en dos etapas sobre el dataset AkaneTendo25/satsuki-dsl-v3, compuesto por 18.000 filas verificadas por compilador que cubren creación estructurada de UI, peticiones libres concisas, ediciones incrementales sin identificadores y rechazos explícitos para peticiones no soportadas o ambiguas, con un 0% de solapamiento topológico con el Holdout A.

La etapa 1 consiste en un fine-tuning completo de 1 época en BF16 (lr=2e-5, schedule coseno) partiendo de Qwen/Qwen3-0.6B, que produce el profesor. La etapa 2 aplica QAT por destilación KL con la pérdida `0.75 * KL(student || teacher_bf16) + 0.25 * CE` sobre 12.000 ejemplos estratificados, usando cuantización falsa `uint4` asimétrica con block_size=32 en 140 capas lineales y INT8 en 56 capas sensibles más `lm_head` y `embed_tokens`. La exportación a WebGPU se realiza con `onnxruntime-genai` (opciones `-p int4 -e webgpu`, `is_symmetric=false`, `matmul_mixed_precision=last_matmul:int8,mixed_layers:int8`), con `rope_theta=1000000`, `kv_cache_dim=128` estático y chat template de Qwen3 embebido. Se aplican dos parches posteriores al grafo ONNX: un grafo `adaptive-slice` en `model_q4f16.onnx` y un `lm_head` híbrido de copia cero en `model_hybrid_q4f16.onnx` (16.384 tokens de vocabulario base más `extra_vocab_ids` dinámicos por petición), compartiendo ambos el mismo binario de pesos.

## Capacidades

- Generación de texto restringida a la tarea de traducción de lenguaje natural a `satsuki-compact-plan/1`.
- Creación inicial de UI sobre 11 primitivas: `heading`, `text`, `input`, `select`, `toggle`, `slider`, `button`, `card`, `row`, `column`, `grid`.
- Ediciones incrementales que preservan estado y sin identificadores: `set`, `unset`, `add`, `remove`, `move`, `replace`.
- Rechazos explícitos `unsupported` y `ambiguous` para peticiones fuera de catálogo o mal especificadas.
- Inferencia local en navegador sobre WebGPU mediante transformers.js / ONNX Runtime.
- Soporte de dos grafos ONNX: firma estándar compatible con `AutoModelForCausalLM.generate()` y grafo híbrido con `lm_head` de vocabulario dinámico.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de UI en el navegador sin servidor: el modelo traduce una petición de usuario a un plan DSL que el frontend de Satsuki renderiza localmente, aprovechando la exportación INT4 WebGPU para evitar latencia de red y costes de cómputo en la nube.
- Edición incremental de interfaces existentes: gracias a las operaciones `set`, `unset`, `add`, `remove`, `move` y `replace` sin identificadores, permite modificar componentes ya renderizados preservando el estado de la UI.
- Prototipado rápido de formularios y paneles: con las 11 primitivas disponibles se pueden componer layouts con `row`, `column` y `grid` más controles como `input`, `select`, `toggle` y `slider` a partir de una descripción en lenguaje natural.
- Filtrado de peticiones no viables: los rechazos `unsupported` y `ambiguous` permiten construir una capa de validación que evita generar planes inválidos o fuera de catálogo antes de tocar el DOM.
- Aplicaciones offline o de privacidad estricta: al ejecutarse en WebGPU local, los datos del usuario no salen del navegador, lo que encaja en escenarios con requisitos de privacidad o conectividad intermitente.
- Reproducción de pipelines de cuantización: el repositorio incluye profesor BF16 y QAT BF16, útiles para re-exportar a GGUF, MLX o TensorRT y para estudiar QAT por destilación KL en modelos pequeños.
- Docencia e investigación sobre QAT: la separación en etapas y las métricas diferenciales publicadas permiten analizar el impacto de INT4 frente a BF16 en una tarea estructurada.

## Benchmarks y rendimiento

| Suite | Resultado |
|---|---|
| Holdout A (800 casos, 0% solapamiento topológico, BF16) | 96,25% exact match (100% compilación válida) |
| Holdout B (22 casos OOD naturales, BF16) | 86,36% exact match (10/10 ediciones sin ID) |
| Holdout C (16 peticiones libres concisas, BF16) | 16/16 compilación válida |
| QAT INT4 ONNX vs BF16 (128 casos de estrés) | 127/128 compilación válida (0 regresiones por cuantización) |
| `lm_head` híbrido vs vocabulario completo (306 casos) | 0 regresiones en `validCompile` / `exactPass` |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ronda 1,2 GB de pesos; la exportación ONNX INT4 ocupa aproximadamente 466 MiB, por lo que en WebGPU/INT4 el consumo es notablemente menor.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta de navegador; para la ruta PyTorch BF16 basta una GPU consumer con al menos 2-3 GB de VRAM libre.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y en GPUs integradas compatibles con WebGPU para la versión INT4.
- Opciones de despliegue: transformers.js con `device: 'webgpu'` y `dtype: 'q4f16'`; ONNX Runtime GenAI; PyTorch/Transformers para BF16; re-exportación posible a GGUF, MLX o TensorRT según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Satsuki Qwen3-0.6B | 596 M | no disponible | Apache-2.0 | Hugging Face (728 descargas) | Especializado en DSL de UI, export ONNX INT4 WebGPU |
| Qwen/Qwen3-0.6B | ~0,6 B | no disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo base generalista; sin especialización en UI ni QAT WebGPU |
| Otros fine-tunes de Qwen3-0.6B para tareas estructuradas | ~0,6 B | variable | habitualmente Apache-2.0 | Hugging Face | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de comparativas cuantitativas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: no es adecuado para conversación general, código, matemáticas ni tareas fuera del DSL `satsuki-compact-plan/1`.
- Idioma: solo inglés documentado; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación estructural: pese a las métricas de compilación válida, puede emitir planes sintácticamente válidos pero semánticamente incorrectos, especialmente en peticiones ambiguas u OOD.
- Longitud de contexto no documentada: conviene no asumir la ventana de Qwen3-0.6B sin verificarla en la configuración del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al derivar de Qwen3-0.6B conviene revisar también las condiciones del modelo base.
- Dependencia de WebGPU: la ruta de navegador requiere un navegador y GPU compatibles; el grafo híbrido `lm_head` tiene fallback al grafo estándar, pero el rendimiento puede variar entre dispositivos.
- Métricas de evaluación limitadas: los holdouts son pequeños (22 y 16 casos en B y C) y no hay benchmarks estándar publicados.
- Fecha de creación futura en los metadatos (2026-11-30): conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AkaneTendo25/satsuki-qwen3-0.6b
- Dataset de entrenamiento: https://huggingface.co/datasets/AkaneTendo25/satsuki-dsl-v3
- Repositorio del proyecto Satsuki: https://github.com/seruva19/satsuki
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
