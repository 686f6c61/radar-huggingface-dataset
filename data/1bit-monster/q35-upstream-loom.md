# 1bit-MONSTER/q35-upstream-loom

## Resumen

La ficha describe `1bit-MONSTER/q35-upstream-loom`, un paquete de despliegue en formato Loom (programas `.loom` y tarjeta `model.json`) construido sobre el checkpoint GGUF cuantizado `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` del repositorio `unsloth/Qwen3.5-35B-A3B-MTP-GGUF`. Lo publica el usuario 1bit-MONSTER el 2 de diciembre de 2026 y su última actualización data del 28 de diciembre de 2026. El modelo base es Qwen3.5-35B-A3B en su variante MTP (multi-token prediction), derivada de la familia Qwen3.5 con arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales y unos 3.000 millones activos, según la nomenclatura del propio identificador.

El paquete resuelve un problema concreto de ingeniería: ofrecer una cuantización de referencia para ejecutar el modelo en hardware AMD integrado (Ryzen AI Max+ 395, nombre en clave "Strix Halo", GPU Radeon 8060S) con el motor Loom sobre ROCm y HRX, sin modificar el GGUF original. El autor documenta una metodología de selección de cuantización basada en divergencia KL frente al checkpoint BF16 de referencia, con umbral de acierto de top-1 del 95 %, y elige `UD-Q4_K_XL` (22,85 GB, 96,28 % ± 0,30 % de coincidencia top-1) como el punto de equilibrio.

Es relevante ahora porque incluye mediciones comparativas entre Loom y llama.cpp ROCm en la misma máquina, con mejoras de hasta +44 % en decodificación a 2k de contexto, +112 % en prefill de 16k y +91 % en prefill de 2k. El pipeline declarado en Hugging Face es `image-text-to-text` y las etiquetas incluyen `vision`, `speculative-decoding` y `dflash`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer; variante MTP (multi-token prediction) de Qwen3.5; el paquete Loom aporta decodificacion especulativa DFlash con profundidad 3 |
| Parametros totales | 35B (segun el identificador del modelo base `Qwen3.5-35B-A3B-MTP`) |
| Parametros activos | 3B (sufijo `A3B`) |
| Longitud de contexto | no disponible en la informacion proporcionada; las mediciones del autor cubren hasta 32.000 tokens de contexto (columnas `decode_32k` y `prefill_32k`) |
| Tipos de cuantizacion | GGUF con cuantizacion `UD-Q4_K_XL` (22,85 GB) como paquete principal; el autor mide tambien `Q8_0` (37,80 GB), `local-Q3_K_M` (17,15 GB) y la referencia BF16 dividida en 2 shards (71,07 GB) |
| Idiomas soportados | no disponible en la informacion proporcionada (el campo de idiomas del repo figura como "no disponibles") |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (checkpoint no modificado) empaquetado como paquete Loom (`.loom` y `model.json`) |
| Tamano del paquete | 22,85 GB para el archivo `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` |
| Pipeline | `image-text-to-text` (vision y texto) |
| Metrica de fidelidad | 0,0103 de divergencia KL media frente a BF16; 96,28 % ± 0,30 % de coincidencia de token top-1 sobre 16 ventanas de 512 tokens de `wikitext-2-raw` |

## Arquitectura y entrenamiento

El modelo base `Qwen3.5-35B-A3B-MTP` es un Mixture-of-Experts de la familia Qwen3.5 con 35.000 millones de parametros totales y 3.000 millones activos por token, mas una cabeza de prediccion multi-token (MTP). La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron etapas de RLHF, DPO o refuerzo por reglas; tampoco se describe la implementacion exacta del enrutador ni el numero de expertos por capa.

El valor diferencial de este repositorio es el paquete de despliegue "Loom" para el checkpoint GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` generado con la herramienta `loom-skills` en un AMD Ryzen AI Max+ 395. El autor documenta un proceso de seleccion de cuantizacion reproducible: referencias logit contra la BF16 de dos shards (`sha256 d6583422...`), evaluacion con `llama-perplexity --kl-divergence` sobre `wikitext-2-raw` en CPU (`-ngl 0 -t 4`, 16 ventanas de 512 tokens), y umbral de aceptacion de coincidencia top-1 ≥ 95 % con al menos un error estandar de margen. Con esa regla, `UD-Q4_K_XL` quedaria en 96,28 % ± 0,30 % (mas de cuatro errores estandar por encima del umbral) frente al 97,38 % ± 0,25 % de `Q8_0` (37,80 GB) y al 87,70 % ± 0,51 % de un `Q3_K_M` local sin imatrix (17,15 GB), que queda por debajo del estandar del autor.

En el apartado de decodificacion especulativa, el paquete habilita DFlash con profundidad 3 para el flujo de un solo stream, y el servidor `loom-serve` ofrece opciones de espera activa de completions (`completion_spin_ns=4294967295`) y de asignacion de memoria fija (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto en modo chat con plantilla conversacional y control de thinking opcional (`enable_thinking` en `chat_template_kwargs`); las etiquetas de razonamiento internas del modelo no se detallan en la informacion disponible.
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`, etiqueta `vision`), dentro de un backend de chat compatible con la API OpenAI de `/v1/chat/completions`.
- Decodificacion especulativa DFlash con profundidad 3, que acelera la generacion de un solo flujo sin cambiar el checkpoint GGUF.
- Servicio multipeticion con hasta 4 streams concurrentes en el backend `loom-serve`, con agregado de decodificacion de 164,8 tokens/s.
- Razonamiento en contextos largos de hasta 32.000 tokens en las mediciones publicadas (prefill y decode).
- Pipelines de prefill de documentos largos de entre 1k y 32k tokens, con velocidades de 2.089 a 2.680 tokens/s.
- Flujo de distribucion reproducible con `loom-fetch huggingface:1bit-MONSTER/q35-upstream-loom:chat --materialize=copy` y materializacion de ficheros del paquete en un directorio de salida.

