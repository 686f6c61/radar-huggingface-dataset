# loom-draft/unsloth-Qwen3.6-35B-A3B-loom

## Resumen

`loom-draft/unsloth-Qwen3.6-35B-A3B-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/Qwen3.6-35B-A3B-GGUF`, en su variante `Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf`. No es un modelo entrenado desde cero, sino una portabilidad del checkpoint de Qwen3.6-35B-A3B (arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del propio nombre) a un runtime alternativo orientado a GPU AMD, concretamente Strix Halo (gfx1151).

El paquete lo publica la organizacion `loom-draft` y se genera con la herramienta `loom-port` (commit `c78994a957`), construida contra `ROCm/hrx-system` (`4804a0259e`). La relevancia de este artefacto es fundamentalmente de infraestructura: permite servir el checkpoint GGUF sin modificar sobre el stack Loom/hrx-loom, exponiendo una API compatible con OpenAI (`/v1/chat/completions`) y compitiendo en rendimiento con llama.cpp en hardware AMD integrado.

El repositorio tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta. Se trata de un borrador de runtime: la propia model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, y de que las mediciones de rendimiento y de correccion en Strix Halo estan pendientes de repetir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (derivada de Qwen3.6-35B-A3B, segun el nombre del checkpoint base) |
| Parametros totales | 35.000 millones (segun nomenclatura del checkpoint base) |
| Parametros activos | 3.000 millones (segun nomenclatura del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (variante UD-Q4_K_XL del checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF (`Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf`) |

Otros parametros operativos declarados en la model card:

| Parametro | Valor |
|---|---|
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Decodificacion especulativa | no aplicable |
| Esfuerzo de razonamiento | no aplicable |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Muestreo | no determinado |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del checkpoint. Este paquete no aporta informacion sobre el entrenamiento del modelo base: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta en la model card ninguna innovacion tecnica del modelo original (atencion, decodificacion especulativa, atencion lineal, etc.); el campo de decodificacion especulativa figura como "no aplicable" en el runtime Loom.

Lo que si documenta la tarjeta es la innovacion del propio runtime: `loom-port` compila el checkpoint GGUF sin modificar a programas Loom ejecutables sobre AMD ROCm/hrx-system, con kernels generados para gfx1151. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` (mediciones, evidencia de gates y versiones) y `REPORT.md` (metodologia de medida). El esquema de tarjeta es `loom-card/3` y el generador de tarjeta es `7742274`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con hasta 40.960 tokens de contexto por peticion.
- Razonamiento y modo thinking: el estado figura como "no determinado" en la model card; no hay evidencia registrada.
- Tool calling / function calling: estado "no determinado"; existe un gate `agent` y `agent_think_off` definidos, pero sin ejecucion registrada.
- Agentes y razonamiento multi-paso: no verificado; el gate `agent` cubre bucle multi-turno de tool calling con renderizado exacto de prompt y reutilizacion de historial, pero aparece como "not yet re-measured".
- Vision: no soportada en Loom, aunque el modelo upstream si la tiene; existe un gate `vision` definido pero sin medicion.
- Audio: no aplicable.
- Multilingue: no disponible (los idiomas del modelo no se detallan en la informacion proporcionada).
- Muestreo: temperatura, top_k y semilla estan definidos como gate `sampling`, pero el estado de la capacidad es "no determinado".
- Concurrencia limitada a una unica peticion simultanea.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete se despliega con `loom-serve` o con Lemonade y expone un endpoint compatible con OpenAI, lo que permite sustituir un backend en la nube por inferencia local en un Ryzen AI Max+ 395 sin cambiar el codigo cliente.
- Evaluacion de runtimes alternativos a llama.cpp: los gates de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) estan disenados para comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de fidelidad numerica.
- Prototipado de agentes con tool calling: aunque el estado es "no determinado", el gate `agent` cubre bucles multi-turno con renderizado exacto de prompt y reutilizacion de historial; una vez medido, el modelo de 3.000 millones de parametros activos es adecuado para iterar rapido en local.
- Procesamiento de documentos largos de hasta 40.960 tokens: el contexto por peticion permite resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens en una sola llamada.
- Generacion de codigo asistida en local: el checkpoint base Qwen3.6-35B-A3B pertenece a la familia Qwen, orientada a codigo y matematicas; el paquete permite servir esa capacidad en hardware de escritorio AMD, aunque sin metricas de calidad registradas en esta tarjeta.
- Integracion en pipelines de CI/CD para validacion de kernels: los programas `.loom` generados y los gates de correccion permiten comprobar en integracion continua que una nueva revision de hrx-loom reproduce la salida de referencia de llama.cpp.
- Despliegue con Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen3.6-35B-A3B-loom` esta documentado como via rapida de instalacion, orientado a usuarios que quieren un servidor local gestionado sin configurar `loom-serve` manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint se distribuye en cuantizacion UD-Q4_K_XL, pero la tarjeta no publica el tamano en bytes del fichero ni el consumo de memoria del runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unico hardware mencionado en la model card.
- Compatibilidad con GPU consumer: no confirmada; el runtime Loom/hrx-system esta orientado a ROCm y el paquete se ha generado contra ese stack. No se menciona soporte para NVIDIA ni para GPU consumer AMD de escritorio.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.6-35B-A3B-loom`) y construccion manual de `loom-serve` con Bazel desde el commit `c78994a957` de `loom-port`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp estan pendientes de repetir.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete, por lo que la comparativa se limita a caracteristicas verificables del artefacto y del checkpoint base.

| Modelo / artefacto | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.6-35B-A3B-loom` | 35B totales / 3B activos | 40.960 tokens | MIT | Loom (`.loom`) | Borrador; 0 descargas, 0 likes |
| `unsloth/Qwen3.6-35B-A3B-GGUF` (base) | 35B totales / 3B activos | no disponible | MIT (heredada) | GGUF (UD-Q4_K_XL) | Publicado por Unsloth |
| Qwen3.6-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | no disponible | safetensors (presumible) | Publicado por Qwen |

La diferencia clave frente al GGUF base es el runtime: el paquete Loom ofrece API compatible con OpenAI y kernels generados para gfx1151, mientras que el GGUF se sirve con llama.cpp u otros motores GGUF. Frente al modelo original, el paquete Loom sacrifica vision (no soportada en Loom) y no tiene verificadas las capacidades de tool calling ni de razonamiento.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra una revision concreta de `ROCm/hrx-system` (`4804a0259e`) con backports de runtime de `loom-port`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todos los gates de correccion figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "no determinado".
- Vision no soportada: el modelo upstream tiene capacidad de entrada de imagen, pero Loom no la soporta en este paquete.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por peticion, lo que restringe escenarios de alto trafico o respuestas muy largas.
- Idioma y sesgos: no se detallan los idiomas soportados ni los sesgos conocidos del modelo base en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Unsloth y del modelo original de Qwen, ya que la tarjeta solo declara MIT a nivel de paquete.
- Repositorio sin adopcion: 0 descargas y 0 likes, sin pipeline declarado; el soporte y la evolucion del paquete no estan garantizados.
- Dependencia de hardware especifico: el artefacto esta generado para AMD gfx1151; no hay evidencia de portabilidad a otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.6-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
