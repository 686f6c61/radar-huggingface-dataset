# loom-draft/tracinginsights-tif1-lfm3-runs-loom

## Resumen

`loom-draft/tracinginsights-tif1-lfm3-runs-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `tracinginsights/tif1-lfm3-runs`, en concreto el archivo `ablit/ABL-own/model-Q4_0.gguf`. El autor del paquete es `loom-draft`, y la generacion se ha realizado con la herramienta `loom-port` (sin ningun LLM en el bucle) contra el runtime ROCm/hrx-system. No es, por tanto, un modelo nuevo: es una reempaquetado para el ecosistema Loom orientado a ejecucion en GPUs AMD, con mencion explicita a Strix Halo (gfx1151).

El modelo base pertenece a la familia LFM3 (segun el nombre del checkpoint), pero la informacion disponible no incluye arquitectura, numero de parametros, datos de entrenamiento ni composicion del dataset. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con un contexto declarado de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de 1 peticion simultanea.

Su relevancia es fundamentalmente de infraestructura: demuestra el flujo de portado de un GGUF a Loom para GPUs AMD y publica una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) frente a llama.cpp. No obstante, el propio autor advierte de que es un runtime en borrador y de que las mediciones aun no se han repetido en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint `tracinginsights/tif1-lfm3-runs`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_0 (GGUF de origen); el paquete Loom usa `weights.loom` generados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `weights.loom` (paquete Loom) |

Especificaciones adicionales del paquete:

| Parametro | Valor |
|---|---|
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion |
| API | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador de tarjeta | `7742274` |
| Commit de `loom-port` | `c78994a957` |
| Revision de `ROCm/hrx-system` | `4804a0259e` |
| Checkpoint de origen | `tracinginsights/tif1-lfm3-runs` @ `d95fb6f`, `ablit/ABL-own/model-Q4_0.gguf` |
| Dispositivo objetivo | AMD Strix Halo (gfx1151), via `amdgpu://` |
| Descargas | 55 |
| Likes | 0 |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base: la tarjeta del paquete no describe si es un transformer denso, MoE, SSM o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. El nombre del checkpoint (`tif1-lfm3-runs`) sugiere que deriva de la familia LFM3, pero no se confirma en la informacion proporcionada.

Lo que si se describe es la capa de ejecucion: `loom-port` compila el GGUF a programas `.loom` que se ejecutan sobre `hrx-system` en GPUs AMD. La tarjeta detalla una bateria de puertas de correccion que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, incluyendo comparacion token a token en modo greedy, proximidad de probabilidades (gate `kl`) frente a una ejecucion f32 del mismo GGUF, consistencia bajo concurrencia, equivalencia de decodificacion especulativa (aunque marcada como no aplicable en la tabla de features), y comportamiento de muestreo (`temperature`, `top_k`, `seed`, `min_p`, penalizaciones). Todas las puertas aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Maximo de 4.096 tokens de salida por respuesta.
- Tool calling: no determinado ("not determined").
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no determinado.
- Entrada/salida de audio: no determinado.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): no determinado; existe una puerta de correccion especifica pero sin mediciones registradas.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en GPUs AMD Strix Halo: el paquete esta pensado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` con `--device=amdgpu://`, permitiendo servir un modelo cuantizado Q4_0 en hardware AMD sin depender de CUDA.
- Evaluacion de la pila Loom frente a llama.cpp: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) permiten comparar token a token y distribucion de probabilidades contra la referencia de llama.cpp sobre el mismo GGUF, util para validar compiladores de kernels.
- Integracion en Lemonade: el paquete se puede recuperar con `lemonade pull loom-draft/tracinginsights-tif1-lfm3-runs-loom`, lo que facilita su uso en un servidor local con API compatible con OpenAI.
- Prototipado de asistentes conversacionales con contexto largo: los 40.960 tokens de contexto permiten mantener conversaciones multi-turno extensas o procesar documentos de decenas de miles de tokens en una sola peticion.
- Pruebas de generacion de codigo y tareas de un solo turno: con 4.096 tokens de salida y API estilo OpenAI, el modelo puede integrarse en scripts de generacion de codigo, resumenes o extraccion de informacion, siempre que se valide la calidad del modelo base (no documentada).
- Banco de pruebas de portabilidad GGUF a Loom: el flujo `loom-fetch` + `loom-serve` sirve como referencia para portar otros checkpoints GGUF al ecosistema Loom y medir su correccion.
- Investigacion sobre decodificacion en GPUs AMD: los parametros `completion_spin_ns=4294967295` y `--pool_backing=fixed` documentados permiten estudiar el compromiso entre latencia de finalizacion en GPU y uso de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion aparecen sin ejecucion registrada.

