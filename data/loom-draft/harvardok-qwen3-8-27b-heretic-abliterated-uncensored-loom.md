# loom-draft/harvardok-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/harvardok-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `RVN-Q4_K_M.gguf` publicado por el usuario harvardok bajo el nombre `Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`. No es un modelo nuevo: es un artefacto de portabilidad que traduce los pesos y la configuración del GGUF original a programas ejecutables por el runtime Loom de AMD (ROCm/hrx-system), orientado a GPUs integradas Strix Halo (gfx1151).

El interés del paquete es de infraestructura más que de modelado: permite servir el checkpoint mediante una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve` o Lemonade, sin depender de llama.cpp. El modelo subyacente se etiqueta como Qwen3.8-27B, con cuantización Q4_K_M, si bien la model card no documenta arquitectura, datos de entrenamiento ni procedencia del ajuste "Heretic-Abliterated-Uncensored".

Se trata de un artefacto en estado de borrador: el repositorio ocupa 0.0 GB, no tiene descargas ni likes, y las mediciones de rendimiento y las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, etc.) figuran como "not yet re-measured". Además, el runtime necesario no está incluido en la versión publicada de hrx-loom 0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el GGUF base se etiqueta como Qwen3.8-27B; arquitectura interna no documentada) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (checkpoint `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `weights.loom` (paquete Loom) |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend | Loom (ROCm/hrx-system), dispositivo `amdgpu://` |
| Modelo base | harvardok/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento. El paquete se limita a declarar que se ha generado con la herramienta `loom-port` (commit `85a695125d`) a partir del GGUF `RVN-Q4_K_M.gguf`, sin LLM en el bucle de generación, y compilado contra ROCm/hrx-system (commit `cffb8e5e85`) con backports del propio loom-port. Los ficheros incluidos son `model.json` y `model.json.lock` (tarjeta y ficheros fuente con verificación sha256), `program/*.loom` y `weights.loom` (programas generados), `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre innovaciones técnicas del modelo base. El nombre del checkpoint sugiere un ajuste de tipo "abliterated" (eliminación de direcciones de rechazo) y "uncensored", pero no se aporta documentación técnica que lo respalde. En el plano del runtime, Loom genera kernels específicos para el dispositivo y aplica decodificación especulativa como característica del motor, aunque en este paquete figura como "not applicable".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Soporte de tool calling: no determinado ("not determined" en la tabla de características).
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Entrada de imagen: no soportada en Loom, aunque el modelo original sí la tiene ("not supported by Loom (the upstream model has it)").
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Decodificación especulativa: no aplicable.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en un Ryzen AI Max+ 395 mediante `loom-serve` o Lemonade, útil para prototipos en hardware integrado sin GPU dedicada.
- Evaluación comparativa de runtimes: sirve para medir el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF, con las puertas de corrección (`golden`, `compare`, `kl`, `sampling`) como criterio de equivalencia numérica.
- Asistente de desarrollo en estación de trabajo con memoria unificada: con 27B en Q4_K_M y 40.960 tokens de contexto, encaja en tareas de revisión de código o resumen de documentos largos siempre que se acepte una única petición concurrente.
- Procesamiento de documentos extensos en local: el límite de 40.960 tokens permite ingerir informes o contratos completos en una sola petición, aunque el throughput no está medido.
- Integración en pipelines con cliente OpenAI: al exponer `/v1/chat/completions`, puede conectarse a frameworks que ya hablan el protocolo OpenAI sin cambios de código, sustituyendo únicamente la URL base.
- Banco de pruebas de cuantizaciones: al estar construido sobre un Q4_K_M concreto, permite comparar la fidelidad de Loom frente a la referencia de llama.cpp en el mismo checkpoint.
- Experimentación con modelos sin filtros: el checkpoint de origen está etiquetado como "uncensored", por lo que puede emplearse en investigación sobre comportamiento de modelos sin alineamiento, con las cautelas legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados para este paquete "are not yet re-measured" en Strix Halo (gfx1151), y todas las puertas de corrección figuran sin medición:

| Puerta | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | no re-medido |
| `golden` | Referencia llama.cpp sobre el mismo GGUF: tokens greedy y top-5 log-probs | no re-medido |
| `compare` | Salida greedy frente a la referencia llama.cpp, token a token | no re-medido |
| `kl` | Distancia de las probabilidades de siguiente palabra respecto a la matemática exacta (ejecución f32) | no re-medido |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | no re-medido |
| `consistency` | Peticiones concurrentes equivalentes a ejecuciones aisladas | no re-medido |
| `spec` | Decodificación especulativa activada equivalente a desactivada | no re-medido |
| `agent` | Bucle multi-turno de tool calling: renderizado de prompt, reutilización de historial | no re-medido |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | no re-medido |
| `sampling` | temperature, top_k y seed; distribución del primer token frente a llama.cpp | no re-medido |
| `logits` | Lectura de logits en host (`llm.logits`): argmax y top-k frente a llama.cpp | no re-medido |
| `decision` | Respuestas de decisión (choice, score, noul probabilities) frente a llama.cpp | no re-medido |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 27B parámetros en Q4_K_M (aproximadamente 4,5 bits efectivos por peso) el peso ronda los 15-16 GB, a lo que hay que sumar la caché KV para 40.960 tokens; la cifra exacta no está publicada en la información disponible.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete está etiquetado con el tag `strix-halo`.
- GPU recomendadas: no disponible. El runtime Loom usa el dispositivo `amdgpu://`, por lo que el soporte se limita a GPUs AMD con ROCm; no se documentan modelos concretos adicionales.
- GPU de consumo: no hay datos sobre compatibilidad con RTX 4090 u otras GPU NVIDIA; el paquete está orientado a AMD.
- Opciones de despliegue: `loom-serve` (pipx install `hrx-loom[hf]==0.3.0`), Lemonade (`lemonade pull ...`), y compilación manual desde el commit de loom-port `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. La versión publicada hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Ajustes de ejecución documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a realizar.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete, por lo que la comparativa se limita a características estructurales frente al checkpoint de origen y a la vía de despliegue alternativa:

| Aspecto | Este paquete (Loom) | GGUF original (harvardok) | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Parametros | 27B (segun nombre) | 27B (segun nombre) | 27B (segun nombre) |
| Contexto | 40.960 tokens por peticion | no disponible | depende de la configuracion del usuario |
| Cuantizacion | Q4_K_M | Q4_K_M (`RVN-Q4_K_M.gguf`) | Q4_K_M |
| Licencia | MIT | MIT | MIT |
| Formato | `.loom` + `weights.loom` | GGUF | GGUF |
| API | OpenAI `/v1/chat/completions` | no aplica | servidor propio de llama.cpp |
| Estado | Borrador, sin mediciones | Publicado por el autor del ajuste | Referencia usada por las puertas de correccion |
| Vision | No soportada en Loom | Soportada por el modelo original | Soportada con el proyector adecuado |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (27B cuantizados para Strix Halo) con datos verificables.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de loom-port (`85a695125d`) y no pueden servirse con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Sin mediciones: ninguna puerta de corrección ni prueba de rendimiento está re-medida en Strix Halo, por lo que no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición simultánea, lo que descarta cargas de producción con múltiples usuarios.
- Límite de 4.096 tokens de salida por petición, que puede ser insuficiente para generaciones largas o agentes con respuestas extensas.
- Sin soporte de visión en Loom, pese a que el modelo original sí la tiene; tampoco hay soporte de audio.
- Tool calling, modo thinking y muestreo figuran como "not determined": no hay garantía de que funcionen correctamente en este paquete.
- El checkpoint de origen está etiquetado como "Heretic-Abliterated-Uncensored", lo que implica que se han eliminado mecanismos de rechazo; esto incrementa el riesgo de generar contenido dañino, sesgado o ilegal y traslada al operador la responsabilidad de filtrado y cumplimiento normativo.
- Riesgo de alucinación: no evaluado; no hay datos de benchmarks ni de calibración.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano u otros idiomas distintos del inglés.
- Licencia MIT declarada, pero la cadena de modelos base (Qwen3.8 y el ajuste de harvardok) puede tener condiciones adicionales no reflejadas en la tarjeta; conviene verificar la licencia del modelo original antes de un uso comercial.
- Repositorio con 0.0 GB declarados, 0 descargas y 0 likes: el artefacto podría estar incompleto o no ser funcional tal como está publicado.
- Dependencia de hardware AMD con ROCm: no hay soporte documentado para GPU NVIDIA ni para CPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/harvardok-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint GGUF de origen: https://huggingface.co/harvardok/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
