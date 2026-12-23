# loom-draft/InternScience-Sage-A1.5-Q4_K_M-loom

## Resumen

`loom-draft/InternScience-Sage-A1.5-Q4_K_M-loom` es un paquete de ejecucion (formato `.loom` mas una tarjeta `model.json`) para el runtime AMD Loom, generado a partir del checkpoint GGUF sin modificar `InternScience/Sage-A1.5-Q4_K_M-GGUF` (`Sage-A1.5-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar un GGUF ya cuantizado a un formato que el runtime Loom pueda servir sobre GPU AMD.

El interes practico esta en el rendimiento: en los benchmarks del autor sobre un AMD Strix Halo a 85 W, Loom alcanza 78,2 tok/s en decodificacion con prompt corto (+8 % frente al mejor llama.cpp ROCm/Vulkan) y hasta 1733,1 tok/s en prefill de documentos de 8k tokens (+20 %). En contextos largos (32k) pierde un 6 % frente a llama.cpp en decodificacion.

Se trata de un artefacto experimental: el propio autor lo etiqueta como "draft runtime", requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y las puertas de correccion (tests de kernel, comparacion contra referencia de llama.cpp, divergencia KL) aparecen sin evidencia. El tamano del repositorio es de 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base `InternScience/Sage-A1.5-Q4_K_M-GGUF`; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Sage-A1.5-Q4_K_M.gguf`) empaquetado como programa `.loom` + `model.json` |
| Tamano del repositorio | 0,1 GB |
| Pipeline declarado | image-text-to-text (segun metadatos de Hugging Face) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento ni si hubo RLHF o DPO: la ficha del paquete no los documenta y el modelo base solo se referencia por su identificador GGUF. El pipeline declarado en los metadatos de Hugging Face es `image-text-to-text`, lo que sugiere que el modelo subyacente es multimodal, pero el paquete Loom no expone esa capacidad.

La innovacion relevante de este artefacto no es de modelado sino de runtime: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF sin modificar, y `loom-serve` los ejecuta sobre `amdgpu://` con dos opciones destacadas: `completion_spin_ns=4294967295`, que activa espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida acotada a 4.096 tokens por respuesta (limite del preset).
- Servicio con 1 peticion concurrente.
- Tool calling / function calling: no determinado.
- Modo de razonamiento o "thinking": no determinado.
- Decodificacion especulativa: no aplicable (sin MTP ni drafter).
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la tiene.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete se instala con `lemonade pull` o `loom-fetch` y expone un endpoint compatible con OpenAI, lo que permite sustituir llamadas a la API en aplicaciones existentes sin cambiar el codigo cliente.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1227,6 tok/s en documentos de 32k, es viable resumir o extraer informacion de informes extensos en una estacion de trabajo con GPU integrada AMD.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia reproducible (mismo GGUF, mismo runner, mismos prompts) frente a llama.cpp ROCm, util para equipos que deciden que motor desplegar en hardware AMD.
- Prototipado de asistentes conversacionales en equipos de desarrollo con GPU AMD: la instalacion via Lemonade o `pipx install "hrx-loom[hf]==0.3.0"` reduce la friccion para pruebas internas.
- Investigacion sobre portabilidad de GGUF: sirve como caso de estudio de generacion automatica de kernels y programas a partir de un checkpoint cuantizado en Q4_K_M.
- Banco de pruebas de latencia en contextos largos: las cifras de decodificacion a 2k y 32k tokens permiten dimensionar requisitos de memoria y rendimiento antes de comprometer un despliegue mayor.
- No es adecuado para cargas con mas de una peticion simultanea (concurrencia 1) ni para casos que requieran entrada de imagen, pese al pipeline declarado.

## Benchmarks y rendimiento

Datos del autor sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 78,2 | +8 % |
| Decode tok/s, contexto 2k | 75,5 | +7 % |
| Decode tok/s, contexto 32k | 54,5 | -6 % |
| Prefill tok/s, documento 1k | 1488,6 | +13 % |
| Prefill tok/s, documento 2k | 1713,3 | +23 % |
| Prefill tok/s, documento 8k | 1733,1 | +20 % |
| Prefill tok/s, documento 16k | 1494,2 | +13 % |
| Prefill tok/s, documento 32k | 1227,6 | +7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margenes dentro de +-3 % se consideran empate; el techo roofline no se calculo. Medicion del 2026-12-20 en runner X2-LA05-S01-D04, Linux, `loom-serve` de `loom-port 85a695125d` sobre `hrx-system cffb8e5`.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,1 GB, coherente con un GGUF Q4_K_M de tamano reducido, pero no se indica el peso exacto del checkpoint ni el consumo en ejecucion.
- GPU objetivo: AMD Strix Halo (GPU integrada de la familia Ryzen AI Max), validada en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU NVIDIA o consumer de otra marca: no disponible; el paquete usa el backend `amdgpu://` de Loom.
- Despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de `loom-port` con Bazel), Lemonade (`lemonade pull`), o `loom-fetch` para descargar el paquete. La version publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia.
- Throughput medido: 78,2 tok/s en decode con prompt corto y hasta 1733,1 tok/s en prefill de 8k tokens en Strix Halo a 85 W.
- Latencia: no disponible de forma directa; puede inferirse del throughput de decode y prefill anteriores.
- Memoria: el preset usa `--pool_backing=fixed`, que compromete el pool de memoria por adelantado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de la misma categoria; la unica comparacion es de motor de ejecucion (Loom frente a llama.cpp), no de modelo.

| Aspecto | Este paquete | llama.cpp ROCm (mismo GGUF) |
|---|---|---|
| Motor | Loom (`loom-serve`) | llama.cpp `b1412` |
| Decode prompt corto | 78,2 tok/s | ~72,4 tok/s (inferido del +8 %) |
| Prefill 8k | 1733,1 tok/s | ~1444 tok/s (inferido del +20 %) |
| Decode 32k | 54,5 tok/s | ~58,0 tok/s (inferido del -6 %) |
| Estado | Draft runtime, requiere compilacion | Version estable publicada |

## Limitaciones y advertencias

- Estado experimental: el autor lo marca como "draft runtime"; las versiones publicadas de `hrx-loom` (0.3.0) y Lemonade no pueden servir estos programas, por lo que hay que compilar `loom-serve` desde un commit concreto.
- Puertas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence". No hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp ni de que las probabilidades se ajusten al calculo exacto del modelo.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con varios usuarios.
- Entrada de imagen no soportada en Loom, aunque el modelo upstream la tiene y el pipeline declarado es `image-text-to-text`.
- Tool calling y modo de razonamiento sin determinar: no se deben asumir en produccion.
- Decodificacion especulativa no disponible (sin MTP ni drafter para este modelo).
- Rendimiento inferior a llama.cpp en decodificacion con contexto de 32k (-6 %), relevante para cargas de generacion sobre documentos muy largos.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al ser un port de un GGUF ajeno, hereda los del modelo base, que no se detallan.
- Idiomas soportados: no disponibles.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `InternScience/Sage-A1.5-Q4_K_M-GGUF`, ya que el paquete solo declara la del artefacto de port.
- Los resultados de rendimiento provienen de un unico tipo de hardware (Strix Halo a 85 W) y de runners que varian entre sesiones; no son extrapolables sin medir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/InternScience-Sage-A1.5-Q4_K_M-loom
- Modelo base GGUF: https://huggingface.co/InternScience/Sage-A1.5-Q4_K_M-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50569121785): https://github.com/loom-fun/loom-port/actions/runs/50569121785
