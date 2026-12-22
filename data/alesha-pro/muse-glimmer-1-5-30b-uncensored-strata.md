# alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Strata es un paquete de despliegue publicado por el usuario alesha-pro que reúne, sin modificar los pesos, el modelo base Muse-Glimmer 1.5 30B en formato INT4 empaquetado de Meta Superintelligence Labs, el drafter DFlash-2 también en INT4 y un vector de dirección de rechazo de 1,36 MB que se aplica en tiempo de ejecución para eliminar las negativas del modelo. El repositorio no entrena ni afina pesos: reorganiza dos repositorios oficiales de Meta (`packed-int4/` y `packed-int4-assistant/`) y añade el vector GGUF junto con un motor CUDA propio (`sm_86`) pensado para GPUs Ampere de consumo como la RTX 3090.

La relevancia del paquete es de ingeniería de despliegue: permite ejecutar un modelo de 30B cuantizado en INT4 con decodificación especulativa (DFlash-2) sobre una o varias RTX 3090 sin NVLink, con paralelismo tensorial sobre PCIe peer-to-peer y una proyección opcional de rechazo activable o desactivable mediante el flag `--cvec`. El autor reporta 317,5 tokens/s en una 3090 y 541,3 tokens/s en cuatro 3090, con 0/64 rechazos en Harmful-Val y una divergencia KL de 0,016 frente al modelo de Meta.

El modelo es multimodal (el shard de pesos incluye codificador de visión y el repositorio contiene `processor_config.json`), está bajo licencia Apache 2.0 y se distribuye en safetensors para el motor Strata y en GGUF para el vector de control. La información disponible no detalla la longitud de contexto, los idiomas soportados ni el número exacto de parámetros activos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cuantización INT4 empaquetada (QAT) y decodificación especulativa mediante drafter DFlash-2 |
| Parámetros totales | 30B (según nomenclatura del modelo base; recuento no verificado en la información disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 empaquetado (QAT) para target y drafter; vector de control en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional de Meta) |
| Formato de pesos | safetensors (target en 4 shards de 16,02 GB y drafter de 1,75 GB); GGUF para el vector de dirección de rechazo |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer 1.5 30B de Meta Superintelligence Labs, entrenado con cuantización consciente de cuantización (QAT) para producir pesos INT4 empaquetados que se cargan directamente en el motor sin descompresión previa. El paquete incluye un segundo modelo, el drafter DFlash-2 en INT4, que actúa como modelo asistente para decodificación especulativa: el target propone y el drafter verifica en paralelo, reduciendo el número de pasos autorregresivos. El motor Strata captura un grafo CUDA por ronda especulativa y reparte el trabajo entre 2 o 4 GPUs mediante paralelismo tensorial sobre PCIe peer-to-peer, sin requerir NVLink.

