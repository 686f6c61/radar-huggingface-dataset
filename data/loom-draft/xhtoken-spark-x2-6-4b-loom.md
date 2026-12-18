# loom-draft/XHToken-Spark-X2.6-4B-loom

## Resumen

XHToken-Spark-X2.6-4B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `XHToken/Spark-X2.6-4B-GGUF`, en su variante cuantizada `Spark-X2.6-4B-Q4_K_M.gguf`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una reempaquetadura del checkpoint base de XHToken para el runtime Loom de AMD (ROCm/hrx-system), orientada a GPUs integradas Strix Halo (gfx1151).

El paquete se publica como borrador ("draft runtime"): los programas se generaron con el commit `c78994a957` de loom-port, compilado contra ROCm/hrx-system `4804a0259e`, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos. Segun la model card, las mediciones de rendimiento y las puertas de correccion para Strix Halo aun no se han vuelto a medir.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de 4B en cuantizacion Q4_K_M sobre hardware AMD Strix Halo mediante una API compatible con OpenAI (`/v1/chat/completions`), con un contexto declarado de 40.960 tokens por peticion y 4.096 tokens maximos de salida. El modelo tiene 53 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF base; no se detalla en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo, Spark-X2.6-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | XHToken/Spark-X2.6-4B-GGUF @ `0e4e6b1` |
| Generador | loom-port `c78994a957`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Spark-X2.6-4B (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO). Todo lo que se documenta en esta ficha corresponde al envoltorio Loom, no al entrenamiento del modelo.

El envoltorio Loom consiste en programas `.loom` generados automaticamente por `loom-port` (el generador, sin LLM en el bucle) a partir del GGUF `Spark-X2.6-4B-Q4_K_M.gguf`, junto con `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El runtime expone una API estilo OpenAI y permite opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).

La tarjeta incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF. Para Strix Halo, todas aparecen como "not yet re-measured", es decir, sin evidencia registrada en esta publicacion.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con 4.096 tokens maximos de salida.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta.
- Razonamiento / thinking: estado "not determined".
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined" en la tarjeta, aunque existe una puerta `sampling` definida para verificarlo.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, de modo que cualquier cliente compatible con OpenAI puede conectarse a `http://127.0.0.1:8080` sin adaptadores adicionales.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir o extraer informacion de documentos de decenas de miles de tokens en una sola peticion, siempre que la salida se mantenga por debajo de 4.096 tokens.
- Evaluacion de runtimes alternativos frente a llama.cpp: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) estan disenadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que convierte este paquete en un banco de pruebas para validar el backend antes de adoptarlo.
- Prototipado de aplicaciones de chat con un modelo de 4B en Q4_K_M: el tamano reducido del checkpoint permite iterar rapido en un equipo de sobremesa con GPU integrada, con un unico hilo de peticiones.
- Integracion en pipelines locales de generacion de texto por lotes: al ser un servidor HTTP local con API OpenAI, puede encadenarse desde scripts o herramientas que ya hablen ese protocolo, procesando las peticiones de forma secuencial (concurrencia 1).
- Banco de pruebas para desarrollo de kernels GPU: el repositorio incluye `REPORT.md` con el procedimiento de medicion y las puertas `kernel_tests`, `consistency` y `spec`, utiles para quien contribuya al runtime Loom o verifique la correccion de kernels generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que ninguna de las puertas de correccion tiene ejecucion registrada para esa plataforma. Tampoco se proporcionan datos de MMLU, HumanEval, GSM8K ni similares para el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es un 4B en Q4_K_M, lo que en la practica ronda los 2,5-3 GB de pesos, pero la tarjeta no publica una cifra de memoria del pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma referenciada en la tarjeta.
- Cabe en GPU consumer: si, en GPUs integradas Strix Halo; no se documenta compatibilidad con NVIDIA ni con otras GPUs AMD.
- Opciones de despliegue:
  - Lemonade: `lemonade pull loom-draft/XHToken-Spark-X2.6-4B-loom` (segun la tarjeta, las versiones publicadas de Lemonade todavia no pueden servir estos programas).
  - `hrx-loom` 0.3.0: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:loom-draft/XHToken-Spark-X2.6-4B-loom:chat --output=Spark-X2.6-4B` y `loom-serve --model=Spark-X2.6-4B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
  - `loom-serve` compilado desde el commit de loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, necesario mientras no exista una release de hrx-loom que incluya esa revision.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo aun no se han repetido para este paquete.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Spark-X2.6-4B ni de sus alternativas en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| XHToken-Spark-X2.6-4B-loom | 4B | 40.960 tokens | MIT | Loom (GGUF Q4_K_M empaquetado), runtime hrx-loom |
| XHToken/Spark-X2.6-4B-GGUF | 4B | no disponible | MIT (segun el paquete derivado) | GGUF, ejecutable con llama.cpp |
| Otros modelos de 4B en GGUF | 4B | no disponible | variable | GGUF, llama.cpp / Ollama |

La diferencia principal frente al checkpoint base no es de calidad del modelo, sino de runtime: este repositorio ofrece programas Loom para AMD Strix Halo, mientras que el GGUF original esta pensado para llama.cpp.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system (`4804a0259e`) con backports de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde el commit `c78994a957` o esperar una release que lo incluya.
- Sin evidencia de correccion registrada: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo; no hay garantia verificada de equivalencia con llama.cpp en esta plataforma.
- Rendimiento sin medir: no hay cifras de latencia ni throughput para este paquete en Strix Halo.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor con carga paralela.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y comportamiento de muestreo figuran como "not determined".
- Sin soporte de imagen, audio ni decodificacion especulativa (marcados como "not applicable").
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo o tasas de alucinacion del modelo base.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del checkpoint base `XHToken/Spark-X2.6-4B-GGUF` de forma independiente.
- Dependencia de hardware: el paquete esta orientado a AMD Strix Halo (gfx1151); no se documenta funcionamiento en otras GPUs.
- El modelo base es de terceros; este repositorio solo aporta el envoltorio de despliegue y no ha modificado los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/XHToken-Spark-X2.6-4B-loom
- Checkpoint base: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
