# loom-draft/OpenUncensored-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/OpenUncensored-Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF`, en su cuantizacion `Q4_K_M`. El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE, segun la nomenclatura A3B del identificador), afinado para eliminar los filtros de rechazo del modelo original.

El paquete no es un modelo nuevo ni un afinado adicional: es una portabilidad del GGUF a un runtime distinto, Loom, orientado a GPUs AMD (en concreto Strix Halo, gfx1151, y el stack ROCm/hrx-system). Su relevancia es de infraestructura mas que de modelado: permite servir un MoE de 35B en hardware AMD integrado con una API compatible con OpenAI, algo que hasta ahora requeria llama.cpp u otros runtimes.

El estado del paquete es de borrador: el runtime publicado (`hrx-loom` 0.3.0) y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo. Debe tratarse como material experimental, no listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del identificador; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf`) empaquetado en programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, lo que situa su coste de inferencia en el orden de un modelo denso de 3B pese a almacenar pesos de 35B. El checkpoint ha sido afinado por el autor `OpenUncensored` para retirar los mecanismos de rechazo del modelo base; no se dispone de informacion sobre el dataset de ese afinado, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO.

El paquete Loom en si no modifica los pesos: `loom-port` genera programas `.loom` y kernels a partir del GGUF original, con el tokenizador (`tokenizer.json`) y la configuracion (`llm_config.json`) extraidos del checkpoint. Segun la model card, la generacion se hizo con `loom-port` en el commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e`, sin ningun LLM en el bucle. El checkpoint de origen esta fijado al commit `81a0b3d`. La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo thinking: la model card marca el soporte como "not determined" (no determinado).
- Tool calling / function calling: marcado como "not determined".
- Agentes y razonamiento multi-paso: existe una puerta de correccion especifica (`agent`, `agent_think_off`) para bucles de tool calling, pero sin medicion registrada.
- Entrada de imagen: el modelo original la soporta, pero Loom no la implementa; la puerta `vision` figura sin medir.
- Audio: no aplica.
- Multilingue: no disponible (idiomas no declarados).
- Concurrencia: 1 peticion simultanea.
- Salida maxima: 4.096 tokens (valor `max_tokens` del preset).
- Muestreo (temperature, top_k, seed, penalizaciones): soporte "not determined".

## Casos de uso

- Servicio local de chat en equipos AMD Strix Halo: el paquete esta pensado para ejecutarse en un Ryzen AI Max+ 395 con gfx1151 mediante `loom-serve` o Lemonade, ofreciendo un endpoint compatible con OpenAI en `127.0.0.1:8080` para asistentes personales o prototipos sin GPU NVIDIA.
- Evaluacion de runtimes alternativos a llama.cpp: las puertas `golden`, `compare` y `kl` comparan la salida de Loom token a token y en probabilidades frente a llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de fidelidad numerica de kernels generados.
- Generacion de texto sin filtros de contenido para investigacion sobre sesgos y seguridad: al tratarse de un afinado "uncensored", es util para estudiar el comportamiento del modelo en dominios donde el modelo base rechaza responder, siempre con supervision humana.
- Prototipado de asistentes con contexto largo: la ventana de 40.960 tokens por peticion permite procesar documentos de decenas de miles de tokens (la bateria de pruebas cubre documentos de 1k a 32k) en una sola llamada.
- Despliegue en un unico equipo con memoria unificada: al ser un MoE de 3B activos con cuantizacion Q4_K_M, el coste por token es bajo y el modelo cabe en la memoria compartida de CPU y GPU de una maquina Strix Halo, lo que facilita entornos de desarrollo sin cluster.
- Integracion en pipelines de evaluacion de modelos: la API OpenAI permite sustituir el backend por este paquete en scripts existentes de generacion por lotes, con la limitacion de una sola peticion concurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran sin medicion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35B parametros en Q4_K_M (aproximadamente 4,5 bits por peso), el peso ronda los 19-20 GB, mas overhead de contexto y de pool fijo (`--pool_backing=fixed` reserva el pool por adelantado).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la model card. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: el paquete esta orientado a memoria unificada AMD, no a GPUs de consumo discretas; no se documenta compatibilidad con estas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilacion desde el commit `c78994a957` de loom-port) y Lemonade (`lemonade pull`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones estan pendientes de repetir.
- Nota de ejecucion: la card recomienda `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| OpenUncensored-Qwen4-35B-A3B-Uncensored-loom | 35B totales / 3B activos | 40.960 tokens (preset Loom) | MIT | Borrador, sin mediciones |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | MIT (segun el paquete) | Checkpoint de origen |
| Modelo Qwen4-35B-A3B base | 35B totales / 3B activos | no disponible | no disponible | No disponible en la informacion |

La comparativa se limita al linaje del propio paquete porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria. No hay cifras de rendimiento para contrastar.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un commit concreto de `loom-port` y requieren compilar `loom-serve` desde ese commit; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: ninguna de las trece puertas de correccion tiene medicion registrada, por lo que no hay garantia de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento, modo thinking y muestreo figuran como "not determined".
- Sin vision: aunque el modelo original acepta imagenes, Loom no lo soporta en este paquete.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe su uso en servicios con carga.
- Modelo "uncensored": el afinado elimina los rechazos del modelo base, por lo que puede producir contenido sensible o inapropiado; requiere politicas de moderacion en cualquier despliegue publico.
- Riesgo de alucinacion: no evaluado; no hay datos de benchmarks de fidelidad factual.
- Idiomas: no declarados; no se puede asumir un soporte multilingue concreto.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del checkpoint de origen; conviene verificar la licencia del modelo Qwen4 base, que no figura en la informacion disponible.
- Los enlaces de la busqueda web no son relevantes: apuntan a la aplicacion de grabacion de pantalla Loom y a la marca de ropa Loom, no al runtime Loom de ROCm.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/OpenUncensored-Qwen4-35B-A3B-Uncensored-loom
- Checkpoint de origen: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
