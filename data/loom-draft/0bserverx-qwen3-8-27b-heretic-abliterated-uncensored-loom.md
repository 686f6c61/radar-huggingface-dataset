# loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF `0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, en su variante `RVN-Q4_K_M.gguf`. El autor del paquete es `loom-draft`, y el modelo base es un fine-tune de la familia Qwen3.8 de 27B de parametros, en una version descrita por el autor como "abliterated" y "uncensored" (es decir, con las capas de rechazo atenuadas mediante tecnicas de abliteration). El paquete no modifica los pesos: solo empaqueta el GGUF original para ejecutarse sobre el runtime Loom de ROCm/hrx-system.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de 27B cuantizado a Q4_K_M orientado a hardware AMD Strix Halo (APU con memoria unificada), un nicho donde la mayoria de stacks de inferencia no estan optimizados. Por otro lado, el paquete incluye mediciones comparativas frente a llama.cpp ROCm en el mismo equipo, lo que permite evaluar el rendimiento real del runtime Loom. Conviene advertir que el propio autor etiqueta el runtime como "draft" y que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que se trata de un artefacto experimental y no de un despliegue listo para produccion.

El modelo base es un transformer denso de 27B de parametros (no MoE, segun la informacion disponible), con ventana de contexto configurada en 40.960 tokens por peticion en el preset de Loom y un maximo de 4.096 tokens de salida. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8); detalles de capas y atencion no disponibles |
| Parametros totales | 27B (segun el nombre del modelo) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF `RVN-Q4_K_M.gguf`); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |
| Tamano del repo | 0,0 GB (el repo no aloja los pesos; los descarga `loom-fetch`) |
| Pipeline | no disponible |
| Modelo base | `0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` |
| Descargas / likes | 96 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-17 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27B de parametros de la familia Qwen3.8, sobre el que el autor `0bserverx` aplico un proceso de fine-tune y "abliteration" para reducir los mecanismos de rechazo del modelo original. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u otra tecnica de alineamiento posterior. Tampoco se documenta la arquitectura interna (numero de capas, dimensiones de atencion, uso de GQA o atencion lineal).

Lo que si documenta el paquete es la capa de ejecucion: los programas `.loom` se generaron con `loom-port` (commit `c78994a957`), compilado contra ROCm/hrx-system `4804a0259e`, y el preset de servicio fija 40.960 tokens de contexto, 1 peticion concurrente y 4.096 tokens maximos de salida. El autor indica explicitamente que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo concreto, por lo que la decodificacion especulativa no esta disponible. La generacion del paquete se hizo con el generador `loom-port` sin LLM en el bucle.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 40.960 tokens por peticion.
- API compatible con OpenAI (`/v1/chat/completions`) servida por `loom-serve`.
- Tool calling / function calling: estado "not determined" en la model card; no verificado.
- Modo de razonamiento o thinking: estado "not determined"; no verificado.
- Esfuerzo de razonamiento configurable: estado "not determined"; no verificado.
- Capacidades multilingues: no disponibles en la informacion del repo.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplica.
- Decodificacion especulativa: no aplicable (sin MTP ni drafter).
- Concurrencia: 1 peticion simultanea en el preset por defecto.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta pensado para ejecutarse sobre APUs Strix Halo con memoria unificada mediante `loom-serve` y `--device=amdgpu://`. Es adecuado porque el preset y las mediciones se han tomado especificamente en runners AMD DevLab Dispatch Strix Halo a 85 W.
- Evaluacion de runtime Loom frente a llama.cpp: el paquete incluye una tabla comparativa con el mismo GGUF, los mismos prompts y el mismo runner, lo que permite reproducir la comparacion de prefill y decode en un entorno controlado.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 381,8 tok/s a 32k, el modelo puede ingerir documentos extensos (informes, contratos, expedientes) en un equipo de escritorio sin GPU dedicada de gran VRAM.
- Prototipado de asistentes conversacionales sin filtros de contenido: al tratarse de una variante "uncensored/abliterated", encaja en entornos de investigacion sobre seguridad de modelos o en aplicaciones donde los rechazos del modelo base resultan un obstaculo, siempre con las cautelas legales y eticas correspondientes.
- Generacion de codigo y texto tecnico en local: un modelo denso de 27B en Q4_K_M ofrece calidad de generacion superior a modelos de 7-8B manteniendo un consumo de memoria manejable en memoria unificada.
- Banco de pruebas de cuantizacion Q4_K_M: sirve para medir la degradacion de calidad de Q4_K_M frente a precisiones mayores en un modelo de 27B, usando el mismo runtime y hardware.
- Despliegue experimental en pipelines internos: la API OpenAI-compatible permite integrarlo con clientes existentes, aunque el estado "draft" del runtime y la ausencia de pruebas de correctitud lo desaconsejan para produccion sin validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El paquete si incluye mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1410` en AMD Strix Halo (runner X2-LA03-S04-D01, limite de 85 W), con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 492,3 | +44 % |
| Prefill tok/s, documento 2k | 512,8 | +45 % |
| Prefill tok/s, documento 8k | 513,0 | +44 % |
| Prefill tok/s, documento 16k | 453,2 | +32 % |
| Prefill tok/s, documento 32k | 381,8 | +20 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia declarada: medianas de 3 sesiones (mediana de 4 muestras en `decode_2k`, una muestra en el resto); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de tuning en ningun motor; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; ruido de misma ejecucion estimado en ±3 %. Medicion realizada el 2026-12-17; roofline no calculado.

## Requisitos de hardware

- VRAM/memoria estimada: un modelo de 27B en Q4_K_M ocupa aproximadamente 15-17 GB de pesos; el repo no publica la cifra exacta ni el pico de memoria del runtime.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma validada en la model card. No se documenta soporte para NVIDIA ni para GPUs discretas AMD.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es hardware de consumo/workstation con memoria unificada; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (runtime hrx-loom) y Lemonade (`lemonade pull`). El autor advierte que hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de arranque relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: 13,4 tok/s de decode en prompt corto y 492-513 tok/s de prefill en documentos de 1k-8k, medidos a 85 W en Strix Halo.
- Concurrencia: 1 peticion simultanea en el preset; no hay medicion de 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` | 27B denso, Q4_K_M | 40.960 tokens (preset Loom) | 13,4 tok/s decode; 492-513 tok/s prefill (Strix Halo, 85 W) | MIT | Paquete Loom experimental; runtime en estado draft |
| `0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` | 27B denso, GGUF | no disponible | no disponible | no disponible | GGUF publico en Hugging Face |
| Qwen3.8-27B original (familia base) | 27B denso | no disponible | no disponible | no disponible | no disponible en la informacion recogida |
| llama.cpp ROCm `b1410` sobre el mismo GGUF | 27B denso, Q4_K_M | 65.536 tokens (`-c 65536`) | Decode entre -4 % y +2 % respecto a Loom; prefill entre -20 % y -45 % | MIT (del paquete) | Runtime estable y ampliamente usado |

