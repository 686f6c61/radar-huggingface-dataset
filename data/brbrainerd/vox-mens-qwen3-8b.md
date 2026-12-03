# brbrainerd/vox-mens-qwen3-8b

## Resumen

Vox MENS Qwen3-8B es un adaptador QLoRA publicado por el usuario brbrainerd sobre el modelo base Qwen/Qwen3-8B. Su propósito no es el de un modelo de propósito general, sino el de especializar un transformer de 8B parámetros en la generación de código en Vox, un lenguaje de programación propio del ecosistema Vox (vox-lang). El adaptador se distribuye bajo licencia Apache 2.0 y con la librería `vox`, y forma parte de una familia de "spokes" (especializaciones) sobre un "hub" común, en una arquitectura de entrenamiento por niveles de tamaño que va desde 0.8B hasta 27B.

La relevancia de esta ficha es doble. Por un lado, documenta un caso concreto de fine-tuning QLoRA con evaluación declarada sobre un benchmark propio de 52 ítems, lo que permite examinar cómo se mide la mejora real frente al modelo base. Por otro, la model card indica explícitamente que este adaptador está "superseded" (reemplazado) por la línea Qwen3.5/Qwen3.8 de Vox Mens, por lo que se conserva únicamente por compatibilidad hacia atrás y como fallback.