## Casos de uso

- Asistentes conversacionales tecnicos sobre AMD Strix Halo: usaria el paquete Loom con `loom-serve --device=amdgpu://` y `completion_spin_ns=4294967295` para mantener un modelo 35B MoE en un equipo Ryzen AI Max+ 395 con 22,85 GB de cuantizacion `UD-Q4_K_XL`, aprovechando que la cuantizacion mantiene un 96,28 % de coincidencia top-1 frente al BF16.
- Procesamiento de documentos largos en local: con prefill de 2.680 tokens/s a 8k de contexto y 2.089 tokens/s a 32k, el modelo es adecuado para tareas de resumen, extraccion y Q&A sobre manuales tecnicos dentro de una ventana de 32k.
- Servicios de chat multiusuario en un mismo host: con 4 streams simultaneos y 164,8 tokens/s agregados, se pueden atender varias sesiones concurrentes de asistencia tecnica sin escalar a GPUs dedicadas.
- Despliegue en entornos de investigacion con huella de memoria restringida: la variante `Q3_K_M` local (17,15 GB) sirve cuando no cabe la cuantizacion recomendada, asumiendo una perdida de fidelidad (87,70 % de top-1 coincidente) que el autor considera por debajo de su estandar.
- Integracion con clientes OpenAI-compatibles: el endpoint `/v1/chat/completions` acepta el modelo "Qwen/Qwen3.5-35B-A3B" y permite conectar herramientas ya existentes (por ejemplo, entornos de testing o scripts de evaluacion) sin adaptar la API.
- Generacion asistida de codigo y explicaciones tecnicas en un entorno de desarrollo sin GPU dedicada, con cuantizacion de 22,85 GB cargada en un equipo Strix Halo.
- Despliegue de vision y lenguaje para tareas de conversacion sobre imagenes dentro del pipeline `image-text-to-text` que elpaquete declara.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento del paquete Loom frente a llama.cpp ROCm, en la misma maquina (AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04), con el mismo GGUF y los mismos prompts; para las filas de un solo flujo, Loom usa DFlash profundidad 3 y llama.cpp ROCm no usa drafting. Los valores son medianas de una sesion.

| Metrica | llama.cpp | Loom | Margen | Roofline | Loom % del roofline |
|---|---:|---:|---:|---:|---:|
| Decode tok/s, prompt corto | 62,5 | 86,0 | +38 % | 81,2 | 106 % |
| Decode tok/s, 2k de contexto | 52,8 | 75,8 | +44 % | 80,0 | 95 % |
| Decode tok/s, 32k de contexto | 41,1 | 43,2 | +5 % | 65,8 | 66 % |
| Prefill tok/s, documento 1k | 1321,1 | 2268,0 | +72 % | 8611,7 | 26 % |
| Prefill tok/s, documento 2k | 1281,2 | 2443,8 | +91 % | 8475,2 | 29 % |
| Prefill tok/s, documento 8k | 1298,3 | 2680,0 | +106 % | 7739,1 | 35 % |
| Prefill tok/s, documento 16k | 1159,3 | 2462,5 | +112 % | 6936,0 | 36 % |
| Prefill tok/s, documento 32k | 988,3 | 2089,2 | +111 % | 5743,8 | 36 % |
| 4 streams, decode agregado tok/s | 136,8 | 164,8 | +20 % | 322,5 | 51 % |

Tabla de fidelidad de cuantizaciones frente a BF16 (divergencia KL media y coincidencia top-1 sobre `wikitext-2-raw`):

| Fichero | Tamano | KLD media vs BF16 | Top-1 coincidente |
|---|---:|---:|---:|
| `Qwen3.5-35B-A3B-BF16-00001-of-00002.gguf` (referencia) | 71,07 GB (2 shards) | 0,0000 | 100,00 % |
| `Qwen3.5-35B-A3B-Q8_0.gguf` | 37,80 GB | 0,0043 | 97,38 ± 0,25 % |
| `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` (paquete principal) | 22,85 GB | 0,0103 | 96,28 ± 0,30 % |
| `Qwen3.5-35B-A3B-local-Q3_K_M.gguf` | 17,15 GB | 0,0774 | 87,70 ± 0,51 % |

