# 1bit-MONSTER/Flint-v1.1-GGUF-loom

## Resumen

Flint-v1.1-GGUF-loom es un paquete de despliegue para AMD Loom (`.loom` y `model.json`) que empaqueta el checkpoint GGUF `flint-v1.1-UD-Q4_K_XL.gguf` del repositorio `unsloth/flint-v1.1-GGUF`, sin modificar los pesos. Lo publica el usuario 1bit-MONSTER y su proposito es ofrecer una via de ejecucion del modelo sobre GPUs AMD, en concreto generado en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante el servidor `loom-serve` con API compatible con OpenAI.

El modelo subyacente es `flint-v1.1`, distribuido en formato GGUF por Unsloth y con licencia Apache 2.0. La ficha del paquete no documenta parametros, arquitectura ni datos de entrenamiento del modelo original; toda la informacion tecnica disponible se refiere al proceso de cuantizacion, a las mediciones de degradacion frente al BF16 de referencia y a las capacidades expuestas por el runtime Loom (contexto de 262.144 tokens, tool calling, modo de razonamiento siempre activo y 4 peticiones concurrentes).

Es relevante ahora porque documenta de forma inusualmente transparente la perdida de calidad de las cuantizaciones: el propio autor advierte que ninguna cuantizacion del repositorio alcanza su umbral de calidad del 95 % de coincidencia top-1 frente a BF16, y que este paquete concreto (UD-Q4_K_XL) se queda en un 82,40 %. Es, por tanto, un caso de estudio sobre evaluacion de cuantizaciones y sobre el ecosistema Loom para hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por peticion (segun runtime Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (este paquete); en el repo base: BF16, Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q3_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `flint-v1.1` (tipo de transformer, atencion, numero de capas o dimensiones) ni sobre su proceso de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO. La model card del paquete Loom no incluye ninguno de estos datos y se limita a describir el empaquetado y las pruebas de correccion del runtime.

Lo que si se documenta es el proceso de cuantizacion y su evaluacion. El paquete fija el fichero `flint-v1.1-UD-Q4_K_XL.gguf` (25,11 GB, sha256 `22053cd4…`) como referencia de pesos, y el autor publica una escala completa de cuantizaciones medida con `llama-perplexity --kl-divergence` de un fork de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw. La referencia es el BF16 del mismo repositorio y revision (3 shards, 79,63 GB, PPL 96,9237 ± 8,17503). La innovacion destacable no es del modelo sino del runtime: `loom-serve` expone un servidor OpenAI-compatible con kernels generados y verificados contra llama.cpp mediante puertas de correccion (kernel_tests 65/65, golden, compare, consistency, agent, sampling).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API `/v1/chat/completions` compatible con OpenAI.
- Tool calling en estilo OpenAI (`tools` y `tool_calls`), con bucle de agente multi-turno verificado contra la referencia de llama.cpp.
- Modo de razonamiento (etiquetas think) siempre activo; no existe control de esfuerzo de razonamiento ni opcion de desactivarlo en este preset.
- Contexto de hasta 262.144 tokens por peticion.
- Concurrencia de 4 peticiones simultaneas con consistencia verificada frente a ejecuciones aisladas.
- Muestreo configurable: `temperature`, `top_p`, `top_k` y `seed`, con primera distribucion de token equivalente a llama.cpp.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Sin soporte de entrada de imagen ni de audio; sin decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en hardware AMD: `loom-serve` expone un endpoint OpenAI-compatible sobre un Ryzen AI Max+ 395, lo que permite conectar clientes existentes (SDKs de OpenAI, interfaces de chat) sin adaptar el codigo, siempre que se acepte la degradacion de calidad del UD-Q4_K_XL.
- Agentes con tool calling en local: el bucle de agente multi-turno esta verificado (renderizado exacto del prompt, reutilizacion de historial y llamadas a herramientas validas), por lo que el modelo puede orquestar funciones externas en flujos de automatizacion sin salir de la maquina.
- Analisis de documentos largos: con 262.144 tokens de contexto por peticion, es adecuado para resumir, buscar y razonar sobre contratos, informes o bases de codigo completas en una sola pasada.
- Evaluacion comparativa de cuantizaciones: el repositorio publica una escala medida de KLD y coincidencia top-1 frente a BF16, lo que lo convierte en material util para investigar el impacto de la cuantizacion en modelos de este tamano.
- Prototipado de aplicaciones de razonamiento: el modo think siempre activo resulta adecuado para tareas de matematicas o logica en entornos de desarrollo donde la latencia no sea critica y no se necesite desactivar el razonamiento.
- Despliegue en estaciones de trabajo con GPU AMD: el paquete `.loom` evita la configuracion manual de llama.cpp en ROCm/HIP y ofrece un preset con pool de memoria fijo (`--pool_backing=fixed`) para asignaciones deterministas.
- Banco de pruebas de runtime: las puertas de correccion (kernel_tests, golden, compare, sampling) permiten usar este paquete para validar nuevas versiones del runtime Loom frente a llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Lo que si se publica es una medicion de fidelidad de cuantizacion frente al BF16 de referencia (16 ventanas de 512 tokens de wikitext-2, CPU, llama.cpp fork `345dbad3c`):

| Fichero | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| `flint-v1.1-BF16-00001-of-00003.gguf` (referencia) | 79,63 GB | 0,0000 | 100,00 % |
| `flint-v1.1-Q8_0.gguf` | 42,35 GB | 0,2520 | 88,11 ± 0,51 % |
| `flint-v1.1-UD-Q6_K_XL.gguf` | 36,37 GB | 0,2562 | 87,35 ± 0,52 % |
| `flint-v1.1-UD-Q5_K_XL.gguf` | 29,97 GB | 0,2963 | 85,91 ± 0,55 % |
| `flint-v1.1-UD-Q4_K_XL.gguf` (este paquete) | 25,11 GB | 0,3943 | 82,40 ± 0,60 % |
| `flint-v1.1-UD-Q3_K_XL.gguf` | 18,54 GB | 0,5749 | 73,55 ± 0,69 % |

Ninguna cuantizacion alcanza el umbral del 95 % de coincidencia top-1 fijado por el autor. La perplejidad del BF16 de referencia es 96,9237 ± 8,17503. No hay mediciones de throughput ni de latencia en Strix Halo: el autor indica explicitamente que no se ha medido rendimiento en ese dispositivo.

## Requisitos de hardware

- VRAM estimada: el fichero UD-Q4_K_XL ocupa 25,11 GB, por lo que la inferencia completa en GPU requiere al menos ese espacio mas la cache KV (dependiente del contexto; con 262.144 tokens sera muy superior). El BF16 de referencia ocupa 79,63 GB en 3 shards.
- GPU recomendadas: el paquete esta generado y verificado en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: el modelo base es demasiado grande para GPUs de consumo con 24 GB o menos en cuantizacion Q4; solo cabria en configuraciones con memoria unificada grande (Strix Halo) o en varias GPUs.
- Despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch huggingface:1bit-MONSTER/Flint-v1.1-GGUF-loom:chat`. El GGUF subyacente es compatible con llama.cpp, segun las pruebas de correccion del propio autor.
- Latencia y throughput: no disponibles; el autor declara que no se han medido en el dispositivo objetivo.
- Nota de configuracion: `--device=amdgpu://?completion_spin_ns=4294967295` activa espera activa en las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni benchmarks de tareas para `flint-v1.1`, por lo que no es posible compararlo con alternativas de la misma categoria. La unica comparacion documentada es interna, entre las distintas cuantizaciones del mismo modelo (ver la tabla de benchmarks): frente al BF16, el UD-Q4_K_XL pierde 17,60 puntos de coincidencia top-1 y multiplica por 0,3943 la divergencia KL.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| flint-v1.1 (UD-Q4_K_XL, este paquete) | no disponible | 262.144 tokens (runtime Loom) | Apache 2.0 | GGUF / `.loom` en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: el propio README advierte que este paquete esta "below our quality bar", con 82,40 % de coincidencia top-1 y KLD 0,3943 frente al BF16. Ninguna cuantizacion del repositorio alcanza el 95 %; para maxima calidad hay que usar el GGUF a precision completa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la degradacion medida de la distribucion de tokens sugiere mayor probabilidad de divergencias en tareas sensibles a la precision.
- Contexto y salida: aunque el runtime admite 262.144 tokens de contexto, la salida maxima esta limitada a 4.096 tokens por peticion y la concurrencia a 4 peticiones.
- Razonamiento no desactivable: el modo think esta siempre activo y no hay control de esfuerzo de razonamiento, lo que incrementa el consumo de tokens y la latencia en tareas simples.
- Sin soporte multimodal: no hay entrada de imagen ni de audio, ni decodificacion especulativa.
- Evidencia incompleta en la puerta de logits: la comprobacion `logits` (lectura de logits en host) figura como "no evidence", y la puerta `decision` aparece truncada en la informacion disponible.
- Rendimiento sin medir: no existen cifras de throughput ni latencia en Strix Halo, por lo que no se puede estimar capacidad de produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero se aplica al paquete y al modelo base; conviene verificar los terminos del repositorio `unsloth/flint-v1.1-GGUF`.
- Idiomas: no se documenta que idiomas soporta el modelo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/1bit-MONSTER/Flint-v1.1-GGUF-loom
- Modelo base GGUF: https://huggingface.co/unsloth/flint-v1.1-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
