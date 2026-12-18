# loom-draft/HauhauCS-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-loom

## Resumen

Este repositorio no contiene un modelo entrenado nuevo, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado con la herramienta `loom-port` a partir del checkpoint GGUF ya existente `HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF`, en su variante cuantizada IQ4_XS. El autor del paquete es `loom-draft`, y el modelo subyacente es un fine-tune de Qwen3.8 de 27.000 millones de parametros, sin censura y con un supuesto head MTP (multi-token prediction) en el nombre, aunque la propia model card indica que el GGUF no incluye dicho head.

El paquete esta orientado a ejecutar el modelo sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom` (ecosistema Loom, con soporte ROCm), exponiendo una API compatible con OpenAI en `/v1/chat/completions`. Su relevancia es acotada: se trata de un artefacto experimental de runtime en estado de borrador, con 97 descargas y sin validacion de correctitud completada, por lo que su utilidad principal es la evaluacion del propio runtime Loom frente a llama.cpp ROCm en hardware AMD integrado.

La informacion disponible sobre arquitectura, entrenamiento, idiomas y capacidades del modelo base es muy escasa; la mayor parte de los datos tecnicos de esta ficha proviene de la model card del paquete de despliegue, no del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8; el paquete no detalla la arquitectura interna) |
| Parametros totales | 27B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | IQ4_XS (GGUF de origen); el paquete Loom sirve el preset incluido |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `model.json` para el runtime Loom |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base mas alla de su denominacion (Qwen3.8, 27B). El nombre del checkpoint sugiere la inclusion de un head MTP (multi-token prediction), pero la model card del paquete aclara explicitamente que el GGUF no contiene dicho head y que no existe un drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable en las mediciones.

Tampoco hay datos sobre el proceso de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion sobre el proceso de generacion del paquete es que se produjo con `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle, y que los programas generados dependen de una revision concreta de `ROCm/hrx-system` (`4804a0259e`) con backports de runtime, por lo que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida segun el preset (`max_tokens`).
- Concurrencia limitada a 1 peticion simultanea en el preset incluido.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion del runtime Loom frente a llama.cpp ROCm: el paquete incluye mediciones comparativas en hardware Strix Halo que permiten reproducir y auditar el rendimiento de `loom-serve` con el mismo GGUF y los mismos prompts, lo que resulta adecuado para equipos que desarrollan o validan backends de inferencia en GPUs AMD.
- Servicio local de chat en GPU integrada AMD: el preset expone un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`, util para integrar el modelo en aplicaciones locales sin depender de APIs en la nube, con 40.960 tokens de contexto por peticion.
- Procesamiento de documentos largos en local: el rendimiento de prefill medido (293,5 tok/s con prompts de 32k tokens) permite procesar documentos extensos en un equipo Strix Halo, aunque con un throughput de decodificacion bajo (9,1 tok/s en contexto de 32k).
- Prototipado de aplicaciones conversacionales con modelos sin censura: el checkpoint base esta orientado a respuestas sin filtros de contenido, lo que puede interesar en investigacion sobre comportamiento de modelos o en dominios creativos y de analisis que requieran menor rechazo de peticiones.
- Banco de pruebas de cuantizacion IQ4_XS: al servir exactamente el mismo GGUF que llama.cpp, el paquete sirve para comparar la fidelidad numerica de kernels generados frente a implementaciones de referencia, una vez completadas las pruebas de correctitud que la model card marca como pendientes.
- Integracion con Lemonade: el paquete esta pensado para descargarse con `lemonade pull` y gestionarse desde Lemonade, lo que facilita su despliegue en entornos de desarrollo que ya utilizan ese gestor de modelos locales.

## Benchmarks y rendimiento

Las mediciones publicadas corresponden al rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) sobre un AMD Strix Halo (DevLab Dispatch runner X2-LA03-S03-D01, limite de 85 W), con el mismo GGUF y los mismos prompts. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 10,8 | -23 % |
| Decode tok/s, contexto 2k | 10,6 | -24 % |
| Decode tok/s, contexto 32k | 9,1 | -25 % |
| Prefill tok/s, documento 1k | 362,0 | +2 % |
| Prefill tok/s, documento 2k | 380,1 | +4 % |
| Prefill tok/s, documento 8k | 364,7 | -1 % |
| Prefill tok/s, documento 16k | 334,1 | -6 % |
| Prefill tok/s, documento 32k | 293,5 | -10 % |
| 4 streams, decode agregado tok/s | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: medianas de 3 sesiones (4 muestras para decode_2k, una muestra para el resto), Loom cronometrado por el cliente y llama.cpp por su servidor, sin ajuste de parametros en ninguno de los dos motores. Argumentos de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion realizada el 2026-12-17.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 27B en IQ4_XS ronda los 14-16 GB de pesos, pero la model card no publica la cifra de memoria consumida por el preset.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unica plataforma medida por el autor.
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA de consumo; el paquete esta orientado a AMD y depende de ROCm.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), o compilacion manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput medidos en Strix Halo a 85 W: decodificacion de 9,1 a 10,8 tok/s segun longitud de contexto; prefill de 293,5 a 380,1 tok/s segun tamano del documento.
- Opciones de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom, Qwen3.8-27B IQ4_XS) | llama.cpp ROCm b1411 con el mismo GGUF | Modelo base sin empaquetar (GGUF IQ4_XS) |
|---|---|---|---|
| Parametros | 27B | 27B | 27B |
| Contexto servido | 40.960 tokens por peticion | 65.536 tokens (`-c 65536`) | depende del runtime |
| Decode (prompt corto) | 10,8 tok/s | ~14 tok/s (inferido del margen -23 %) | no disponible |
| Prefill 2k | 380,1 tok/s | ~365 tok/s (inferido del margen +4 %) | no disponible |
| Licencia | MIT | MIT (herramienta) | MIT (segun el paquete) |
| Estado | Borrador, sin pruebas de correctitud completadas | Estable | Checkpoint publicado |
| Plataforma | AMD Strix Halo (ROCm) | AMD ROCm / Vulkan | multiplataforma segun runtime |

Nota: los valores de llama.cpp de la tabla se derivan de los margenes porcentuales publicados en la model card, no de cifras absolutas reportadas directamente.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra una revision no publicada de `hrx-system`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud: las pruebas `kernel_tests`, `golden` y `compare` figuran como "no evidence", por lo que no hay garantia de que la salida coincida con la de llama.cpp ni de que los kernels generados sean numericamente correctos.
- Rendimiento inferior a llama.cpp en decodificacion: entre un 23 % y un 25 % menos de tokens por segundo en todas las longitudes de contexto medidas.
- Concurrencia limitada a una peticion simultanea en el preset; no se midio el rendimiento agregado con 4 streams.
- Sin decodificacion especulativa: el GGUF no incluye head MTP y no hay drafter publicado, por lo que no se aprovecha el MTP que sugiere el nombre del modelo.
- Sin soporte de imagen en Loom, pese a que el modelo original la soporta.
- Tool calling, modo thinking, esfuerzo de razonamiento y muestreo figuran como "not determined".
- Modelo "uncensored": el fine-tune elimina filtros de contenido, lo que incrementa el riesgo de generar contenido inapropiado o danoso y exige controles adicionales en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se aplican las limitaciones habituales de los modelos de 27B cuantizados a 4 bits.
- Idiomas soportados: no disponibles; no hay evaluacion multilingue publicada.
- Licencia MIT declarada en el paquete, pero no se detallan las condiciones de la licencia del checkpoint base ni del modelo Qwen subyacente.
- Hardware restringido: las mediciones y el soporte se limitan a AMD Strix Halo con ROCm; no hay datos de funcionamiento en otras GPUs.
- Repositorio con 97 descargas y 0 likes, sin senales de mantenimiento ni comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-loom
- Modelo base GGUF: https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50106254580
