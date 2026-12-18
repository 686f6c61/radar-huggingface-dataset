# loom-draft/mradermacher-AdaVaR-3B-loom

## Resumen

AdaVaR-3B-loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF cuantizado `AdaVaR-3B.Q4_K_M.gguf` de mradermacher, que a su vez deriva del modelo base `ZejunLi/AdaVaR-3B`. El autor del paquete es `loom-draft` y la generacion se realizo con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso. El objetivo no es publicar un modelo nuevo, sino ofrecer un artefacto listo para servir en GPUs AMD (en concreto Strix Halo) mediante el runtime `hrx-loom`.

El modelo subyacente tiene 3.000 millones de parametros y una ventana de contexto de 40.960 tokens por peticion, segun la model card del paquete. La relevancia actual es de infraestructura: el paquete demuestra un runtime alternativo a llama.cpp sobre ROCm con mejoras de prefill de hasta el 39 % en documentos de 2k tokens, aunque con una perdida del 20 % en decodificacion a 32k de contexto. Es un artefacto en estado de borrador (draft runtime), no servible todavia con versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado en la informacion) |
| Parametros totales | 3B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base `ZejunLi/AdaVaR-3B`, ni sobre el dataset de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) o innovaciones como atencion lineal o decodificacion especulativa. La model card indica explicitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

Lo que si documenta la model card es la capa de empaquetado: los programas `.loom` se generan con `loom-port` contra `ROCm/hrx-system` (revision `4804a0259e`) con backports de runtime propios. El paquete se sirve con `loom-serve` sobre dispositivo AMD (`amdgpu://`) con dos opciones relevantes: `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija de memoria en lugar de crecimiento elastico). La API expuesta es compatible con OpenAI en `/v1/chat/completions`.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (valor predefinido en el preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no aplica segun la tabla de caracteristicas.
- Razonamiento / thinking: no aplica.
- Razonamiento con esfuerzo configurable: no aplica.
- Decodificacion especulativa: no aplica.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplica.
- Muestreo (sampling): estado no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de chat en GPUs AMD Strix Halo: el paquete esta optimizado para `loom-serve` sobre `amdgpu://` y ofrece 94,1 tok/s de decodificacion en prompt corto, lo que lo hace adecuado para asistentes conversacionales en hardware de escritorio con aceleracion AMD.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 4.171 tok/s en documentos de 1k y 1.582 tok/s en 32k, es viable resumir o extraer informacion de contratos, informes o expedientes sin salir del equipo.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y resultados frente a llama.cpp ROCm `b1411`, por lo que sirve como banco de pruebas reproducible para medir el rendimiento de Loom frente a llama.cpp en la misma GPU.
- Integracion como backend compatible con OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede conectar a clientes y frameworks que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Prototipado de aplicaciones de chat con modelos de 3B cuantizados en Q4_K_M: el tamano reducido permite iterar rapido en un equipo de desarrollo antes de escalar a modelos mayores.
- Despliegue en entornos con restricciones de licencia permisivas: la licencia MIT del paquete facilita su inclusion en productos internos o comerciales, siempre que se cumplan las condiciones del modelo base.

## Benchmarks y rendimiento

La model card publica resultados de rendimiento (no de calidad) medidos el 2026-12-17 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S04-D01), con limite de potencia de 85 W, frente a llama.cpp ROCm `b1411` con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 94,1 | +3 % |
| Decodificacion tok/s, contexto 2k | 90,1 | +1 % |
| Decodificacion tok/s, contexto 32k | 48,4 | -20 % |
| Prefill tok/s, documento 1k | 4.171,2 | +36 % |
| Prefill tok/s, documento 2k | 3.964,8 | +39 % |
| Prefill tok/s, documento 8k | 3.141,4 | +27 % |
| Prefill tok/s, documento 16k | 2.373,9 | +14 % |
| Prefill tok/s, documento 32k | 1.582,3 | +2 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card tampoco incluye evidencia de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`): todas figuran como "no evidence".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete usa cuantizacion Q4_K_M de un modelo de 3B, lo que en la practica situa el peso en torno a 2 GB, aunque la model card no lo confirma.
- GPU recomendadas: AMD Strix Halo, unica plataforma medida en la model card (runners AMD DevLab Dispatch, limite de 85 W).
- Compatibilidad con GPU de consumo: no confirmada; el runtime Loom se sirve sobre `amdgpu://`, por lo que no hay soporte documentado para NVIDIA ni para GPUs AMD consumer distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte que esa version publicada no sirve estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/mradermacher-AdaVaR-3B-loom`), con la misma salvedad de version.
- Latencia y throughput: decodificacion de 94,1 tok/s en prompt corto y prefill de 4.171,2 tok/s en documentos de 1k, segun las mediciones citadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdaVaR-3B-loom (este paquete) | 3B | 40.960 tokens | 94,1 tok/s decodificacion (Strix Halo) | MIT | Paquete Loom en HF, runtime en borrador |
| mradermacher/AdaVaR-3B-GGUF | 3B | no disponible | Referencia de comparacion en la model card | no disponible | GGUF en HF |
| ZejunLi/AdaVaR-3B | 3B | no disponible | no disponible | no disponible | Modelo base en HF |
| llama.cpp ROCm `b1411` con el mismo GGUF | 3B | 65.536 tokens (argumento `-c 65536`) | Base de comparacion: hasta 20 % mejor en decodificacion a 32k | MIT (llama.cpp) | Runtime estable |

La comparativa se limita al mismo modelo en distintos formatos y al runtime de referencia; no se dispone de datos de modelos de 3B alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision no publicada de `hrx-loom`; las versiones publicadas 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia documentada de que la salida coincida con la de llama.cpp o con la matematica exacta del modelo.
- Perdida de rendimiento en contextos largos: la decodificacion a 32k es un 20 % mas lenta que llama.cpp, lo que desaconseja este runtime para cargas con contexto muy extendido.
- Concurrencia limitada a 1 peticion simultanea, insuficiente para servicios multiusuario.
- Sin soporte de tool calling, razonamiento ni decodificacion especulativa.
- Sin soporte de entrada de imagen en Loom, pese a que el modelo original si la soporta.
- Idioma y sesgos: no hay informacion sobre idiomas soportados ni sesgos conocidos; el riesgo de alucinacion no esta evaluado en la informacion disponible.
- Licencia MIT en el paquete, pero la licencia y condiciones del modelo base `ZejunLi/AdaVaR-3B` no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- Los resultados de rendimiento se midieron en un runner concreto (Strix Halo, 85 W) y pueden no trasladarse a otro hardware.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-AdaVaR-3B-loom
- GGUF de origen: https://huggingface.co/mradermacher/AdaVaR-3B-GGUF
- Modelo base: https://huggingface.co/ZejunLi/AdaVaR-3B
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50180216618