El autor advierte que la carga media de la maquina durante la sesion oscilo entre 3,84 al inicio y 5,26 al final sobre 32 nucleos, con otras cargas activas. Los argumentos exactos del servidor llama.cpp ROCm no se registraron. No se publican benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 22,85 GB para la cuantizacion `UD-Q4_K_XL`, 37,80 GB para `Q8_0` y 17,15 GB para el `Q3_K_M` local. Los pesos GGUF se cargan en la GPU integrada Radeon 8060S del Ryzen AI Max+ 395 mediante el backend ROCm de Loom.
- GPU recomendada: la unica maquina con mediciones publicadas es AMD Ryzen AI Max+ 395 con Radeon 8060S Graphics y 32 nucleos de CPU, sistema Puppy 26.04. No se han documentado pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no hay mediciones publicadas en GPU de consumo dedicadas; el paquete esta orientado a GPU integrada AMD Strix Halo.
- Despliegue: Loom con `hrx-loom[hf]==0.3.0` y servidor `loom-serve` (backend ROCm, API OpenAI-compatible en `http://127.0.0.1:8080/v1/chat/completions`), usando `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
- En un host con `memlock` estandar de 8 MiB, el autor recomienda lanzar `loom-serve` mediante `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` (sin root, para que IREE use el proactor POSIX) o bien subir `ulimit -l`.
- Latencia y throughput: 86,0 tokens/s en decodificacion con prompt corto y DFlash 3; 75,8 tokens/s a 2k de contexto; 43,2 tokens/s a 32k; 2.089 a 2.680 tokens/s de prefill segun longitud; 164,8 tokens/s agregados con 4 streams.
- Comparativa de motor: frente a llama.cpp ROCm del mismo repositorio y configuracion por defecto, Loom gana en todas las filas publicadas, con margin +38 % a +44 % en decode y +72 % a +112 % en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plicacion de fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/q35-upstream-loom` (UD-Q4_K_XL) | 35B MoE (3B activos) | hasta 32k en mediciones | 96,28 % top-1 vs BF16; KLD 0,0103 | Apache-2.0 | Hugging Face, 124 descargas |
| `unsloth/Qwen3.5-35B-A3B-MTP-GGUF` (Q8_0) | 35B MoE | no disponible | 97,38 % top-1; KLD 0,0043; 37,80 GB | Apache-2.0 | Hugging Face |
| `Qwen3.5-35B-A3B-local-Q3_K_M.gguf` (generado localmente) | 35B MoE | no disponible | 87,70 % top-1; KLD 0,0774; 17,15 GB | Apache-2.0 | Generado con `llama-quantize` localmente |
| Referencia BF16 de dos shards | 35B MoE | no disponible | 100,00 %; KLD 0,0000; 71,07 GB | Apache-2.0 | Repositorio upstream sujetholista |

No se han documentado comparaciones del paquete Loom frente a otros motores de inferencia (vLLM, TGI, Ollama) en la informacion disponible. La unica comparativa de rendimiento publicada es frente a llama.cpp ROCm en la misma maquina.

## Limitaciones y advertencias

- La fidelidad de la cuantizacion `UD-Q4_K_XL` no es perfecta: 96,28 % ± 0,30 % de coincidencia de token top-1 respecto al BF16, con divergencia KL media de 0,0103 sobre `wikitext-2-raw`. En tareas sensibles a tokens exactos (codigo, matematicas) puede haber derivas frente al modelo original.
- Las mediciones de rendimiento provienen de una unica sesion en Linux (Puppy 26.04) con carga de fondo en la maquina (load average 3,84 a 5,26 sobre 32 nucleos) y con los argumentos del servidor llama.cpp ROCm sin registrar, por lo que los margenes de hasta +112 % deben leerse como indicativos, no como garantia reproducible.
- El margen del 106 % sobre roofline en decode con prompt corto se presenta como un outlier respecto al resto de filas (entre 26 % y 95 %), y el propio autor lo marca con una nota al pie; conviene no extrapolarlo a cargas reales.
- El rendimiento solo esta documentado sobre AMD Ryzen AI Max+ 395 con Radeon 8060S. No hay pruebas en A100, H100, RTX 4090 u otras GPUs, ni en CPU pura mas alla de la evaluacion de perplejidad.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no se puede comparar calidad de tarea con modelos de la misma categoria.
- No se detallan los datos de entrenamiento, sesgos conocidos, idiomas soportados, ni cualquir restriccion de uso derivada del modelo base. La licencia Apache-2.0 del paquete Loom no necesariamente coincide con la del modelo base original de Qwen, cuya licencia no se declara en esta ficha.
- El repositorio tiene 124 descargas y 0 likes, actualizado el 28 de diciembre de 2026; el paquete esta pensado para un backend concreto (Loom sobre ROCm) y el autor no documenta versiones para otros backends (Ollama, llama.cpp, vLLM, TGI).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/q35-upstream-loom
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-MTP-GGUF
- Documentacion del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Workflow `loom-skills`: https://github.com/loom-fun/loom-skills
- Sistema HRX/ROCm: https://github.com/ROCm/hrx-system
- Referencia de `wikitext-2-raw`: fichero `wikitext-2-raw` (sha256 `173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08`) documentado en la model card del autor.
