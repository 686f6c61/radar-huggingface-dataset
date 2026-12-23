# loom-draft/bartowski-Qwen_Qwen3-8B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-8B-loom` es un paquete de despliegue para AMD Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `bartowski/Qwen_Qwen3-8B-GGUF`, en concreto la cuantizacion `Qwen_Qwen3-8B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle) contra ROCm/hrx-system. El modelo subyacente es Qwen3-8B, el modelo abierto de Qwen (Alibaba) de 8.000 millones de parametros con modo de razonamiento y ventana de contexto de 32.768 tokens.

El objetivo del paquete no es ofrecer un modelo nuevo, sino una ruta de inferencia alternativa a llama.cpp sobre GPU AMD Strix Halo (APU con memoria unificada). La model card reporta mejoras de prefill de entre el 18 % y el 28 % frente a la mejor configuracion de llama.cpp ROCm/Vulkan en el mismo hardware, y un decode practicamente empatado (+2 % en prompts cortos y 2k, -4 % en 32k). Es relevante ahora porque demuestra que el ecosistema de runtimes alternativos para hardware AMD puede competir en rendimiento con llama.cpp en un modelo popular de 8B, aunque el runtime se publica como borrador y no esta integrado todavia en las versiones estables de hrx-loom ni en Lemonade.

La licencia declarada es MIT, heredada del modelo base, y el repositorio ocupa 0,0 GB segun los metadatos de Hugging Face (los pesos se descargan por separado mediante `loom-fetch`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B), empaquetado como paquete Loom sobre GGUF |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | no aplicable (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen_Qwen3-8B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,0 GB (metadatos HF) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: es una traduccion del GGUF `Qwen_Qwen3-8B-Q4_K_M.gguf` a programas `.loom` generados por `loom-port` (commit `85a695125d`), compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime propios. El modelo subyacente, Qwen3-8B, es un transformer denso de la familia Qwen3 con soporte de modo de razonamiento (etiquetas think) y una ventana nativa de 32.768 tokens; los detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) no se documentan en la informacion proporcionada.

La innovacion tecnica del paquete es el propio runtime Loom: ejecuta los kernels generados sobre `amdgpu://` con dos opciones destacadas, `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La model card indica que la decodificacion especulativa no aplica: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. Tampoco hay resultados de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`): todas aparecen como "no evidence".

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento (etiquetas think) del modelo base Qwen3-8B; el estado en la tabla de features del paquete aparece como "not determined".
- Tool calling / function calling: el paquete lo marca como "not determined"; el modelo base Qwen3-8B lo soporta, pero no esta verificado en este runtime.
- Contexto de 32.768 tokens por peticion, con prefill medido hasta documentos de 32k.
- Salida maxima de 4.096 tokens por peticion (limite del preset).
- Capacidades multilingues: no verificadas en este paquete; los idiomas del modelo base no se listan en la informacion disponible.
- Vision, audio y decodificacion especulativa: no aplicables en este paquete.
- Concurrencia de 1 peticion simultanea.

## Casos de uso

