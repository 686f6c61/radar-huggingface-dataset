# loom-draft/turintech-gemma-4-E4B-it-Artemis-loom

## Resumen

`loom-draft/turintech-gemma-4-E4B-it-Artemis-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF sin modificar `turintech/gemma-4-E4B-it-Artemis-GGUF` (`gemma-4-E4B-it-Artemis-Q4_0.gguf`). El modelo subyacente es un Gemma 4 E4B instruction-tuned de Turintech, derivado de la familia Gemma 4 de Google, y el paquete lo empaqueta para su ejecucion sobre GPU AMD Strix Halo mediante el runtime `loom-serve` del ecosistema Loom/ROCm.

El interes de esta publicacion no es el modelo en si, sino el runtime: ofrece una alternativa a llama.cpp para inferencia en APUs AMD Strix Halo, con resultados medidos de decodificacion cercanos a llama.cpp (entre un 2 % y un 10 % por debajo segun contexto) pero con un prefill entre un 48 % y un 55 % mas lento. Es un artefacto experimental ("draft runtime") publicado por `loom-port`, sin evidencia de validacion de correctitud (kernels, golden, compare, KL) y con soporte limitado en las versiones publicadas de `hrx-loom` y Lemonade.

El tamano del repositorio es de 0,0 GB, con 55 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto de nicho y muy reciente (creado el 17 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; arquitectura detallada no especificada en la informacion proporcionada) |
| Parametros totales | no disponible (la denominacion E4B sugiere ~4B efectivos, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete Loom) |
| Tipos de cuantizacion | Q4_0 (GGUF `gemma-4-E4B-it-Artemis-Q4_0.gguf`); el paquete Loom lo sirve como preset cuantizado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. Se sabe que el checkpoint de origen es `turintech/gemma-4-E4B-it-Artemis-GGUF`, un modelo de la familia Gemma 4 en variante instruction-tuned y cuantizado en Q4_0, y que el paquete Loom se genera con `loom-port` (commit `85a695125d`) sin LLM en el bucle, es decir, mediante traduccion automatica del grafo de computo a programas `.loom` ejecutables sobre el runtime `hrx-system` de ROCm.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documenta ninguna innovacion tecnica del modelo en si; la innovacion relevante esta en el runtime, que compila el GGUF a kernels especificos para Strix Halo y expone una API compatible con OpenAI (`/v1/chat/completions`). El paquete no incluye cabecera MTP ni drafter, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida configurado en el preset (`max_tokens`).
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Tool calling: no determinado en la informacion proporcionada.
- Razonamiento / modo thinking: no determinado en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no determinado.
- Capacidades multilingues: no disponibles.
- Vision: no soportada por Loom, aunque el modelo upstream si la tiene segun la model card.
- Audio: no soportado por Loom, aunque el modelo upstream lo tiene segun la model card.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter publicado para este modelo exacto).
- Muestreo: no determinado.

## Casos de uso

- Evaluacion de runtimes alternativos en Strix Halo: el paquete sirve para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts; util para equipos que quieran medir si el prefill mas lento compensa con la decodificacion cercana.
- Chat local en portatiles o mini-PC con APU AMD Strix Halo: el preset cabe en un unico dispositivo `amdgpu://` y expone una API compatible con OpenAI, adecuado para asistentes personales o prototipos offline con contexto largo (hasta 40k tokens).
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir o consultar documentos extensos, aunque el prefill medido (entre 1.062 y 1.645 tok/s segun tamano) penaliza el tiempo hasta el primer token en documentos de 8k-32k tokens.
- Integracion en pipelines de investigacion sobre ROCm: el paquete documenta el commit exacto de `loom-port` y `hrx-system`, lo que permite reproducir el entorno y servir el modelo con `loom-serve` para experimentos de compilacion de grafos.
- Despliegue mediante Lemonade: la model card incluye `lemonade pull loom-draft/turintech-gemma-4-E4B-it-Artemis-loom`, pensado para usuarios que ya usan Lemonade como capa de servicio local (aunque la version publicada de Lemonade aun no sirve estos programas).
- Pruebas de correctitud de kernels generados: el paquete define gates (`kernel_tests`, `golden`, `compare`, `kl`) que sirven como base para validar la fidelidad numerica de los kernels generados frente a llama.cpp, aunque en la informacion disponible ninguno tiene evidencia registrada.

