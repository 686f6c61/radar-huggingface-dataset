# brbrainerd/vox-mens-qwen3.5-2b

## Resumen

Vox Mens 2B es un modelo de generación de texto especializado en el lenguaje de programación Vox (`.vox`), desarrollado por el autor `brbrainerd` sobre el modelo base Qwen/Qwen3.5-2B. El modelo se ha ajustado mediante QLoRA y RS LoRA para generar funciones, tablas de base de datos y tests unitarios en Vox, un lenguaje orientado a código que el autor usa en su ecosistema (`vox-lang`). Resuelve un problema concreto: los modelos generalistas tienden a arrastrar sintaxis de Rust o TypeScript al escribir Vox, por lo que el ajuste directo sobre programas `.vox` verificados por compilador ancla la sintaxis correcta.

La ficha pública declara 446 descargas, 0 likes y una licencia Apache 2.0, con un tamaño de repositorio de 11,8 GB. El autor publica resultados en un banco de pruebas privado de 52 elementos: el pass@1 en generación de código Vox sin modo razonamiento alcanza el 75,0% (39/52) frente al 0,0% (0/52) del modelo base en el mismo test. Además, hay comprobaciones de regresión en modo razonamiento sobre GSM8K, MATH-500 y un conjunto propio de Vox.

El modelo está etiquetado en Hugging Face con `transformers`, `safetensors`, `vllm`, `candle`, `qlora` y `rslora`, lo que indica compatibilidad con los principales motores de inferencia. Su relevancia actual radica en ser un modelo pequeño (2B parámetros) que puede ejecutarse en portátiles y entornos locales con Ollama o vLLM mientras ofrece un ajuste específico de dominio poco común en modelos de código abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen 3.5 (transformer con gated delta networks, segun etiquetas del autor) |
| Parametros totales | 2B (segun el nombre del modelo; dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT + pesos base Qwen3.5-2B) |

Nota: el autor indica que los pesos son un checkpoint independiente con PEFT, pero el modelo base sigue siendo Qwen/Qwen3.5-2B. El campo de tamaño del repositorio (11,8 GB) es administrativo y no debe interpretarse como tamaño de inferencia.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2B parámetros que la ficha etiqueta con soporte para gated delta networks (un híbrido entre atención lineal y atención estándar). Sobre esta base se ha aplicado un ajuste supervisado con QLoRA y RS LoRA, según las etiquetas de la ficha, orientado a la generación de código en lenguaje Vox. El autor indica que enseñar al modelo directamente con programas `.vox` comprobados por el compilador mantiene la sintaxis "anclada" en lugar de reutilizar hábitos de Rust o TypeScript.

La model card menciona que el proceso de generación de código desactiva el modo de razonamiento (el autor indica el parámetro `enable_thinking=False` para el 2B) para devolver código fuente `.vox` limpio de forma inmediata, dejando las etiquetas think para preguntas de planificación. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset (salvo los datasets `vox-foundation/vox-mens-eval-vox-lang-bench` y `vox-foundation/vox-mens-data-vox-lang`), ni si hubo RLHF o DPO. El pico de memoria QLoRA medido durante el entrenamiento fue de 22 537 MiB, según `run_summary`.

## Capacidades

- Generación de código en el lenguaje Vox (`.vox`): funciones, tablas de base de datos, tests unitarios y componentes de interfaz, con una sintaxis anclada al compilador del lenguaje.
- Modo de razonamiento adicional: etiquetas think disponibles para preguntas de planificación y comprobaciones de razonamiento, según regresiones declaradas sobre GSM8K, MATH-500 y un banco propio.
- Generación conversacional y de texto general, heredada de la base Qwen3.5-2B.
- Compatibilidad con el ecosistema `transformers`, `vllm`, `candle` y Ollama para despliegue local.
- Integración con Inference Providers de Hugging Face mediante API compatible con OpenAI (endpoints `:auto` y `:featherless-ai`).
- Capacidad multilingüe limitada al inglés (la ficha declara solo `en`).
- No se han documentado capacidades de visión, audio o tool calling en la información disponible.

## Casos de uso

- Generación de funciones Vox en el editor: el modelo devuelve código `.vox` sintácticamente válido con una pasada, adecuado para autocompletado o generación de esqueletos de funciones en entornos de desarrollo locales.
- Creación de tests unitarios: el autor muestra ejemplos con anotaciones `@test`, por lo que el modelo puede generar pruebas focalizadas a partir de la firma de una función o de una descripción.
- Modelado de tablas y consultas: la model card menciona tablas de base de datos; el modelo puede proponer definiciones de tabla y consultas en el dominio del lenguaje Vox para proyectos de backend pequeño.
- Asistencia en portátiles con memoria limitada: con 2B parámetros y despliegue vía Ollama o vLLM, el modelo deja sitio a navegador y compilador locales, lo que lo hace útil para desarrolladores con hardware modesto.
- Integración en pipeline CI de verificación de sintaxis: al emplear modelos con QLoRA y salidas `.vox`, se puede usar como generador candidato en tests automáticos antes de pasar el compilador.
- Servicio de API compatible con OpenAI: mediante Inference Providers de Hugging Face o un servidor vLLM local, el modelo puede sustituir a un endpoint de chat en aplicaciones internas orientadas a código Vox.
- Aprendizaje del lenguaje y demos: el playground público de Vox (`vox-foundation/vox-mens-playground`) permite probar prompts y ver resultados sin infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor (métricas no verificadas por la plataforma):

