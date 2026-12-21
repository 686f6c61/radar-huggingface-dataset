# loom-draft/HauhauCS-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`, publicado por el usuario HauhauCS. El paquete lo publica `loom-draft` y tiene como objetivo ejecutar ese GGUF concreto sobre GPUs AMD mediante el runtime Loom (`hrx-loom`), con una ruta de servicio compatible con la API de OpenAI (`/v1/chat/completions`).

El modelo subyacente es un Qwen3.6 de 35.000 millones de parámetros totales con 3.000 millones activos (MoE, segun la nomenclatura A3B del identificador), afinado para retirar los filtros de rechazo ("uncensored") y con un ajuste "Aggressive" del autor HauhauCS. La relevancia de esta ficha radica en que documenta el rendimiento medido del runtime Loom frente a llama.cpp ROCm sobre AMD Strix Halo, con cifras de decodificacion y prefill, y en que advierte de que el paquete es un runtime en borrador que no funciona con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin recompilar.

El repositorio ocupa 0,1 GB, lo que indica que no incluye los pesos completos del modelo, sino unicamente los programas y metadatos del paquete Loom; los pesos se descargan aparte con `loom-fetch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida del identificador Qwen3.6-35B-A3B; no detallada en la informacion disponible |
| Parametros totales | 35.000 millones (35B, segun el identificador del modelo) |
| Parametros activos | 3.000 millones (3B, segun el sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom sirve ese mismo checkpoint sin modificar |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` mas `model.json` |
| Tamano del repo | 0,1 GB |
| Descargas | 215 |
| Likes | 0 |
| Modelo base | HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo subyacente mas alla de lo que sugiere su nombre: un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, derivado de la familia Qwen3.6. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste por preferencias. El sufijo "Uncensored" indica un afinado orientado a eliminar comportamientos de rechazo, y "Aggressive" un ajuste adicional del autor HauhauCS, pero no se detallan ni el metodo ni los datos empleados en esos afinados.

La innovacion tecnica destacable de este repositorio no esta en el modelo, sino en el runtime: el paquete Loom compila programas especificos para ejecutar el GGUF sobre AMD Strix Halo con espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). El autor indica que el paquete se genero con `loom-port` en el commit `85a695125d`, compilado contra `ROCm/hrx-system` en el commit `cffb8e5e85`, con backports del propio `loom-port`, y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo sin recompilar `loom-serve` desde ese commit.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con salida maxima de 4.096 tokens configurada en el preset (`max_tokens`).
- Concurrencia de 1 peticion simultanea en el preset publicado.
- Tool calling (function calling): no determinado en la model card.
- Razonamiento o modo de pensamiento: no determinado; la model card no confirma si el modelo emite etiquetas think.
- Decodificacion especulativa: no aplicable, porque el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta segun la model card.
- Entrada y salida de audio: no aplicable.
- Muestreo: no determinado en la model card.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI con `loom-serve` y consumirlo desde cualquier cliente que hable el protocolo, sin depender de CUDA. Es adecuado porque el paquete incluye los programas compilados para ese hardware y un preset ya ajustado.
- Evaluacion comparativa de runtimes de inferencia: el repositorio publica cifras de decodificacion y prefill frente a llama.cpp ROCm en el mismo equipo, con metodologia detallada, lo que permite reproducir o auditar la comparativa en un entorno concreto (Strix Halo a 85 W).
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 1.245,9 tok/s para un documento de 32k, el modelo puede ingerir contratos, informes o expedientes extensos en una sola peticion con latencias de decenas de segundos.
- Asistente de codigo en estaciones de trabajo sin GPU NVIDIA: el modelo de 35B con 3B activos y cuantizacion Q4_K_M ocupa un espacio compatible con memoria unificada de Strix Halo, y ofrece decodificacion de 75-77 tok/s, suficiente para autocompletado interactivo y generacion de fragmentos.
- Prototipado de agentes con contexto largo: el limite de una peticion concurrente lo hace mas adecuado para prototipado monousuario que para produccion multiusuario; sirve para validar flujos de varios pasos antes de escalar a un servidor con mayor concurrencia.
- Banco de pruebas de contenido sin filtros: el ajuste "Uncensored" del modelo base permite estudiar comportamiento de modelos sin rechazo, siempre que el uso cumpla la licencia MIT y la legislacion aplicable; el paquete Loom no anade ningun filtro adicional.
- Integracion en pipelines de investigacion con Lemonade: el comando `lemonade pull` descarga el paquete, aunque el autor advierte de que las versiones actuales de Lemonade no pueden servirlo hasta que se publique una version de hrx-loom con el commit necesario.