## Benchmarks y rendimiento

Los unicos datos disponibles son mediciones del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y las mismas prompts, mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 58,0 | -10 % |
| Decode tok/s, contexto 2k | 55,8 | -6 % |
| Decode tok/s, contexto 32k | 45,0 | -2 % |
| Prefill tok/s, documento 1k | 1583,2 | -53 % |
| Prefill tok/s, documento 2k | 1645,1 | -48 % |
| Prefill tok/s, documento 8k | 1542,4 | -55 % |
| Prefill tok/s, documento 16k | 1331,6 | -52 % |
| Prefill tok/s, documento 32k | 1062,7 | -53 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se ha calculado el techo roofline.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_0 de un modelo de ~4B efectivos, por lo que la huella esperada es de pocos GB, pero no se confirma en la informacion.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch X2-LA03-S02-D04 a 85 W.
- No se documenta compatibilidad con NVIDIA ni con GPU de consumo dedicadas como RTX 4090; el runtime es especifico de ROCm/`amdgpu://`.
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte que la version publicada 0.3.0 y Lemonade no sirven estos programas y recomienda compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel) o Lemonade (`lemonade pull loom-draft/turintech-gemma-4-E4B-it-Artemis-loom`).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas para este paquete; el propio benchmark usa llama.cpp como referencia con el GGUF original.
- Latencia y throughput: segun la tabla de benchmarks, 58,0 tok/s de decode en prompt corto y entre 1.062 y 1.645 tok/s de prefill segun tamano de documento en Strix Halo a 85 W.
- Ajustes de ejecucion relevantes: `--pool_backing=fixed` para comprometer la memoria del preset de antemano y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion disponible es frente a llama.cpp ROCm ejecutando el mismo GGUF, resumida a continuacion:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1413 |
|---|---|---|
| Modelo | Mismo GGUF Q4_0 | Mismo GGUF Q4_0 |
| Hardware | Strix Halo, 85 W | Strix Halo, 85 W |
| Decode corto | 58,0 tok/s | ~10 % superior |
| Decode 32k | 45,0 tok/s | ~2 % superior |
| Prefill 1k-32k | 1.062-1.645 tok/s | ~48-55 % superior |
| Contexto servido | 40.960 tokens | 65.536 (`-c 65536`) |
| Concurrencia | 1 peticion | 1 slot (`-np 1`) |
| API | OpenAI-compatible | Servidor llama.cpp |
| Madurez | Draft runtime, sin gates de correctitud con evidencia | Version estable |

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` `85a695125d` y requieren compilar `loom-serve` desde ese commit; `hrx-loom` 0.3.0 y Lemonade publicados no pueden servirlos todavia.
- Sin evidencia de correctitud: los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay garantia documentada de que la salida coincida con la referencia de llama.cpp.
- Prefill entre un 48 % y un 55 % mas lento que llama.cpp, lo que penaliza cargas con prompts largos o documentos de 8k-32k tokens.
- Concurrencia limitada a 1 peticion simultanea en el preset; no apto para servir varios usuarios sin ajustes.
- Sin tool calling ni modo thinking confirmados (estado "not determined").
- Vision y audio no soportados por Loom, aunque el modelo upstream los tenga.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.
- Contexto efectivo de 40.960 tokens en el preset, inferior a los 65.536 configurados en la comparativa de llama.cpp.
- Licencia MIT declarada en los metadatos, pero la informacion no detalla las condiciones de la licencia del modelo base Gemma 4 de Google; conviene revisar los terminos del modelo upstream antes de uso comercial.
- Idiomas soportados y sesgos conocidos no documentados.
- Riesgo de alucinacion inherente a un modelo de ~4B cuantizado en Q4_0; no hay evaluaciones publicadas que lo cuantifiquen.
- Repositorio de 0,0 GB con 55 descargas y 0 likes: artefacto muy reciente y de nicho, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/turintech-gemma-4-E4B-it-Artemis-loom
- Modelo base (GGUF): https://huggingface.co/turintech/gemma-4-E4B-it-Artemis-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50651773504
