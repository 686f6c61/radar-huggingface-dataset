# loom-draft/LiquidAI-LFM3-VL-2B-loom

## Resumen

LiquidAI-LFM3-VL-2B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM3-VL-2B-GGUF`, en su variante de cuantizacion `LFM3-VL-2B-Q4_K_M.gguf`. El autor del repositorio es `loom-draft` y el paquete se ha producido con la herramienta `loom-port`, sin intervencion de un LLM en el proceso de generacion. El modelo subyacente es un modelo de vision-lenguaje de 2.000 millones de parametros desarrollado por Liquid AI, del que este repositorio solo redistribuye los artefactos de ejecucion para el runtime Loom sobre GPUs AMD.

La relevancia de esta ficha es fundamentalmente de infraestructura: no se trata de un modelo nuevo ni de un fine-tuning, sino de una empaquetadura que permite servir el GGUF original mediante `loom-serve` sobre AMD Strix Halo con un rendimiento de decodificacion superior al de llama.cpp ROCm en contextos cortos y medios. El paquete es un borrador de runtime: requiere compilar `loom-serve` desde un commit concreto de `loom-port` y no funciona con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade en el momento de la publicacion.

La licencia declarada es MIT. El contexto por peticion que expone el runtime es de 40.960 tokens, con un maximo de 4.096 tokens de salida y una sola peticion concurrente. La entrada de imagen, presente en el modelo original, no esta soportada por Loom en esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-VL-2B; arquitectura no descrita en la informacion proporcionada) |
| Parametros totales | 2.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` y `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LiquidAI/LFM3-VL-2B: no se detalla si emplea transformer denso, mezcla de expertos, atencion lineal u otra variante, ni se indican datos de entrenamiento, numero de tokens, composicion del dataset o si hubo etapas de RLHF o DPO. Lo unico verificable es que el modelo base tiene 2.000 millones de parametros, que el checkpoint redistribuido esta cuantizado en Q4_K_M y que el modelo original admite entrada de imagen, capacidad que el runtime Loom no expone en este paquete.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-port` traduce el GGUF a programas `.loom` ejecutables por `hrx-system` sobre ROCm, con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El paquete se construyo contra el commit `c78994a957` de `loom-port` y `4804a0259e` de `ROCm/hrx-system`, con backports de runtime propios.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con maximo de 4.096 tokens generados.
- Tool calling: no determinado en la model card.
- Razonamiento o modo de pensamiento: no determinado.
- Entrada de imagen: no soportada por Loom en este paquete, aunque el modelo upstream si la admite.
- Entrada y salida de audio: no aplicable.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete esta pensado para ejecutarse en equipos con GPU integrada Strix Halo mediante `loom-serve` o Lemonade, ofreciendo un endpoint compatible con OpenAI sin depender de CUDA.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts, tal como documenta el autor en su tabla de benchmarks.
- Prototipado de aplicaciones de texto con contexto largo: los 40.960 tokens por peticion permiten procesar documentos extensos o conversaciones largas en un unico turno, con un coste de prefill que el autor mide hasta 32k tokens.
- Integracion en pipelines de desarrollo con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan ese protocolo sin adaptadores adicionales.
- Experimentacion con cuantizacion Q4_K_M en produccion ligera: util para validar la calidad de la cuantizacion de 4 bits del modelo de 2B en tareas de generacion de texto antes de desplegar variantes mayores.
- Docencia e investigacion sobre compilacion de modelos: el paquete ilustra el flujo completo de `loom-port` desde un GGUF hasta programas ejecutables, con artefactos reproducibles y commits fijados.

## Benchmarks y rendimiento

El autor publica mediciones de throughput de Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, con el mismo GGUF y los mismos prompts. Los valores son la mediana de 6 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 150,6 | +7 % |
| Decode, contexto de 2k | 146,5 | +15 % |
| Decode, contexto de 32k | 117,1 | +16 % |
| Prefill, documento de 1k | 5.786,9 | +7 % |
| Prefill, documento de 2k | 5.313,3 | +3 % |
| Prefill, documento de 8k | 3.110,7 | -38 % |
| Prefill, documento de 16k | 1.913,8 | -57 % |
| Prefill, documento de 32k | 1.055,6 | -73 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud del runtime (`kernel_tests`, `golden`, `compare`, `kl`) figuran como sin evidencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_M de un modelo de 2.000 millones de parametros, lo que en la practica se situa en el orden de 1,5 a 2 GB de pesos mas la cache KV para hasta 40.960 tokens.
- GPU objetivo: AMD Strix Halo (medido en runners AMD DevLab Dispatch, dispositivo X2-LA03-S03-D07).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el runtime `hrx-system` esta orientado a ROCm y el paquete no documenta soporte CUDA.
- Opciones de despliegue: `loom-serve` compilado desde el commit `c78994a957` de `loom-port` con Bazel, o Lemonade mediante `lemonade pull loom-draft/LiquidAI-LFM3-VL-2B-loom` (sujeto a que la version publicada del runtime incluya la revision necesaria).
- Latencia y throughput: 150,6 tok/s de decode en prompt corto y 5.786,9 tok/s de prefill en documento de 1k, medidos con espera activa de GPU y pool de memoria fijo.
- Advertencia de despliegue: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM3-VL-2B-loom (este) | 2.000 M | 40.960 tokens (preset Loom) | `.loom` + `model.json` | MIT | Runtime Loom sobre AMD Strix Halo; sin vision en Loom |
| LiquidAI/LFM3-VL-2B-GGUF (base) | 2.000 M | no disponible | GGUF | MIT | Checkpoint original; admite imagen; ejecutable con llama.cpp |
| llama.cpp ROCm b1411 (runtime) | no aplica | 65.536 tokens configurados (`-c 65536`) | GGUF | MIT | Referencia de rendimiento usada por el autor; decode entre 7 % y 16 % por debajo de Loom en contextos cortos y medios |

No se dispone de datos de otros modelos de 2B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete en estado de borrador: requiere compilar `loom-serve` desde un commit concreto de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no lo sirven todavia.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como sin evidencia, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Sin soporte de imagen: aunque el modelo upstream es de vision-lenguaje, Loom no expone entrada de imagen en este paquete.
- Concurrencia limitada a una peticion simultanea, lo que restringe el uso en produccion con varios usuarios.
- Prefill degradado en contextos largos: el rendimiento cae entre un 38 % y un 73 % frente a llama.cpp en documentos de 8k a 32k tokens.
- Tool calling y modo de razonamiento no determinados; no deben asumirse en integraciones de agentes.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponible en la informacion proporcionada.
- Licencia MIT declarada en el repositorio, pero la informacion no detalla restricciones adicionales del modelo base de Liquid AI; conviene verificar la licencia del checkpoint original antes de uso comercial.
- El repositorio tiene un tamano declarado de 0,0 GB y 97 descargas, lo que sugiere que los artefactos pueden no estar completos o que el calculo de tamano no es fiable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM3-VL-2B-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50136988433
