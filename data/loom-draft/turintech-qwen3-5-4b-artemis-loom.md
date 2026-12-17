# loom-draft/turintech-Qwen3.5-4B-Artemis-loom

## Resumen

`loom-draft/turintech-Qwen3.5-4B-Artemis-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3.5-4B-Artemis-Q4_K_M.gguf`, publicado por el usuario `loom-draft`. No es un modelo nuevo: es una reempaquetado del modelo base `turintech/Qwen3.5-4B-Artemis-GGUF` (una variante de Qwen3.5 de 4B parametros) para el runtime Loom, orientado a GPU AMD con arquitectura Strix Halo (gfx1151).

El paquete lo genera la herramienta `loom-port` (commit `c78994a957`), construida contra `ROCm/hrx-system` (`4804a0259e`) con backports del runtime. Su relevancia es acotada: se trata de un borrador de runtime que no puede servirse todavia con la version publicada de `hrx-loom` 0.3.0 ni con Lemonade, y requiere compilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

El modelo subyacente es un Qwen3.5 de 4B parametros, cuantizado en Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por peticion, concurrencia de 1 peticion simultanea y un limite de 4.096 tokens de salida. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles de capas y atencion no disponibles |
| Parametros totales | 4B (segun el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3.5-4B-Artemis-Q4_K_M.gguf`); empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| Runtime objetivo | Loom sobre AMD Strix Halo (gfx1151), via `loom-serve` / Lemonade |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `turintech/Qwen3.5-4B-Artemis-GGUF`: no se detallan numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal), ni si emplea mezcla de expertos. Por el nombre, se trata de un Qwen3.5 de 4B parametros, pero no hay datos verificables en la informacion proporcionada sobre su configuracion de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

Lo que si esta documentado es el proceso de empaquetado: `loom-port` (generador automatico, sin LLM en el bucle) toma el GGUF sin modificar y produce programas `.loom`, un `weights.loom`, un `tokenizer.json`, un `llm_config.json` y un `model.json` con los hashes sha256 de los ficheros fuente. El paquete se genero con la version de tarjeta `loom-card/3` y el generador `7742274`. No se documenta ninguna innovacion tecnica del modelo en si (decodificacion especulativa marcada como "not applicable", effort de razonamiento "not applicable").

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion.
- Limite de 4.096 tokens de salida por defecto (preset `max_tokens`).
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta pensado para ejecutarse en GPU integradas gfx1151 (Ryzen AI Max+ 395) mediante `loom-serve`, lo que permite desplegar un modelo de 4B cuantizado en Q4_K_M sin GPU dedicada.
- Prototipado de chat conversacional con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite integrar el modelo en clientes existentes que hablen el protocolo de OpenAI, con hasta 40.960 tokens de contexto por peticion.
- Evaluacion de runtime Loom frente a llama.cpp: la tarjeta define gates de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) que permiten comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos largos de hasta ~40k tokens: util para resumen o extraccion sobre textos extensos en una unica peticion, siempre que el caso no requiera concurrencia ni salidas superiores a 4.096 tokens.
- Banco de pruebas para desarrolladores de `hrx-loom`: al requerir compilar `loom-serve` desde un commit concreto de `loom-port`, sirve como caso de prueba para validar backports del runtime antes de que se publiquen en una release.
- Integracion via Lemonade: el flujo `lemonade pull loom-draft/turintech-Qwen3.5-4B-Artemis-loom` esta documentado, aunque la tarjeta advierte de que Lemonade todavia no puede servir estos programas hasta que una release de `hrx-loom` incluya la revision necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un GGUF Q4_K_M de 4B parametros, el peso ronda los ~2,5-3 GB, pero la tarjeta no publica cifras de memoria.
- GPU objetivo: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395 con GPU integrada; el runtime se invoca con `--device=amdgpu://`.
- GPU consumer: no se documenta compatibilidad con NVIDIA ni con GPUs AMD discretas; el paquete esta orientado a Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull`), con la advertencia de que la release publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Ajustes de rendimiento documentados: `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/turintech-Qwen3.5-4B-Artemis-loom` | 4B | 40.960 tokens | Loom (`.loom`) sobre GGUF Q4_K_M | MIT | Borrador de runtime; requiere `loom-serve` compilado desde commit |
| `turintech/Qwen3.5-4B-Artemis-GGUF` | 4B | no disponible | GGUF | MIT | Publicado en Hugging Face; es el checkpoint fuente |
| `Qwen/Qwen3.5-4B` (modelo upstream referenciado en la tarjeta) | 4B | no disponible | no disponible | no disponible | Referenciado como `"model": "Qwen/Qwen3.5-4B"` en la peticion de ejemplo |

La comparativa se limita a estas tres entradas porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria (parametros, contexto, rendimiento o licencia). No hay cifras de rendimiento para comparar.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `c78994a957` con backports del runtime; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde el mismo commit.
- Sin evidencia de correccion: todos los gates de la tarjeta figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Tool calling y razonamiento sin determinar: ambos aparecen como "not determined", por lo que no se recomienda su uso en flujos de agentes o function calling en produccion.
- Sin soporte de imagen en Loom: aunque el modelo upstream tiene entrada de imagen, el runtime Loom no la soporta.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor con carga concurrente.
- Limite de 4.096 tokens de salida por defecto, insuficiente para generaciones largas sin ajustar el preset.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- Sesgos y alucinacion: no hay informacion especifica en la documentacion proporcionada; al ser un modelo de 4B cuantizado en Q4_K_M, cabe esperar la perdida de precision habitual de la cuantizacion, pero no se documenta.
- Repositorio sin uso registrado (0 descargas, 0 likes) y tamano de repo de 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o accesibles.
- La busqueda web no devolvio resultados relevantes sobre este modelo: los enlaces encontrados corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al runtime Loom de AMD.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/turintech-Qwen3.5-4B-Artemis-loom
- Modelo base (GGUF): https://huggingface.co/turintech/Qwen3.5-4B-Artemis-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit referenciado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
