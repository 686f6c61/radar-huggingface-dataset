# loom-draft/Thaurock-z-DeepSeek-R1-Distill-Llama-70B-abliterated-loom

## Resumen

`loom-draft/Thaurock-z-DeepSeek-R1-Distill-Llama-70B-abliterated-loom` es un paquete de ejecucion para el runtime Loom de AMD, publicado por el usuario `loom-draft`, que empaqueta el checkpoint GGUF `DeepSeek-R1-Distill-Llama-70B-abliterated-Q4_K_M.gguf` (procedente de `Thaurock-z/DeepSeek-R1-Distill-Llama-70B-abliterated-GGUF`) en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo ni un fine-tuning adicional: el propio autor indica que el GGUF se usa sin modificar y que el paquete se genera con la herramienta `loom-port` (commit `85a695125d`), sin ningun LLM en el bucle de generacion.

El modelo subyacente es un DeepSeek-R1-Distill-Llama-70B en su variante "abliterated", es decir, una version de la destilacion de DeepSeek-R1 sobre Llama-3.3-70B con las direcciones de rechazo suprimidas. El interes practico del paquete es la portabilidad: permite servir ese checkpoint de 70B en GPUs AMD via ROCm/hrx-system y, en particular, en el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con una API compatible con OpenAI.

El repositorio tiene 0 descargas y 0 likes, un tamano de 0.0 GB y fue creado y actualizado el 19 de diciembre de 2026. Se trata de un borrador de runtime: segun la model card, las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas y es necesario compilar `loom-serve` desde el commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.3-70B destilado de DeepSeek-R1, segun el modelo base) |
| Parametros totales | 70B (segun el nombre del checkpoint base; no verificado en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |

Otros parametros del paquete Loom:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 0.0 GB |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Esquema de tarjeta | `loom-card/3` |
| Generador de tarjeta | `7742274` |
| Dispositivo objetivo | `amdgpu://` (Strix Halo, gfx1151) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en la arquitectura del modelo: es un envoltorio de ejecucion generado por `loom-port` a partir de un GGUF cuantizado en Q4_K_M. La arquitectura subyacente corresponde a la familia Llama-3.3-70B, sobre la que DeepSeek aplico destilacion a partir de DeepSeek-R1; la variante "abliterated" proviene de un proceso de supresion de direcciones de rechazo aplicado por el autor del checkpoint original. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica relevante esta en la capa de runtime, no en el modelo. Loom compila programas especificos para el dispositivo (`program/*.loom`) a partir de `llm_config.json`, con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). La tarjeta declara una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) frente a llama.cpp como referencia, pero todas ellas aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de su cumplimiento.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades de DeepSeek-R1-Distill-Llama-70B, orientado a tareas de razonamiento con cadenas de pensamiento. La tarjeta del paquete marca "reasoning / thinking" y "reasoning effort" como "not applicable", lo que indica que el runtime no expone control explicito sobre el modo de razonamiento.
- Codigo y matematicas: capacidades esperables del modelo base destilado de R1, aunque no se aportan mediciones en la informacion disponible.
- Tool calling / function calling: no soportado en este paquete ("not applicable" en la tabla de caracteristicas).
- Agentes y razonamiento multi-paso: no soportado por el runtime; las puertas `agent` y `agent_think_off` no tienen medicion registrada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada ("image input: not applicable").
- Audio: no soportado.
- Decodificacion especulativa: no aplicable en este paquete.
- Muestreo: estado "not determined"; las puertas de `sampling` no tienen medicion registrada.
- Servidor HTTP compatible con OpenAI: expone `/v1/chat/completions` en `127.0.0.1:8080`, con 1 peticion concurrente y hasta 4.096 tokens de salida.

## Casos de uso

