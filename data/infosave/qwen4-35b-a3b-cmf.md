# infosave/Qwen4-35B-A3B-cmf

## Resumen

Qwen4-35B-A3B-cmf es una distribucion cuantizada del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. El repositorio lo mantiene el usuario infosave y empaqueta el modelo de texto como tres ficheros CMF independientes (q2tp, q4tp y q8_2f), cada uno acompanado de un pequeno fichero `.mtp.cmf` con la cabeza de prediccion multi-token, para su uso en `cortiq`, un motor de inferencia escrito en Rust sin Python ni frameworks de aprendizaje automatico.

La relevancia de esta distribucion es practica: proporciona copias listas para ejecutar en CUDA, Vulkan, DX12 y Metal con distintos niveles de compresion, permitiendo desplegar un MoE de 35B en GPU de consumo (RTX 3060 de 12 GB, L4 de 24 GB), en Mac con Metal e incluso en movil con 8 GB de RAM, manteniendo el headroom necesario mediante volcado de expertos a memoria del sistema. El modelo base anade a los parametros del MoE una tabla de embeddings de n-gramas de 20.500 millones de parametros y una cabeza de borrador para decodificacion especulativa.

El repositorio tiene 116,7 GB, licencia Apache 2.0, pipeline de generacion de texto y soporte declarado para ingles, ruso y chino. La ultima actualizacion es del 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) sobre arquitectura Qwen4, con tabla de embeddings de n-gramas y cabeza de prediccion multi-token (MTP) |
| Parametros totales | 35B en el MoE; 20,5B adicionales en la tabla de embeddings de n-gramas |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible de forma explicita; se han medido prompts de hasta 27.200 tokens y lectura de 16.700 tokens |
| Tipos de cuantizacion | q2tp, q4tp, q8_2f (formato CMF); existe ademas un fichero NVFP4 en repositorio separado |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (tres ficheros independientes) y `.mtp.cmf` para la cabeza de borrador; SHA-256 publicado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 en configuracion MoE: 35.000 millones de parametros totales con unos 3.000 millones activos por token, a los que se suman una tabla de embeddings de n-gramas de 20.500 millones de parametros y una cabeza de prediccion multi-token que actua como borrador para decodificacion especulativa. El chat template expone cuatro niveles de razonamiento configurables: `xhigh`, `high` (por defecto), `low` y `off`, seleccionables en `cortiq` mediante `--no-think` o `--reasoning-effort LEVEL`.

