# loom-draft/fairy322-Total04-DeepSeek-R1-Distill-Llama-70B-heretic-i1-loom

## Resumen

`loom-draft/fairy322-Total04-DeepSeek-R1-Distill-Llama-70B-heretic-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `fairy322/Total04-DeepSeek-R1-Distill-Llama-70B-heretic-i1-GGUF`, en su variante cuantizada `Q4_K_M`. Lo publica el usuario `loom-draft` y esta generado con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el bucle de generacion. No es un modelo nuevo: es un empaquetado de inferencia para el runtime Loom de AMD (proyecto `ROCm/hrx-system`).

El modelo subyacente pertenece a la familia DeepSeek-R1-Distill-Llama-70B, es decir, un Llama-70B ajustado con datos de destilacion de razonamiento de DeepSeek-R1, y sobre el que se ha aplicado un ajuste adicional de tipo "heretic" (ablacion de rechazos) y una fusion o mezcla identificada como `Total04`. El paquete esta orientado a hardware AMD con memoria unificada, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), y expone una API compatible con OpenAI (`/v1/chat/completions`).

La relevancia es acotada pero concreta: permite ejecutar un modelo de 70B en cuantizacion Q4_K_M sobre un APU AMD con memoria compartida, sin depender de llama.cpp, con un contexto declarado de 40.960 tokens por peticion y una concurrencia de 1. El repositorio tiene 0 descargas y 0 likes, tamano de 0,0 GB y estado de borrador ("draft runtime"), por lo que debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, derivado de DeepSeek-R1-Distill-Llama-70B); no se detalla en la informacion disponible |
| Parametros totales | 70B (segun el nombre del modelo base); no disponible el desglose exacto |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (declarado en la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `weights.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | Loom / `hrx-loom` (ROCm/hrx-system), API OpenAI-compatible |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es la de DeepSeek-R1-Distill-Llama-70B: un transformer decoder-only de la familia Llama con 70.000 millones de parametros, obtenido por destilacion de trazas de razonamiento de DeepSeek-R1 sobre Llama-70B. Sobre esa base, el checkpoint `fairy322/Total04-DeepSeek-R1-Distill-Llama-70B-heretic-i1` incorpora un ajuste de tipo "heretic" (ablacion de comportamientos de rechazo) y una mezcla o fusion etiquetada como `Total04`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en estas etapas.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: `loom-port` traduce el GGUF a programas `.loom` especificos para el backend Loom sobre ROCm, con kernels generados y verificables. La tarjeta documenta un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp con el mismo GGUF; en el momento de publicar la tarjeta, ninguna de esas puertas tiene medicion registrada para Strix Halo. No hay decodificacion especulativa (marcada como "not applicable"), ni tool calling, ni "reasoning effort"; el modo de razonamiento y el soporte de imagen y audio figuran como "not determined".

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Razonamiento por cadenas de pensamiento heredado de la destilacion de DeepSeek-R1 (el estado del modo "thinking" figura como no determinado en la tarjeta).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: no aplicable segun la tarjeta.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no determinada.
- Entrada y salida de audio: no determinadas.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente local de razonamiento en un equipo con Ryzen AI Max+ 395: el modelo se sirve via `loom-serve` o Lemonade y responde por HTTP en `127.0.0.1:8080`, lo que permite integrarlo en herramientas de escritorio sin depender de la nube y con 40.960 tokens de contexto para pegar documentos extensos.
- Analisis de documentos largos en local: con 40.960 tokens de ventana se pueden procesar informes, contratos o expedientes completos en una sola peticion, util en entornos con requisitos de confidencialidad donde no se quiere enviar el texto a un proveedor externo.
- Evaluacion de la cadena de herramientas Loom: el paquete sirve como banco de pruebas para validar `loom-port`, `loom-fetch` y `loom-serve` frente a llama.cpp con el mismo GGUF, midiendo las puertas de correccion (`golden`, `compare`, `kl`, `sampling`).
- Generacion de codigo asistida en el editor: el modelo base (DeepSeek-R1-Distill-Llama-70B) esta orientado a tareas de codigo y matematicas; con la API compatible con OpenAI puede conectarse a clientes que hablen ese protocolo, siempre que se respete el limite de 4.096 tokens de salida.
- Prototipado de agentes conversacionales multi-turno: aunque la tarjeta marca el tool calling como no aplicable, el contexto de 40.960 tokens permite mantener historiales largos en un bucle controlado por el cliente.
- Investigacion sobre ajustes "heretic": el checkpoint permite estudiar el efecto de la ablacion de rechazos en un modelo destilado de razonamiento, comparando respuestas con la version sin modificar del mismo modelo base.
- Despliegue en entornos ROCm sin llama.cpp: para equipos que ya usan el stack `hrx-system` y quieren servir modelos GGUF con un runtime nativo, este paquete evita compilar y mantener una capa adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguna de las puertas de correccion tiene evidencia registrada. Tampoco se proporcionan datos de MMLU, HumanEval, GSM8K ni similares para el checkpoint base.