El componente "Uncensored" no proviene de un fine-tuning: es un vector de dirección de rechazo de 1,36 MB con 51 capas de dimensión 6656 en F32, almacenado como GGUF y aplicado en tiempo de ejecución mediante proyección sobre las activaciones (`--cvec`). Al ser una operación de inferencia y no un cambio de pesos, el efecto es reversible y los shards de Meta permanecen byte a byte idénticos a los originales, verificados con SHA-256. El autor reporta una divergencia KL de 0,016 respecto al modelo de Meta, lo que indica que la proyección altera poco la distribución de salida fuera de las respuestas de rechazo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva con decodificación especulativa acelerada por el drafter DFlash-2.
- Procesamiento multimodal: el repositorio incluye un shard de codificador de visión y `processor_config.json`, lo que indica soporte de entrada de imágenes.
- Razonamiento y generación de código y matemáticas: capacidades heredadas del modelo base de Meta, sin benchmarks publicados en la información disponible.
- Eliminación opcional de rechazos mediante vector de control activable en tiempo de ejecución (`--cvec`), con 0/64 rechazos reportados en Harmful-Val.
- Ejecución en paralelo tensorial sobre 2 o 4 GPUs Ampere sin NVLink.
- Compatibilidad con el ecosistema safetensors y GGUF para el vector de control.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: el vector de dirección de rechazo permite activar y desactivar el comportamiento de negativa en tiempo de ejecución, lo que facilita estudios controlados de cómo se distribuye la dirección de rechazo en las 51 capas sin reentrenar el modelo.
- Despliegue de 30B en hardware de consumo: con pesos INT4 empaquetados de 16 GB y un drafter de 1,75 GB, el modelo cabe en una RTX 3090 y escala a 4 GPUs por PCIe, lo que permite servir un modelo de 30B en estaciones de trabajo con GPUs usadas.
- Generación de texto de alta velocidad en producción: los 317,5 tokens/s en una 3090 y 541,3 tokens/s en cuatro 3090 permiten servir cargas interactivas con latencia baja sin recurrir a GPUs de centro de datos.
- Evaluación de cuantización QAT: al mantener los pesos oficiales de Meta intactos y verificados por SHA-256, el paquete sirve como referencia reproducible para medir el impacto de INT4 frente a FP16 en tareas de razonamiento y generación.
- Procesamiento de documentos con imágenes: el codificador de visión incluido permite tareas de descripción de imágenes o extracción de información de capturas y documentos escaneados, siempre que el motor exponga la ruta multimodal.
- Benchmarking de decodificación especulativa: la combinación target más drafter DFlash-2 y el grafo CUDA por ronda permiten medir el factor de aceleración de la especulación en distintos tamaños de lote y configuraciones de paralelismo.
- Experimentación con modelos sin filtros de rechazo: para casos de investigación en los que se necesita que el modelo responda a prompts que el modelo base rechazaría, el vector de control ofrece un mecanismo reversible y auditable.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Throughput, 1× RTX 3090 | 317,5 tok/s (324,3 con cvec) | Inferencia con decodificación especulativa DFlash-2 |
| Throughput, 4× RTX 3090 sin NVLink | 541,3 tok/s | Paralelismo tensorial sobre PCIe peer-to-peer |
| Harmful-Val | 0/64 rechazos | Con vector de control activado |
| Divergencia KL vs. Meta | 0,016 | Efecto del vector de control sobre la distribución de salida |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para los pesos INT4 del target más 1,75 GB del drafter, más overhead de activaciones y KV cache; el autor confirma que cabe en una RTX 3090 de 24 GB.
- GPUs recomendadas: RTX 3090 (Ampere, `sm_86`) como objetivo principal; el motor está compilado específicamente para `sm_86` con CUDA 13, por lo que no funciona en arquitecturas distintas sin recompilar.
- Escalado: 2 o 4 RTX 3090 mediante paralelismo tensorial sobre PCIe peer-to-peer, sin necesidad de NVLink.
- Despliegue: motor Strata (`alesha-pro/Strata`, rama `muse-glimmer15-sm86`), que carga directamente los safetensors empaquetados y aplica el vector GGUF con `--cvec`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 317,5 tokens/s en una 3090 y 541,3 tokens/s en cuatro 3090 según el autor.
- Requisitos de compilación: Linux x86-64, C++20 y CMake.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Strata | 30B | no disponible | INT4 empaquetado + vector F32 | Apache 2.0 | Hugging Face, motor Strata |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | INT4 empaquetado | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | no disponible | no disponible | INT4 empaquetado | Apache 2.0 | Hugging Face |
| alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction | no aplica (vector) | no aplica | F32 GGUF | Apache 2.0 | Hugging Face |

El paquete Strata se diferencia de los repositorios oficiales de Meta por incluir el vector de control y el motor CUDA optimizado para `sm_86`, mientras que los pesos son idénticos. No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El vector de dirección de rechazo elimina negativas del modelo; su uso puede producir respuestas a prompts dañinos o sensibles, por lo que requiere controles de contenido externos en producción.
- La licencia Apache 2.0 se acompaña de un `USAGE_POLICY.md` de Meta cuyo contenido no se detalla en la información disponible; conviene revisarlo antes de uso comercial.
- El motor Strata está compilado para `sm_86` (RTX 3090 y GPUs Ampere equivalentes) con CUDA 13; no hay soporte documentado para Hopper, Ada o GPUs de generaciones anteriores.
- El paralelismo tensorial funciona sobre PCIe peer-to-peer sin NVLink, lo que limita el escalado frente a configuraciones con interconexión dedicada.
- No se documentan la longitud de contexto, los idiomas soportados ni el número de parámetros activos, lo que dificulta evaluar el modelo para tareas de contexto largo o multilingües.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay benchmarks de calidad publicados que permitan cuantificarlo.
- El recuento de parámetros de 30B proviene de la nomenclatura del modelo base y no está verificado en la información disponible.
- La cuantización INT4 puede degradar tareas de razonamiento matemático y código frente a precisión completa, aunque el entrenamiento QAT de Meta está diseñado para mitigarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Vector de dirección de rechazo: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction
- Motor Strata (rama `muse-glimmer15-sm86`): https://github.com/alesha-pro/Strata/tree/muse-glimmer15-sm86
- Motor Strata original: https://github.com/d0rc/Strata
