# loom-draft/mradermacher-Hemmingway-1-loom

## Resumen

`loom-draft/mradermacher-Hemmingway-1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `mradermacher/Hemmingway-1-GGUF`, concretamente la cuantizacion `Hemmingway-1.Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) contra el runtime ROCm `hrx-system`.

Su relevancia es de infraestructura mas que de modelado: permite servir el modelo en GPU AMD (especificamente Strix Halo) mediante `loom-serve` o Lemonade, con una API compatible con OpenAI en `/v1/chat/completions`. El paquete se marca explicitamente como "draft runtime": la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde el commit concreto de `loom-port`.

No se dispone de informacion sobre la arquitectura interna, el numero de parametros, el entrenamiento ni los idiomas del modelo base Hemmingway-1: la model card solo documenta el empaquetado y las mediciones de rendimiento del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como paquete Loom: `.loom` + `model.json`) |

Datos adicionales del paquete: concurrencia de 1 peticion simultanea, `max_tokens` del preset fijado en 4.096, tamano del repositorio 0,0 GB, 133 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo subyacente (tipo de transformer, atencion, capas, cabezas), ni sobre el corpus de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF, DPO) o innovaciones tecnicas del checkpoint. El paquete Loom no modifica el GGUF: lo consume tal cual y genera kernels y un preset de ejecucion especificos para el runtime ROCm `hrx-system`.

Lo unico documentado a nivel tecnico es el runtime de despliegue: `loom-serve` con backend `amdgpu://`, opcion `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria del preset por adelantado en lugar de crecimiento elastico). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens segun el preset.
- Concurrencia de una sola peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat en GPU AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` y exponer un endpoint compatible con OpenAI, lo que permite integrarlo en aplicaciones existentes sin cambiar el cliente HTTP.
- Procesamiento de documentos largos de hasta 32k-40k tokens: el prefill medido alcanza 302,1 tok/s con 32k tokens y 511,6 tok/s con 2k, adecuado para resumir o extraer informacion de documentos extensos en una sola pasada.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts.
- Prototipado con Lemonade: `lemonade pull loom-draft/mradermacher-Hemmingway-1-loom` permite desplegar el modelo en entornos Lemonade, aunque con la caveat del runtime draft.
- Integracion en pipelines de generacion de texto por lotes: con 1 peticion concurrente y 13,2 tok/s de decode a 2k de contexto, es viable para tareas offline de baja concurrencia mas que para servicio interactivo de alta demanda.
- Investigacion sobre portabilidad de GGUF a runtimes alternativos: el paquete documenta el proceso de generacion con `loom-port` y los commits exactos de `hrx-system` necesarios, util para replicar el port a otros modelos.

## Benchmarks y rendimiento

Mediciones del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, con el mismo GGUF y las mismas prompts. Valores: mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`, una muestra para el resto). Margen dentro de +-3 % se considera empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,5 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 490,8 | +43 % |
| Prefill tok/s, documento 2k | 511,6 | +45 % |
| Prefill tok/s, documento 8k | 507,8 | +43 % |
| Prefill tok/s, documento 16k | 428,8 | +25 % |
| Prefill tok/s, documento 32k | 302,1 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa; sin barrido de ajuste en ninguno de los dos motores. El techo roofline no se calculo. Medicion realizada el 2026-12-20 en un runner X2-LA03-S03-D04.

No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no se indica el numero de parametros del modelo; el GGUF es Q4_K_M).
- GPU objetivo documentada: AMD Strix Halo (runners AMD DevLab Dispatch), con limite de potencia de 85 W en las mediciones.
- Compatibilidad con GPU consumer NVIDIA: no documentada; el paquete esta generado contra el backend `amdgpu://` de ROCm.
- Despliegue: `loom-serve` (via `hrx-loom[hf]==0.3.0` o compilado desde el commit `85a695125d` de `loom-port`) o Lemonade.
- Latencia y throughput: 13,5 tok/s de decode en prompt corto, 11,0 tok/s a 32k de contexto, 302,1-511,6 tok/s de prefill segun longitud del documento.
- Memoria: el preset usa `--pool_backing=fixed`, que compromete el pool de memoria por adelantado; el tamano concreto del pool no se detalla.

## Comparativa con modelos similares

| Aspecto | Hemmingway-1 (Loom) | Hemmingway-1 GGUF (llama.cpp) |
|---|---|---|
| Formato | Paquete Loom (`.loom` + `model.json`) | GGUF Q4_K_M |
| Motor | `loom-serve` / Lemonade | llama.cpp ROCm |
| Contexto | 40.960 tokens por peticion | 65.536 configurado en el benchmark |
| Decode corto | 13,5 tok/s | ~13,2 tok/s (margen +2 %) |
| Prefill 2k | 511,6 tok/s | ~353 tok/s (margen +45 %) |
| Licencia | MIT | MIT (heredada del base) |
| Disponibilidad | Draft runtime, requiere compilar `loom-serve` | Estable en `llamacpp-rocm/b1412` |

No se dispone de comparativas con otros modelos de la misma categoria porque se desconocen los parametros y la arquitectura de Hemmingway-1.

## Limitaciones y advertencias

- Runtime en estado draft: `hrx-loom` 0.3.0 publicado y Lemonade no pueden servir el paquete todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto`.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicio de produccion con trafico paralelo.
- Salida maxima de 4.096 tokens por defecto en el preset.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que los kernels generados coincidan con la implementacion de referencia.
- Tool calling, razonamiento y muestreo no determinados: no se puede asumir soporte de function calling ni de modo thinking.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado.
- Modelo base sin documentacion: se desconocen parametros, arquitectura, idiomas, sesgos y riesgo de alucinacion; no hay datos de evaluacion de calidad.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base `mradermacher/Hemmingway-1-GGUF` antes de uso comercial.
- Mediciones realizadas en un unico tipo de hardware (Strix Halo a 85 W); los margenes frente a llama.cpp son pequenos (+-3 % en decode) y pueden no trasladarse a otras GPUs.
- Los resultados de busqueda web no aportan informacion sobre el modelo: los enlaces encontrados corresponden a la herramienta de grabacion de video Loom y a la marca de ropa Loom, sin relacion con este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Hemmingway-1-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Hemmingway-1-GGUF
- Runtime ROCm hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50597434698