## Benchmarks y rendimiento

Los datos publicados comparan el runtime Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF, el mismo equipo (AMD DevLab Dispatch Strix Halo, limite de 85 W) y las mismas peticiones. Valores en tokens por segundo, mediana de 3 sesiones:

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 77,6 tok/s | +7 % |
| Decodificacion, contexto de 2k | 75,3 tok/s | +6 % |
| Decodificacion, contexto de 32k | No medido | No medido |
| Prefill, documento de 1k | 1.568,6 tok/s | +10 % |
| Prefill, documento de 2k | 1.734,5 tok/s | +22 % |
| Prefill, documento de 8k | 1.770,0 tok/s | +20 % |
| Prefill, documento de 16k | 1.517,5 tok/s | +13 % |
| Prefill, documento de 32k | 1.245,9 tok/s | +6 % |
| 4 flujos, decodificacion agregada | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplicable | No aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion del runtime (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card, lo que significa que no hay verificacion publicada de que las salidas de Loom coincidan token a token con la referencia de llama.cpp.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (memoria unificada), segun la model card y el tag `strix-halo`. No se documenta soporte para otras GPUs en este paquete.
- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_M de un modelo de 35B parametros, lo que situa el peso de los pesos en el orden de 20 GB, aunque la cifra exacta no figura en la informacion proporcionada.
- GPU recomendadas: AMD Strix Halo con al menos la memoria unificada necesaria para el checkpoint cuantizado. No se mencionan A100, H100 ni RTX 4090, y el paquete no esta compilado para ellas.
- Encaje en GPU de consumo: si, en equipos con memoria unificada suficiente como Strix Halo; no hay datos para GPUs de consumo con VRAM discreta.
- Opciones de despliegue: `loom-serve` (con `loom-fetch` para descargar), Lemonade (con la advertencia de que las versiones actuales no sirven el paquete), y llama.cpp ROCm como alternativa para el mismo GGUF sin el paquete Loom.
- Latencia y throughput: decodificacion de 77,6 tok/s con prompt corto y 75,3 tok/s con contexto de 2k; prefill entre 1.245,9 y 1.770,0 tok/s segun la longitud del documento, medidos a 85 W en Strix Halo.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa en GPU, consume CPU) y `--pool_backing=fixed` (reserva de memoria por adelantado). Las mediciones se hicieron con ambos activados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.6-35B-A3B Uncensored via Loom) | 35B totales / 3B activos | 40.960 tokens (preset) | 77,6 tok/s decodificacion, 1.770 tok/s prefill maximo en Strix Halo | MIT | Hugging Face, runtime en borrador |
| Mismo GGUF con llama.cpp ROCm | 35B totales / 3B activos | Configurable (se uso `-c 65536`) | Inferior en un 6-22 % segun la metrica | MIT (modelo) | Ampliamente disponible |
| Modelo base sin ajuste uncensored (Qwen3.6-35B-A3B) | 35B totales / 3B activos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de calidad ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparacion se limita al mismo checkpoint ejecutado con otro runtime.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` en el commit `85a695125d` y no funcionan con `hrx-loom` 0.3.0 publicado ni con Lemonade sin recompilar `loom-serve`. El autor indica que hay que compilar desde ese commit con Bazel.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", de modo que no esta verificado que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta su uso directo en produccion multiusuario.
- Sin soporte de vision en Loom, aunque el modelo original la tenga; sin audio; tool calling y modo de razonamiento sin determinar.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- El ajuste "Uncensored" y "Aggressive" implica que el modelo puede producir contenido que otros modelos rechazarian; el responsable del despliegue debe aplicar sus propias politicas de moderacion y cumplir la legislacion vigente.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad, por lo que el riesgo no esta cuantificado.
- Idiomas soportados no documentados; no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- La licencia MIT del repositorio cubre el paquete Loom; las condiciones del modelo base y del ajuste de HauhauCS no se detallan en la informacion disponible y conviene verificarlas antes de un uso comercial.
- Las mediciones de rendimiento se tomaron en runners de AMD DevLab que varian entre sesiones, y el autor indica que los margenes dentro de +-3 % son empate estadistico.
- El repositorio no contiene los pesos (0,1 GB), solo el paquete de ejecucion; sin descargar el GGUF no es utilizable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50515347738
