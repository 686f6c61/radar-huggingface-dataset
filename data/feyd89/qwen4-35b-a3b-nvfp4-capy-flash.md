# Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash

## Resumen

Qwen4-35B-A3B-NVFP4-capy-flash es un artefacto cuantizado y listo para servir del modelo Qwen4-35B-A3B de Qwen (Alibaba), empaquetado por el usuario Feyd89 para el motor de inferencia capy-flash v0.17.0 o superior. No se trata del modelo original en BF16, sino de una conversion a NVFP4 (W4A16) de los expertos enrutados, con el resto de componentes en Q8, Q6 y FP8, disenada para ejecutarse en dos GPU de 16 GB en paralelo de tensor. El artefacto incluye la torre de vision, una cabeza MTP para decodificacion especulativa y soporte de hasta 1.048.576 tokens de contexto con la cache KV en RAM.

El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, orientado a tareas multimodales (image-text-to-text). La relevancia de este artefacto radica en que permite servir un MoE de ese tamano en hardware de consumo de gama alta, manteniendo todos los expertos enrutados residentes en VRAM y con una calidad muy cercana al BF16 original: la divergencia KL media frente al BF16 es de 0,0245 en los tokens generados por el asistente, con un 95,3 % de coincidencia en el token superior.

La ficha se centra en el artefacto cuantizado y su ecosistema (capy-flash, perfiles, ficheros auxiliares), ya que la model card proporcionada describe la conversion y el despliegue, no el entrenamiento original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion, Gated DeltaNet, expertos compartidos, hyper-connections e indexer; incluye torre de vision (profundidad 27, anchura 1152, merger a 2048) |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (modelo base, MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens con la cache KV en RAM |
| Tipos de cuantizacion | NVFP4 W4A16 en expertos enrutados (texto y MTP); Q8 en atencion, Gated DeltaNet, expertos compartidos, hyper-connections, indexer y proyecciones n-gram; Q6 en la cabeza de salida; FP8 E4M3 en la tabla de embeddings n-gram; BF16 en routers, gates, norms y convoluciones |
| Idiomas soportados | No disponible (la model card no los enumera; menciona respuestas en italiano e ingles y deslizamientos ocasionales al chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario `.ninfer` (dos ficheros: `qwen4_35b_a3b_nvfp4_a16_vision.ninfer` y `.part-0001`), 42.810.509.056 bytes en total; incluye `conversion.json`, `draft_shortlist.txt` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de texto y 256 expertos enrutados por capa, complementado por una torre de vision para entrada de imagenes. La arquitectura incorpora Gated DeltaNet, hyper-connections, un indexer y proyecciones n-gram, ademas de una cabeza MTP (multi-token prediction) usada para decodificacion especulativa. La model card no detalla los datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esa informacion no esta disponible en el material proporcionado.

La contribucion tecnica de este artefacto es la receta de cuantizacion `qwen3_8_flash_next_nvfp4_a16` aplicada desde la release BF16. Los expertos enrutados de las 40 capas de texto se cuantizan a NVFP4 con activaciones BF16 (W4A16) sin datos de calibracion; los expertos enrutados de la capa MTP usan NVFP4 con activaciones de 4 bits y escalas derivadas solo de los pesos. El resto de componentes se mantiene en Q8, Q6 o FP8 segun su sensibilidad. La tabla de embeddings n-gram (160.003.584 filas x 128) ocupa 20,8 GB en FP8 E4M3. La conversion se realizo con el conversor de capy-flash v0.17.0 (26 minutos en un Ryzen 9 9900X para texto y MTP, mas la torre de vision).

La calidad de la cuantizacion se midio con dos evaluaciones teacher-forced contra la implementacion oficial de transformers con cache KV int8: frente a BF16, KL media de 0,0245 ± 0,0021, 95,3 % de coincidencia en el token superior y perplejidad x0,999; frente a FP32, KL de 0,095 (mediana 0,010), 91,6 % de coincidencia y perplejidad x1,011. La decodificacion especulativa MTP alcanza 421-447 tok/s segun la version del artefacto y el uso de la lista corta de drafts.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 1.048.576 tokens con KV en RAM).
- Procesamiento de imagenes y texto (pipeline image-text-to-text) gracias a la torre de vision incluida.
- Razonamiento con modo thinking: la model card menciona etiquetas think y un parametro `--answer-reserve` que cierra el razonamiento 8.000 tokens antes de `max_tokens`.
- Generacion de codigo y matematicas (evaluado en subconjuntos de GSM8K y MMLU-Pro).
- Decodificacion especulativa mediante cabeza MTP, con lista corta de 117.053 tokens para acelerar el borrador.
- Soporte multilingue parcial: la model card menciona respuestas en italiano e ingles, con deslizamientos ocasionales al chino; existe la opcion `--mask-scripts cjk` para filtrar caracteres CJK.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Servicio de chat multimodal en dos GPU de 16 GB: el artefacto mantiene todos los expertos enrutados en VRAM y permite conversaciones multi-turno con imagenes y contexto largo, adecuado para prototipos y despliegues de gama alta en hardware de consumo.
- Analisis de documentos extensos con imagenes: con hasta 1.048.576 tokens de contexto y la cache KV en RAM, se pueden procesar manuales, informes o expedientes completos que combinen texto e imagenes en una sola pasada.
- Asistencia de codigo en local: el modelo genera codigo y se evalua en subconjuntos de GSM8K y MMLU-Pro; su despliegue en capy-flash permite integrarlo en entornos de desarrollo sin depender de la nube.
- Razonamiento matematico con modo thinking: el perfil `35b-a3b` y la reserva de respuesta permiten cadenas de razonamiento largas antes de emitir la solucion final, util para problemas de varios pasos.
- Generacion asistida en italiano o ingles: la model card documenta respuestas en ambos idiomas; con `--mask-scripts cjk` se evitan deslizamientos al chino en produccion.
- Aceleracion de inferencia en produccion: la cabeza MTP con lista corta de drafts eleva la decodificacion a 421-447 tok/s, adecuada para servicios interactivos con requisitos de latencia ajustados.
- Evaluacion de calidad de cuantizaciones: el artefacto incluye `conversion.json` y metricas KL frente a BF16 y FP32, util para equipos que comparan recetas de cuantizacion antes de adoptarlas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (subconjunto de capy-flash) | 0,932 (de 161) | Preguntas elegidas donde difieren las builds; no representa el benchmark completo; razonamiento activado |
| MMLU-Pro (subconjunto de capy-flash) | 0,697 (de 228) | Mismas condiciones que GSM8K |
| KL vs BF16 (tokens del asistente) | 0,0245 ± 0,0021 | 36 conversaciones, 12.153 posiciones; 95,3 % mismo token superior; perplejidad x0,999 |
| KL vs FP32 (16 textos de 1.024 tokens) | 0,095 (mediana 0,010) | 91,6 % mismo token superior; perplejidad x1,011 |
| Decodificacion (tok/s) | 421-447 | 362 → 421 con la nueva capa MTP; 420 → 447 con la lista corta de drafts |

## Requisitos de hardware

- VRAM: el artefacto esta disenado para dos GPU de 16 GB en paralelo de tensor; la model card indica aproximadamente 0,8 GiB adicionales por tarjeta con `--prefill-chunk auto` respecto a la version anterior.
- GPU recomendadas: dos tarjetas de 16 GB (por ejemplo, RTX 4080/4090 o A4000) en configuracion de tensor parallel; no se documentan requisitos para A100 o H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en dos GPU de 16 GB; el artefacto no esta pensado para una sola tarjeta.
- Despliegue: motor capy-flash v0.17.0 o superior con el perfil `--profile 35b-a3b`; opciones `--kv-ram-active`, `--prefill-chunk auto`, `--answer-reserve` y `--mask-scripts cjk`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: decodificacion de 421-447 tok/s; prefill aproximadamente un 30 % mas rapido (31-39 % con `--kv-ram-active`) y chunks de hasta 8192 tokens con el lanzador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16, original) | 35B totales / 3B activos | No disponible | BF16 | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash (este artefacto) | 35B totales / 3B activos | 1.048.576 tokens | NVFP4 W4A16 + Q8/Q6/FP8 | Apache 2.0 | Hugging Face, formato `.ninfer` |
| Build NVFP4 de Basalt del mismo modelo | 35B totales / 3B activos | No disponible | NVFP4 | Apache 2.0 | Referenciado en la model card (KL 0,0230 ± 0,0028 en 28 conversaciones) |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- No es el modelo BF16: los pesos estan cuantizados con la receta `qwen3_8_flash_next_nvfp4_a16`; la calidad se aproxima pero no es identica al original.
- Deslizamientos linguisticos: la model card advierte de que el modelo introduce ocasionalmente palabras en chino en respuestas en italiano o ingles; `--mask-scripts cjk` lo evita, pero no debe usarse si se escriben esos idiomas.
- Idiomas soportados no documentados de forma exhaustiva; la informacion disponible solo menciona italiano, ingles y deslizamientos al chino.
- Riesgo de alucinacion: no se documenta en la informacion disponible; aplican las limitaciones habituales de los modelos generativos.
- Sesgos: no se documentan sesgos conocidos en el material proporcionado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base y de los componentes incluidos.
- Dependencia de un motor concreto: el artefacto solo es utilizable con capy-flash v0.17.0 o superior en formato `.ninfer`; no hay conversion a GGUF ni safetensors documentada.
- Requiere dos GPU de 16 GB en tensor parallel; no cabe en una sola tarjeta de consumo.
- El contexto de 1.048.576 tokens depende de mantener la cache KV en RAM, lo que condiciona la memoria del sistema anfitrion.
- La lista corta de drafts y la capa MTP requieren actualizaciones especificas (`update_mtp.py`, descarga del fichero de 0,7 MB) si se dispone de una copia anterior del artefacto.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de la capa MTP retrenada: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Notas de la version v0.17.8: https://github.com/ValerioDolci/capy-flash/releases/tag/v0.17.8
- Notas de la version v0.17.3: https://github.com/ValerioDolci/capy-flash/releases/tag/v0.17.3
- Script de actualizacion MTP: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/tools/capy_flash/update_mtp.py
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