- Inferencia local de un 70B en hardware AMD integrado: el paquete esta pensado para ejecutar el checkpoint Q4_K_M en un Ryzen AI Max+ 395 (Strix Halo, gfx1151) mediante `loom-serve`, evitando depender de CUDA o de GPUs discretas de gran memoria.
- Evaluacion de runtimes alternativos a llama.cpp: las puertas de correccion (`golden`, `compare`, `kl`, `logits`, `sampling`) permiten comparar token a token la salida de Loom frente a una referencia de llama.cpp sobre el mismo GGUF, util para validar backends ROCm en entornos de investigacion.
- Laboratorio de razonamiento sin filtros de rechazo: la variante abliterated se usa en experimentos de seguridad y alineamiento donde se quiere estudiar el comportamiento del modelo con las direcciones de rechazo suprimidas, con fines de analisis de robustez.
- Prototipado de asistentes conversacionales via API OpenAI: al exponer `/v1/chat/completions`, se puede conectar un cliente existente (SDK de OpenAI, frameworks de orquestacion) apuntando a `http://127.0.0.1:8080` sin reescribir el codigo de integracion.
- Generacion de texto largo con contexto amplio: el preset admite 40.960 tokens por peticion, adecuado para resumir documentos extensos o mantener conversaciones multi-turno largas en local, siempre que se acepte la concurrencia de 1 peticion.
- Banco de pruebas de cuantizacion Q4_K_M: sirve para medir el impacto de la cuantizacion de 4 bits en un modelo de 70B sobre tareas de razonamiento, comparando la salida con el checkpoint en f32 usado como referencia en la puerta `kl`.
- Integracion en flujos de investigacion sobre ROCm: al estar construido contra `ROCm/hrx-system` y compilarse con Bazel, es un caso de uso realista para equipos que desarrollan kernels o backends propios y necesitan un modelo grande de referencia para pruebas de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un 70B en Q4_K_M, el peso de los parametros ronda los 40 GB, a los que hay que sumar la cache KV para 40.960 tokens de contexto; el paquete usa `--pool_backing=fixed`, lo que compromete el pool de memoria por adelantado.
- GPU recomendadas: el objetivo declarado es AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada. No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en el caso concreto de Strix Halo con memoria unificada; no hay datos para GPUs consumer discretas.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull loom-draft/Thaurock-z-DeepSeek-R1-Distill-Llama-70B-abliterated-loom`). La tarjeta advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia y que hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.
- Ajustes de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` activa la espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` fija el pool de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/Thaurock-z-DeepSeek-R1-Distill-Llama-70B-abliterated-loom` | 70B | 40.960 tokens (preset) | Paquete Loom (`.loom`), runtime hrx-loom | MIT | Borrador de runtime, sin mediciones registradas |
| `Thaurock-z/DeepSeek-R1-Distill-Llama-70B-abliterated-GGUF` | 70B | no disponible | GGUF (Q4_K_M y otras) | MIT | Checkpoint de origen, sin empaquetar para Loom |
| `DeepSeek-R1-Distill-Llama-70B` (modelo original de DeepSeek) | 70B | no disponible | safetensors / GGUF | MIT (segun el modelo base) | Version no abliterated, con filtros de rechazo |
| `huihui-ai/DeepSeek-R1-Distill-Llama-70B-abliterated` | 70B | no disponible | safetensors / GGUF | MIT | Variante abliterated citada en el ejemplo de peticion de la tarjeta |

La comparativa se limita a variantes del mismo checkpoint; no se dispone de datos de rendimiento que permitan comparar calidad entre ellas.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte que los programas provienen de un commit concreto de `loom-port` (`85a695125d`) y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, `consistency`, `spec`, `agent`) aparecen como "not yet re-measured" en Strix Halo, por lo que no hay validacion publicada frente a llama.cpp.
- Concurrencia limitada a 1 peticion y maximo de 4.096 tokens de salida por peticion, lo que restringe escenarios de produccion con carga concurrente.
- Sin tool calling, sin vision, sin audio y sin decodificacion especulativa en este paquete.
- Variante abliterated: la supresion de direcciones de rechazo elimina los mecanismos de negativa del modelo, con el consiguiente riesgo de generar contenido inapropiado o danino; debe tratarse con cautela en entornos de produccion.
- Riesgo de alucinacion: inherente a los modelos de la familia, agravado por la cuantizacion Q4_K_M; no hay mediciones de calidad en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar el comportamiento multilingue del checkpoint destilado.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del checkpoint base y del modelo original de DeepSeek, que no se detallan en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o que el paquete es un borrador sin publicacion efectiva.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU, lo que puede afectar a despliegues con otros procesos en la misma maquina.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Thaurock-z-DeepSeek-R1-Distill-Llama-70B-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/Thaurock-z/DeepSeek-R1-Distill-Llama-70B-abliterated-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
