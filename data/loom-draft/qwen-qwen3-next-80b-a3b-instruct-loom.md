# loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom` es un paquete de ejecucion en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen/Qwen3-Next-80B-A3B-Instruct-GGUF` en su cuantizacion Q4_K_M. Lo genera la herramienta `loom-port` a partir de un GGUF de Qwen3-Next-80B-A3B-Instruct, un modelo MoE de Qwen con 80.000 millones de parametros totales y 3.000 millones activos, pensado para ejecutarse en GPU AMD Strix Halo.

El paquete no es un modelo nuevo ni un fine-tune: es un port de runtime que permite servir el GGUF original mediante `loom-serve` y la API OpenAI-compatible `/v1/chat/completions`, con un preset de contexto de 40.960 tokens y concurrencia de una peticion. Su relevancia es acotada: sirve como prueba de concepto de un runtime alternativo a llama.cpp sobre hardware Strix Halo, con rendimiento de decodificacion comparable (+2 % en prompts cortos y 2k, -11 % en 32k) y prefill entre un 13 % y un 20 % por debajo.

La ficha describe el paquete tal y como se publica, con 47 descargas, 0 likes, repositorio de 0,0 GB y licencia MIT, y advierte de que el runtime es un borrador no integrado aun en la version publicada de hrx-loom 0.3.0 ni en Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen3-Next-80B-A3B-Instruct; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 80.000 millones (segun el nombre del modelo base) |
| Parametros activos | 3.000 millones (segun el nombre del modelo base, sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (preset del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Next-80B-A3B-Instruct, un transformer con mezcla de expertos (MoE) de 80.000 millones de parametros totales y 3.000 millones activos por token, publicado por Qwen. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se incluye en esta ficha.

El elemento diferencial de este repositorio no es el modelo sino el runtime: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF Q4_K_M sin modificar los pesos, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El paquete expone un preset con `max_tokens` de 4.096, una peticion concurrente y opciones de servidor como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-compatible (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, segun el preset del paquete.
- Salida maxima de 4.096 tokens (`max_tokens` del preset).
- Concurrencia de una unica peticion simultanea.
- Tool calling: no determinado en la model card del paquete.
- Razonamiento o modo thinking: no aplicable segun la tabla de caracteristicas del paquete.
- Entrada de imagen y de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de runtimes alternativos en Strix Halo: comparar `loom-serve` frente a llama.cpp ROCm con el mismo GGUF, los mismos prompts y el mismo runner, usando las metricas de decodificacion y prefill publicadas (55,8 tok/s en prompt corto, 765,5 tok/s de prefill en documento de 1k).
- Pruebas de integracion con clientes OpenAI: el endpoint `/v1/chat/completions` permite apuntar un cliente existente a `http://127.0.0.1:8080` sin adaptar el codigo de aplicacion, util para validar compatibilidad de API.
- Analisis de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede procesar documentos extensos en una sola pasada, aunque el prefill cae a 695,3 tok/s en 32k.
- Prototipado de asistentes conversacionales sobre hardware AMD de escritorio: el paquete se distribuye via Lemonade (`lemonade pull`) y mediante `loom-fetch`, lo que simplifica el despliegue en equipos con GPU Strix Halo.
- Investigacion sobre cuantizacion Q4_K_M en modelos MoE de gran tamano: permite medir el impacto de la cuantizacion de 4 bits en un MoE de 80B con 3B activos en un entorno controlado.
- Banco de pruebas de desarrollo de kernels: el repositorio documenta gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) que sirven como marco para validar nuevos kernels generados por `loom-port`.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 55,8 | +2 % |
| Decode tok/s, contexto 2k | 54,3 | +2 % |
| Decode tok/s, contexto 32k | 39,8 | -11 % |
| Prefill tok/s, documento 1k | 765,5 | -15 % |
| Prefill tok/s, documento 2k | 839,0 | -13 % |
| Prefill tok/s, documento 8k | 783,4 | -20 % |
| Prefill tok/s, documento 16k | 789,8 | -14 % |
| Prefill tok/s, documento 32k | 695,3 | -15 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras), sin ajuste fino de parametros en ninguno de los dos motores, Loom con espera activa y llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion realizada el 2026-12-20 en el runner X2-LA03-S01-D04. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 80.000 millones de parametros en Q4_K_M, lo que implica del orden de 40-45 GB de pesos, aunque la informacion proporcionada no confirma la cifra.
- GPU objetivo: AMD Strix Halo (runners AMD DevLab Dispatch a 85 W); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el unico hardware validado en la informacion es Strix Halo.
- Opciones de despliegue: `loom-serve` (build desde el commit `85a695125d` de loom-port), Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom`) y `loom-fetch` para descarga. La version publicada de hrx-loom 0.3.0 no puede servir estos programas.
- Latencia y throughput: decodificacion de 39,8 a 55,8 tok/s segun contexto; prefill de 695,3 a 839,0 tok/s segun longitud del documento; una peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom | 80B totales / 3B activos | 40.960 tokens (preset) | MIT | GGUF Q4_K_M empaquetado en Loom | Runtime experimental para Strix Halo |
| Qwen/Qwen3-Next-80B-A3B-Instruct-GGUF | 80B totales / 3B activos | no disponible | no disponible | GGUF | Modelo base sin modificar; sirve como referencia |
| llama.cpp ROCm b1412 con el mismo GGUF | 80B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | no disponible | GGUF | Motor de comparacion; mejor prefill, peor decode en contexto corto |

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Correccion sin evidencia: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a una peticion simultanea, lo que restringe el uso en produccion con multiples usuarios.
- Contexto efectivo de 40.960 tokens por peticion, inferior a los 65.536 configurados en la comparacion con llama.cpp.
- Decodificacion especulativa no disponible: el GGUF no incluye cabecera MTP y no hay drafter publicado para este modelo.
- Tool calling y muestreo sin determinar en la model card.
- Idiomas soportados no disponibles.
- Rendimiento de prefill entre un 13 % y un 20 % por debajo de llama.cpp, con caida adicional en contexto de 32k (-11 % en decode).
- Licencia MIT declarada en el paquete, pero la licencia y condiciones del modelo base no se detallan en la informacion proporcionada; conviene verificar la licencia de Qwen3-Next antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50635980307
