# loom-draft/turintech-Nemotron-3.5-Bolt-E4B-Artemis-loom

## Resumen

`loom-draft/turintech-Nemotron-3.5-Bolt-E4B-Artemis-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Nemotron-3.5-Bolt-E4B-Artemis-Q4_K_XL.gguf`, publicado por el usuario `loom-draft` y derivado del repositorio `turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF`. No es un modelo nuevo ni un fine-tuning adicional: es un empaquetado generado con la herramienta `loom-port` (sin LLM en el bucle) que traduce el GGUF original a un runtime especifico de AMD ROCm denominado Loom, orientado a GPU Strix Halo.

El interes practico del repositorio es que documenta el rendimiento de ese runtime frente a llama.cpp ROCm sobre el mismo checkpoint GGUF en hardware AMD Strix Halo a 85 W: decode de 52,9 tok/s en prompt corto, 51,1 tok/s con 2k de contexto y 42,0 tok/s con 32k, con margenes de +5 %, +6 % y +9 % respectivamente; en prefill, en cambio, Loom queda entre un 25 % y un 38 % por debajo de llama.cpp. La etiqueta del nombre (`E4B`) sugiere un modelo de aproximadamente 4.000 millones de parametros, aunque la model card no desglosa arquitectura, parametros ni datos de entrenamiento.

