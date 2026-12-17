# johnlockejrr/Qwen3.8-27B-QSA-loom

## Resumen

Qwen3.8-27B-QSA-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario johnlockejrr para ejecutar el checkpoint GGUF `Qwen3.8-27B-QSA-Unsloth-UD-Q6_K.gguf` en GPUs AMD, en concreto en el Ryzen AI Max+ 395 "Strix Halo" con gráficos Radeon 8060S. No se trata de un modelo nuevo ni de un fine-tune propio: los pesos son los del GGUF de referencia `johnlockejrr/Qwen3.8-27B-QSA-GGUF`, que a su vez procede de `higa2515/Qwen3.8-27B-QSA-GGUF`, y el paquete aporta la configuración de servicio, los presets de memoria y las optimizaciones de decodificación para el runtime Loom.

El modelo subyacente pertenece a la familia Qwen3.8, con 27.000 millones de parámetros en una arquitectura densa con 16 capas QSA (atención dispersa opcional) y soporte declarado de visión y de decodificación especulativa mediante MTP (multi-token prediction) con profundidad 3. La longitud de contexto nativa es de 262.144 tokens, y el paquete está dimensionado para servir hasta esa cifra por petición en Strix Halo con un pool de memoria fijo de 54 GB.

Su relevancia es práctica: demuestra cómo ejecutar un modelo de 27B en cuantización UD-Q6_K sobre hardware AMD integrado con aceleración ROCm, con cifras medidas de aproximadamente 20,6 tokens/s en decodificación de contexto corto, 37,6 tokens/s agregados con 4 flujos y 579,5 tokens/s de prefill para un documento de 8.000 tokens. La licencia es MIT y el paquete se distribuye con la librería `loom`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 16 capas QSA (atención dispersa opcional, `qsa.enable_sparse`) |
| Parametros totales | 27.000 millones (según denominación del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | UD-Q6_K (Unsloth Dynamic Q6_K) en el GGUF empaquetado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como paquete Loom (`.loom` + `model.json`) |
| Pipeline | text-generation (etiquetas adicionales: vision, image-text-to-text) |
| Libreria | loom |
| Modelo base | johnlockejrr/Qwen3.8-27B-QSA-GGUF (upstream: higa2515/Qwen3.8-27B-QSA-GGUF) |
| Decodificacion especulativa | MTP con profundidad 3 dentro del GGUF |
| Descargas / likes | 625 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-11-25 / 2026-12-16 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27.000 millones de parámetros con 16 capas QSA, un mecanismo de atención dispersa que el paquete puede activar o desactivar. Por defecto, `loom-serve` sirve estas capas con "dense flash2" (`qsa.enable_sparse=0`), de modo que la atención se ejecuta de forma densa y el rendimiento iguala o supera la línea base densa. La ruta opcional `qsa.enable_sparse=1` ejecuta el flujo indexer → select → sparse attend, aunque según la model card las fases de pool y publish siguen condicionadas. El checkpoint GGUF incorpora además un cabezal MTP (multi-token prediction) con profundidad 3, que se usa como borrador para decodificación especulativa en el runtime Loom.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original pasó por RLHF o DPO; la model card del paquete Loom no documenta el proceso de entrenamiento del modelo Qwen3.8-27B-QSA, solo el empaquetado y la configuración de inferencia. El paquete se generó con el flujo de trabajo `loom-skills` sobre un Ryzen AI Max+ 395 y no modifica los pesos del GGUF de origen. Las innovaciones técnicas destacables del paquete son la gestión de un pool de memoria fijo (`--pool_backing=fixed`, 54 GB comprometidos de antemano), el ajuste `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y la integración del borrador MTP en el motor de servicio.

## Capacidades

- Generación de texto en un pipeline de `text-generation`, con plantilla de chat y control opcional de razonamiento mediante `enable_thinking` (etiquetas think del modelo).
- Procesamiento de imagen y texto (`image-text-to-text`, etiqueta `vision`), aunque la model card no detalla el codificador visual ni los formatos de imagen admitidos.
- Decodificación especulativa con MTP de profundidad 3, que acelera la generación en un solo flujo.
- Servicio concurrente con múltiples flujos (se midieron 4 flujos en paralelo con 37,6 tokens/s agregados).
- Contexto largo de hasta 262.144 tokens por petición en el preset de Strix Halo.
- Atención dispersa experimental mediante QSA (`qsa.enable_sparse=1`).
- API compatible con OpenAI (`/v1/chat/completions`) expuesta por `loom-serve`.
- No se documentan capacidades de tool calling, function calling, uso de agentes, matemáticas o código en la información disponible.

## Casos de uso

- Procesamiento de documentos extensos en local: con 262.144 tokens de contexto nativo, el modelo puede ingerir contratos, informes o expedientes completos en una sola petición, lo que evita trocear el texto y perder dependencias entre secciones.
- Asistente de análisis de imágenes en escritorio: las etiquetas de visión e image-text-to-text permiten describir capturas, diagramas o documentos escaneados directamente en un equipo con GPU AMD integrada, sin depender de servicios en la nube.
- Servicio de chat multiusuario en hardware de consumo: con 4 flujos concurrentes y 37,6 tokens/s agregados en un Ryzen AI Max+ 395, el paquete es adecuado para un pequeño grupo de usuarios o para un entorno de desarrollo compartido.
- Evaluación de cuantizaciones y motores de inferencia: el paquete incluye una tabla comparativa frente a llama.cpp ROCm con metodología explícita, por lo que sirve como banco de pruebas reproducible para medir decodificación, prefill y concurrencia en GPUs AMD.
- Resumen y extracción de información sobre corpus largos: el prefill de 579,5 tokens/s para documentos de 8.000 tokens permite procesar lotes de documentos en minutos en un solo equipo, útil para clasificación y resumen por lotes.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede integrar en clientes y frameworks existentes sin cambiar el código, apuntando la URL base a `127.0.0.1:8160`.
- Investigación sobre decodificación especulativa: el MTP de profundidad 3 integrado en el GGUF permite estudiar la tasa de aceptación de tokens borrador y su impacto en la latencia de decodificación en un solo flujo.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento medida en un AMD Ryzen AI Max+ 395 con Radeon 8060S (Pop!_OS 24.04, hrx-loom 0.3.0) frente a llama.cpp ROCm. Solo algunas celdas tienen valores; el resto figura como no medido.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decodificacion tok/s, prompt corto | No disponible | 20,6 | No disponible | No disponible | No disponible |
| Decodificacion tok/s, contexto 2k | No disponible | No disponible | No disponible | No disponible | No disponible |
| Decodificacion tok/s, contexto 32k | No disponible | No disponible | No disponible | No disponible | No disponible |
| Prefill tok/s, documento 1k | No disponible | No disponible | No disponible | No disponible | No disponible |
| Prefill tok/s, documento 2k | No disponible | No disponible | No disponible | No disponible | No disponible |
| Prefill tok/s, documento 8k | No disponible | 579,5 | No disponible | No disponible | No disponible |
| Prefill tok/s, documento 16k | No disponible | No disponible | No disponible | No disponible | No disponible |
| Prefill tok/s, documento 32k | No disponible | No disponible | No disponible | No disponible | No disponible |
| 4 flujos, decodificacion agregada tok/s | No disponible | 37,6 | No disponible | No disponible | No disponible |
| Decodificacion especulativa, tokens aceptados | No disponible | No disponible | No disponible | n/a | n/a |

Notas de metodología: la comparación usa el mismo GGUF, la misma máquina y sesión y las mismas peticiones; Loom se sirve con espera activa y MTP de profundidad 3 en las filas de un flujo, mientras que llama.cpp ROCm no usa borrador (no es la misma configuración en ambos motores). Los valores son la mediana de una sesión (mediana de 4 muestras para decodificación y prefill de 8k). La medición se realizó el 2026-11-26. No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/pool de memoria: el paquete está dimensionado para un pool fijo de 54 GB (`--memory_bytes=54000000000`), suficiente para servir hasta 262.144 tokens por petición en Strix Halo.
- GPU recomendada: AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo), la plataforma para la que se generó y midió el paquete.
- GPU de consumo: el paquete está orientado a APUs AMD con memoria unificada; no se documenta compatibilidad con GPUs NVIDIA ni con tarjetas AMD de escritorio, y la model card indica que los archivos del paquete son los mismos en cualquier GPU, pero las mediciones solo cubren Strix Halo.
- Despliegue: `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete y `loom-serve` para servirlo; se recomienda `--workers=8` y `--device='amdgpu://?completion_spin_ns=4294967295'`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este paquete (llama.cpp solo aparece como referencia comparativa).
- Latencia y throughput medidos en Strix Halo: 20,6 tokens/s de decodificación con prompt corto, 579,5 tokens/s de prefill para 8.000 tokens y 37,6 tokens/s agregados con 4 flujos.
- Almacenamiento: no se indica el tamaño exacto del paquete en disco; el GGUF de origen es una cuantización UD-Q6_K de un modelo de 27B.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar este paquete con alternativas de la misma categoría: no se publican resultados de benchmarks del modelo Qwen3.8-27B-QSA frente a otros modelos, ni se documentan parámetros, contexto o licencia de modelos comparables. La única comparación disponible es de motor de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo GGUF y la misma máquina, con los valores parciales recogidos en la sección de benchmarks.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-QSA-GGUF (checkpoint original) | 27B | 262.144 | No disponible | MIT (según este paquete) | Hugging Face |
| Otros modelos de 27B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El paquete es específico del runtime Loom (`library_name: loom`) y no es un GGUF directamente cargable en llama.cpp, Ollama o vLLM; requiere `hrx-loom` 0.3.0.
- Las mediciones de rendimiento solo cubren una máquina (Ryzen AI Max+ 395 con Radeon 8060S) y una sesión; la tabla comparativa está mayoritariamente vacía y la comparación con llama.cpp no usa la misma configuración de decodificación especulativa en ambos motores.
- La atención dispersa QSA (`qsa.enable_sparse=1`) es experimental y las fases de pool y publish están condicionadas según la model card; el modo por defecto es denso.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de 27B en cuantización Q6_K, cabe esperar degradación menor frente a precisión completa, pero no hay datos que lo cuantifiquen.
- La licencia MIT se declara en el paquete, pero no se detallan las condiciones de la licencia del modelo base Qwen3.8-27B-QSA ni de los GGUF de origen; conviene verificar la licencia upstream antes de uso comercial.
- El campo `inference: false` en los metadatos indica que el paquete no está pensado para inferencia directa desde la librería de Hugging Face, sino mediante `loom-serve`.
- La model card incluye avisos y llamadas a donaciones del autor; no afectan al funcionamiento del modelo, pero conviene separar el contenido técnico del promocional.
- No hay información sobre tool calling, agentes ni capacidades de código o matemáticas, por lo que no deben asumirse en producción sin pruebas previas.

## Enlaces

- Paquete Loom: https://huggingface.co/johnlockejrr/Qwen3.8-27B-QSA-loom
- GGUF base: https://huggingface.co/johnlockejrr/Qwen3.8-27B-QSA-GGUF
- GGUF upstream: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
