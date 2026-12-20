# loom-draft/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-loom

## Resumen

`loom-draft/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF` (variante Q4_K_M). No es un modelo nuevo: reempaqueta un derivado de Qwen4-35B-A3B, un modelo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, en un runtime orientado a GPUs AMD (ROCm/hrx-system) y, segun la model card, optimizado para Strix Halo.

Su relevancia es fundamentalmente de infraestructura: la model card publica mediciones comparativas frente a llama.cpp ROCm (build b1412) en runners AMD DevLab Dispatch Strix Halo a 85 W, con ventajas de entre el 10 % y el 18 % en decodificacion y una penalizacion de aproximadamente el 85 % en prefill. El paquete esta marcado como borrador: requiere una revision concreta de `hrx-loom` construida desde el mismo commit de `loom-port`, y la version publicada 0.3.0 no puede servirlo.

La informacion disponible sobre el modelo subyacente (datos de entrenamiento, idiomas, benchmarks de calidad) es muy escasa: la model card se centra en el empaquetado y el rendimiento del runtime, no en las capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (derivada de Qwen4-35B-A3B); detalles internos no disponibles |
| Parametros totales | 35.000 millones (segun el identificador del modelo) |
| Parametros activos | 3.000 millones (segun el identificador del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa `.loom` + `model.json` |
| Modelo base | dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de lo que sugiere su nombre: un transformer Mixture-of-Experts de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF, DPO u otro ajuste por preferencias. El sufijo "Uncensored-Abliterated" indica que el checkpoint base ha sido modificado para eliminar o reducir mecanismos de rechazo y filtros de contenido, pero no se documenta la metodologia concreta de esa modificacion.

La innovacion tecnica destacable de este repositorio no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle, apuntando a ROCm/hrx-system. La model card menciona soporte de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y de un pool de memoria de respaldo fijo (`--pool_backing=fixed`), ajustes que segun el autor son la configuracion empleada en las mediciones de rendimiento. No se documenta decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling: no determinado en la model card.
- Razonamiento o modo de pensamiento: no determinado. La model card no confirma si el modelo emite etiquetas think.
- Esfuerzo de razonamiento configurable: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo aguas arriba si la soporta segun la model card.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin drafter ni cabecera MTP).
- Concurrencia: limitada a una peticion simultanea en el preset publicado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://`, con un preset ya ajustado y sin barrido de tuning. Es adecuado cuando se quiere maxima velocidad de decodificacion en una APU Strix Halo a 85 W.
- Servicio de chat en un unico flujo: con 1 peticion concurrente y 40.960 tokens de contexto, encaja en asistentes personales o internos de baja concurrencia donde prima la latencia de decodificacion (58,5 tok/s en prompt corto) sobre el throughput agregado.
- Procesamiento de documentos de hasta 32k tokens: el modelo mantiene 56,9 tok/s de decodificacion tras un contexto de 32k, aunque el prefill es lento (166,3 tok/s a 32k), por lo que es mas apto para cargas donde el prompt se reutiliza que para consultas cortas sobre documentos largos.
- Evaluacion comparativa de runtimes: el repositorio sirve como banco de pruebas reproducible de Loom frente a llama.cpp ROCm, con metodologia y resultados publicados, util para equipos que deciden que motor usar en AMD.
- Experimentacion con modelos sin filtros: al tratarse de una variante "uncensored-abliterated", puede interesar en investigacion sobre comportamiento de modelos sin rechazo, siempre que se asuma el riesgo de contenido inapropiado y la ausencia de garantias de seguridad.
- Integracion en Lemonade: el paquete se puede instalar con `lemonade pull`, lo que facilita probarlo dentro de un stack local de inferencia ya existente, aunque con la caveat de que la version publicada de hrx-loom 0.3.0 no puede servirlo todavia.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del runtime (no de calidad del modelo) frente a llama.cpp ROCm `llamacpp-rocm/b1412`, con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W. Valores como mediana de 3 sesiones:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 58,5 | +10 % |
| Decode, contexto 2k | 57,4 | +11 % |
| Decode, contexto 32k | 56,9 | +18 % |
| Prefill, documento 1k | 170,1 | -84 % |
| Prefill, documento 2k | 169,1 | -85 % |
| Prefill, documento 8k | 168,2 | -85 % |
| Prefill, documento 16k | 167,1 | -85 % |
| Prefill, documento 32k | 166,3 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La seccion de correccion de la model card indica "no evidence" en las puertas `kernel_tests` y `golden`, y la comparacion token a token frente a la referencia de llama.cpp aparece truncada en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 35.000 millones de parametros suele requerir del orden de 20-22 GB, pero este dato no aparece en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (runners AMD DevLab Dispatch, modelo X2-LA03-S01-D05), via `amdgpu://` con ROCm/hrx-system.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta orientado a AMD Strix Halo y no se documenta soporte para NVIDIA ni para otras GPUs de consumo.
- Opciones de despliegue: `loom-serve` (requiere build desde el commit `85a695125d` de `loom-port` mientras no se publique una release de hrx-loom con esa revision), `lemonade pull` (con la misma caveat de version), y `loom-fetch` para descargar el paquete. El GGUF subyacente es compatible con llama.cpp, segun la comparativa.
- Throughput medido: 58,5 tok/s de decodificacion en prompt corto, 56,9 tok/s tras 32k de contexto, 166-170 tok/s de prefill. No se midio el throughput agregado con 4 streams.
- Latencia: no se publican cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom) | 35B totales / 3B activos | 40.960 | MIT | `.loom` + GGUF, runtime Loom | Borrador; requiere build concreta de hrx-loom |
| Mismo GGUF en llama.cpp ROCm b1412 | 35B / 3B | 65.536 (segun argumentos `-c 65536`) | MIT | GGUF, llama.cpp | Referencia de la comparativa; +10-18 % mas lento en decode, ~85 % mas rapido en prefill |
| Modelo base Qwen4-35B-A3B (sin modificaciones) | 35B / 3B | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria (otros MoE de ~35B o modelos abliterated similares) mas alla del propio GGUF ejecutado en llama.cpp.

## Limitaciones y advertencias

- Paquete en estado de borrador: la model card indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correccion: las puertas `kernel_tests` y `golden` aparecen como "no evidence", y la comparacion frente a la referencia de llama.cpp esta incompleta en la informacion disponible. No hay garantia publicada de que la salida coincida token a token con la referencia.
- Modelo "uncensored-abliterated": el checkpoint base ha sido modificado para eliminar filtros de rechazo. Esto implica riesgo elevado de generar contenido inapropiado, sesgado o danino, y la ausencia de garantias de seguridad para uso en produccion orientado al publico.
- Licencia MIT: permite uso comercial, pero el modelo base y su procedencia no estan documentados en detalle; conviene verificar la licencia del modelo Qwen4 original antes de un despliegue comercial.
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens de salida maxima en el preset publicado; no apto para cargas de alta concurrencia sin reconfigurar.
- Prefill lento frente a llama.cpp (aproximadamente el 85 % mas lento), lo que penaliza cargas con prompts largos y poco reutilizados.
- Sin soporte de imagen en Loom aunque el modelo aguas arriba si la tenga.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingue concreto.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad que permitan acotarlo.
- Mediciones de rendimiento realizadas en runners concretos de AMD DevLab Dispatch; los propios autores advierten de que los runners varian entre sesiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-loom
- Checkpoint GGUF base: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50548782183

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca textil Loom, sin relacion con este proyecto; no se han incluido como enlaces relevantes.