## Requisitos de hardware

- VRAM/memoria estimada: un modelo de 70B en Q4_K_M ocupa del orden de 40 GB de pesos; en Strix Halo se usa memoria unificada del APU, no VRAM dedicada. La cifra exacta no esta disponible en la informacion proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la tarjeta.
- Compatibilidad con GPU de consumo: no hay datos para RTX 4090, A100, H100 ni otras; el paquete esta generado para el backend ROCm/hrx-system de AMD.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/...`) y `loom-fetch` para descargar el paquete. Se requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` porque la version publicada de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas.
- Ajustes de ejecucion recomendados por la tarjeta: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/fairy322-Total04-DeepSeek-R1-Distill-Llama-70B-heretic-i1-loom` | 70B | 40.960 tokens | Loom (ROCm/hrx-system), pesos GGUF Q4_K_M | MIT | Borrador, 0 descargas |
| `fairy322/Total04-DeepSeek-R1-Distill-Llama-70B-heretic-i1-GGUF` | 70B | no disponible | GGUF (llama.cpp y derivados) | MIT (segun el paquete derivado) | Modelo base del paquete |
| DeepSeek-R1-Distill-Llama-70B (original) | 70B | no disponible | safetensors / GGUF | MIT | Publicado por DeepSeek |

La comparativa se limita a estas tres entradas porque la informacion disponible no incluye datos de rendimiento ni especificaciones detalladas de alternativas. La diferencia clave del paquete Loom frente al GGUF de origen es el runtime: Loom genera kernels especificos para gfx1151, mientras que el GGUF se sirve con llama.cpp o derivados.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte de que los programas provienen de un commit concreto de `loom-port` y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, entre otras) tiene medicion registrada en Strix Halo, por lo que no hay garantia documentada de paridad con llama.cpp.
- Repositorio vacio en la practica: 0 descargas, 0 likes y tamano de 0,0 GB, lo que sugiere que los artefactos pueden no estar subidos o que el paquete es un esqueleto.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens, insuficiente para tareas que requieran respuestas muy largas o servicio multipeticion.
- Tool calling, decodificacion especulativa y "reasoning effort" figuran como no aplicables; el soporte de vision, audio y muestreo figura como no determinado.
- El ajuste "heretic" implica una ablacion deliberada de comportamientos de rechazo, lo que puede aumentar la probabilidad de respuestas no filtradas o inapropiadas; en produccion conviene anadir capas de moderacion externas.
- Riesgo de alucinacion propio de los modelos destilados de razonamiento de 70B, agravado por la ausencia de benchmarks publicados en esta ficha.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- Licencia MIT declarada en la tarjeta, pero la informacion disponible no detalla obligaciones adicionales del checkpoint base ni del ajuste "heretic".
- Dependencia de hardware muy especifico (AMD Strix Halo, gfx1151): no hay datos de funcionamiento en otras GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/fairy322-Total04-DeepSeek-R1-Distill-Llama-70B-heretic-i1-loom
- Modelo base (GGUF): https://huggingface.co/fairy322/Total04-DeepSeek-R1-Distill-Llama-70B-heretic-i1-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
