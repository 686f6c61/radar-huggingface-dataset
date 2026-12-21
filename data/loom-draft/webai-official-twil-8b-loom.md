# loom-draft/webAI-Official-TwIL-8B-loom

## Resumen

`loom-draft/webAI-Official-TwIL-8B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `webAI-Official/TwIL-8B`, en su variante `TwIL-8B-Q4_K_M-verbose.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (solo el generador, sin LLM en el bucle) contra el runtime `ROCm/hrx-system`. No es, por tanto, un modelo nuevo: es una distribucion lista para servir el modelo base en GPUs AMD mediante el stack Loom y Lemonade.

El interes practico esta en el runtime: el paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`), con un preset de 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida. La model card incluye mediciones comparativas frente a llama.cpp ROCm sobre AMD Strix Halo a 85 W, con margenes de entre -2 % y -87 % segun la fase (decode frente a prefill de documentos largos).

Es relevante ahora porque documenta el estado embrionario del ecosistema Loom para GPUs AMD: los programas publicados dependen de una revision concreta de `loom-port` (`85a695125d`) y de `hrx-system` (`cffb8e5e85`), y ni `hrx-loom 0.3.0` ni Lemonade pueden servirlos todavia sin compilar `loom-serve` desde ese commit. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base `webAI-Official/TwIL-8B`; la model card no la describe) |
| Parametros totales | 8B (segun el nombre del modelo base; no se detalla en la card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF `TwIL-8B-Q4_K_M-verbose.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | `webAI-Official/TwIL-8B` |
| Fecha de publicacion / actualizacion | 2026-12-17 / 2026-12-20 |
| Descargas / likes | 74 / 0 |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento: no se indican tipo de transformer, numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo unico que se puede afirmar es que el checkpoint subyacente es un GGUF cuantizado en Q4_K_M y que no incluye cabeza MTP (multi-token prediction), dato que la propia card menciona al justificar la ausencia de decodificacion especulativa en las pruebas.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: los programas `.loom` se generan con `loom-port` y se ejecutan sobre `hrx-system`, con opciones de servidor como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elastico). Las mediciones se hicieron con esas dos opciones activas.

## Capacidades

- Generacion de texto conversacional a traves de un endpoint compatible con la API de chat completions de OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Muestreo (parametros de sampling): estado "no determinado".
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado para este modelo exacto).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponibles; la card no declara idiomas.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio de chat local en GPU AMD: el paquete se sirve con `loom-serve` o con Lemonade y expone `/v1/chat/completions`, por lo que puede conectarse a cualquier cliente compatible con OpenAI sin adaptar el codigo de la aplicacion.
- Asistentes sobre documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede procesar informes, contratos o expedientes completos en una sola llamada, aunque el prefill de documentos de 16k-32k tokens es lento (179,6 y 87,1 tok/s respectivamente en Strix Halo) y conviene reservarlo para cargas no interactivas.
- Prototipado de pipelines de IA generativa en hardware Strix Halo: el paquete incluye un preset y mediciones reproducibles, lo que permite evaluar el stack Loom frente a llama.cpp ROCm en el mismo equipo antes de decidir el motor de inferencia.
- Generacion de codigo y texto en entornos de desarrollo con GPU integrada AMD: el modelo de 8B en Q4_K_M cabe en la memoria unificada de un Strix Halo, y el servidor local evita depender de APIs externas para tareas de autocompletado o resumen.
- Evaluacion comparativa de runtimes: la model card documenta metodologia (medianas de 3 sesiones, mismos prompts, mismos runners) y resultados, lo que sirve como plantilla para benchmarks internos de motores de inferencia.
- Despliegue experimental en entornos con requisitos de licencia permisiva: al ser MIT, el paquete puede integrarse en productos propietarios, siempre que se asuma que el runtime es una version en borrador no publicada.
- Investigacion sobre cuantizacion Q4_K_M: permite medir el impacto de la cuantizacion de 4 bits en un modelo de 8B sobre un backend concreto (ROCm en Strix Halo) con datos de throughput publicados.

## Benchmarks y rendimiento

