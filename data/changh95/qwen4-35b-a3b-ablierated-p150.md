# changh95/Qwen4-35B-A3B-ablierated-p150

## Resumen

Qwen4-35B-A3B-abliterated-p150 es un port cuantizado de inferencia en metal desnudo del modelo Qwen4-35B-A3B-abliterated, una variante del Qwen4-35B-A3B de Alibaba en la que se ha eliminado el subespacio de rechazo (abliteration). El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, 256 expertos enrutados (8 enrutados mas 1 compartido por token) y una tabla de embeddings n-gram de 20.000 millones de parametros. La arquitectura alterna tres capas de Gated DeltaNet (atencion lineal) por cada capa de Qwen Sparse Attention, con 40 capas en total y una ventana de contexto nativa de 1.048.576 tokens.

El paquete, publicado por el usuario changh95, no contiene pesos nuevos: es un bundle de tt-model-manager v6 para una unica tarjeta Tenstorrent Blackhole p150. Incluye el binario `bin/tt-lab-qwen4`, escrito en C++ para metal desnudo con firmware RISC-V propio, que se ejecuta directamente sobre Linux sin Python, PyTorch, tt-metal, Docker ni compilador en tiempo de ejecucion. Los pesos se descargan de los repositorios upstream y las imagenes de pesos para dispositivo se obtienen de un repositorio de imagenes aparte.

Su relevancia es doble: por un lado demuestra la viabilidad de servir un MoE de 35B con contexto de 1M tokens sobre hardware no-GPU (un acelerador Tenstorrent); por otro, al estar basado en un checkpoint abliterado, elimina en gran medida el alineamiento de rechazo, lo que lo orienta a investigacion de mecanismos de rechazo, interpretabilidad y red teaming, no a despliegues de produccion sin controles de seguridad adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 3 capas Gated DeltaNet (atencion lineal) + 1 capa Qwen Sparse Attention por bloque, 40 capas; 256 expertos enrutados (8 + 1 compartido por token) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (nativa, soportada por ambos perfiles de servicio) |
| Tipos de cuantizacion | Imagenes de pesos para dispositivo preconvertidas (perfiles `default` y `fast`); tabla n-gram en int8; no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Imagenes de pesos para dispositivo (19,56-24,85 GiB por perfil) + checkpoint upstream de 113,7 GB; tabla n-gram int8 de 21,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion lineal y atencion dispersa: cada bloque de cuatro capas contiene tres capas Gated DeltaNet y una capa Qwen Sparse Attention con 16 cabezas de consulta y 2 de clave/valor, dotada de un indexador que selecciona 2.048 tokens anteriores. Cada capa va seguida de la capa de expertos (256 expertos enrutados, 8 activos mas 1 compartido). Ademas incorpora una tabla de embeddings n-gram de 20.000 millones de parametros, de la que el CPU del host recupera las filas correspondientes desde una tabla int8 en memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La variante abliterated elimina el subespacio de rechazo del checkpoint original, un proceso de modificacion de pesos que reduce la tendencia del modelo a negarse a responder. El port a p150 anade infraestructura propia: Prefill Engine v2, decodificacion especulativa MTP (con limite de 128K en el perfil `default` y 256K en `fast`), mascara de gramatica JSON Schema 2020-12 y cache de prefijos de hasta 6 GiB en el host.

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Generacion de codigo y matematicas (heredadas del modelo base; sin datos de benchmark disponibles).
- Llamada a herramientas (tool calling) y function calling.
- Generacion estructurada con mascara de gramatica JSON Schema 2020-12.
- Razonamiento multi-paso y uso como agente.
- Procesamiento de documentos largos de hasta 1M tokens (contexto nativo completo en ambos perfiles).
- Compatibilidad con clientes OpenAI y Anthropic.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Vision y audio: no disponible; el paquete sirve unicamente el modelo de texto.
- Alineamiento de rechazo sustancialmente eliminado (abliteration), lo que afecta a su comportamiento ante peticiones sensibles.

## Casos de uso

- Investigacion del mecanismo de rechazo: el checkpoint abliterado permite estudiar como se representa y se suprime la negativa a responder, comparando activaciones con el modelo original.
- Red teaming y evaluacion de robustez: util para probar defensas y filtros de moderacion frente a un modelo sin alineamiento de rechazo, en entornos aislados y controlados.
- Analisis de documentos muy largos: con 1M tokens de contexto nativo se pueden procesar libros completos, expedientes o bases de codigo en una sola pasada sin trocear.
- Generacion estructurada de JSON: la mascara de gramatica JSON Schema 2020-12 garantiza salidas validas para integracion en pipelines de datos o APIs.
- Agentes con tool calling: la compatibilidad con clientes OpenAI y Anthropic permite conectarlo a frameworks de agentes existentes sin adaptadores.
- Inferencia local y offline sobre hardware no-GPU: el binario en metal desnudo evita Python, PyTorch y Docker, lo que simplifica despliegues en entornos con requisitos estrictos de aislamiento.
- Servicio de chat de baja latencia en una sola tarjeta: el Prefill Engine v2 alcanza 2.484-2.741 tok/s a 1K y 2.690-2.923 tok/s a 32K, adecuado para prototipos de atencion al cliente con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de inferencia:

