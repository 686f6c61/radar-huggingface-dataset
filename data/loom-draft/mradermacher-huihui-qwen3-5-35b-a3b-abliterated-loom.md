# loom-draft/mradermacher-Huihui-Qwen3.5-35B-A3B-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.5-35B-A3B-abliterated-loom` es un paquete de despliegue en formato Loom (archivos `.loom` y un `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `Huihui-Qwen3.5-35B-A3B-abliterated.Q4_K_M.gguf` publicado por `mradermacher`. No es un modelo entrenado desde cero: es una empaquetacion de un GGUF ya cuantizado para el runtime Loom sobre GPUs AMD, en concreto orientada a Strix Halo.

El modelo subyacente es una variante abliterada (se han eliminado direcciones de rechazo del espacio de activaciones) de Qwen3.5-35B-A3B, un modelo de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion Q4_K_M reduce el peso para que quepa en memoria unificada de un APU Strix Halo, lo que permite inferencia local de un MoE de 35B en hardware de consumo.

Su relevancia actual es doble: por un lado, la variante abliterada elimina las restricciones de rechazo del modelo original, algo buscado en entornos de investigacion sin moderacion; por otro, el paquete Loom incluye mediciones de rendimiento frente a llama.cpp ROCm en Strix Halo (77,4 tok/s de decodificacion en prompt corto y 1.680,5 tok/s de prefill con 2k tokens). El paquete es un draft de runtime: la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo sin compilar `loom-serve` desde el commit de loom-port indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (Qwen3.5-35B-A3B); arquitectura exacta de capas y atencion no disponible |
| Parametros totales | 35.000 millones (segun el nombre del modelo) |
| Parametros activos | 3.000 millones (segun el nombre del modelo, sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom; contexto nativo del modelo original no disponible) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom incluye los programas generados para ese checkpoint |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen3.5 es multilingue, pero no se documenta la lista |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) empaquetado como programas `.loom` y `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-35B-A3B, un transformer con mezcla de expertos (MoE) en el que cada token activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones. Este diseno reduce el coste de computo por token frente a un modelo denso del mismo tamano, manteniendo la capacidad representacional. El checkpoint concreto es una version abliterada: se han modificado los pesos o activaciones para suprimir la direccion de rechazo, de modo que el modelo responde a peticiones que el modelo original rechazaria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion en el modelo original. La parte Loom del paquete no implica entrenamiento: `loom-port` (commit `85a695125d`) genera los programas `.loom` y el `model.json` a partir del GGUF sin LLM en el bucle, segun la model card. El runtime se compilo contra ROCm/hrx-system `cffb8e5e85` con backports de loom-port.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y generacion de codigo: capacidades inherentes al modelo base Qwen3.5-35B-A3B, aunque la model card no las verifica en este paquete.
- Tool calling: no determinado ("not determined" en la model card).
- Modo de razonamiento / thinking: no determinado.
- Reasonig effort: no aplicable en este runtime.
- Decodificacion especulativa: no aplicable (no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo original la soporta segun la model card.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Multilingue: no documentado en la ficha; el modelo base Qwen3.5 es multilingue, pero no se detalla la lista de idiomas.

## Casos de uso

- Inferencia local de un MoE de 35B en Strix Halo: el paquete esta optimizado para APUs AMD con memoria unificada y ofrece 77,4 tok/s de decodificacion y hasta 1.697,4 tok/s de prefill, lo que permite usar un modelo de 35B en un equipo de consumo sin GPU dedicada.
- Despliegue con API OpenAI-compatible: el runtime expone `/v1/chat/completions`, por lo que se puede conectar a clientes existentes (SDKs de OpenAI, frameworks de agentes) sin adaptar el codigo de la aplicacion.
- Entornos de investigacion sin moderacion: la variante abliterada suprime las direcciones de rechazo, util para estudiar comportamiento sin filtros o para generar contenido que el modelo original bloquearia; requiere evaluacion propia de riesgos.
- Procesamiento de documentos largos: con 40.960 tokens por peticion y prefill de 1.471,6 tok/s a 16k y 1.212,9 tok/s a 32k, es viable resumir o analizar documentos de decenas de miles de tokens en local.
- Generacion de codigo en pipelines internos: el modelo base Qwen3.5-35B-A3B esta orientado a codigo; el despliegue local evita enviar codigo propietario a servicios externos.
- Prototipado de agentes conversacionales: la API compatible con OpenAI y el limite de 4.096 tokens de salida permiten construir asistentes de un solo turno o conversaciones cortas; la concurrencia de 1 peticion limita el uso a un usuario o a un flujo serial.
- Comparativa de motores de inferencia: el paquete incluye un benchmark frente a llama.cpp ROCm en el mismo hardware y los mismos prompts, util para decidir entre Loom y llama.cpp en Strix Halo.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1420` con el mismo GGUF y los mismos prompts. Mediana de 3 sesiones; Loom con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 77,4 | +7 % |
| Decodificacion tok/s, contexto 2k | 74,6 | +6 % |
| Decodificacion tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1.472,8 | +6 % |
| Prefill tok/s, documento 2k | 1.680,5 | +13 % |
| Prefill tok/s, documento 8k | 1.697,4 | +9 % |
| Prefill tok/s, documento 16k | 1.471,6 | +4 % |
| Prefill tok/s, documento 32k | 1.212,9 | -1 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. Roofline no calculado. Medicion del 2026-12-28 en el runner X2-LA05-S01-D06, Linux, hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

