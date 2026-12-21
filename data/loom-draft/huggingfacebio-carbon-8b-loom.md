# loom-draft/HuggingFaceBio-Carbon-8B-loom

## Resumen

HuggingFaceBio-Carbon-8B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar HuggingFaceBio/Carbon-8B-GGUF, concretamente la cuantizacion `carbon-8b-q4_k_m.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, que produce los programas sin intervencion de un LLM en el proceso. No es, por tanto, un modelo nuevo ni un fine-tune: es un empaquetado de inferencia optimizado para GPUs AMD via ROCm y el runtime hrx-system.

El interes practico esta en el rendimiento medido en AMD Strix Halo: el paquete incluye benchmarks frente a llama.cpp ROCm `b1412` sobre el mismo GGUF y el mismo hardware, con mejoras de prefill de entre el 5 % y el 11 % y un decode entre el 3 % y el 12 % por debajo del mejor backend de llama.cpp segun la longitud de contexto. El modelo base Carbon-8B tiene 8.000 millones de parametros y una ventana de contexto de 32.768 tokens por peticion segun la configuracion del preset.

Es relevante porque documenta una via alternativa de ejecucion de GGUF en aceleradores AMD, con API compatible con OpenAI (`/v1/chat/completions`), y porque el autor publica metodologia, numeros y enlaces a las ejecuciones de CI que los respaldan. La contrapartida es que el runtime es un borrador: la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas, y hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Carbon-8B; no se detalla en la informacion proporcionada) |
| Parametros totales | 8B (segun el nombre del checkpoint base, Carbon-8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado: `carbon-8b-q4_k_m.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Carbon-8B ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, numero de capas, cabezas de atencion, tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Todo lo que se sabe es que el checkpoint base es un GGUF cuantizado en Q4_K_M de 8.000 millones de parametros.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime. `loom-port` genera programas `.loom` especificos para el GGUF, con kernels compilados para AMD via ROCm/hrx-system, un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`), que es la configuracion usada en las mediciones. El servidor expone una API estilo OpenAI. No hay decodificacion especulativa: el autor indica que el GGUF no tiene cabeza MTP ni existe un drafter publicado para este modelo exacto, por lo que la fila de speculative decoding figura como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante `/v1/chat/completions` con formato de mensajes tipo OpenAI.
- Ventana de contexto de 32.768 tokens por peticion.
- Salida maxima de 4.096 tokens configurada en el preset (`max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Muestreo (sampling): no determinado.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Servicio local de chat en estaciones de trabajo AMD Strix Halo: el paquete se sirve con `loom-serve` o con Lemonade y expone un endpoint compatible con OpenAI, de modo que cualquier cliente que hable el protocolo de chat completions puede conectarse sin cambios de codigo.
- Evaluacion de runtimes alternativos a llama.cpp en hardware AMD: el repositorio incluye una metodologia reproducible (mismos prompts, mismo GGUF, mismo runner, mediana de 3 sesiones) que sirve para comparar motores de inferencia en ROCm con criterios homogeneos.
- Procesamiento de documentos largos de hasta 32k tokens: el prefill medido se mantiene entre 899,8 y 1.320,3 tokens/s en documentos de 1k a 32k, lo que permite resumir o extraer informacion de contratos, informes o expedientes en una sola pasada.
- Asistente de codigo en local: con 8B de parametros en Q4_K_M y salida de hasta 4.096 tokens, el modelo cabe en una GPU integrada de gama alta y puede usarse para autocompletado y explicacion de fragmentos sin enviar codigo a la nube.
- Prototipado de agentes conversacionales de un solo hilo: la limitacion a 1 peticion concurrente lo hace adecuado para demos y entornos de desarrollo, no para cargas con varios usuarios simultaneos.
- Integracion en pipelines de CI para validar el runtime: los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) descritos en la model card permiten montar comprobaciones automaticas de que los kernels generados coinciden con la referencia de llama.cpp antes de desplegar una nueva version.
- Chat de soporte interno con contexto medio: con 36,8 a 37,4 tokens/s de decode en contextos cortos y de 2k, la latencia es aceptable para interaccion humana en un puesto de trabajo individual.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo, limite de potencia de 85 W, frente a llama.cpp ROCm `b1412` con el mismo GGUF, los mismos prompts y el mismo runner. Valores de Loom: mediana de 3 sesiones. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 36,8 | -12 % |
| Decode tok/s, contexto de 2k | 37,4 | -6 % |
| Decode tok/s, contexto de 32k | 23,2 | -3 % |
| Prefill tok/s, documento de 1k | 1.303,6 | +6 % |
| Prefill tok/s, documento de 2k | 1.320,3 | +7 % |
| Prefill tok/s, documento de 8k | 1.188,7 | +7 % |
| Prefill tok/s, documento de 16k | 1.056,6 | +5 % |
| Prefill tok/s, documento de 32k | 899,8 | +11 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los gates de correccion de la model card (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en el momento de la publicacion.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo, con ROCm via hrx-system; las mediciones se hicieron en runners AMD DevLab Dispatch con limite de 85 W.
- VRAM estimada: no disponible de forma explicita; un checkpoint de 8B en Q4_K_M ocupa del orden de 5 GB de pesos, pero la informacion proporcionada no detalla el consumo total con pool de memoria fijo.
- GPU recomendadas: no se listan modelos concretos; el unico hardware documentado es Strix Halo.
- Compatibilidad con GPU de consumo: no confirmada para NVIDIA ni para GPUs AMD discretas; el paquete esta generado para el backend `amdgpu://` de hrx-system.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`) y Lemonade (`lemonade pull loom-draft/HuggingFaceBio-Carbon-8B-loom`), aunque la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hace falta compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel.
- Latencia y throughput: decode de 36,8 tokens/s en prompt corto, 37,4 tokens/s a 2k de contexto y 23,2 tokens/s a 32k; prefill de 899,8 a 1.320,3 tokens/s segun longitud del documento.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HuggingFaceBio-Carbon-8B-loom (este) | 8B | 32.768 | MIT | Hugging Face, runtime en borrador | Paquete Loom para AMD Strix Halo; decode 36,8-37,4 tok/s, prefill hasta 1.320,3 tok/s |
| HuggingFaceBio/Carbon-8B-GGUF | 8B | no disponible en la informacion | MIT (hereda) | Hugging Face | Checkpoint GGUF original; mismo modelo sin empaquetado Loom |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 8B | 65.536 configurado (`-c 65536`) | MIT (herramienta) | GitHub | Referencia de comparacion; margen de Loom entre -12 % y +11 % segun metrica |

No se dispone de datos de otros modelos de 8B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` contra hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: los cuatro gates (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Funcionalidades sin determinar: tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "no determinado"; no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas multiusuario sin replicacion.
- Decodificacion especulativa no disponible: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.
- El rendimiento publicado corresponde a un unico tipo de hardware (AMD Strix Halo a 85 W) y a un unico medidor; los propios runners cambian entre sesiones, segun indica el autor.
- En decode, Loom queda por debajo del mejor backend de llama.cpp en todas las longitudes medidas (-12 %, -6 % y -3 %); la ventaja esta en prefill.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que conviene verificar antes de desplegar.
- Sesgos, riesgo de alucinacion y limitaciones idiomaticas del modelo base: no disponibles en la informacion proporcionada.
- El repositorio figura con 0,0 GB de tamano y 71 descargas, sin likes; no hay senales de adopcion ni de mantenimiento a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HuggingFaceBio-Carbon-8B-loom
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-8B-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de CI con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50564485028