| Tarea | Conjunto | Métrica | Valor |
|---|---|---|---|
| Generación de código Vox | Vox held-out bench (52 elementos) | pass@1 (`qwen3_non_thinking_codegen_v1`) | 0,75 (39/52) |
| Regresión de razonamiento (thinking) | `gsm8k_think` (128 elementos) | accuracy | 0,5391 |
| Regresión de razonamiento (thinking) | `math500_think` (128 elementos) | accuracy | 0,3359 |
| Regresión de razonamiento (thinking) | `vox_think` (128 elementos) | accuracy | 0,4062 |

El autor declara que el modelo base pasa de 0/52 (0,0%) a 39/52 (75,0%) en el banco de pruebas held-out de código Vox. No hay comparativa pública con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 2B parámetros, la inferencia en bf16/fp16 suele situarse en torno a 4-6 GB, y en cuantización de 4 bits (no documentada por el autor) en el rango de 2-3 GB. No se han publicado cifras de VRAM de inferencia en la información disponible.
- GPU recomendadas: tarjetas con 8 GB o más (RTX 3060/4060, RTX 4090, A10, A100, H100) cubren la inferencia con holgura.
- Cabe en GPU de consumo: sí, siempre que se disponga de 8 GB o más; con cuantización de 4 bits podría ejecutarse en tarjetas de 4-6 GB (no probado por el autor).
- Opciones de despliegue: vLLM (`vllm serve`), Ollama (`ollama run hf.co/vox-foundation/vox-mens-qwen3.5-2b`), Hugging Face Inference Providers (endpoints `:auto` y `:featherless-ai`), Candle y la CLI nativa del lenguaje Vox.
- Latencia y throughput: no disponibles. El autor solo publica el pico de memoria de entrenamiento con QLoRA (22 537 MiB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 2B | 2B | no disponible | pass@1 Vox 75,0% (39/52); GSM8K think 53,91% | Apache 2.0 | Hugging Face, Ollama, vLLM |
| Qwen3.5-2B (base) | 2B | no disponible | 0/52 (0,0%) en el banco Vox del autor | apache-2.0 (presumible, no confirmado en la informacion) | Hugging Face |
| Vox Mens 0.8B | 0,8B | no disponible | no disponible | no disponible | mencionado por el autor |
| Vox Mens 4B / 9B | 4B / 9B | no disponible | no disponible | no disponible | mencionado por el autor |

La comparativa con modelos de código generalistas (por ejemplo, familias Code Llama, Qwen2.5-Coder o DeepSeek-Coder) no está disponible en la información proporcionada, y tampoco hay datos públicos del autor para los tamaños 0.8B, 4B y 9B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La ficha solo declara inglés como idioma, por lo que el comportamiento en castellano no está verificado.
- Riesgo de alucinación: el modelo puede generar código Vox sintácticamente plausible pero incorrecto; el autor propone un "self-fix arch" y una pasada automática de reparación, pero no hay datos de fiabilidad más allá del 75% de pass@1 en 52 elementos.
- Contexto limitado: la longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no detalla condiciones sobre el modelo base Qwen3.5-2B (conviene revisar la licencia del base antes de producción).
- Caveats de producción: los benchmarks declarados tienen `verified: false`; el banco held-out es pequeño (52 elementos) y los slices de razonamiento (128 elementos cada uno) no equivalen a evaluaciones oficiales. La cifra de descargas (446) y la ausencia de likes indican un modelo poco validado por la comunidad.
- El modelo es un fine-tune con PEFT, por lo que el despliegue requiere cargar el base Qwen3.5-2B; la model card indica que también se ofrece como checkpoint independiente, pero la información disponible no detalla ese procedimiento.
- No está documentado el soporte de tool calling ni de agentes, pese a las etiquetas `conversational` y `code`.

## Enlaces

- Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3.5-2b
- Documentación de modelos Mens en voxlang.org: https://voxlang.org/reference/mens-models/#state-legend
- Referencia de "hub and spoke" de Vox: https://voxlang.org/reference/mens-models/#hub-and-spoke
- Playground público (2B): https://huggingface.co/spaces/vox-foundation/vox-mens-playground?model=vox-foundation/vox-mens-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