El modelo base Qwen3-8B aporta las capacidades generales de razonamiento y generación de texto, mientras que el adaptador añade la sintaxis y semántica de Vox. El resultado es un modelo que, según los datos del autor, corrige 8 de 52 ítems del benchmark held-out y no rompe ninguno, con una precisión declarada de 0.8906 en una porción de GSM8K en modo thinking.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador QLoRA |
| Parámetros totales | 8B (modelo base Qwen3-8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye como pesos QLoRA; el repo ocupa 0.4 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador QLoRA sobre Qwen3-8B (librería `vox`); no se especifica safetensors/GGUF para el adaptador |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre el checkpoint de Qwen3-8B con revisión `b968826d9c46dd6066d109eabc6255188de91218`. Se trata, por tanto, de un fine-tuning de bajo rango sobre un transformer decoder-only denso de 8B parámetros, no de un modelo nuevo. El autor declara un pico de memoria de entrenamiento de 36 356 MiB (`peak_source`: run_summary), lo que sitúa el entrenamiento en el rango de una GPU de 40-48 GB o de una configuración multi-GPU con offloading.

La especialización se orienta a la sintaxis de Vox: el adaptador aprende a emitir construcciones como `fn ... to int`, `let mut`, `len(xs)`, `mutation ... to Result[str]` y `action`, corrigiendo errores de tipos y de parseo que comete el modelo base. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; la model card remite a un corpus verificado (`vox-mens-data-vox-lang`) y a una suite de evaluación (`vox-mens-eval-vox-lang-bench`) alojados en Hugging Face. Tampoco se documentan innovaciones de decodificación (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de código en Vox: funciones, mutaciones, acciones, control de flujo y manejo de errores con `Result`.
- Razonamiento en modo thinking: el adaptador conserva el modo de razonamiento del Qwen3 base, con evaluaciones declaradas en GSM8K, Math500 y un benchmark propio `vox_think`.
- Generación de texto en inglés: el modelo base Qwen3-8B mantiene sus capacidades generales de texto, aunque el adaptador está especializado en código.
- Corrección de errores de tipos y de parseo en código Vox generado por el modelo base.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo thinking sugiere capacidad de cadenas de razonamiento, pero no hay datos de evaluación de agentes.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Generación de código Vox en el editor: el adaptador puede autocompletar funciones y mutaciones en Vox con la sintaxis correcta (`fn ... to int`, `let mut`, `len(xs)`), reduciendo los errores de tipos que produce el modelo base en este lenguaje.
- Migración de código desde otros lenguajes a Vox: dado un fragmento en Python o similar, el modelo puede reescribirlo en Vox respetando las construcciones del lenguaje, útil en proyectos que adoptan vox-lang.
- Asistente de corrección en CI: integrado en un pipeline, el modelo puede revisar PRs de código Vox y señalar errores de parseo o de tipos antes de la compilación, aprovechando su entrenamiento específico en la sintaxis.
- Generación de tests unitarios en Vox: el modelo puede producir casos de prueba para funciones existentes, lo que encaja con su capacidad de generar código estructurado y con el benchmark de code generation del autor.
- Docencia y ejemplos de vox-lang: útil para generar snippets didácticos y ejemplos de referencia del lenguaje, dado que el adaptador corrige construcciones que el base no domina.
- Evaluación comparativa de fine-tuning: sirve como caso de estudio reproducible de QLoRA sobre Qwen3-8B, con benchmark propio de 52 ítems y métricas declaradas, para investigadores que estudien especialización en lenguajes de programación.
- Fallback en despliegues legacy: al estar marcado como "superseded", se puede mantener como respaldo en sistemas que ya consumen este adaptador y aún no han migrado a la línea Qwen3.5/Qwen3.8.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Generación de código Vox | Vox held-out bench (52 ítems) | pass@1 (qwen3_non_thinking_codegen_v1) | 0.2500 |
| Razonamiento (thinking) | gsm8k_think (128 ítems) | accuracy | 0.8906 |
| Razonamiento (thinking) | math500_think (128 ítems) | accuracy | 0.4766 |
| Razonamiento (thinking) | vox_think (128 ítems) | accuracy | 0.9375 |

El autor indica además que, de los 52 ítems del held-out bench, el adaptador corrige 8 y rompe 0 respecto al modelo base. No se han publicado en la información disponible resultados de MMLU, HumanEval estándar ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM de inferencia: no disponible para el adaptador; depende de la cuantización del modelo base Qwen3-8B (aproximadamente 16 GB en FP16, 8-10 GB en 8 bits y 5-6 GB en 4 bits, como referencia orientativa del base, no medida para este adaptador).
- Memoria de entrenamiento declarada: 36 356 MiB de pico, lo que requiere una GPU de 40-48 GB (A100 40GB, A6000, L40S) o configuración multi-GPU.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento; para inferencia, RTX 4090 (24 GB) o superior en FP16, o GPUs de 8-12 GB con cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, con cuantización, en RTX 3090/4090 y tarjetas de 12 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base cuantizado; el adaptador requiere cargarse sobre Qwen3-8B con PEFT o con la librería `vox`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox MENS Qwen3-8B (este) | 8B | No disponible | Código Vox (QLoRA) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible en la información | Propósito general | Apache 2.0 | Hugging Face |
| Vox Mens Qwen3.5/Qwen3.8 (línea sucesora) | 0.8B–27B | No disponible | Código Vox | No disponible | Hugging Face (vox-foundation) |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y especialización.

## Limitaciones y advertencias

- Modelo marcado como "superseded": el autor recomienda migrar a la línea Qwen3.5/Qwen3.8; este adaptador solo se mantiene por compatibilidad y fallback.
- Especialización estrecha: está entrenado para Vox y en inglés; su rendimiento en otros lenguajes de programación o en texto general no está evaluado y puede degradarse respecto al base.
- Métricas no verificadas: todos los resultados del model-index tienen `verified: false` y proceden del propio autor; el benchmark held-out es de solo 52 ítems, lo que limita la significación estadística.
- Riesgo de alucinación: como todo modelo generativo, puede producir APIs o construcciones de Vox inexistentes; conviene validar el código con el compilador de vox-lang.
- Idiomas: solo inglés declarado; no hay soporte documentado de castellano ni de otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3-8B y citar adecuadamente.
- Sin datos de contexto, cuantización ni latencia: la información disponible no permite dimensionar despliegues en producción con precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Índice Vox Mens: https://huggingface.co/vox-foundation/vox-mens-index
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Suite de evaluación: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Corpus de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Documentación de modelos Vox Mens: https://voxlang.org/reference/mens-models/
