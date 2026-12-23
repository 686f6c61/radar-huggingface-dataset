# loom-draft/nokeepai-Inkling-2-Mini-Unbound-loom

## Resumen

Inkling-2-Mini-Unbound-loom es un paquete de despliegue para el runtime Loom de AMD, publicado por el usuario loom-draft, que empaqueta el checkpoint GGUF sin modificar `nokeepai/Inkling-2-Mini-Unbound-GGUF` (variante Q4_K_M) en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo ni un fine-tune: es una conversión de formato generada automáticamente con la herramienta loom-port, orientada a ejecutar el modelo sobre GPUs AMD Strix Halo (APUs con memoria unificada) mediante el stack ROCm/hrx-system.

Su relevancia es acotada pero concreta: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD de consumo mediante el servidor `loom-serve` o Lemonade, ofreciendo una alternativa a llama.cpp ROCm en ese ecosistema. El paquete está marcado explícitamente como "draft runtime": requiere una revisión concreta de loom-port y no funciona con versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin recompilar.

La información disponible se limita a la model card del paquete de despliegue; no se publican parámetros, arquitectura, datos de entrenamiento ni benchmarks de calidad del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen empaquetado como programas `.loom` + `model.json` |

Datos adicionales del paquete: salida maxima de 4.096 tokens (preset `max_tokens`), concurrencia de 1 peticion simultanea, API OpenAI-style, tamano del repositorio 0,0 GB, 55 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo subyacente (tipo de transformer, atencion, capas, dimensiones) ni sobre su entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card del paquete solo describe el proceso de conversion: los programas `.loom` se generaron con loom-port en el commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios de loom-port, y sin ningun LLM en el bucle de generacion.

La innovacion tecnica del paquete es de infraestructura, no de modelado: traduce el grafo GGUF a kernels y programas nativos de Loom para AMD, con opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia de una sola peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / thinking mode: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponible.
- Muestreo: no determinado.

## Casos de uso

- Prototipado de inferencia local en AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en una APU con memoria unificada usando `loom-serve` o Lemonade, util para desarrolladores que quieren probar modelos GGUF en hardware AMD sin depender de llama.cpp ROCm.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF, las mismas prompts y el mismo runner, tal como hace el propio autor en sus mediciones.
- Asistentes conversacionales de contexto largo: con 40.960 tokens por peticion, el modelo puede mantener conversaciones multi-turno o procesar documentos extensos, siempre que el caso tolere una unica peticion concurrente.
- Procesamiento de documentos de hasta 32k tokens: la model card reporta prefill de 61,0 tok/s con documentos de 32k, suficiente para resumen o extraccion por lotes en entornos de un solo usuario.
- Integracion en pipelines internos via API HTTP: el endpoint `/v1/chat/completions` permite conectar el modelo a herramientas existentes que hablan el protocolo OpenAI, sin cambios de cliente.
- Experimentacion con cuantizacion Q4_K_M en hardware AMD: el paquete facilita medir el impacto de la cuantizacion en calidad y velocidad dentro del ecosistema Loom.
- Desarrollo de kernels y backends: al estar generado por loom-port, el paquete es util para validar la generacion automatica de kernels frente a implementaciones de referencia (aunque las puertas de correccion del propio paquete figuran sin evidencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si incluye mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` en AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y las mismas prompts (mediana de 3 sesiones; Loom cronometrado por el cliente, llama.cpp por su servidor):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 30,2 | -25 % |
| Decode, contexto 2k | 27,5 | -21 % |
| Decode, contexto 32k | 19,0 | -12 % |
| Prefill, documento 1k | 319,2 | -54 % |
| Prefill, documento 2k | 270,3 | -63 % |
| Prefill, documento 8k | 190,7 | -74 % |
| Prefill, documento 16k | 117,9 | -82 % |
| Prefill, documento 32k | 61,0 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

En todos los casos medidos, Loom queda por debajo de llama.cpp ROCm, con una desventaja que crece con la longitud del contexto en prefill. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %. No se calculo roofline. Medicion del 2026-12-20 en un runner X2-LA05-S01-D02.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun las etiquetas `strix-halo` y las mediciones del autor.
- VRAM estimada: no disponible; el paquete no publica el consumo de memoria del preset.
- GPU recomendadas: no disponibles; el unico hardware documentado es AMD Strix Halo en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo NVIDIA: no disponible (el runtime es especifico de ROCm/Loom).
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/nokeepai-Inkling-2-Mini-Unbound-loom`) o `loom-serve` instalado via `pipx install "hrx-loom[hf]==0.3.0"`. Requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) porque las versiones publicadas de hrx-loom 0.3.0 no sirven estos programas.
- Throughput estimado: 30,2 tok/s en decode con prompt corto, 27,5 tok/s a 2k de contexto y 19,0 tok/s a 32k; prefill entre 319,2 tok/s (1k) y 61,0 tok/s (32k), en Strix Halo a 85 W.
- Latencia: no disponible de forma explicita; se deduce de las cifras de prefill y decode anteriores.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

No hay datos suficientes para comparar el modelo subyacente con alternativas de la misma categoria, ya que no se publican parametros, contexto nativo ni resultados de calidad. La comparativa disponible es de runtimes, no de modelos:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Modelo ejecutado | Mismo GGUF Q4_K_M | Mismo GGUF Q4_K_M |
| Hardware de medida | AMD Strix Halo, 85 W | AMD Strix Halo, 85 W |
| Decode, prompt corto | 30,2 tok/s | Superior (margen -25 % para Loom) |
| Decode, 32k de contexto | 19,0 tok/s | Superior (margen -12 % para Loom) |
| Prefill, 32k | 61,0 tok/s | Superior (margen -89 % para Loom) |
| Estado de madurez | Draft runtime, requiere compilacion | Version publicada |
| API | OpenAI-style `/v1/chat/completions` | Servidor propio compatible |

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con loom-port `85a695125d` y no los sirven las versiones publicadas de hrx-loom 0.3.0 ni Lemonade sin recompilar `loom-serve` desde ese commit.
- Rendimiento inferior a llama.cpp ROCm en todas las metricas medidas, con desventajas de hasta el 89 % en prefill de 32k.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas multiusuario sin encolar.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la tiene.
- Tool calling y muestreo figuran como "no determinado"; no deben asumirse en produccion.
- Las puertas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad del modelo subyacente.
- Licencia MIT del paquete; las condiciones del modelo base deben consultarse en su repositorio de origen.
- La model card indica que el modelo upstream tiene entrada de imagen, pero el paquete no la expone; no debe confundirse el alcance del paquete con el del modelo base.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/nokeepai-Inkling-2-Mini-Unbound-loom
- Modelo base GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50615668658
