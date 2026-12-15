# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M es una derivacion comunitaria no oficial del modelo multimodal Qwen/Qwen3.8-27B, publicada por GCSA-AiLab en formato GGUF con cuantizacion Q4_K_M. El modelo base es un vision-language de aproximadamente 26.900 millones de parametros (segun los metadatos del Hub), orientado a tareas de image-text-to-text, conversacion multilingue y despliegue en llama.cpp. La variante "Abliterated" incorpora ajustes experimentales sobre el comportamiento de rechazo, y la etiqueta MTP hace referencia a Multi-Token Prediction, pensado para decodificacion especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~27B en hardware de consumo mediante cuantizacion Q4_K_M (15,4 GiB de pesos, 15,9 GiB con el proyector de vision `mmproj`), algo que el modelo original en precision completa no permite. No obstante, se trata de un artefacto experimental sin descargas ni validacion publica, y el propio autor advierte de que la reduccion de rechazos no garantiza mejor precision ni capacidades intactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), segun tags y pipeline `image-text-to-text`; detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica precision publicada en este repo) |
| Idiomas soportados | Multilingue (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal + `mmproj` para vision + archivo MTP opcional en BF16) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen/Qwen3.8-27B en la documentacion proporcionada. Los tags indican que es un modelo multimodal de tipo vision-language con pipeline `image-text-to-text`, lo que implica un encoder de vision acoplado a un LLM base, con un proyector (`mmproj`) que traduce representaciones visuales al espacio del modelo de lenguaje. El repo incluye un archivo MTP (`mtp-Qwen3.8-27B-BF16.gguf`) para decodificacion especulativa, una tecnica de Multi-Token Prediction que predice varios tokens por paso para acelerar la inferencia cuando el runtime la soporta.

El proceso de "abliteration" aplicado por GCSA-AiLab consiste en modificaciones experimentales sobre los pesos para reducir el comportamiento de rechazo del modelo base. El autor no documenta el metodo exacto, el conjunto de datos de calibracion ni el impacto cuantificado sobre capacidades. Tampoco se proporcionan datos sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) mas alla de lo que pueda figurar en la model card del modelo base, que no se incluye en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`), siempre que se cargue el proyector `mmproj-Qwen3.8-27B-Q4_K_M.gguf` junto al modelo.
- Soporte multilingue (tag `multilingual`; idiomas concretos no disponibles).
- Decodificacion especulativa mediante MTP si el runtime lo soporta (archivo MTP separado, en BF16).
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en llama.cpp.
- Comportamiento de rechazo reducido respecto al modelo base (abliteration); el autor advierte de que esto no implica mayor precision.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni otras modalidades.

## Casos de uso

- Investigacion de comportamiento de modelos: el proposito declarado por el autor es la investigacion sobre comportamiento de modelos y evaluaciones autorizadas; el ajuste de abliteration permite estudiar como cambia la tasa de rechazo y si se degradan otras capacidades.
- Clasificacion y descripcion de imagenes en local: cargando el modelo y el `mmproj` en llama.cpp se puede generar texto descriptivo a partir de imagenes sin depender de APIs externas, util para prototipos de vision por computador.
- Asistente conversacional multilingue en estacion de trabajo: con 15,4 GiB de pesos en Q4_K_M cabe en GPUs de 24 GB (RTX 3090/4090) y permite conversaciones multilingues con contexto razonable, aunque la longitud de contexto no esta documentada.
- Evaluacion de decodificacion especulativa: el archivo MTP permite medir el speedup de Multi-Token Prediction frente a decodificacion autoregresiva estandar en entornos de investigacion.
- Experimentos de cuantizacion: comparar Q4_K_M frente al modelo base en BF16 para medir perdida de calidad en tareas de vision y texto.
- Despliegue experimental en pipelines de llama.cpp: integracion en aplicaciones de escritorio o servidores ligeros que ya usan llama.cpp y quieren anadir entrada de imagen sin cambiar de stack.
- Analisis de imagenes en entornos con requisitos de privacidad: al ejecutarse en local, las imagenes no salen de la infraestructura propia, adecuado para prototipos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~15,4 GiB para los pesos Q4_K_M; ~15,9 GiB si se anade el proyector de vision; hay que sumar la memoria de la cache KV, que depende del contexto configurado (no documentado).
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) o superiores; A100/H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas con Q4_K_M; en GPUs de 16 GB queda muy justo y puede requerir descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el autor menciona oMLX como backend de ejemplo sin garantizar compatibilidad. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; el MTP puede acelerar la decodificacion si el runtime lo soporta, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M | ~26,9B | no disponible | GGUF Q4_K_M | Apache-2.0 | Derivacion comunitaria con abliteration y MTP |
| Qwen/Qwen3.8-27B (base) | ~26,9B | no disponible | safetensors (original) | Apache-2.0 | Modelo oficial sin abliteration ni cuantizacion GGUF |
| Alternativas de ~27B en GGUF | no disponible | no disponible | GGUF | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparativa detallada con otros modelos de la misma categoria no esta disponible en la documentacion proporcionada.

## Limitaciones y advertencias

- Derivacion no oficial: no es un lanzamiento del proveedor del modelo base; el autor lo publica para investigacion y evaluacion autorizada.
- Abliteration experimental: altera los mecanismos de rechazo del modelo base y puede degradar salvaguardas; el autor advierte de que la reduccion de rechazos no implica mejor precision ni capacidades intactas.
- Riesgo de alucinacion: los outputs pueden ser inexactos, especialmente tras modificaciones de pesos no validadas.
- Sin validacion publica: 0 descargas y 0 likes en el Hub; no hay benchmarks ni evaluaciones independientes.
- Contexto e idiomas no documentados: no se especifica la longitud de contexto efectiva ni la lista de idiomas soportados.
- Compatibilidad de runtime incierta: el autor indica que una descarga correcta no garantiza que el backend (oMLX u otro) pueda ejecutar el modelo; el MTP requiere soporte especifico del runtime.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar avisos de copyright y atribucion al redistribuir; las dependencias de inferencia tienen sus propias condiciones.
- Proyector de vision obligatorio para entrada de imagen: debe usarse el `mmproj` correspondiente a la precision Q4_K_M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Apache-2.0 del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/pt.md
- Repositorio padre con archivos MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF
- Archivo MTP BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/Q4_K_M/mtp-Qwen3.8-27B-BF16.gguf
- README original de la guia: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/README.md