El repositorio es un borrador experimental: el propio autor advierte de que los programas se generaron contra una revision concreta de `hrx-system` y que la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos, por lo que hay que compilar `loom-serve` desde el mismo commit de `loom-port`. Ademas, las puertas de correccion (`kernel_tests`, `golden`, `compare`) figuran sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF derivado de `turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF`; el sufijo `E4B` sugiere ~4B parametros, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_XL) empaquetado como programas `.loom` + `model.json` |
| Modelo base | `turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Tamano del repo | 0,0 GB (sin pesos en el repositorio; se descargan con `loom-fetch`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente: no se indican tipo de transformer, atencion, capas, dimensiones ni si emplea mezcla de expertos. El unico dato estructural es el nombre `E4B`, que en la convencion de la familia Nemotron Bolt apunta a un modelo de unos 4.000 millones de parametros, y la referencia a que el modelo original (upstream) soporta entrada de imagen y de audio, capacidades que el runtime Loom no implementa.

Tampoco hay datos de entrenamiento: no se especifica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo que si esta documentado es el proceso de empaquetado: `loom-port` en el commit `85a695125d`, compilado contra `ROCm/hrx-system` en el commit `cffb8e5e85` con backports de runtime, genera los programas `.loom` a partir del GGUF sin modificar los pesos. El rendimiento declarado se midio el 2026-12-20 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S01-D02) bajo Linux, con `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida con el preset por defecto.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Tool calling / function calling: no determinado (`?` en la tabla de caracteristicas).
- Razonamiento o modo thinking: no determinado (`?`); el campo de esfuerzo de razonamiento figura como no aplicable.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream si las tiene.
- Muestreo: no determinado (`?`).
- Capacidades multilingues: no disponibles en la informacion del repositorio.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete sirve un endpoint `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para prototipos de chat en estaciones de trabajo con memoria unificada y presupuesto de 85 W.
- Evaluacion comparativa de runtimes en ROCm: al incluir una metodologia reproducible (mismos prompts, mismo GGUF, misma maquina, medianas de 3 sesiones) frente a llama.cpp ROCm `b1413`, sirve como banco de pruebas para medir decode y prefill en Strix Halo.
- Procesamiento de documentos largos en local: con 32k de contexto el modelo mantiene 42,0 tok/s de decode, util para resumen o preguntas sobre documentos extensos siempre que se acepte el coste de prefill (1.214 tok/s a 32k, un 38 % por debajo de llama.cpp).
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/turintech-Nemotron-3.5-Bolt-E4B-Artemis-loom` esta previsto para gestores de modelos locales, aunque el autor advierte de que la version publicada de Lemonade todavia no puede servir estos programas.
- Desarrollo y depuracion de kernels Loom: el repositorio documenta el commit exacto de `loom-port` y el comando `bazel build` para compilar `loom-serve`, por lo que es util como caso de referencia al portar otros GGUF a Loom.
- Despliegue de un modelo de ~4B cuantizado en Q4_K_XL con licencia MIT: para entornos donde se requiere una licencia permisiva y no se necesita concurrencia (el preset solo admite 1 peticion a la vez).

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `b1413` sobre el mismo GGUF, en AMD DevLab Dispatch Strix Halo a 85 W (medido el 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 52,9 | +5 % |
| Decode tok/s, contexto 2k | 51,1 | +6 % |
| Decode tok/s, contexto 32k | 42,0 | +9 % |
| Prefill tok/s, documento 1k | 1.857,5 | -28 % |
| Prefill tok/s, documento 2k | 1.920,7 | -25 % |
| Prefill tok/s, documento 8k | 1.893,9 | -28 % |
| Prefill tok/s, documento 16k | 1.571,3 | -33 % |
| Prefill tok/s, documento 32k | 1.214,1 | -38 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion `kernel_tests`, `golden` y `compare` figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con un modelo de ~4B en Q4_K_XL se situa en el entorno de 2,5-3 GB de pesos, pero la informacion proporcionada no da cifras de memoria del preset ni del pool fijo.
- GPU objetivo: AMD Strix Halo (memoria unificada), unica plataforma medida; el runtime es ROCm/hrx-system.
- GPU consumer: no hay datos para NVIDIA ni para GPUs AMD discretas; el paquete esta orientado a Strix Halo y no se documenta compatibilidad con otras.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull`), aunque con la advertencia de que la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Opciones de inferencia alternativa: llama.cpp ROCm `llamacpp-rocm/b1413` con `-ngl 99 -cram 0 -c 65536 -np 1`, usado como referencia en el benchmark.
- Latencia y throughput: decode 42,0-52,9 tok/s segun contexto; prefill 1.214-1.921 tok/s segun longitud del documento, en Strix Halo a 85 W con espera activa (`completion_spin_ns=4294967295`).
- Ajustes relevantes: `--pool_backing=fixed` reserva el pool de memoria por adelantado; `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | Mismo GGUF en llama.cpp ROCm | Checkpoint upstream `turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF` |
|---|---|---|---|
| Parametros | no disponible (~4B por el sufijo E4B) | igual | igual |
| Contexto | 40.960 tokens (preset) | 65.536 configurado en el benchmark (`-c 65536`) | no disponible |
| Decode (prompt corto, Strix Halo) | 52,9 tok/s | ~50,4 tok/s (referencia, +5 % para Loom) | no disponible |
| Prefill 32k | 1.214,1 tok/s | ~1.958 tok/s (Loom -38 %) | no disponible |
| Licencia | MIT | MIT (mismo checkpoint) | MIT |
| Formato | `.loom` + `model.json` | GGUF | GGUF |
| Estado | Borrador, requiere compilar `loom-serve` | Estable | Publicado |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra `hrx-system` `cffb8e5e85` y la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden` y `compare` no tienen evidencia registrada, por lo que no hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- Rendimiento inferior en prefill: entre un 25 % y un 38 % por debajo de llama.cpp ROCm en documentos de 1k a 32k, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado; la fila de 4 streams no se midio.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Capacidades multimodales no disponibles en Loom: el modelo upstream soporta imagen y audio, pero el runtime no.
- Tool calling, razonamiento y muestreo figuran como "no determinado", por lo que no deben asumirse en produccion.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingue concreto.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al tratarse de un modelo de ~4B cuantizado a Q4, cabe esperar degradacion respecto a versiones de mayor precision, pero no hay mediciones que lo cuantifiquen.
- Licencia MIT permisiva para uso comercial, pero el estado experimental del runtime y la ausencia de pruebas de correccion desaconsejan su uso en produccion sin validacion propia.
- La medicion se hizo en runners concretos de AMD DevLab Dispatch y los propios autores advierten de que los runners varian entre sesiones; el margen de ruido se estima en +-3 %.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/turintech-Nemotron-3.5-Bolt-E4B-Artemis-loom
- Modelo base (GGUF): https://huggingface.co/turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50652852134
- `info.json` con datos brutos de throughput: https://huggingface.co/loom-draft/turintech-Nemotron-3.5-Bolt-E4B-Artemis-loom/blob/main/info.json
