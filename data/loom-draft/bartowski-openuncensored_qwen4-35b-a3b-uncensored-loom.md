# loom-draft/bartowski-OpenUncensored_Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/bartowski-OpenUncensored_Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom`) generado a partir del checkpoint GGUF `bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF`, en concreto la cuantizacion `Q4_K_M`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una conversion de formato realizada con la herramienta `loom-port` (commit `c78994a957`) contra el runtime `ROCm/hrx-system` (commit `4804a0259e`), pensada para ejecutar el modelo en GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un Qwen de la familia Qwen4 con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun se deduce del nombre del checkpoint; el autor del paquete no publica la ficha tecnica del modelo base, por lo que la mayor parte de especificaciones detalladas no estan disponibles en la informacion proporcionada. La relevancia de este repositorio es de infraestructura: demuestra la ruta de ejecucion de GGUF sobre ROCm mediante Loom, con una API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto configurada en 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

Es un paquete en estado de borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, y las mediciones de rendimiento y de correccion frente a llama.cpp no se han vuelto a medir para esta build. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Qwen4; detalles de capas y atencion no disponibles |
| Parametros totales | 35B (segun el nombre del checkpoint) |
| Parametros activos | 3B (segun el nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas Loom (`.loom`, `weights.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la soporta) |
| Decodificacion especulativa | No aplicable |
| Entrada/salida de audio | No aplicable |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Por el nombre del checkpoint se infiere una arquitectura MoE con 35B parametros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. El modelo base aparece etiquetado como "Uncensored", lo que sugiere un fine-tune con las capas de rechazo reducidas o eliminadas, aunque no se documenta el procedimiento.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-port` traduce el GGUF a programas `.loom` ejecutables sobre ROCm, con un `model.json` que fija los ficheros fuente por sha256 y un `llm_config.json` con la configuracion usada para generar los programas. El arranque recomendado usa `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI.
- Razonamiento y modo "thinking": el estado figura como "not determined" en la tabla de caracteristicas del paquete; la model card menciona pruebas de bucle de tool calling con thinking desactivado (`agent_think_off`), pero sin resultados registrados.
- Tool calling / function calling: estado "not determined"; existe una puerta de correccion `agent` para bucles multi-turno con llamadas a herramientas, sin evidencia registrada.
- Capacidades multimodales: el modelo upstream soporta entrada de imagen, pero Loom no la implementa en este paquete.
- Multilingue: no disponible; no se declaran idiomas.
- Concurrencia limitada a una peticion simultanea.
- Muestreo (`temperature`, `top_k`, semilla, penalizaciones): estado "not determined", con puerta `sampling` sin ejecutar.

## Casos de uso

- Inferencia local en equipos con APU AMD Strix Halo: el paquete esta construido especificamente para gfx1151 (Ryzen AI Max+ 395), de modo que permite ejecutar un MoE de 35B en Q4_K_M en memoria unificada sin GPU dedicada, usando `loom-serve` o Lemonade como servidor.
- Servicio compatible con OpenAI en red local: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede conectar cualquier cliente que hable el protocolo de OpenAI (SDKs de Python, integraciones de terceros) sin adaptar el codigo, aunque con una sola peticion concurrente.
- Procesamiento de documentos largos: la ventana de 40.960 tokens por peticion permite resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes de decenas de miles de tokens en una sola pasada.
- Experimentacion con modelos sin filtros de rechazo: el checkpoint "Uncensored" esta orientado a escenarios de investigacion donde se necesita que el modelo no decline peticiones por politicas de contenido; debe usarse con controles propios de moderacion.
- Evaluacion comparativa de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `logits`) estan disenadas para comparar token a token la salida de Loom frente a llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de fidelidad numerica en ROCm.
- Integracion en pipelines de generacion de codigo o texto con salida acotada: el limite de 4.096 tokens de salida y la API estandar permiten usarlo como backend de tareas de generacion de longitud media, siempre que no se requiera paralelismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo "no se han vuelto a medir" y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada. Tampoco hay comparativa de velocidad frente a llama.cpp en este paquete.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un GGUF Q4_K_M de 35B parametros suele ocupar del orden de 20 GB, pero el paquete no publica la cifra y el modelo usa memoria unificada en el APU objetivo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend `amdgpu://` de ROCm.
- GPU consumer: no se documenta compatibilidad con GPUs NVIDIA ni con Radeon discretas; el paquete esta generado para el runtime ROCm/hrx-system y el dispositivo `amdgpu://`.
- Despliegue: `lemonade pull` (Lemonade) o `loom-serve` instalado con `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Ajustes de ejecucion: `completion_spin_ns=4294967295` y `--pool_backing=fixed`; el primero consume CPU durante la espera activa de finalizaciones de GPU.
- Latencia y throughput: no disponibles; no hay mediciones registradas para esta build.
- Alternativas de despliegue: llama.cpp puede ejecutar el GGUF original (`bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF`), que es la referencia usada por las puertas de correccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen4-35B-A3B Uncensored Q4_K_M) | 35B totales / 3B activos | 40.960 tokens | Loom (`.loom`) | MIT | Runtime draft, solo ROCm/Strix Halo, 1 peticion concurrente |
| `bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF` | 35B totales / 3B activos | no disponible | GGUF | MIT (segun este paquete) | Modelo base del que se genera este paquete; ejecutable con llama.cpp |
| Modelos densos de ~30-35B en Q4_K_M | ~30-35B | variable | GGUF | variable | Mayor coste por token al activar todos los parametros; no hay datos comparativos en la informacion disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Estado de borrador: el paquete se genero con una revision no publicada de `hrx-loom`; las versiones estables de hrx-loom 0.3.0 y Lemonade no lo sirven. Requiere compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: ninguna puerta de calidad (`golden`, `compare`, `kl`, `logits`, `agent`, `sampling`, etc.) tiene resultados registrados para esta build, por lo que no hay garantia medida de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay latencia ni throughput publicados para Strix Halo en este paquete.
- Concurrencia de 1: no es adecuado para servir a varios usuarios simultaneos sin despliegues adicionales.
- Salida limitada a 4.096 tokens: insuficiente para tareas que requieran respuestas muy largas en una sola generacion.
- Sin vision: aunque el modelo upstream acepta imagenes, Loom no soporta entrada de imagen en este paquete.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir que funcionen en produccion sin probarlos.
- Modelo "Uncensored": el fine-tune reduce los rechazos del modelo base, lo que incrementa el riesgo de generar contenido danino o inapropiado; requiere moderacion propia y revision legal antes de exponerlo a usuarios finales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual para el modelo base en la informacion disponible.
- Idiomas: no declarados; no se puede asumir un buen rendimiento multilingue sin evaluarlo.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint original no se detalla en la informacion proporcionada; conviene verificar la del modelo base antes de uso comercial.
- Hardware restringido: disenado para ROCm/amdgpu y, en la practica, para Strix Halo; no hay ruta documentada para NVIDIA u otras GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-OpenUncensored_Qwen4-35B-A3B-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