La model card publica mediciones de throughput de Loom comparadas con llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre AMD Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 38,3 | -2 % |
| Decode, contexto de 2k | 35,8 | -2 % |
| Decode, contexto de 32k | 18,0 | -8 % |
| Prefill, documento de 1k | 968,9 | -13 % |
| Prefill, documento de 2k | 785,8 | -29 % |
| Prefill, documento de 8k | 331,3 | -66 % |
| Prefill, documento de 16k | 179,6 | -79 % |
| Prefill, documento de 32k | 87,1 | -87 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; los valores son medianas de 3 sesiones (mediana de muestras por sesion: 4 muestras para decode_2k, 1 muestra para el resto); llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; las mediciones son del 2026-12-20 en un runner AMD DevLab Dispatch Strix Halo (X2-LA03-S01-D07) bajo Linux, con `loom-serve` de `loom-port 85a695125d` y `hrx-system cffb8e5`. La roofline no se calculo. El margen dentro de +-3 % se considera empate segun la propia card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es un GGUF Q4_K_M de un modelo de 8B, lo que en la practica ronda los 5-6 GB de pesos, pero la card no publica cifras de memoria.
- GPU objetivo: AMD Strix Halo (memoria unificada), unico hardware con mediciones publicadas.
- GPU recomendadas: no disponibles; el paquete esta orientado a AMD con ROCm (`--device=amdgpu://`), no a NVIDIA.
- Cabe en GPU consumer: si, en APUs AMD Strix Halo con memoria unificada; no hay datos para GPUs discretas consumer.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull loom-draft/webAI-Official-TwIL-8B-loom`), y compilacion manual de `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 38,3 tok/s con prompt corto, 35,8 tok/s a 2k de contexto y 18,0 tok/s a 32k; prefill de 968,9 tok/s para 1k y 87,1 tok/s para 32k, medidos en Strix Halo a 85 W con espera activa de GPU.
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar este paquete con modelos de la misma categoria en parametros, contexto, rendimiento y licencia. La unica comparacion publicada es de motor de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo GGUF, no frente a otros modelos.

| Aspecto | Loom (este paquete) | llama.cpp ROCm (mismo GGUF) |
|---|---|---|
| Modelo | TwIL-8B Q4_K_M | TwIL-8B Q4_K_M |
| Contexto | 40.960 tokens | 65.536 tokens configurados (`-c 65536`) |
| Decode, prompt corto | 38,3 tok/s | ~2 % superior |
| Prefill, 32k | 87,1 tok/s | ~87 % superior |
| API | OpenAI-style `/v1/chat/completions` | servidor propio compatible con OpenAI |
| Licencia del paquete | MIT | MIT (llama.cpp) |
| Estado | Borrador, requiere build concreta | Version `b1413` publicada |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra `loom-port 85a695125d` y `hrx-system cffb8e5e85`; ni `hrx-loom 0.3.0` ni Lemonade pueden servirlos todavia, y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card. No hay verificacion publicada de que las salidas coincidan token a token con la referencia de llama.cpp.
- Rendimiento de prefill muy inferior a llama.cpp en documentos largos: el margen empeora desde -13 % a 1k hasta -87 % a 32k, lo que penaliza cargas con prompts extensos.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, por lo que no se puede acelerar el decode con drafting.
- Concurrencia limitada a 1 peticion simultanea en el preset; no apto para servidores con trafico paralelo sin cambios en la configuracion.
- Funcionalidades sin determinar: tool calling, razonamiento, reasoning effort y parametros de muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Capacidades multimodales ausentes: sin imagen ni audio.
- Idiomas no declarados: la card no especifica cobertura linguistica.
- Sesgos y riesgo de alucinacion: no hay informacion especifica; son riesgos generales de un modelo de 8B cuantizado a 4 bits y deben evaluarse con datos propios.
- Mediciones en hardware concreto: los numeros provienen de runners AMD DevLab Dispatch Strix Halo a 85 W y pueden variar entre sesiones y equipos.
- El endpoint de ejemplo de la card usa el identificador de modelo `ibm-granite/granite-4.2-8b` y el directorio de salida `granite-4.2-8b`, lo que sugiere que la plantilla se reutilizo de otro paquete; conviene verificar el identificador real antes de integrarlo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/webAI-Official-TwIL-8B-loom
- Modelo base: https://huggingface.co/webAI-Official/TwIL-8B
- Repositorio de Loom (`ROCm/hrx-system`): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit concreto de `loom-port`: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50680484983
- `info.json` con throughput y fuentes de medida: https://huggingface.co/loom-draft/webAI-Official-TwIL-8B-loom/blob/main/info.json

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, y no guardan relacion con este paquete; se han descartado.