- Asistente de chat local en escritorio o mini-PC con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone una API compatible con OpenAI, por lo que cualquier cliente existente puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de codigo.
- Procesamiento de documentos largos en local: con 32.768 tokens de contexto y un prefill de 959-1.547 tok/s en documentos de 2k a 32k, es adecuado para resumir o extraer informacion de contratos, informes o articulos de hasta ~25.000 palabras en una sola pasada.
- Evaluacion comparativa de runtimes AMD: el paquete incluye metodologia reproducible (mismo GGUF, mismo runner, mismos prompts, medianas de 3 sesiones) y enlaces a los jobs de DevLab, util para equipos que comparan Loom frente a llama.cpp ROCm/Vulkan sobre el mismo hardware.
- Prototipado de agentes con razonamiento: el modelo base Qwen3-8B admite modo de razonamiento y tool calling, de modo que el paquete sirve para probar flujos multi-paso en local antes de llevarlos a produccion, siempre que se valide el soporte de tool calling en Loom (marcado como no determinado).
- Generacion de codigo asistida en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm/Strix Halo y caber en memoria unificada con Q4_K_M, permite integrar un asistente de codigo en un portatil o mini-PC AMD sin depender de la nube.
- Banco de pruebas para desarrolladores de kernels: el paquete documenta las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) y su estado actual, por lo que es un caso de uso real ejecutar esas verificaciones frente a la referencia de llama.cpp antes de adoptar el runtime.
- Inferencia de un solo flujo con baja concurrencia: con 1 peticion concurrente y 44 tok/s de decode en prompt corto, encaja en herramientas interactivas de un solo usuario (CLI, IDE, chat personal) mas que en servicios multi-tenant.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones; margen dentro de +-3 % considerado empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 44,0 | +2 % |
| Decode tok/s, contexto 2k | 41,3 | +2 % |
| Decode tok/s, contexto 32k | 21,8 | -4 % |
| Prefill tok/s, documento 1k | 1439,2 | +18 % |
| Prefill tok/s, documento 2k | 1547,0 | +26 % |
| Prefill tok/s, documento 8k | 1323,0 | +21 % |
| Prefill tok/s, documento 16k | 1164,6 | +22 % |
| Prefill tok/s, documento 32k | 959,0 | +28 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Argumentos de llama.cpp usados en la comparacion: `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-19 en el runner X2-LA03-S03-D01 (Linux). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las puertas de correccion del paquete aparecen todas sin evidencia.

## Requisitos de hardware

- VRAM/memoria estimada: el GGUF Q4_K_M de un modelo de 8B ocupa del orden de 5 GB; en Strix Halo se usa memoria unificada, y el preset reserva el pool con `--pool_backing=fixed`. La cifra exacta de consumo no esta disponible en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada) mediante ROCm/hrx-system; el paquete esta construido especificamente para `amdgpu://`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete; para esas GPU habria que usar el GGUF original con llama.cpp, vLLM u otro runtime.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo; no hay datos para GPU discretas AMD o NVIDIA con este runtime.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch huggingface:loom-draft/bartowski-Qwen_Qwen3-8B-loom:chat --output=Qwen3-8B`) o Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3-8B-loom`). Requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque hrx-loom 0.3.0 y Lemonade publicados no sirven estos programas.
- Throughput y latencia: 44 tok/s de decode en prompt corto, 41,3 tok/s con 2k de contexto, 21,8 tok/s con 32k; prefill entre 959 y 1.547 tok/s segun longitud del documento. Con 1 peticion concurrente, la latencia por token en decode ronda los 23 ms en prompt corto.
- Nota de consumo: la espera activa (`completion_spin_ns=4294967295`) usa CPU mientras hay trabajo de GPU en vuelo; con `--pool_backing=fixed` se compromete la memoria del pool al arrancar.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen_Qwen3-8B-loom | 8B denso, Q4_K_M | 32.768 | 44 tok/s decode, 1.547 tok/s prefill (Strix Halo, 85 W) | MIT | HF, runtime en borrador (loom-port `85a695125d`) |
| bartowski/Qwen_Qwen3-8B-GGUF (modelo base) | 8B denso, Q4_K_M | 32.768 (segun Qwen3-8B) | Referencia de la comparacion: hasta -28 % en prefill frente a Loom | MIT | HF, ampliamente disponible |
| Qwen3-8B con llama.cpp ROCm `b1412` | 8B denso, Q4_K_M | 65.536 configurado (`-c 65536`) | Base de la comparacion; empate en decode, peor en prefill | MIT | Disponible en produccion |
| Qwen3-8B con Lemonade | 8B denso | no disponible | No puede servir este paquete todavia | MIT | Disponible, sin soporte para estos `.loom` |

La comparativa se limita al mismo modelo en distintos runtimes porque la informacion disponible no incluye datos de otros modelos de 8B (Llama 3.1 8B, Mistral 7B, etc.) medidos en este hardware.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `85a695125d`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos. Hay que compilar `loom-serve` desde ese commit concreta.
- Sin evidencia de correccion: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence"; no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Rendimiento en contexto largo: el decode cae de 44 tok/s (prompt corto) a 21,8 tok/s con 32k de contexto, y el margen frente a llama.cpp pasa a -4 %.
- Concurrencia limitada a 1 peticion; no apto para servicios multi-usuario sin cambios en el runtime.
- Salida maxima de 4.096 tokens por peticion, lo que puede truncar respuestas largas o razonamientos extensos.
- Tool calling, razonamiento y muestreo aparecen como "not determined" en la tabla de features del paquete: no estan verificados en Loom aunque el modelo base los soporte.
- Hardware restringido: solo AMD Strix Halo con ROCm/hrx-system; no hay soporte documentado para GPU NVIDIA ni para otras GPU AMD.
- Sin datos de sesgos, alucinacion ni idiomas en la informacion proporcionada; al ser un empaquetado del modelo base, hereda los sesgos y riesgos de Qwen3-8B.
- Licencia MIT declarada en el paquete y en el modelo base; no se documentan restricciones adicionales, pero conviene revisar la licencia del checkpoint original antes de uso comercial.
- Repositorio de 0,0 GB en HF: los pesos no se alojan en el repo, se descargan con `loom-fetch`; si el origen cambia o se retira, el paquete deja de ser reproducible.
- La medicion se hizo en runners de DevLab que cambian entre sesiones y con un solo backend valido en algunas filas; los margenes de +-3 % se consideran ruido.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-8B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3-8B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Job de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50538254250
- Datos crudos de rendimiento: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-8B-loom/blob/main/info.json
