# loom-draft/ccore-Inkling-2-Mini-3D-Coder-loom

## Resumen

`loom-draft/ccore-Inkling-2-Mini-3D-Coder-loom` es un paquete de despliegue para el runtime Loom (ecosistema de ROCm/hrx-system) que empaqueta el checkpoint GGUF Q4_K_M del modelo `ccore/Inkling-2-Mini-3D-Coder`. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los del modelo base sin modificar, y lo que aporta este repositorio son los programas `.loom` generados con la herramienta `loom-port` y una tarjeta `model.json` para servir el modelo sobre GPUs AMD, en concreto Strix Halo.

El interés del paquete es de infraestructura más que de modelado: permite ejecutar un coder de ~2-3B en GPUs integradas AMD con una API compatible con OpenAI (`/v1/chat/completions`), sin depender de llama.cpp. La model card publica mediciones comparativas frente a llama.cpp ROCm en runners Strix Halo a 85 W, con decodificación de 31,2 tok/s en contexto corto y 19,2 tok/s con 32k de contexto, aunque el prefill queda entre un 54 % y un 90 % por debajo de llama.cpp según la longitud del documento.

Es relevante ahora porque el soporte de GGUF en hardware AMD de consumo sigue siendo un cuello de botella, y este paquete documenta de forma explícita tanto el rendimiento alcanzado como las carencias (runtime en estado draft, sin verificación de correctitud, sin tool calling confirmado). El modelo base está orientado a generación de código, con capacidades 3D según su nombre, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `ccore/Inkling-2-Mini-3D-Coder`, sin detalle en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0.0 GB (no refleja el peso real del checkpoint) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | Loom (hrx-loom, `loom-serve`), backend AMD ROCm |
| Hardware objetivo | AMD Strix Halo (APU) |
| Descargas / likes | 49 / 0 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base: no se indica si es un transformer denso, MoE o hibrido, ni el numero de parametros, ni la composicion del dataset de entrenamiento, ni si hubo RLHF, DPO o fases de instruccion. El nombre del modelo (`Inkling-2-Mini-3D-Coder`) sugiere un modelo de codigo con capacidades 3D, pero no hay detalle tecnico que lo confirme en la informacion proporcionada.

Lo que si documenta el paquete es la capa de ejecucion: los programas `.loom` se generan con `loom-port` en el commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85`, sin intervencion de un LLM en el bucle de generacion. El runtime usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto y codigo, heredada del modelo base `Inkling-2-Mini-3D-Coder`.
- Capacidades 3D segun el nombre del modelo base; no hay documentacion que las detalle.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Ventana de contexto de 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling / function calling: no determinado (marcado como `?` en la model card).
- Razonamiento / thinking: no aplicable segun la model card; no se mencionan etiquetas think.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo con APU AMD Strix Halo: el paquete permite servir el modelo con `loom-serve` y consumirlo desde un IDE mediante la API compatible con OpenAI, aprovechando los 40.960 tokens de contexto para incluir varios ficheros del proyecto en la peticion.
- Autocompletado y generacion de funciones en entornos sin GPU dedicada: con 31,2 tok/s de decodificacion en contexto corto, es viable para completados interactivos de codigo en un portatil o mini-PC con Strix Halo a 85 W.
- Analisis de repositorios medianos: el prefill de documentos de 8k tokens a 191,9 tok/s y de 16k a 116,9 tok/s permite resumir o revisar ficheros largos, aunque el coste de prefill crece de forma pronunciada por encima de 16k.
- Evaluacion de runtimes alternativos a llama.cpp en AMD: el paquete incluye mediciones reproducibles (run 50542833767 de DevLab Dispatch) y sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF.
- Prototipado de pipelines de generacion de codigo en CI: la API HTTP permite integrar el modelo en scripts de revision o generacion de tests, siempre que se acepte la limitacion de una sola peticion concurrente.
- Experimentacion con modelos 3D asistidos por lenguaje: si el modelo base confirma sus capacidades 3D, el paquete permite probarlas en hardware AMD integrado con un coste de despliegue bajo.
- Base para portar otros GGUF a Loom: el flujo `loom-port` + `loom-fetch` + `loom-serve` documentado aqui es replicable para otros checkpoints cuantizados en Q4_K_M.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom (espera activa) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner y mismos prompts. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 31,2 | -25 % |
| Decode tok/s, contexto 2k | 28,4 | -20 % |
| Decode tok/s, contexto 32k | 19,2 | -12 % |
| Prefill tok/s, documento 1k | 322,7 | -54 % |
| Prefill tok/s, documento 2k | 273,8 | -63 % |
| Prefill tok/s, documento 8k | 191,9 | -74 % |
| Prefill tok/s, documento 16k | 116,9 | -83 % |
| Prefill tok/s, documento 32k | 60,7 | -90 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete; sin barrido de ajuste en ningun motor; sin drafting en ninguna de las filas de un stream. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. El techo roofline no se calculo. Medicion realizada el 2026-12-19 en el runner X2-LA03-S04-D03.

No hay benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M y el preset reserva un pool de memoria fijo con `--pool_backing=fixed`, pero no se publica el tamano del pool.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system y del backend `amdgpu://`.
- Consumer GPU: el paquete esta pensado para APUs AMD Strix Halo, no para GPUs NVIDIA de consumo.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port) o Lemonade con `lemonade pull loom-draft/ccore-Inkling-2-Mini-3D-Coder-loom`.
- Latencia y throughput: 31,2 tok/s de decode en contexto corto, 28,4 tok/s a 2k y 19,2 tok/s a 32k; prefill de 322,7 tok/s (1k) a 60,7 tok/s (32k).
- Concurrencia: 1 peticion simultanea; el rendimiento con 4 streams no se midio.
- Nota de compatibilidad: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni calidad de `ccore/Inkling-2-Mini-3D-Coder` ni de modelos comparables en la informacion proporcionada. La unica comparativa publicada es de motor de ejecucion, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Mismo GGUF Q4_K_M | Si | Si |
| Decode, contexto corto | 31,2 tok/s | ~25 % superior |
| Decode, 32k | 19,2 tok/s | ~12 % superior |
| Prefill, 1k | 322,7 tok/s | ~54 % superior |
| Prefill, 32k | 60,7 tok/s | ~90 % superior |
| API | OpenAI `/v1/chat/completions` | Servidor propio de llama.cpp |
| Estado | Runtime draft | Version estable |

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con un commit concreto de `loom-port` y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Sin tool calling confirmado: marcado como "not determined"; no conviene asumir soporte de function calling en produccion.
- Sin decodificacion especulativa: no hay MTP head en el GGUF ni drafter publicado.
- Entrada de imagen no soportada en Loom, aunque el modelo upstream si la soporta.
- Concurrencia limitada a 1 peticion; el rendimiento agregado con 4 streams no se midio.
- Prefill muy por debajo de llama.cpp, especialmente en contextos largos (-90 % a 32k), lo que penaliza tareas de analisis de documentos extensos.
- Rendimiento medido en un unico tipo de hardware (Strix Halo a 85 W) y con runners que varian entre sesiones; no hay datos para otras GPUs.
- Sesgos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero al ser un paquete de despliegue sobre un modelo base de terceros conviene revisar tambien la licencia del modelo base `ccore/Inkling-2-Mini-3D-Coder`.
- El tamano del repo figura como 0.0 GB, lo que indica que los pesos no se almacenan en este repositorio y se descargan desde el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ccore-Inkling-2-Mini-3D-Coder-loom
- Modelo base: https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50542833767
