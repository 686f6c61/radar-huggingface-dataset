# brbrainerd/vox-mens-qwen3.5-4b

## Resumen

Vox Mens 4B es un ajuste fino supervisado del modelo base Qwen/Qwen3.5-4B, desarrollado por el autor brbrainerd bajo el paraguas de vox-foundation. Su propósito es especializar un modelo generalista de 4.205.751.296 parámetros en la generación y reparación de código en Vox (`.vox`), un lenguaje full-stack que compila a Rust y TypeScript y en el que un único fichero define tablas de base de datos, consultas y mutaciones de backend, componentes de interfaz web y flujos de trabajo. La motivación declarada es que los modelos generalistas tienden a alucinar sintaxis de Rust o TypeScript cuando se les pide Vox, lo que produce código que no compila.

El modelo se distribuye con licencia Apache 2.0, pesos en safetensors y adaptadores PEFT, y está pensado para ejecutarse en local en portátiles y equipos de sobremesa con GPU modesta (Windows, Linux o macOS) mediante Ollama, vLLM, Python o el comando `vox mens serve`, además de a través de Hugging Face Inference Providers. La model card lo presenta como el "modelo local de uso diario" dentro de una familia escalonada (2B, 4B, 9B, 27B) que comparte un esquema de hub-and-spoke: una base común de 4B intercambia adaptadores especialistas como `vox-lang` para ficheros `.vox` completos.

La relevancia actual del modelo es acotada pero clara: cubre un nicho de lenguaje propietario/de nicho con un ajuste fino verificado, reporta una mejora de pass@1 del 1,9 % al 80,8 % en su banco held-out de 52 ítems y conserva capacidad de razonamiento en modo thinking sobre recortes de GSM8K, MATH500 y un conjunto propio `vox_think`. No obstante, los resultados son declarados por el autor, no verificados de forma independiente, y el modelo solo declara soporte de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (etiqueta `qwen3_5_text`), con atención basada en gated delta networks según los tags del repositorio; ajuste fino con QLoRA y RS-LoRA |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card menciona despliegue vía Ollama y vLLM, pero no enumera formatos) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors + adaptadores PEFT; tag `candle`; repo de 17,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y se ajusta mediante QLoRA con RS-LoRA, según los tags del repositorio. La arquitectura subyacente es la de Qwen3.5, un transformer con atención basada en gated delta networks (los tags incluyen `gated-delta-networks`), lo que sugiere mecanismos de atención lineal o híbrida en lugar de atención cuadrática clásica, aunque la model card no detalla la configuración interna de capas ni cabezas. El resultado se empaqueta como safetensors standalone más adaptadores PEFT, y existe compatibilidad declarada con `transformers`, `text-generation-inference`, `vllm` y `candle`.

El entrenamiento se realizó sobre el dataset `vox-foundation/vox-mens-data-vox-lang`, compuesto por ejemplos verificados de `.vox`, y se evaluó contra `vox-foundation/vox-mens-eval-vox-lang-bench`. La model card indica que el modelo pasó un "release check" (tag `gate-passed`) y que el pico de memoria medido durante la ejecución QLoRA del 4B fue de 42.708 MiB. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. El ajuste parece orientado a preservar el modo thinking del modelo base, ya que se reportan comprobaciones de regresión de razonamiento en modo thinking.

## Capacidades

- Generación de código en Vox (`.vox`): tablas de base de datos, consultas y mutaciones de backend, componentes de UI reactivos y flujos de trabajo en un único fichero.
- Reparación de código Vox existente que no compila.
- Razonamiento en modo thinking, con comprobaciones de regresión sobre GSM8K, MATH500 y un conjunto propio `vox_think`.
- Generación de código en modo no-thinking (el benchmark de codegen usa `qwen3_non_thinking_codegen_v1`).
- Conversación multi-turno (tags `conversational` y `text-generation`).
- Tool calling y enrutamiento de herramientas a través de quality gates, según la descripción del esquema hub-and-spoke de la familia.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: adaptadores especialistas intercambiables sobre una base compartida (esquema hub-and-spoke); no se declara visión ni audio.

## Casos de uso

