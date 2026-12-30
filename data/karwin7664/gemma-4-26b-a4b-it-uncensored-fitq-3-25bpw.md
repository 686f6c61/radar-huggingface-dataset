# karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw

## Resumen

El modelo `karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw` es una cuantización FITQ 1.0 (Fewest-Instruction Trellis Quantization) de 3,25 bits por peso del checkpoint `TrevorJS/gemma-4-26B-A4B-it-uncensored`, una variante "uncensored" de la familia Gemma 4 con 26 000 millones de parámetros totales y 4 000 millones activos (arquitectura MoE). Lo publica el usuario `karwin7664` y lo convierte automáticamente la herramienta EPYC2 FITQ Model Factory.

El problema que resuelve es el coste de despliegue: el ligero que proporciona la cuantización (3,25 bpw) sitúa el fichero completo en un peso extremo de 12,12 GB, permitiendo ejecutar un MoE de 26B con contexto de 64 000 tokens en una GPU de 12 GiB de VRAM, con KV cache cuantizada a `q8` y respaldo automático de CPU/RAM. Es relevante porque Fabrica además una usabilidad de unicidad que convierte al recompilador de pesos concretos (a diferencia de GGUF), cuyo formato propietario `.fitq` depende de los motores CUDAXceed del autor.

El checkpoint hereda el nombre `gemma-4-26B-A4B-it`, lo que indica una variante instruct (it) y MoE con 4B de parámetros activos, pero el modelo base, el proceso de entrenamiento y los filtros de censura no se documentan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE afinada de un transformer, herencia de Gemma 4 (A4B = 4B activos); detalles internos no disponibles |
| Parámetros totales | 26 000 millones (según el identificador del modelo) |
| Parámetros activos | 4 000 millones (según el identificador del modelo) |
| Longitud de contexto | 64 000 tokens (objetivo de la conversión) |
| Tipos de cuantización | FITQ 1.0 / trellis-quantization a 3,25 bpw; KV cache `q8` |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0), formato propietario hardware-neutral compatible con CUDA `sm_61+` y Apple Metal |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo `TrevorJS/gemma-4-26B-A4B-it-uncensored`, miembro de la familia Gemma 4 con patrón de mezcla de expertos (MoE) y 4B de parámetros activos sobre 26B totales, lo que reduce el coste de cómputo por token.a-prefix. El proceso de cuantización es FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de retículo de 3,25 bpw que según la model card es determinista y neutral en hardware: el mismo fichero `.fitq` se ejecuta en arquitecturas CUDA `sm_70` (Volta), `sm_80`/`sm_86` (Ampere), `sm_89` (Ada), `sm_90` (Hopper) y `sm_100`/`sm_120` (Blackwell) sin reconversión, así como en Apple Metal. La verificación de integridad (`fitq verify PASS`) y un `SHA256SUMS.txt` acompañan al checkpoint; se menciona la SHA-256 truncada `a317939ba7deed2aabf19c13...`.

No se dispone de información sobre la composición o número de tokens del dataset de entrenamiento del modelo base, ni sobre proceso de alineación (RLHF/DPO). El sufijo `uncensored` indica que el modelo base presenta los filtros de rechazo eliminados o reducidos, pero no se documenta el método empleado. Tampoco hay detalle sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (película `text-generation`, tag `conversational`).
- La variante `it`/instruct sugiere capacidad de seguir instrucciones y diálogo multiturno, aunque no se detalla el formato de prompt.
- No se documentan capacidades específicas de razonamiento, código, matemáticas o visión.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible.
- Modo de razonamiento tipo "thinking": no disponible.

Al ser un modelo "uncensored", se espera que no aplique filtros de rechazo en la misma medida que su hermano instruccional estándar, pero esto no está cuantificado.

## Casos de uso