| Gate | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | no medido |
| `golden` | Referencia de llama.cpp sobre el mismo GGUF: tokens greedy y top-5 log-probs | no medido |
| `compare` | Salida greedy frente a llama.cpp, token a token | no medido |
| `kl` | Proximidad de probabilidades frente a una ejecucion f32 del mismo GGUF | no medido |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | no medido |
| `consistency` | Consistencia bajo peticiones concurrentes | no medido |
| `spec` | Equivalencia de decodificacion especulativa | no medido |
| `agent` | Bucle multi-turno de tool calling | no medido |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | no medido |
| `sampling` | Comportamiento de temperature, top_k, seed, min_p y penalizaciones | no medido |
| `logits` | Lectura de logits en host (`llm.logits on`) | no medido |
| `decision` | Respuestas de decision (choice, score, noul probabilities) | no medido |

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint de origen es Q4_0, pero no se publica el numero de parametros, por lo que no se puede calcular una cota fiable.
- GPU recomendadas: el paquete esta orientado a AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer NVIDIA; el runtime declarado es `amdgpu://` sobre ROCm/hrx-system.
- Opciones de despliegue:
  - `loom-serve` (hrx-loom 0.3.0, o compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
  - Lemonade (`lemonade pull loom-draft/tracinginsights-tif1-lfm3-runs-loom`).
  - `loom-fetch huggingface:loom-draft/tracinginsights-tif1-lfm3-runs-loom:chat --output=tif1-lfm3-runs`.
- Latencia y throughput: no disponibles. La tarjeta menciona que las mediciones de rendimiento usan `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria), pero no publica cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, y el paquete no documenta parametros ni rendimiento que permitan una comparacion cuantitativa. La unica referencia de comparacion mencionada es llama.cpp como implementacion de referencia sobre el mismo GGUF, pero sin resultados numericos.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con los backports de runtime.
- Sin mediciones de correccion: todas las puertas (`golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de fidelidad frente a llama.cpp.
- Sin datos de rendimiento: no se publican latencia ni throughput.
- Capacidades no determinadas: tool calling, razonamiento/thinking, entrada de imagen, audio y muestreo figuran como "not determined", lo que impide asumir su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe el uso en escenarios de alta carga.
- Contexto y salida acotados: 40.960 tokens de entrada por peticion y 4.096 tokens de salida como maximo del preset.
- Modelo base sin documentar: se desconocen arquitectura, parametros, idiomas y datos de entrenamiento, asi que no se pueden evaluar sesgos ni riesgo de alucinacion a partir de la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint de origen (`tracinginsights/tif1-lfm3-runs`) y de los componentes de runtime (hrx-loom, ROCm) antes de desplegar en produccion.
- Dependencia de hardware AMD: el paquete declara el dispositivo `amdgpu://`; no hay evidencia de funcionamiento en GPUs NVIDIA.
- Fecha de creacion y actualizacion muy recientes (diciembre de 2026) y solo 55 descargas, lo que indica un paquete poco contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/tracinginsights-tif1-lfm3-runs-loom
- Modelo base: https://huggingface.co/tracinginsights/tif1-lfm3-runs
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
