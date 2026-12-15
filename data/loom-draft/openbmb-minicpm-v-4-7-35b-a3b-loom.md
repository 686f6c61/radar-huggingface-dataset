# loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom

## Resumen

`loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom` es un paquete de despliegue para AMD Loom del checkpoint GGUF `openbmb/MiniCPM-V-4.7-35B-A3B-gguf` (concretamente la cuantizacion `Q4_K_M`), generado con la herramienta `loom-port` a partir del repositorio oficial de openbmb. No es un modelo nuevo ni un fine-tune: es un artefacto de distribucion que empaqueta programas `.loom`, un `model.json` y el tokenizador para poder servir el modelo mediante `loom-serve` o Lemonade sobre GPUs AMD (ROCm/hrx-system), con foco declarado en Strix Halo (gfx1151).

El modelo subyacente es un MiniCPM-V de la serie 4.7, con nomenclatura `35B-A3B`, lo que indica una arquitectura de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La ficha del paquete documenta el contrato de servicio (API compatible con OpenAI, contexto de 40.960 tokens por peticion, 1 peticion concurrente, maximo de 4.096 tokens de salida) y un conjunto de puertas de correccion frente a llama.cpp, pero todas ellas aparecen como "not yet re-measured" en el momento de la publicacion.

Su relevancia es acotada y experimental: se trata de un runtime en estado de borrador (`Draft runtime`) que no puede servirse con la version publicada de `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve` desde un commit concreto de `loom-port`. El repo tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, por lo que debe tratarse como un artefacto de pruebas y no como una via de despliegue estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base MiniCPM-V 4.7; detalles internos de capas no disponibles |
| Parametros totales | 35B (segun nomenclatura `35B-A3B`) |
| Parametros activos | 3B (segun nomenclatura `35B-A3B`) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`MiniCPM-V-4_7-35B-A3B-Q4_K_M.gguf`) empaquetado como `weights.loom` y programas `.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `40c6eb6cf9`, contra `ROCm/hrx-system` `4804a0259e` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se documentan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo unico conocido es la arquitectura declarada por la nomenclatura del checkpoint: un transformer de mezcla de expertos con 35B parametros totales y 3B activos, lo que en inferencia se traduce en un coste computacional por token cercano al de un modelo denso de 3B, aunque con una huella de memoria determinada por los 35B (o por su version cuantizada a Q4_K_M).

La innovacion tecnica relevante de este repositorio no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` y kernels especificos para el dispositivo a partir del GGUF sin modificar el checkpoint, y `loom-serve` los ejecuta sobre ROCm/hrx-system. La tarjeta describe dos opciones de ejecucion con impacto en rendimiento: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo, y es la configuracion usada en las mediciones), y `--pool_backing=fixed`, que reserva por adelantado el pool de memoria en lugar de usar backing elastico. El paquete no implementa decodificacion especulativa (marcada como "not applicable") ni razonamiento con esfuerzo configurable ("not applicable").

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada de que funcione.
- Razonamiento / modo thinking: estado "not determined"; el modelo base podria soportarlo, pero el paquete no lo verifica.
- Entrada de imagen: no soportada en Loom, pese a que el modelo upstream MiniCPM-V si la soporta. La puerta `vision` existe pero figura como "not yet re-measured".
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): estado "not determined"; la puerta `sampling` no tiene ejecucion registrada.
- Capacidades multilingues: no disponibles; la tarjeta no declara idiomas.
- Concurrencia: 1 peticion concurrente; la puerta `consistency` (misma salida en concurrencia que en ejecucion aislada) no tiene medicion registrada.

## Casos de uso