- Despliegue en una GPU de 12 GiB: con 12,12 GB de pesos y KV cache `q8` a 64 000 tokens, un modelo MoE de 26B puede ejecutarse en GPUs como RTX 3060 12 GB, RTX 4070 Ti 12 GB o RTX 4090 12 GB, cubriendo contextos de 64k. Es adecuado para prototipos locales donde no hay tarjetas de 40-80 GB.
- Kick-off de prototipos de asistente conversacional: el core del modelo es un MoE con solo 4B activos, lo que reduce la latencia por token frente a un modelo denso de parámetros comparables y permite conversaciones interactivas en hardware de consumo.
- Análisis de documentos largos en local: la ventana de 64 000 tokens permite ingerir contratos, informes o transcripciones extensas en una sola pasada sin troceado, manteniendo el KV cache cuantizado a `q8` para no superar el presupuesto de VRAM.
- Proyectos de investigación con contenido sensible sin filtros: la variante `uncensored` resulta útil para estudios de alineación, estudios de jailbreak o generación de contenido editorial que los filtros estándar bloquean, siempre dentro de los límites legales.
- Evaluación comparativa de cuantizaciones FITQ: el checkpoint incluye verificación de integridad y un formato que se ejecuta en múltiples generaciones de GPU, por lo que sirve para medir la degradación de calidad a 3,25 bpw frente al modelo original.
- Despliegue en Apple Silicon: el formato `.fitq` cubre ejecución en Metal, lo que hace viable correr el modelo en Mac con memoria unificada de 16-24 GB, mediante el hub CUDAXceed y los forks compatibles.
- Integración en pipelines de generación de texto: al ser `text-generation` puro, es conectable a frameworks de inferencia que admitan el formato `.fitq` y los motores CUDAXceed correspondientes por arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con la versión sin cuantizar; tampoco se aportan mediciones de perplejidad ni de degradación por cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: 12 GiB con KV cache `q8`, según la model card; el fichero de pesos ocupa 12,12 GB.
- GPU compatibles (según el hub CUDAXceed): NVIDIA `sm_61+`, con builds nativos para Ampere (`sm_80`/`sm_86`), Ada (`sm_89`), Hopper (`sm_90a`), Volta (`sm_70`) y Blackwell (`sm_100a`/`sm_103a`/`sm_120a`/`sm_121a`); también Apple Metal.
- GPUs de consumo aptas: RTX 30 con 12 GB o más (RTX 3060 12 GB, RTX 3080 12 GB), RTX 40 (RTX 4070 Ti 12 GB, RTX 4080 16 GB, RTX 4090 24 GB) y RTX 50 con 12 GB o más. Las tarjetas de 8-10 GB no caben sin offload.
- Opciones de despliegue: los motores del ecosistema CUDAXceed y sus forks por arquitectura (AmpereXceed, AdaXceed, HopperXceed, TuringXceed, VoltaXceed, BlackwellXceed); se menciona además modo de offload automático a CPU/RAM. No hay constancia de soporte en vLLM, llama.cpp, Ollama ni TGI, ya que `.fitq` no es GGUF.
- Latencia y throughput estimados: no disponibles; no se publican números de tokens por segundo ni tiempo a primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw` | 26B totales / 4B activos | 64k | FITQ 1.0, 3,25 bpw | apache-2.0 | Hugging Face (309 descargas), motor CUDAXceed |
| `TrevorJS/gemma-4-26B-A4B-it-uncensored` (modelo base) | 26B totales / 4B activos | no disponible | sin cuantizar, pesos de precisión completa | apache-2.0 | Hugging Face |
| Otras cuantizaciones GGUF de 4-bit de modelos de tamaño similar | 26B | limitado por VRAM | GGUF Q4_K_M | variable | amplia, vía llama.cpp/Ollama |

La conversión a FITQ 1.0 reduce el modelo a 12,12 GB, pero exige un runtime específico distinto de los ecosistemas GGUF convencionales; el modelo base exige probablemente más de 40 GB en fp16. No hay datos de rendimiento por token para ninguno de los dos, por lo que la comparación cualitativa queda limitada.

## Limitaciones y advertencias

- Riesgo de alucinación: inherente a los modelos generativos; no hay datos de evaluación que lo cuantifiquen en esta cuantización.
- Calidad tras cuantización: no se publica perplejidad ni comparación con el modelo base; a 3,25 bpw es esperable degradación en tareas sensibles a precisión numérica (matemáticas, código), sin evidencia publicada.
- Variante "uncensored": el modelo puede generar contenido que los modelos estándar rechazan; no hay documentación sobre los límites remanentes ni sobre la metodología de destapado.
- Sesgos: no se documentan sesgos conocidos; al ser un derivado de Gemma 4, hereda los del modelo base, que no se describen aquí.
- Idiomas y contexto: los idiomas soportados figuran como no disponibles; el contexto declarado (64k) es un objetivo de conversión, no una garantía de calidad a máxima longitud.
- Compatibilidad: el formato `.fitq` no es estándar en llama.cpp, vLLM, Ollama ni TGI; requiere los motores CUDAXceed y forks del mismo autor, lo que introduce dependencia de un proyecto pequeño y reciente.
- Licencia: apache-2.0 se declara heredada del modelo base, pero conviene verificar los términos originales del modelo Gemma de origen en la model card del upstream, ya que la familia Gemma suele tener licencias propias distintas.
- Producción: 309 descargas, 0 likes y un ecosistema de inferencia poco extendido implican poca madurez; no se recomienda para cargas críticas sin evaluación previa.
- La model card contiene enlaces y texto promocional multilingüe que no aportan verificación técnica independiente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Forks por arquitectura: AmpereXceed, AdaXceed, HopperXceed, TuringXceed, VoltaXceed y BlackwellXceed (en https://github.com/wjsghk7664/)
- Herramienta de cuantización: https://github.com/wjsghk7664/fitq-Volta
- Especificación del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Verificación de integridad: SHA256SUMS.txt en el repositorio de Hugging Face
- X (Twitter): https://x.com/CudaXceed