| Metrica | Perfil `default` | Perfil `fast` |
|---|---|---|
| Prefill HTTP a 1K | 2.484-2.741 tok/s | no disponible |
| Prefill HTTP a 32K | 2.690-2.923 tok/s | no disponible |
| Limite de decodificacion especulativa MTP | 128K | 256K |
| Arranque en caliente | 25,0 s (13,6 s carga de pesos + 10,0 s lectura n-gram) | 18,0 s (10,9 s carga de pesos + resto n-gram) |
| Arranque en frio desde disco | 71,0 s | no disponible |
| Pico de memoria del host (`RssAnon`) | 21,66 GB | 21,12 GB |
| Pico de memoria del host (`VmRSS`) | 22,63 GB | 22,09 GB |
| Imagenes de pesos para dispositivo | 26,7 GB / 24,85 GiB | 21,0 GB / 19,56 GiB |

## Requisitos de hardware

- Acelerador: una tarjeta Tenstorrent Blackhole p150 y el driver tt-kmd 2.10 o superior; el servidor abre el chip 0 (`/dev/tenstorrent/0`) salvo que se indique otro con `-- --device N` o `QWEN4_DEVICE=N`.
- No es compatible con GPU NVIDIA ni AMD: el binario esta escrito para el firmware RISC-V de Blackhole.
- CPU del host: Linux x86-64 con AVX2 y glibc 2.35 o superior (Ubuntu 22.04 o superior).
- Memoria del host: 64 GB recomendados; medido un pico de 21,66 GB `RssAnon` en servicio HTTP con contexto de 1M.
- Paginas enormes: una hugepage libre de 1 GiB por servidor, usada como buffer DMA; `run.sh` no arranca sin ella.
- Disco: 113,7 GB del checkpoint upstream mas 26,7 GB (perfil `default`) o 21,0 GB (`fast`) de imagenes; unos 162 GB para `default` y 183 GB con ambos perfiles, mas 21,1 GB de tabla n-gram.
- Despliegue: tt-model-manager (`tt-model pull` / `serve` / `check` / `stop`) o bash con `install.sh` / `run.sh`; sin vLLM, llama.cpp, Ollama ni TGI.
- Acceso al checkpoint upstream: el repositorio `orcarouter/Qwen4-35B-A3B-abliterated` es de acceso restringido (`gated: auto`) y requiere aceptar el acuerdo y autenticarse con `HF_TOKEN` o `hf auth login`.
- Latencia y throughput: ver tabla de benchmarks; el arranque en caliente es de 25,0 s en `default` y 18,0 s en `fast`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-p150 | 35B / 3B | 1.048.576 | Apache-2.0 | Tenstorrent Blackhole p150 | Port en metal desnudo de un checkpoint abliterado |
| Qwen4-35B-A3B (original) | 35B / 3B | 1.048.576 | Apache-2.0 | GPU convencional | Modelo base con alineamiento de rechazo intacto |
| Qwen4-35B-A3B-abliterated | 35B / 3B | 1.048.576 | Apache-2.0 | GPU convencional | Checkpoint abliterado sin port a hardware especifico |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparativa con modelos de otros fabricantes no esta disponible.

## Limitaciones y advertencias

- El alineamiento de rechazo ha sido sustancialmente eliminado: el modelo puede responder a peticiones que el modelo original rechazaria. Los usuarios son responsables de anadir controles de seguridad, moderacion y cumplimiento antes de cualquier despliegue.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingue adecuado.
- Licencia Apache-2.0, que permite uso comercial, pero el paquete es un port de terceros no afiliado ni respaldado por OrcaRouter, el equipo de Qwen ni Alibaba Cloud.
- Dependencia de hardware muy especifico: solo funciona en una tarjeta Tenstorrent Blackhole p150 con driver tt-kmd 2.10 o superior; no hay soporte para GPU.
- Requisitos de disco y memoria elevados: unos 162-183 GB de disco y 64 GB de RAM recomendados en el host.
- El acceso al checkpoint upstream esta restringido y requiere autenticacion en Hugging Face.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- El paquete sirve unicamente el modelo de texto; no incluye vision ni audio.

## Enlaces

- [Hugging Face: changh95/Qwen4-35B-A3B-ablierated-p150](https://huggingface.co/changh95/Qwen4-35B-A3B-ablierated-p150)
- [Imagenes de pesos para dispositivo: changh95/Qwen4-35B-A3B-ablierated-p150-images](https://huggingface.co/changh95/Qwen4-35B-A3B-ablierated-p150-images)
- [Checkpoint upstream abliterado: orcarouter/Qwen4-35B-A3B-abliterated](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
- [Codigo fuente del port: extra_code/tt_lab_qwen4](https://huggingface.co/changh95/Qwen4-35B-A3B-ablierated-p150/tree/main/extra_code/tt_lab_qwen4)
