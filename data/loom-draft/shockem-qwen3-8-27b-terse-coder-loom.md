# loom-draft/Shockem-Qwen3.8-27b-Terse-Coder-loom

## Resumen

Shockem-Qwen3.8-27b-Terse-Coder-loom es un paquete de ejecucion para AMD Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen3.8-27b-Terse-Coder.Q4_K_M.gguf` de Shockem/Qwen3.8-27b-Terse-Coder-GGUF. Lo publica el usuario `loom-draft` y esta pensado para ejecutarse sobre GPUs AMD Strix Halo mediante el stack `hrx-loom` y el servidor `loom-serve`, con compatibilidad parcial con Lemonade.

No es un modelo nuevo: es un port de inferencia. El modelo subyacente es un Qwen3.8 de 27.000 millones de parametros afinado para generacion de codigo con estilo "terse" (respuestas concisas), cuantizado en Q4_K_M. El interes practico del paquete es que ofrece una via de despliegue en hardware AMD integrado (Strix Halo, limite de 85 W) con un servidor compatible con la API OpenAI de `/v1/chat/completions`.

El paquete se publica como borrador de runtime: los programas generados con `loom-port` (commit `85a695125d`) no pueden servirse con `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve`. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8; familia transformer, dato no confirmado en la informacion) |
| Parametros totales | 27.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF se evalua hasta 32k en los benchmarks |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`); checkpoint origen GGUF Q4_K_M |

## Arquitectura y entrenamiento

La ficha corresponde a un artefacto de despliegue, no a un entrenamiento. El paquete contiene programas `.loom` generados automaticamente con `loom-port` (sin LLM en el bucle) a partir del GGUF `Qwen3.8-27b-Terse-Coder.Q4_K_M.gguf`, construidos contra `ROCm/hrx-system` en el commit `cffb8e5e85` con backports de runtime de `loom-port`. El checkpoint origen es un afinado de Qwen3.8-27b orientado a codigo y a respuestas concisas, cuantizado en Q4_K_M.

No se dispone de informacion sobre la arquitectura interna del modelo base (atencion, capas, si es denso o MoE), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones tecnicas del modelo base. La unica innovacion documentada es del runtime: el servidor `loom-serve` con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), que es la configuracion usada en las mediciones de rendimiento.

## Capacidades