La comparacion relevante no es tanto entre modelos como entre motores de inferencia sobre el mismo GGUF: Loom gana de forma clara en prefill (hasta +45 % en documentos de 2k-8k) y empata en decode dentro del ruido de ±3 %, con la contrapartida de un runtime no publicado y sin pruebas de correctitud.

## Limitaciones y advertencias

- Runtime en estado "draft": el autor indica que hrx-loom 0.3.0 y Lemonade no sirven estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence". No hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- Modelo "uncensored/abliterated": la atenuacion de los mecanismos de rechazo implica mayor probabilidad de generar contenido inapropiado, sesgado o danino. Requiere filtros y politicas de uso propias si se despliega con usuarios.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; un modelo de 27B cuantizado a Q4_K_M puede degradar la precision respecto al checkpoint original.
- Capacidades no verificadas: tool calling, modo de razonamiento y esfuerzo de razonamiento aparecen como "not determined".
- Multilingue: no se documentan los idiomas soportados.
- Vision: no soportada por Loom aunque el modelo upstream si la tenga.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens en el preset; para cargas de servidor habria que ajustar el preset o usar otro runtime.
- Plataforma unica validada: AMD Strix Halo. No hay datos de rendimiento en NVIDIA ni en GPUs discretas AMD.
- Licencia MIT: permite uso comercial, pero el autor del paquete no ofrece garantias y el modelo base es un fine-tune de terceros cuyos terminos de uso originales no se detallan en la informacion disponible.
- Repo sin pesos: el tamano del repo es 0,0 GB; los pesos se descargan con `loom-fetch`, lo que anade una dependencia externa al despliegue.
- Trazabilidad de mediciones: los runners DevLab cambian entre sesiones y el ruido de misma ejecucion se estima en ±3 %, por lo que diferencias menores deben interpretarse con cautela.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio ROCm/hrx-system (runtime Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/49977201348

Nota: las busquedas web realizadas devolvieron resultados sobre Loom (la herramienta de grabacion de pantalla de Atlassian) y Loom (la marca de ropa francesa), que no guardan relacion con el runtime Loom de ROCm. No se han encontrado en la web enlaces adicionales relevantes sobre este modelo.
