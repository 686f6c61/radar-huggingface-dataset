# loom-draft/runmyai-Flint-40B-TokenWing-loom

## Resumen

`loom-draft/runmyai-Flint-40B-TokenWing-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `flint-UD-Q4_K_XL.tokenwing.gguf` del modelo base `runmyai/Flint-40B-TokenWing`. No es un modelo nuevo: es un empaquetado de inferencia generado con `loom-port`, una herramienta que compila programas especificos para el runtime Loom de ROCm (`hrx-system`), sin intervencion de un LLM en el bucle de generacion.

El objetivo del paquete es servir el checkpoint GGUF sin modificar sobre GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), exponiendo una API compatible con OpenAI (`/v1/chat/completions`). El modelo base tiene 40.000 millones de parametros segun su nombre, cuantizado en UD-Q4_K_XL, con una ventana de contexto configurada de 40.960 tokens por peticion y un limite de 4.096 tokens de salida.

Su relevancia es acotada y experimental: es un borrador de runtime (las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`), el repositorio ocupa 0,0 GB en el momento de la consulta y no hay mediciones de rendimiento ni de correctitud registradas para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de un modelo de 40B; arquitectura interna no documentada en la informacion disponible) |
| Parametros totales | 40B (segun el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (unica variante empaquetada: `flint-UD-Q4_K_XL.tokenwing.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |

Otros datos del paquete:

| Parametro | Valor |
|---|---|
| Tamano del repo | 0,0 GB (segun la API de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |
| Esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `c78994a957`, contra `ROCm/hrx-system` commit `4804a0259e` |
| Checkpoint origen | `runmyai/Flint-40B-TokenWing` @ `4a58b96` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base `runmyai/Flint-40B-TokenWing`: no se indica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, cabezas o dimension de embeddings. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si se documenta es la capa de despliegue. `loom-port` genera, a partir del GGUF y de `llm_config.json`, un conjunto de programas `.loom` (`program/*.loom`) y un fichero `weights.loom`, junto con `tokenizer.json`, `model.json` (con hashes sha256 de los ficheros fuente verificados por `loom-fetch`) y `info.json`. El runtime Loom ejecuta kernels generados especificamente para el dispositivo AMD objetivo. El paquete activa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y reserva de antemano el pool de memoria (`--pool_backing=fixed`); estas dos opciones son las usadas en las mediciones de la tarjeta, aunque para este paquete dichas mediciones aun no se han repetido. No se mencionan innovaciones como decodificacion especulativa (marcada como "no aplicable"), atencion lineal ni modos de razonamiento.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "no determinado" en la tabla de caracteristicas del autor.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperatura, top_k, semilla): estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de la pila Loom sobre Strix Halo: el paquete sirve para probar el runtime `hrx-loom` y los kernels generados por `loom-port` en una APU AMD Ryzen AI Max+ 395, comparando la salida y las probabilidades del siguiente token contra la referencia de llama.cpp sobre el mismo GGUF.
- Desarrollo de kernels de inferencia para ROCm: los ficheros `program/*.loom` y las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) permiten validar implementaciones de kernel contra implementaciones de referencia y contra el calculo exacto en f32 del mismo GGUF.
- Asistente conversacional local con contexto largo: con 40.960 tokens de ventana y una API estilo OpenAI, puede atender conversaciones multi-turno o analisis de documentos extensos en una maquina de escritorio con GPU AMD, siempre que se acepte el limite de una peticion concurrente.
- Integracion en Lemonade: el paquete esta pensado para `lemonade pull loom-draft/runmyai-Flint-40B-TokenWing-loom`, de modo que encaja en flujos de despliegue local gestionados por Lemonade una vez que una version publicada de `hrx-loom` incluya la revision necesaria.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: al fijar una unica cuantizacion y un unico checkpoint, sirve para medir el impacto de esa cuantizacion en calidad y velocidad frente a otras variantes del mismo modelo base.
- Referencia para portar otros GGUF a Loom: el paquete documenta el flujo completo (`loom-fetch`, `loom-serve`, `model.json.lock` con sha256) y puede tomarse como plantilla para empaquetar otros checkpoints de 40B en el mismo runtime.
- Validacion de agentes multi-turno con tool calling: la puerta `agent` y `agent_think_off` estan definidas para comprobar el renderizado exacto de prompts, la reutilizacion de historial y la validez de las llamadas a herramientas frente a llama.cpp, aunque en este paquete aun no hay resultados registrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una seccion de rendimiento frente a llama.cpp para Strix Halo (gfx1151), pero indica explicitamente que los resultados de este paquete aun no se han vuelto a medir. Todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia teorica, un checkpoint de 40B en Q4_K_XL ocupa del orden de 22-24 GB de pesos, pero la informacion proporcionada no confirma el tamano real del fichero ni el consumo del pool de memoria de Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), la unica plataforma mencionada en la tarjeta.
- Otras GPU AMD o NVIDIA: no disponible; el paquete se genera contra `ROCm/hrx-system` y no se documenta soporte para otras arquitecturas.
- Cabe en GPU de consumo: no confirmado. Strix Halo es una APU con memoria unificada, no una GPU discreta de consumo; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue:
  - `loom-serve` desde `hrx-loom[hf]==0.3.0` (con la salvedad de que las versiones publicadas no pueden servir este paquete y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
  - Lemonade (`lemonade pull loom-draft/runmyai-Flint-40B-TokenWing-loom`), con la misma limitacion de version.
  - `loom-fetch huggingface:loom-draft/runmyai-Flint-40B-TokenWing-loom:chat --output=flint` para descargar el paquete.
  - llama.cpp: no es una via de despliegue de este paquete, pero se usa como referencia de correctitud sobre el mismo GGUF.
- Latencia y throughput: no disponibles; las mediciones para este paquete no se han repetido.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete, por lo que la comparativa se limita a aspectos de formato y licencia. Las alternativas son el propio checkpoint GGUF sin empaquetar y otras variantes de cuantizacion del mismo modelo base.

| Aspecto | `loom-draft/runmyai-Flint-40B-TokenWing-loom` | `runmyai/Flint-40B-TokenWing` (GGUF original) | Otras cuantizaciones del mismo base |
|---|---|---|---|
| Parametros | 40B (segun nombre) | 40B (segun nombre) | 40B (segun nombre) |
| Contexto | 40.960 tokens por peticion | no disponible | no disponible |
| Cuantizacion | UD-Q4_K_XL | UD-Q4_K_XL (`flint-UD-Q4_K_XL.tokenwing.gguf`) | no disponible |
| Formato | programas `.loom` + `weights.loom` | GGUF | GGUF |
| Runtime | Loom (`hrx-loom`, ROCm) | llama.cpp y compatibles GGUF | llama.cpp y compatibles GGUF |
| Licencia | MIT | MIT (heredada del base) | no disponible |
| Estado | Borrador, sin mediciones | Publicado | no disponible |
| Concurrencia | 1 peticion | depende del runtime | depende del runtime |

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- El repositorio figura con 0,0 GB en la API de Hugging Face, lo que sugiere que los artefactos pueden no estar completos o no haberse subido; conviene verificar antes de usarlo.
- Sin mediciones de rendimiento ni de correctitud: todas las puertas de la tarjeta estan como "not yet re-measured", por lo que no hay evidencia de que la salida coincida con llama.cpp en este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con varios usuarios concurrentes.
- Maximo de 4.096 tokens de salida por respuesta, independientemente del contexto de entrada de 40.960 tokens.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no se puede asumir su funcionamiento en produccion.
- Sin soporte de vision ni de audio (marcados como no aplicables).
- Hardware restringido: solo se documenta Strix Halo (gfx1151); no hay informacion sobre otras GPU AMD, NVIDIA ni CPU.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base `runmyai/Flint-40B-TokenWing` no tiene documentacion de entrenamiento, sesgos ni datos de procedencia en la informacion disponible, por lo que no se pueden evaluar riesgos de sesgo, alucinacion ni cumplimiento normativo.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de ningun tipo.
- El paquete depende de un commit concreto de `loom-port` y de `ROCm/hrx-system`; cambios de version pueden romper la compatibilidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/runmyai-Flint-40B-TokenWing-loom
- Modelo base: https://huggingface.co/runmyai/Flint-40B-TokenWing
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
