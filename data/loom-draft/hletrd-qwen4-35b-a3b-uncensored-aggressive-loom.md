# loom-draft/hletrd-Qwen4-35B-A3B-Uncensored-Aggressive-loom

## Resumen

`loom-draft/hletrd-Qwen4-35B-A3B-Uncensored-Aggressive-loom` es un paquete de despliegue en formato Loom (`.loom`) generado por `loom-port` a partir del checkpoint GGUF `hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo: es una reempaquetadura del GGUF original en programas Loom y una tarjeta `model.json`, pensada para ejecutar el modelo en GPUs AMD mediante la pila `hrx-loom` / ROCm hrx-system. El autor del paquete es `loom-draft` y el modelo base procede del usuario `hletrd` (todo apunta a un fine-tune "uncensored" de un supuesto Qwen4-35B-A3B, del que no se aportan detalles de arquitectura ni de entrenamiento).

Su relevancia es de nicho: sirve para probar el runtime Loom en hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) con un modelo MoE grande cuantizado a 4 bits, aprovechando la memoria unificada del chip. La tarjeta advierte de que los programas se generaron con un commit concreto de `loom-port` (`85a695125d`) y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos, por lo que es necesario compilar `loom-serve` desde ese mismo commit.

El paquete expone una API compatible con OpenAI en `/v1/chat/completions`, con contexto de 40 960 tokens, un maximo de 4 096 tokens de salida y concurrencia de 1 peticion. Las mediciones de rendimiento y las puertas de correccion frente a llama.cpp no se han vuelto a medir en esta tarjeta, por lo que no hay evidencia publicada de rendimiento ni de calidad numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (segun el nombre, MoE con 35B totales y 3B activos; no confirmado en la tarjeta) |
| Parametros totales | no disponible (el nombre sugiere 35B) |
| Parametros activos | no disponible (el nombre sugiere 3B) |
| Longitud de contexto | 40 960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete es formato Loom |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`weights.loom`, `program/*.loom`, `tokenizer.json`, `llm_config.json`, `model.json`) derivado de GGUF Q4_K_M |

## Arquitectura y entrenamiento

La tarjeta no describe la arquitectura del modelo base mas alla de lo que sugiere su nombre comercial (Qwen4, 35B totales, 3B activos), ni detalla el dataset, el numero de tokens de entrenamiento, el proceso de fine-tuning o si hubo RLHF/DPO. Lo unico documentado es el pipeline de conversion: `loom-port` en el commit `85a695125d`, sin LLM en el bucle, traduce el GGUF `Qwen4-35B-A3B-Uncensored-Aggressive-Q4_K_M.gguf` a programas Loom compilados contra ROCm `hrx-system` en el commit `cffb8e5e85` con backports del propio `loom-port`.

La innovacion tecnica del paquete no esta en el modelo, sino en el runtime: Loom compila kernels especificos para la arquitectura AMD de destino y ofrece un servidor compatible con la API de OpenAI. La tarjeta documenta la existencia de pruebas (`gates.sh`) que comparan las distribuciones de salida frente a llama.cpp (token de referencia greedy, top-5 log-probs, divergencias en empates, KL frente a la matematica exacta del GGUF en f32, consistencia concurrente, tool calling multirrueda, muestreo y logits de host), pero para Strix Halo todas aparecen como "not yet re-measured".

## Capacidades

- Generacion de texto conversacional via `/v1/chat/completions` con formato de mensajes tipo OpenAI.
- Ventana de contexto de 40 960 tokens por peticion y hasta 4 096 tokens de salida (valor `max_tokens` del preset).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado no determinado en la tarjeta ("not determined").
- Razonamiento / thinking: estado no determinado en la tarjeta; hay pruebas previstas (`agent_think_off`, `reasoning`, `reasoning effort`) pero no se han ejecutado.
- Entrada de imagen: no soportada por Loom, aunque el modelo base la tiene según la propia tarjeta.
- Audio: no aplicable.
- Muestreo (`temperature`, `top_k`, `seed`, penalizaciones): estado no determinado en esta tarjeta.

## Casos de uso

- Experimentacion en hardware AMD Strix Halo: el paquete esta pensado para ejecutarse con Ryzen AI Max+ 395 (gfx1151) usando memoria unificada; es el escenario principal documentado y el motivo por el que se generan kernels especificos para esa GPU.
- Pruebas del runtime Loom frente a llama.cpp: el ecosistema define puertas de fidelidad numerica (top-5 log-probs, KL frente a f32, consistencia concurrente) que permiten validar la compatibilidad de las salidas del paquete con el GGUF de referencia en un mismo prompt.
- Integracion mediante API OpenAI-like: al exponer `/v1/chat/completions` en el puerto 8080, se puede apuntar a `127.0.0.1:8080` desde clientes existentes (curl, SDK de OpenAI, etc.) sin reescribir el codigo de integracion.
- Chat con contexto largo en una sola maquina: con 40 960 tokens de contexto se pueden pasar documentos medianos (la tarjeta menciona pruebas hasta 32k en `golden`) para crear un asistente de lectura local sin subir datos a la nube.
- Desarrollo sobre Lemonade cuando se publique la version compatible: la tarjeta indica `lemonade pull loom-draft/...` como via de instalacion una vez que `hrx-loom` incluya el commit de referencia, lo que encajaria en un flujo de trabajo local con un servidor de modelos unificado.
- Evaluacion de fine-tunes "uncensored": al ser un paquete derivado de un GGUF `hletrd` sin filtros editoriales, puede servir para comparar su comportamiento frente al modelo Qwen original en laboratorio, siempre con cautela por la ausencia de documentacion de entrenamiento.
- Referencia para desarrollar `loom-port`: el propio paquete incluye `REPORT.md` y `info.json` con el proceso de generacion, versiones y parametros, por lo que es un ejemplo util si se quiere portar otro GGUF a Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta de Strix Halo marca tanto la seccion de rendimiento frente a llama.cpp como todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K, velocidad de decodificacion ni tiempo de primera token para este paquete.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395 con memoria unificada. No hay soporte documentado para otras GPUs (NVIDIA, AMD discretas, Apple Silicon) en esta tarjeta.
- VRAM: no se da una cifra concreta. El modelo base es GGUF Q4_K_M y, por el nombre, MoE de 35B totales, lo que tipicamente situa el checkpoint en la veintena de GB; la ausencia de mediciones impide confirmar el uso real en Strix Halo.
- Consumidor: el hardware objetivo es un APU de escritorio/movil con memoria unificada (128 GB en las configuraciones tope), no una GPU consumer NVIDIA o AMD discreta.
- Despliegue: `hrx-loom 0.3.0` con `loom-fetch` y `loom-serve`, o Lemonade (`lemonade pull ...`), siempre que `loom-serve` se compile desde el commit `85a695125d` de `loom-port` porque las versiones publicadas no pueden servir aun estos programas. Para `loom-serve` se recomienda `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y rendimiento: no disponibles. La tarjeta remite a `REPORT.md` para el detalle, pero no incorpora cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| `hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF` (modelo base) | no disponible (sugiere 35B totales / 3B activos) | no disponible | no disponible | GGUF Q4_K_M |
| `loom-draft/hletrd-Qwen4-35B-A3B-Uncensored-Aggressive-loom` (esta ficha) | no disponible | 40 960 | MIT | Loom, runtime `hrx-loom` |
| Otros paquetes Loom del mismo repositorio | no disponible | variable | no disponible | Loom |

No se identifican alternativas publicas equivalentes con datos verificables en la informacion proporcionada. La busqueda web no devolvio resultados relacionados con este runtime ni con el modelo base (los resultados se refieren a Loom, la aplicacion de grabacion de video/ropa), por lo que no es posible ofrecer una comparativa de rendimiento con llama.cpp, vLLM u otras implementaciones.

## Limitaciones y advertencias

- Paquete en estado "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin mediciones: rendimiento y puertas de correccion frente a llama.cpp no se han vuelto a medir en Strix Halo. No hay evidencia propia de que la salida coincida con la del GGUF original.
- Concurrencia limitada a 1 peticion: no apto para servidores con trafico concurrente elevado.
- Salida maxima de 4 096 tokens: insuficiente para tareas que requieran respuestas muy largas.
- Vision no soportada en Loom pese a que el modelo base, segun la tarjeta, si admite imagenes. Ademas, la propia puerta `vision` figura como "not yet re-measured".
- Estado de tool calling, razonamiento, muestreo y penalizaciones sin determinar en esta tarjeta.
- Modelo base con sufijo "Uncensored-Aggressive": por definicion, los fine-tunes sin censura suelen relajar los rechazos de seguridad, por lo que puede generar contenido sensible o inapropiado. No hay documentacion sobre el dataset ni sobre las tecnicas de entrenamiento, lo que impide auditar sesgos.
- Idiomas no declarados: no se puede asumir soporte fiable en castellano u otros idiomas distintos del ingles.
- Licencia MIT declarada en la tarjeta del paquete, pero la licencia real del modelo base `hletrd` no aparece en la informacion disponible; conviene verificar la del GGUF original antes de uso comercial.
- Riesgo de alucinacion desconocido: sin benchmarks ni evaluaciones de calidad publicadas.
- Dependencia de hardware concreto: los kernels se compilan para AMD y no hay garantia de portabilidad a otras GPU.
- Riesgo de reproducibilidad: la tarjeta apunta a un commit concreto de `loom-port`/`hrx-system`; cambios futuros en esas herramientas pueden invalidar el paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/hletrd-Qwen4-35B-A3B-Uncensored-Aggressive-loom
- Modelo base (GGUF): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port de referencia: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Modelos comparables en la busqueda web: no disponible (los resultados devueltos por la busqueda corresponden a productos ajenos al ambito de IA).