Estado de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" (sin evidencia) en la model card; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.

## Requisitos de hardware

- VRAM/memoria: el checkpoint es Q4_K_M de un modelo de 35B; la model card no publica el consumo de memoria, pero el paquete esta disenado para memoria unificada de Strix Halo y el preset usa un pool de memoria fijo (`--pool_backing=fixed`). Tamano exacto en VRAM no disponible.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada); es el unico hardware con mediciones publicadas (DevLab Dispatch runners a 85 W).
- GPU de consumo: no hay datos publicados para RTX 4090 u otras GPU NVIDIA; el runtime Loom se compila contra ROCm y usa `amdgpu://`, por lo que no hay soporte documentado para CUDA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/mradermacher-Huihui-Qwen3.5-35B-A3B-abliterated-loom`), aunque la version publicada de Lemonade y hrx-loom 0.3.0 aun no sirven estos programas.
- Latencia y throughput: 77,4 tok/s de decodificacion con prompt corto, 74,6 tok/s con contexto 2k y 1.212,9-1.697,4 tok/s de prefill segun longitud del documento, en Strix Halo a 85 W.
- Requisito de CPU: la espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en la GPU; las mediciones de rendimiento usan esa configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M de Qwen3.5-35B-A3B abliterado) | 35B totales / 3B activos | 40.960 tokens por peticion | 77,4 tok/s decod.; 1.680,5 tok/s prefill (2k) en Strix Halo | MIT | Paquete draft en Hugging Face; requiere build de `loom-serve` |
| mradermacher/Huihui-Qwen3.5-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible | Medido en el mismo benchmark como llama.cpp ROCm: ~72 tok/s decod. (el margen de Loom es +7 %) | MIT | GGUF publico, compatible con llama.cpp |
| Mismo GGUF con llama.cpp Vulkan | 35B totales / 3B activos | no disponible | Referencia secundaria del benchmark; valores por fila no disponibles | MIT | En funcion de la build de llama.cpp |

No se han identificado en la informacion disponible otros modelos comparables de 35B MoE con 3B activos y contexto de 40k en el mismo rango de hardware.

## Limitaciones y advertencias

- Runtime draft: los programas se generaron con loom-port `85a695125d`; hrx-loom 0.3.0 publicada y Lemonade no pueden servirlos todavia. Hasta que ha hrx-loom incluya esa revision, hay que compilar `loom-serve` manualmente.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen evidencia en la model card, por lo que no esta verificado que la salida de Loom coincida con la referencia de llama.cpp.
- Modelo abliterado: la supresion de las direcciones de rechazo implica mayor riesgo de generar contenido danino o inapropiado; requiere moderacion externa en produccion.
- Tool calling, modo de razonamiento y muestreo: no determinados en este paquete; no se puede asumir que funcionen igual que en el modelo original.
- Entrada de imagen no soportada por Loom, aunque el modelo original la admita.
- Concurrencia limitada a 1 peticion y 4.096 tokens de salida por defecto; no apto para cargas con multiples usuarios concurrentes sin ajustar el preset.
- Contexto efectivo limitado a 40.960 tokens por peticion, inferior al contexto nativo potencial de Qwen3.5, no documentado aqui.
- Idiomas: la model card no documenta la lista de idiomas soportados; el comportamiento multilingue debe verificarse empiricamente.
- Licencia MIT del paquete, pero el modelo base y el checkpoint GGUF origen tienen sus propias condiciones que deben revisarse antes de uso comercial.
- Hardware: solo hay datos de Strix Halo; el rendimiento en otras GPU AMD o NVIDIA no esta documentado.
- Repositorio con 0 descargas y 0 likes y tamano de 0.0 GB en la ficha de Hugging Face: los archivos reales y su peso no estan confirmados por la API.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-35B-A3B-abliterated-loom
- Checkpoint origen (GGUF): https://huggingface.co/mradermacher/Huihui-Qwen3.5-35B-A3B-abliterated-GGUF
- Modelo abliterado de referencia: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-35B-A3B-abliterated
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/52238837268
