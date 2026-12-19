# flintglass/PrismOPA-9B

## Resumen

PrismOPA-9B es un adaptador LoRA (PEFT) especializado en generación de políticas Rego v1 para Open Policy Agent (OPA), desarrollado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-9B. Su objetivo es resolver un problema muy concreto: los modelos generalistas, incluso de frontera, producen políticas Rego sintácticamente incorrectas o semánticamente inválidas con mucha frecuencia, lo que impide su uso en pipelines de policy-as-code sin revisión humana. PrismOPA-9B se entrena específicamente para emitir políticas que superan la validación oficial `opa check --strict` y se ejecutan correctamente contra cargas JSON reales.

El adaptador se distribuye como pesos PEFT en safetensors (0,2 GB de tamaño de repositorio), lo que implica que requiere cargar el modelo base Qwen3.5-9B (9B parámetros) junto con el LoRA. El corpus de entrenamiento es flintglass/PrismOPA-Hard-Corpus, con profesores 100% Apache-2.0 y evaluación mediante ejecución real con OPA v1.0.1. Su relevancia radica en que demuestra que un modelo de 9B con ajuste fino específico puede superar ampliamente a modelos de frontera zero-shot en una tarea de dominio estrecho y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | 9B (modelo base) + adaptador LoRA (tamaño del repo: 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el adaptador; existe versión GGUF separada (flintglass/PrismOPA-9B-GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros. No se especifica en la información disponible el rango del LoRA, el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su nombre (flintglass/PrismOPA-Hard-Corpus) y de que los profesores son 100% Apache-2.0. El checkpoint se seleccionó únicamente sobre el conjunto de validación, y el conjunto de test (`hard_test`) contiene dominios de seguridad empresarial no vistos durante el entrenamiento.

La innovación técnica principal es el enfoque de "execution-verified": cada predicción se valida con `opa check --strict` y se ejecuta en vivo con `opa eval` contra 12 cargas JSON (4 visibles y 8 casos límite ocultos) a temperatura 0,0 y con 1-shot sin retroalimentación. El entrenamiento se orienta a producir políticas Rego v1 conformes a la especificación oficial de CNCF OPA v1.0.1, reduciendo además la longitud media de salida un 44,9% respecto al modelo base (de 393,9 a 217,2 tokens).

## Capacidades

- Generación de políticas Rego v1 para Open Policy Agent (OPA), conformes a la especificación CNCF OPA v1.0.1.
- Validación sintáctica estricta: las salidas superan `opa check --strict` en el 97,60% de los casos del benchmark.
- Ejecución correcta contra cargas JSON reales: 84,00% de Pass@1 en la evaluación "All-12" (4 visibles + 8 casos límite ocultos).
- Generalización a dominios de seguridad empresarial no vistos en entrenamiento (85,20% en los 8 casos límite ocultos).
- Reducción de verbosidad: menor número de tokens de salida que el modelo base, lo que abarata la inferencia.
- Capacidades heredadas del modelo base Qwen3.5-9B (razonamiento, generación de texto, código) aunque el ajuste está orientado a Rego.
- No se documenta soporte explícito de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación de políticas de control de acceso en Kubernetes: el modelo puede emitir políticas Rego para validar manifiestos y admisión de pods, integrándose en un pipeline de CI/CD que ejecute `opa check --strict` y `opa test` antes de aplicar las políticas al clúster.
- Revisión automática de pull requests de policy-as-code: dado un diff o una descripción de requisitos, el modelo propone la política Rego correspondiente, que se valida automáticamente con OPA antes de la revisión humana, reduciendo el tiempo de revisión.
- Migración de políticas desde versiones antiguas de Rego a Rego v1: el modelo puede reescribir políticas existentes para cumplir la sintaxis v1 y verificar su conformidad con `opa check --strict`.
- Generación de casos de prueba para políticas OPA: a partir de una política y una descripción de escenarios, el modelo puede producir cargas JSON de entrada y salidas esperadas para `opa test`, aprovechando su entrenamiento con ejecución verificada.
- Asistentes de seguridad para equipos de plataforma: un chatbot interno que, dada una pregunta sobre una regla de seguridad (por ejemplo, "ningún contenedor debe ejecutarse como root"), devuelve una política Rego lista para usar y validada.
- Cumplimiento normativo automatizado: traducción de requisitos de cumplimiento (controles de acceso, etiquetado obligatorio, restricciones de red) a políticas Rego ejecutables que se aplican en tiempo de admisión.
- Formación y documentación técnica: generación de ejemplos comentados de políticas Rego v1 para documentación interna o materiales de formación, con la ventaja de que las salidas son ejecutables y no meramente ilustrativas.

## Benchmarks y rendimiento

Evaluación oficial CNCF OPA v1.0.1 sobre `hard_test` (n = 500 políticas / 6.000 evaluaciones JSON en vivo), temperatura 0,0, 1-shot sin retroalimentación:

| Modelo | All-12 Pass@1 | Strict Rego v1 | Visible 4/4 | Hidden 8/8 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismOPA-9B (9B) | 84,00% | 97,60% | 94,80% | 85,20% | 217,2 |
| Qwen/Qwen3.5-9B (base) | 2,60% | 4,20% | 2,80% | 3,00% | 393,9 |
| Gemma-4-31B-IT (zero-shot) | 50,60% | 58,80% | 56,80% | 50,80% | 388,2 |
| DeepSeek-V3.2 (zero-shot) | 34,60% | 47,20% | 41,60% | 35,80% | 240,4 |
| Qwen3.8-27B (zero-shot) | 15,20% | 18,80% | 16,20% | 15,20% | 253,1 |
| Qwen3.6-35B-A3B (zero-shot) | 14,40% | 35,80% | 20,60% | 14,80% | 380,1 |
| GPT-OSS-120B (zero-shot) | 1,40% | 2,80% | 1,80% | 1,60% | 438,0 |

El ajuste LoRA eleva el Pass@1 de ejecución del 2,60% al 84,00% (+81,40 puntos) y la conformidad estricta de Rego v1 del 4,20% al 97,60%, superando a todos los modelos de frontera evaluados en zero-shot, incluido Gemma-4-31B-IT (50,60%) y GPT-OSS-120B (1,40%).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,2 GB; el modelo base Qwen3.5-9B en FP16 requiere aproximadamente 18 GB de VRAM, en 8 bits unos 9-10 GB y en 4 bits unos 5-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 o GPUs con 12-16 GB para cuantización en 8 bits; GPUs consumer con 8 GB para cuantización 4 bits vía GGUF.
- Cabe en GPU consumer: sí, mediante la versión GGUF (flintglass/PrismOPA-9B-GGUF) en GPUs con 8 GB o más en cuantización Q4.
- Opciones de despliegue: vLLM o TGI para el adaptador PEFT con el modelo base; llama.cpp, Ollama y LM Studio para la versión GGUF; también es posible cargar el LoRA con la librería PEFT de Hugging Face.
- Latencia y throughput estimados: no disponible en la información proporcionada. El modelo reduce el número de tokens de salida un 44,9% respecto al base, lo que reduce proporcionalmente el coste de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-12 Pass@1 | Strict Rego v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismOPA-9B | 9B + LoRA | no disponible | 84,00% | 97,60% | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 2,60% | 4,20% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 50,60% | 58,80% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 34,60% | 47,20% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 1,40% | 2,80% | no disponible | no disponible |

La comparativa se limita a los datos publicados por el autor en la model card; no se dispone de información independiente sobre los modelos de frontera evaluados en zero-shot ni sobre especialistas alternativos en Rego.

## Limitaciones y advertencias

- Sesgo de distribución sintética: aunque `hard_test` emplea dominios no vistos y cargas adversarias ocultas, las tareas comparten el formato de prompt de PrismOPA-Hard-Corpus; el autor recomienda validar sobre bundles OPA propios antes de desplegar en producción.
- Riesgo de alucinación: el 15,80% de las evaluaciones All-12 fallan y el 2,40% de las políticas no superan `opa check --strict`; toda salida debe pasar por validación automática con OPA antes de aplicarse.
- Idioma: el modelo está entrenado y etiquetado únicamente en inglés; no hay garantía de rendimiento en otros idiomas.
- Contexto: no se documenta la longitud de contexto soportada, lo que limita la planificación de casos con políticas muy extensas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado antes de un despliegue comercial.
- Dependencia del modelo base: el adaptador no es autónomo; requiere cargar Qwen/Qwen3.5-9B, lo que implica los requisitos de hardware y las limitaciones del modelo base.
- Popularidad y soporte: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Especialización estrecha: el ajuste está orientado exclusivamente a Rego v1; no debe esperarse buen rendimiento en otras tareas de código o razonamiento general más allá de lo que herede del base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/flintglass/PrismOPA-9B
- Versión GGUF: https://huggingface.co/flintglass/PrismOPA-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Open Policy Agent (proyecto CNCF): https://www.openpolicyagent.org/