- Generación de ficheros `.vox` completos en local: el modelo produce un único fichero con tablas, consultas, mutaciones y vistas, lo que encaja con el modelo de programación de Vox y evita que el desarrollador tenga que separar capas manualmente.
- Reparación de código Vox que no compila: dado un fragmento `.vox` con errores de sintaxis o de tipos, el modelo puede reescribirlo siguiendo los ejemplos verificados del dataset de entrenamiento, reduciendo la dependencia de APIs en la nube.
- Asistente de desarrollo en portátil: al ser un modelo de 4B con adaptadores PEFT y soporte de Ollama, puede ejecutarse en equipos con GPU modesta o memoria de sistema suficiente, ofreciendo tiempos de respuesta rápidos sin coste por prompt.
- Integración en pipelines de CI/CD para Vox: el modelo puede invocarse vía vLLM o TGI para validar y corregir automáticamente fragmentos `.vox` antes de compilar a Rust y TypeScript.
- Enrutamiento de tool calling en agentes: la arquitectura hub-and-spoke descrita permite usar el 4B como orquestador que decide qué adaptador o herramienta invocar, con quality gates para validar la salida.
- Docencia y prototipado de Vox: al estar especializado en un lenguaje poco representado en los corpus generalistas, sirve para generar ejemplos didácticos y andamiaje de proyectos en Vox sin que el alumno tenga que corregir sintaxis inventada.
- Evaluación comparativa de ajustes finos: el modelo y sus bancos (`vox-mens-heldout-bench`, `vox_think`) permiten reproducir la comparación entre el modelo base y el ajustado, útil para investigar metodologías QLoRA/RS-LoRA.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Generación de código Vox | Vox held-out bench (52 ítems) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,8077 (80,8 %) |
| Comprobación de regresión de razonamiento (thinking) | gsm8k_think (recorte de 128 ítems) | accuracy | 0,8125 (81,25 %) |
| Comprobación de regresión de razonamiento (thinking) | math500_think (recorte de 128 ítems) | accuracy | 0,5234 (52,34 %) |
| Comprobación de regresión de razonamiento (thinking) | vox_think (recorte de 128 ítems) | accuracy | 0,6719 (67,19 %) |

La model card reporta además que el modelo base obtenía 1/52 (1,9 %) en el mismo banco held-out antes del ajuste, frente a 42/52 (80,8 %) tras el ajuste. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU o HumanEval, ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.205.751.296 parámetros, en fp16 serían necesarios aproximadamente 8,4 GB solo para pesos, y en cuantizaciones de 8 o 4 bits, del orden de 4,2 o 2,1 GB respectivamente (estimación orientativa, no confirmada por el autor).
- Memoria de entrenamiento declarada: pico de 42.708 MiB durante la ejecución QLoRA del 4B (`run_summary`).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría esperar GPUs de consumo como RTX 4090 o RTX 3090 en fp16, y GPUs profesionales A100/H100 para despliegues concurrentes.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en GPUs con 8-12 GB o más según cuantización, aunque el autor no publica una tabla de requisitos.
- Opciones de despliegue: Ollama, vLLM, Python, `vox mens serve`, Hugging Face Inference Providers, y compatibilidad declarada con `transformers`, `text-generation-inference` y `candle`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 4B (este modelo) | 4.205.751.296 | no disponible | Código Vox (`.vox`) | apache-2.0 | Hugging Face, Ollama, vLLM, HF Inference Providers |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Generalista, multilingüe | no disponible en la información | Hugging Face |
| Alternativas de 4B para código generalista | no disponible | no disponible | Código en lenguajes mainstream | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos con otros modelos de la misma categoría; la única comparación publicada es frente al modelo base Qwen3.5-4B en el banco held-out propio (1,9 % frente a 80,8 % de pass@1).

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y marcados como `verified: false`; no han sido validados de forma independiente.
- El modelo solo declara soporte de inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Es un ajuste fino estrecho sobre Vox: fuera de ese lenguaje su comportamiento puede degradarse respecto al modelo base, y las comprobaciones de regresión en MATH500 (52,34 %) sugieren cierta pérdida de rendimiento en matemáticas complejas.
- Riesgo de alucinación de sintaxis: aunque el ajuste reduce la invención de Rust o TypeScript, no la elimina; conviene validar la salida compilando el `.vox` generado.
- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni filtrado de datos, lo que dificulta evaluar riesgos de sesgo.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados, lo que limita la planificación de despliegues en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene revisar antes de un despliegue comercial.
- El repositorio tiene 279 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación de Vox: https://voxlang.org
- Referencia de modelos Mens (estado y esquema hub-and-spoke): https://voxlang.org/reference/mens-models/
- Playground del modelo: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Dataset de evaluación: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