La distribucion CMF no reentrena el modelo: cuantiza los pesos bf16 originales a tres precisiones distintas. La fidelidad medida frente a un forward independiente en PyTorch f32 sobre los pesos bf16 originales es de KL medio 0,04-0,06 para q8_2f, 0,09-0,13 para q4tp y 0,43-0,74 para q2tp, con resultados equivalentes en CUDA, Vulkan y Metal. La cabeza MTP, cuando se coloca junto al modelo, borra tres tokens por paso en decodificacion greedy; sin ella el modelo funciona igualmente sin especulacion. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en tareas de codigo, prosa, conversacion y JSON.
- Razonamiento configurable en cuatro niveles (`xhigh`, `high`, `low`, `off`) mediante el chat template de Qwen4.
- Decodificacion especulativa con cabeza MTP propia (tres tokens por paso) o con el drafter externo DFlash 2.
- Ejecucion en multiples backends: CUDA, Vulkan, DX12 y Metal (wgpu).
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`) con dashboard web en el mismo puerto, consumible desde cualquier cliente OpenAI.
- Soporte multilingue declarado para ingles, ruso y chino.
- No se documenta soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con q4tp en una RTX 3060 de 12 GB se obtienen 79-152 tok/s y lectura de prompts de 7.349 tokens a 1.973 tok/s, adecuado para autocompletado y generacion de funciones sin depender de la nube.
- Servicio de generacion en produccion sobre GPU de gama media: con q2tp en una NVIDIA L4 de 24 GB (15,6 GB ocupados, 80-119 tok/s) se puede exponer un endpoint OpenAI-compatible con `cortiq serve` y atender cargas de escritura y codigo.
- Procesado de documentos largos: la lectura medida de 27.200 tokens en 6,1 s sobre 2x Tesla V100 hace viable resumir o analizar expedientes extensos con un prellenado rapido.
- Despliegue en portatiles macOS: q2tp funciona por Metal en un MacBook Air M4 de 24 GB a 8-10 tok/s sin ventilador, util para pruebas offline y edicion asistida.
- Inferencia en movil y entornos con memoria limitada: q2tp (26 GB de ficheros, con expertos en RAM del sistema) responde a 2,9 tok/s en iPhone 16 y 2 tok/s en Snapdragon 778G con 8 GB, util para demos y asistentes ligeros sin conexion.
- Generacion de JSON y respuestas estructuradas: las mediciones de 290 tok/s en JSON con q8_2f sobre 2x V100 indican idoneidad para extraccion de datos y relleno de formularios.
- Tuberias de investigacion reproducibles en Rust: el motor sin Python ni framework ML simplifica contenedores y auditoria de dependencias en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican mediciones de inferencia:

| Escenario | Backend / GPU | Fichero | Decodificacion | Prellenado |
|---|---|---|---|---|
| L4 24 GB | CUDA | q2tp | 80-119 tok/s | 5.288 tokens en 2,6 s |
| L4 24 GB | CUDA | q4tp | 80-112 tok/s (Qwen3.6-35B-A3B q4tp: 72-88 tok/s) | prompt de 5.288 en 3,7 s (Qwen3.6) |
| RTX PRO 6000 Blackwell 96 GB | CUDA | q4tp | 285-717 tok/s (DFlash 2), 301-458 (cabeza propia) | 16.700 tokens a 17.100 tok/s |
| RTX PRO 6000 Blackwell 96 GB | CUDA | q8_2f | 483 tok/s | no disponible |
| L4 24 GB | Vulkan | q2tp | 61-84 tok/s | 5.288 tokens en 7,5 s |
| RTX 3060 12 GB | CUDA | q4tp | 79-152 tok/s | 7.349 tokens a 1.973 tok/s (mitad de expertos en RAM) |
| GPUs de 12 / 8 / 6 GB | CUDA | q2tp | 84-104 / 54-73 / 30-34 tok/s | no disponible |
| 4x Tesla V100 32 GB | CUDA | q8_2f | 141-176 tok/s (cabeza propia), hasta 270 (DFlash 2) | 16K tokens a 5.700-5.800 tok/s |
| 2x Tesla V100 | CUDA | q8_2f | 190 tok/s a temp 0,7 (codigo 260, JSON 290, prosa 153) | 27.200 tokens en 6,1 s |
| MacBook Air M4 24 GB | Metal | q2tp | 8-10 tok/s | no disponible |
| iPhone 16 / Snapdragon 778G | movil | q2tp | 2,9 / 2 tok/s | no disponible |

Precision: KL medio frente a PyTorch f32 sobre bf16 original de 0,04-0,06 (q8_2f), 0,09-0,13 (q4tp) y 0,43-0,74 (q2tp).

## Requisitos de hardware

- q2tp: 15,6 GB en L4 24 GB; rinde en 12 GB (84-104 tok/s), 8 GB (54-73) y 6 GB (30-34) con expertos en RAM; en Vulkan, 45-49 tok/s en 12 GB y 23-27 en 8 GB.
- q4tp: funciona en RTX 3060 de 12 GB con mitad de expertos en RAM; en RTX PRO 6000 Blackwell 96 GB alcanza los maximos medidos.
- q8_2f: orientado a servidor; probado en 2x y 4x Tesla V100 32 GB, y en RTX PRO 6000.
- Requiere cortiq 0.9.29 o superior; 0.9.75+ en RTX 30/40, A100 y L4 con CUDA; 0.9.74+ para las cifras de RTX PRO 6000 y V100.
- Despliegue: `cortiq run` o `cortiq serve` (API OpenAI-compatible), compilado con `cargo install cortiq-cli --features cuda` o sin CUDA para Vulkan/DX12/Metal. Tamanos de repo de 116,7 GB en total, ocupacion en disco elevada para q8_2f; no hay despliegue documentado en vLLM, llama.cpp, Ollama ni TGI.
- Ancho de banda y latencia: dependen del backend; el prellenado escala hasta 17.100 tok/s en RTX PRO 6000 con 16.700 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-cmf (este) | 35B MoE / ~3B activos + 20,5B de n-gramas | Hasta 27.200 tokens probados | 80-119 tok/s q2tp en L4; 483 tok/s q8_2f en RTX PRO 6000 | Apache 2.0 | Hugging Face, motor cortiq |
| Qwen3.6-35B-A3B | 35B MoE | no disponible | 72-88 tok/s en q4tp sobre L4, 19,0 GB | no disponible | Hugging Face |
| Qwen4-35B-A3B-Blackwell-cmf (NVFP4) | 35B MoE | no disponible | 600 tok/s en RTX PRO 6000 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base bf16) | 35B MoE + 20,5B de n-gramas | no disponible | Referencia de precision | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las cuantizaciones agresivas degradan la fidelidad: q2tp tiene un KL medio de 0,43-0,74 frente al bf16 original, por lo que se recomienda para tareas tolerantes a error; q8_2f es la opcion mas fiel (KL 0,04-0,06).
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K); el rendimiento debe evaluarse por caso de uso.
- Solo se declaran los idiomas ingles, ruso y chino; el rendimiento en castellano o castellano de Espana no esta documentado.
- La tabla de embeddings de n-gramas anade 20,5B de parametros; el peso en disco (116,7 GB en el repositorio) requiere planificar almacenamiento y descarga.
- El servidor `cortiq serve` no documenta autenticacion de API (cualquier clave es aceptada), por lo que debe exponerse detras de un proxy con control de acceso.
- El esfuerzo `xhigh` puede aumentar la longitud de generacion y el coste en produccion; el modo `off` (`--no-think`) esta disponible para respuestas directas.
- El encuadre de tareas depende de cortiq 0.9.29+ (y versiones superiores segun GPU); versiones antiguas no reproducen las cifras publicadas ni cargan la cabeza MTP.
- La cabeza de borrador solo acelera decodificacion greedy; en muestreo con temperatura no se documenta su ganancia.
- Riesgo de alucinacion inherente a modelos generativos: no hay datos de evaluaciones de veracidad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Variante NVFP4 Blackwell: https://huggingface.co/infosave/Qwen4-35B-A3B-Blackwell-cmf
- Perfil del autor: https://huggingface.co/infosave