- Generacion de texto y codigo en un unico modelo de 27.000 millones de parametros (segun el nombre del checkpoint base; sin evaluacion publicada en esta ficha).
- API compatible con OpenAI: endpoint `/v1/chat/completions` en `http://127.0.0.1:8080`.
- Ventana de contexto de 40.960 tokens por peticion en el preset Loom.
- Concurrencia de 1 peticion simultanea.
- Limite de salida de 4.096 tokens (`max_tokens` del preset).
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta, segun la model card).
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Asistente de codigo local en un equipo con AMD Strix Halo: el paquete permite servir el modelo con `loom-serve` y consumirlo desde un cliente compatible con OpenAI, sin GPU dedicada, a 13,4 tokens/s en decodificacion de prompt corto y 477,3 tokens/s de prefill con un documento de 1k.
- Procesado de documentos largos en local: con 40.960 tokens de contexto por peticion y 297,2 tokens/s de prefill a 32k, es viable resumir o extraer informacion de documentos de decenas de miles de tokens en una maquina de escritorio con GPU integrada.
- Evaluacion de stacks de inferencia alternativos a llama.cpp en ROCm: el paquete incluye una comparativa reproducible frente a `llamacpp-rocm/b1413` con el mismo GGUF, los mismos prompts y el mismo runner, util para equipos que quieran medir el margen de Loom (+43 % a +45 % en prefill de 1k-8k, -5 % en decodificacion a 32k).
- Prototipado de agentes de codigo de un solo hilo: la API OpenAI y el limite de 4.096 tokens de salida permiten integrar el modelo en scripts de generacion de parches o revision de codigo, aunque el soporte de tool calling no esta determinado y la concurrencia es de 1 peticion.
- Despliegue en entornos con requisitos de licencia permisiva: al ser MIT, el paquete puede integrarse en productos internos o distribuidos sin restricciones de licencia, siempre que se respete la licencia del modelo base.
- Banco de pruebas de cuantizacion Q4_K_M en hardware AMD: util para comparar la calidad y el rendimiento de la cuantizacion Q4_K_M frente a otras cuantizaciones del mismo modelo en Strix Halo.
- Integracion con Lemonade: `lemonade pull loom-draft/Shockem-Qwen3.8-27b-Terse-Coder-loom` permite incorporar el paquete al flujo de Lemonade, aunque el runtime publicado puede no servirlo todavia (ver limitaciones).

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF, los mismos prompts y el mismo runner. Medianas de 3 sesiones; margen dentro de +-3 % considerado empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 13,4 | +2 % |
| Decodificacion tok/s, contexto 2k | 13,2 | +1 % |
| Decodificacion tok/s, contexto 32k | 10,9 | -5 % |
| Prefill tok/s, documento 1k | 477,3 | +43 % |
| Prefill tok/s, documento 2k | 497,8 | +45 % |
| Prefill tok/s, documento 8k | 497,1 | +43 % |
| Prefill tok/s, documento 16k | 420,0 | +25 % |
| Prefill tok/s, documento 32k | 297,2 | -5 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada); las mediciones se hicieron en runners AMD DevLab Dispatch X2-LA03-S04-D06 a 85 W.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 27.000 millones de parametros ocupa del orden de 16-17 GB, pero la cifra no esta confirmada en la informacion proporcionada.
- GPU recomendadas: Strix Halo es el unico hardware validado en la model card. No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el paquete esta construido contra el stack ROCm/hrx-system y el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`), Lemonade (`lemonade pull`) y descarga con `loom-fetch`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este paquete.
- Latencia y throughput: 13,4 tokens/s de decodificacion con prompt corto; 10,9 tokens/s a 32k de contexto; prefill entre 297,2 y 497,8 tokens/s segun longitud del documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shockem-Qwen3.8-27b-Terse-Coder-loom | 27.000 M (Q4_K_M) | 40.960 tokens (preset Loom) | 13,4 tok/s decodificacion, 477,3 tok/s prefill 1k en Strix Halo | MIT | Paquete Loom en Hugging Face; runtime en borrador |
| Shockem/Qwen3.8-27b-Terse-Coder-GGUF | 27.000 M (Q4_K_M) | no disponible | mismo GGUF; referencia llama.cpp en la comparativa (+2 % decodificacion, -43 % prefill frente a Loom) | MIT | GGUF en Hugging Face |
| llama.cpp ROCm b1413 sobre el mismo GGUF | 27.000 M (Q4_K_M) | 65.536 configurado (`-c 65536`) | base de comparacion | MIT (llama.cpp) | Servidor llama.cpp |

No se dispone de comparativas con otros modelos de la misma categoria (por ejemplo, otros Qwen de 27.000 millones o modelos de codigo de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` y no pueden servirse con `hrx-loom 0.3.0` publicado ni con Lemonade; es necesario compilar `loom-serve` desde ese commit con Bazel.
- Compatibilidad limitada a AMD Strix Halo y al backend `amdgpu://`; no hay soporte documentado para CUDA ni para otras GPUs.
- Concurrencia de 1 peticion simultanea y limite de 4.096 tokens de salida en el preset.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "no determinado": no se debe asumir su funcionamiento en produccion.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados publicados, por lo que no hay garantia de equivalencia numerica frente a llama.cpp.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Decodificacion especulativa no disponible para este GGUF (sin cabeza MTP ni drafter publicado).
- No hay datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad del modelo base en la informacion disponible.
- La licencia MIT del paquete no exime de verificar las condiciones del modelo base y del stack ROCm/hrx-system.
- Los resultados de rendimiento provienen de runners distintos entre sesiones y de una unica medicion en varias filas (solo `decode_2k` tiene 4 muestras), por lo que la variabilidad puede ser relevante.
- El repo ocupa 0,0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos no estan alojados en el propio repo y se descargan desde el modelo base.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Shockem-Qwen3.8-27b-Terse-Coder-loom
- Modelo base GGUF: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50640148791
