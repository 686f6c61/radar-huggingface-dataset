# loom-draft/empero-ai-Qwythos-9B-v2-loom

## Resumen

`loom-draft/empero-ai-Qwythos-9B-v2-loom` es un paquete de distribucion en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `empero-ai/Qwythos-9B-v2-GGUF`, en su variante `Qwythos-9B-v2-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), orientada al ecosistema Loom sobre ROCm/hrx-system y, segun las etiquetas, a hardware AMD Strix Halo.

No es un modelo nuevo: es un empaquetado de ejecucion para servir un modelo de 9B ya existente mediante `loom-serve` o Lemonade con una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es de infraestructura: permite ejecutar el checkpoint GGUF en GPUs AMD con un runtime alternativo a llama.cpp, con mejoras medidas de prefill (hasta +59 % en documentos de 1k tokens) y paridad en decode.

La informacion disponible es escasa en cuanto al modelo subyacente (arquitectura, datos de entrenamiento, benchmarks de calidad) y se centra en el rendimiento del runtime y en las caracteristicas del paquete Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 9B, detalles no publicados en la informacion disponible) |
| Parametros totales | 9B (segun el nombre del modelo base `Qwythos-9B-v2`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |
| Hardware objetivo | AMD Strix Halo (runtime ROCm/hrx-system) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo base `empero-ai/Qwythos-9B-v2-GGUF`. La informacion proporcionada solo describe el empaquetado: programas `.loom` generados por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`), con backports de runtime de `loom-port`.

El paquete se distribuye como runtime en estado de borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia; es necesario compilar `loom-serve` desde el mismo commit de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. El checkpoint GGUF subyacente no se modifica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Maximo de 4.096 tokens de salida por defecto (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Muestreo (sampling): no determinado en la informacion disponible.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta segun la tarjeta.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI con `loom-serve` o Lemonade y consumirlo desde clientes estandar mediante `curl` o SDKs de OpenAI, sin recompilar el modelo.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de hasta 1.601,8 tok/s en documentos de 2k tokens, es adecuado para resumir o extraer informacion de documentos extensos en una sola peticion.
- Prototipado de aplicaciones de chat sobre hardware de escritorio AMD: la cuantizacion Q4_K_M reduce los requisitos de memoria y permite ejecutar un modelo de 9B en equipos con GPU integrada de gran ancho de banda.
- Evaluacion de runtimes alternativos: util para comparar el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones, como hace la propia tarjeta.
- Integracion en pipelines de inferencia local con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a frameworks que esperan ese contrato sin cambios de codigo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion y uso comercial, siempre que se respeten las condiciones del modelo base.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`), medido en AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y las mismas peticiones (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 38,6 | +0 % |
| Decode tok/s, contexto 2k | 38,3 | +1 % |
| Decode tok/s, contexto 32k | 32,0 | +0 % |
| Prefill tok/s, documento 1k | 1.529,7 | +59 % |
| Prefill tok/s, documento 2k | 1.601,8 | +58 % |
| Prefill tok/s, documento 8k | 1.542,4 | +49 % |
| Prefill tok/s, documento 16k | 1.375,7 | +37 % |
| Prefill tok/s, documento 32k | 1.047,8 | +14 % |
| 4 streams, decode agregado | no medido | no aplicable |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Medicion del 2026-12-20 en runner X2-LA03-S01-D08, Linux, hrx-loom `loom-serve` desde `loom-port 85a695125d`. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la tarjeta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 9B en Q4_K_M requiere aproximadamente 5-6 GB de memoria para los pesos, mas el espacio de la cache KV para hasta 40.960 tokens de contexto.
- GPU objetivo segun la tarjeta: AMD Strix Halo (GPU integrada con memoria unificada), a 85 W de limite de potencia en las mediciones.
- Compatibilidad con GPU de consumo: el paquete esta orientado a AMD Strix Halo; no se indica soporte para NVIDIA ni para otras GPU de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull loom-draft/empero-ai-Qwythos-9B-v2-loom`), `loom-fetch` para descargar el paquete. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven el paquete todavia.
- Latencia y throughput: decode de 38,6 tok/s en prompt corto, 38,3 tok/s a 2k de contexto y 32,0 tok/s a 32k; prefill entre 1.047,8 y 1.601,8 tok/s segun la longitud del documento (Strix Halo, 85 W).

## Comparativa con modelos similares

| Aspecto | Qwythos-9B-v2 (paquete Loom) | llama.cpp ROCm con el mismo GGUF | Modelos de 9B en Q4_K_M (generico) |
|---|---|---|---|
| Parametros | 9B | 9B | 9B |
| Contexto | 40.960 tokens | 65.536 tokens configurados (`-c 65536`) | variable |
| Decode (prompt corto) | 38,6 tok/s | ~38,6 tok/s (empate) | no disponible |
| Prefill (documento 1k) | 1.529,7 tok/s | ~962 tok/s (Loom +59 %) | no disponible |
| Licencia | MIT | MIT (runtime) | variable |
| Disponibilidad | paquete Loom en Hugging Face, runtime en borrador | ampliamente disponible | no disponible |

No se dispone de datos para comparar con otros modelos de la misma categoria en calidad (benchmarks de razonamiento, codigo o matematicas).

## Limitaciones y advertencias

- Runtime en estado de borrador: requiere compilar `loom-serve` desde un commit concreto de `loom-port`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo.
- Concurrencia de 1 peticion: no es adecuado para cargas con multiples usuarios simultaneos sin escalado externo.
- Maximo de 4.096 tokens de salida por defecto (preset `max_tokens`): puede limitar respuestas largas si no se ajusta.
- Sin soporte de entrada de imagen en Loom, aunque el modelo original si la soporta.
- Tool calling, razonamiento y muestreo figuran como "no determinados": no hay garantia de que funcionen en este paquete.
- Puertas de correccion sin evidencia (`kernel_tests`, `golden`, `compare`, `kl`): no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Sin datos de sesgos, alucinacion ni cobertura idiomatica del modelo base en la informacion disponible.
- Licencia MIT del paquete: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `empero-ai/Qwythos-9B-v2-GGUF`.
- El tamano del repo figura como 0,0 GB en los metadatos, lo que no refleja el tamano real de los pesos; puede indicar metadatos incompletos o pesos no incluidos en el repositorio.
- Las mediciones de rendimiento corresponden a un unico tipo de hardware (AMD Strix Halo a 85 W) y no son extrapolables a otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwythos-9B-v2-loom
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-v2-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50554624092