- Evaluacion de runtimes AMD ROCm: el paquete sirve para probar `loom-serve` y el pipeline `loom-port` sobre una GPU AMD concreta (Strix Halo / gfx1151) usando un MoE de 35B en Q4_K_M como carga representativa, midiendo latencia y throughput frente a llama.cpp.
- Integracion en Lemonade: mediante `lemonade pull loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom` se puede incorporar el modelo al catalogo local de Lemonade, siempre que la version de `hrx-loom` incluya la revision de runtime requerida.
- Servicio local de chat con API OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, frameworks de agentes) sin adaptadores, con un contexto de 40.960 tokens apto para resumir documentos largos en local.
- Pruebas de regresion de kernels: las puertas `kernel_tests`, `golden`, `compare` y `kl` de `loom-benchmark` permiten comparar la salida del runtime Loom frente a llama.cpp sobre el mismo GGUF, token a token, en prompts cortos y documentos de 1k a 32k tokens.
- Escenarios de razonamiento multi-paso y agentes: la puerta `agent` contempla bucles multi-turno con tool calling (incluida la variante con thinking desactivado), por lo que el paquete esta pensado para validar esos flujos, aunque el estado actual de tool calling es "not determined".
- Despliegue en equipos con memoria unificada: al ser un MoE de 3B activos en Q4_K_M, el modelo es candidato para equipos tipo Strix Halo con memoria compartida CPU/GPU, donde un denso de 35B en la misma cuantizacion resultaria mas lento por token.
- Validacion de cuantizacion Q4_K_M: util para medir la perdida de calidad de esta cuantizacion concreta frente a la ejecucion en f32 del mismo GGUF, que es justamente lo que evalua la puerta `kl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran sin ejecucion registrada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia aritmetica, un MoE de 35B en Q4_K_M ocupa del orden de 20 GB de pesos, a lo que hay que sumar la cache KV para 40.960 tokens de contexto; el runtime no publica cifras medidas.
- GPU objetivo declarada: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395 con memoria unificada. El paquete esta etiquetado con `strix-halo`.
- Compatibilidad con GPU consumer: no verificada. El runtime es especifico de ROCm/hrx-system y no se mencionan NVIDIA, Apple Silicon ni GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull ...`) y el propio cliente `loom-fetch`. La tarjeta advierte de que la version publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia: hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom` | 35B totales / 3B activos (MoE) | 40.960 tokens | `.loom` + GGUF Q4_K_M sobre `loom-serve` (ROCm) | MIT | Borrador, 0 descargas, gates sin medir |
| `openbmb/MiniCPM-V-4.7-35B-A3B-gguf` | 35B totales / 3B activos (MoE) | no disponible en la informacion proporcionada | GGUF, ejecutable con llama.cpp y otros runtimes GGUF | MIT (segun la tarjeta del paquete) | Checkpoint upstream, referenciado en el commit `adc779c` |
| Otros MoE de ~30-40B con ~3B activos | ~30-40B totales / ~3B activos | no disponible | GGUF, safetensors | variable | no disponible: no se han proporcionado datos de modelos comparables |

La comparacion relevante es entre el paquete Loom y su propio checkpoint upstream: el primero anade un runtime especifico de AMD con API OpenAI, pero pierde la entrada de imagen que el modelo upstream si soporta y no tiene mediciones de rendimiento ni de correccion publicadas.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de `ROCm/hrx-system` (`4804a0259e`) con backports de `loom-port`; `hrx-loom 0.3.0` y Lemonade no pueden servirlos sin recompilar `loom-serve`.
- Sin evidencia de correccion: las doce puertas de `loom-benchmark` figuran como "not yet re-measured"; no hay pruebas registradas de que la salida coincida con llama.cpp en texto, tool calling, muestreo ni logits.
- Sin datos de rendimiento: no hay mediciones de throughput ni latencia en Strix Halo para este paquete.
- Vision no soportada: el modelo upstream es multimodal, pero Loom no admite entrada de imagen; cualquier caso de uso con imagenes queda descartado en este paquete.
- Tool calling y modo thinking sin determinar: no se puede asumir que funcionen en produccion.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de alta carga o generaciones muy largas.
- Contexto efectivo limitado a 40.960 tokens por peticion, por debajo de lo que el modelo base podria soportar en otros runtimes.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue ni calidad por idioma.
- Licencia MIT: permisiva y apta para uso comercial, pero la tarjeta no detalla condiciones adicionales del modelo upstream ni de los pesos; conviene verificar la licencia del checkpoint original antes de un despliegue comercial.
- Riesgo de alucinacion: no evaluado; sin puertas de calidad registradas no hay base para estimarlo.
- Repositorio vacio en la practica: 0 descargas, 0 likes y 0.0 GB de tamano reportado; el artefacto debe considerarse no validado por la comunidad.
- Dependencia de hardware concreto: el paquete esta orientado a gfx1151 (Strix Halo) y no se documenta soporte para otras GPUs.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom
- Checkpoint base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-gguf
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
