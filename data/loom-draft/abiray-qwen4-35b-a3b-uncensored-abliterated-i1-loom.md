# loom-draft/Abiray-Qwen4-35B-A3B-Uncensored-abliterated-i1-loom

## Resumen

`loom-draft/Abiray-Qwen4-35B-A3B-Uncensored-abliterated-i1-loom` es un paquete de inferencia para el runtime AMD Loom, generado por la herramienta `loom-port` a partir del checkpoint GGUF `Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune adicional: el autor publica los programas `.loom` y el `model.json` que permiten ejecutar ese GGUF sobre GPU AMD mediante `loom-serve` o Lemonade, sin modificar los pesos.

El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales y 3.000 millones activos (arquitectura Mixture of Experts, segun la nomenclatura A3B), en una variante "abliterated" y "uncensored" que elimina o atenua los mecanismos de rechazo del modelo original. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con un limite de 40.960 tokens de contexto por peticion y 4.096 tokens maximos de salida.

Su relevancia es acotada pero tecnica: documenta el estado de portabilidad de un GGUF de Qwen4 a un runtime alternativo a llama.cpp sobre hardware AMD Strix Halo (gfx1151), e incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, etc.) aunque todas aparecen como "not yet re-measured" en esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (deducida de la nomenclatura A3B del modelo base; no detallada en la model card) |
| Parametros totales | 35.000 millones (35B, segun el nombre del checkpoint) |
| Parametros activos | 3.000 millones (3B, segun la nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` y `weights.loom` para el runtime Loom |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Runtime | hrx-loom (build concreto de loom-port `c78994a957`), Lemonade |

## Arquitectura y entrenamiento

La model card de este paquete no describe la arquitectura ni el proceso de entrenamiento del modelo subyacente: se limita a empaquetar el GGUF `Qwen4-35B-A3B-Uncensored-i1-Q4_K_M.gguf` para el runtime Loom. Por la nomenclatura del checkpoint (Qwen4, 35B-A3B) cabe inferir un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, pero no hay en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones como decodificacion especulativa o atencion lineal.

El sufijo "abliterated" y "uncensored" indica que el checkpoint de origen ha sido modificado para reducir los mecanismos de rechazo del modelo base, pero la model card no documenta la metodologia empleada (por ejemplo, edicion de direcciones de activacion o fine-tuning selectivo). El paquete Loom en si anade una capa de portabilidad: los programas `.loom` se generan automaticamente con `loom-port` a partir del GGUF y del `llm_config.json`, y la card declara explicitamente que la generacion se hizo "the generator alone, no LLM in the loop".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado "not determined" en la model card; no hay evidencia publicada de que funcione en este runtime.
- Razonamiento / modo thinking: estado "not determined"; no se confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta (la card lo indica explicitamente).
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Decodificacion especulativa: no aplicable en este paquete.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Prototipado de chat sobre GPU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en un Ryzen AI Max+ 395 usando `loom-serve` o Lemonade, util para validar cargas de trabajo de 35B MoE en hardware integrado sin depender de CUDA.
- Evaluacion de portabilidad de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `agent`) estan disenadas para comparar token a token la salida de Loom frente a llama.cpp sobre el mismo GGUF, lo que convierte este paquete en un banco de pruebas para medir la fidelidad de un runtime alternativo.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens en una sola llamada.
- Generacion de texto sin filtros editoriales: la variante "uncensored/abliterated" esta orientada a casos donde se requiere menor tasa de rechazos (ficcion, redaccion creativa, analisis de contenido sensible), siempre bajo responsabilidad del operador.
- Integracion en pipelines locales de desarrollo: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo OpenAI sin modificar el codigo de la aplicacion.
- Experimentacion con cuantizacion Q4_K_M en MoE: permite medir el impacto de la cuantizacion de 4 bits en un modelo de 35B con solo 3B activos, comparando calidad frente a otras cuantizaciones del mismo checkpoint.
- Base para fine-tuning o destilacion posterior: el checkpoint GGUF y la licencia MIT facilitan experimentos derivados, aunque el paquete Loom en si solo sirve para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion "Performance vs llama.cpp" para Strix Halo (gfx1151) pero indica explicitamente que "the results for this package are not yet re-measured". Todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35.000 millones de parametros en Q4_K_M (aproximadamente 4,5 bits por peso), el peso del modelo ronda los 20 GB; a ello hay que sumar la memoria del pool fijo de Loom (`--pool_backing=fixed`) y el espacio para la KV cache de 40.960 tokens, no cuantificada en la card.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. No se mencionan otras GPU.
- GPU recomendadas: no disponible; el paquete esta generado especificamente para el backend `amdgpu` de Loom.
- Compatibilidad con GPU consumer: no confirmada; el unico hardware referenciado es Strix Halo.
- Opciones de despliegue: `loom-serve` (build concreto de loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/Abiray-Qwen4-35B-A3B-Uncensored-abliterated-i1-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete todavia.
- Parametros de ejecucion recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/Abiray-Qwen4-35B-A3B-Uncensored-abliterated-i1-loom | 35B totales / 3B activos | 40.960 tokens | No disponible (puertas sin re-medir) | MIT | Paquete Loom para AMD Strix Halo |
| Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF | 35B totales / 3B activos | No disponible en la informacion | No disponible | MIT (segun el paquete derivado) | GGUF para llama.cpp y runtimes compatibles |
| Qwen4-35B-A3B (modelo base de Qwen) | 35B totales / 3B activos | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros y formato de distribucion.

## Limitaciones y advertencias

- Paquete en estado draft: los programas se generaron con un commit concreto de loom-port (`c78994a957`) contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos, y es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las doce puertas de correccion figuran como "not yet re-measured"; no hay pruebas publicadas de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo aparecen como "not determined".
- Vision no soportada: aunque el modelo upstream acepta imagenes, Loom no las procesa en este paquete.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe su uso en produccion con carga concurrente.
- Modelo "uncensored/abliterated": la reduccion de mecanismos de rechazo implica mayor probabilidad de generar contenido sensible o inapropiado; el operador debe aplicar sus propias politicas de moderacion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual para este checkpoint ni para la variante abliterated.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint original de Qwen4 no se detalla en la informacion disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- Sin mediciones de latencia ni throughput en Strix Halo; el rendimiento real es desconocido.
- El ajuste `completion_spin_ns=4294967295` consume CPU de forma activa mientras hay trabajo en GPU, lo que puede afectar a cargas co-localizadas.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Abiray-Qwen4-35B-A3B-Uncensored-abliterated-i1-loom
- Checkpoint base GGUF: https://huggingface.co/Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
