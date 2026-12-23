# loom-draft/Abiray-Inkling-2-Mini-Uncensored-loom

## Resumen

Abiray-Inkling-2-Mini-Uncensored-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `Abiray/Inkling-2-Mini-Uncensored-GGUF`, en concreto la cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` en Hugging Face y su proposito no es entrenar un modelo nuevo, sino empaquetar un modelo existente para el runtime Loom sobre GPUs AMD, con soporte explicito para Strix Halo.

El modelo subyacente es Inkling-2-Mini-Uncensored, una variante "uncensored" de la familia Inkling-2-Mini de Thinking Machines, distribuida en GGUF. El paquete Loom anade una API compatible con OpenAI (`/v1/chat/completions`), un preset con contexto de 40.960 tokens por peticion y limites de concurrencia y salida fijados por el preset. Su relevancia actual es acotada: se trata de un runtime en estado de borrador (draft), no servible con versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade, y pensado para evaluar el rendimiento de Loom frente a llama.cpp ROCm en hardware AMD.

El repositorio ocupa 0,0 GB y registra 58 descargas y 0 likes en el momento de la consulta. La licencia declarada es MIT. No se dispone de informacion sobre arquitectura interna, parametros, datos de entrenamiento ni capacidades del modelo base mas alla de lo que indica la tarjeta del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base en GGUF; el paquete no describe la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun el preset del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `model.json` |
| Modelo base | Abiray/Inkling-2-Mini-Uncensored-GGUF |
| Runtime | Loom (`loom-serve`, `hrx-loom`), backend AMD ROCm |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base (tipo de transformer, atencion, posible mezcla de expertos, numero de capas o dimensiones). Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion como RLHF o DPO. La tarjeta del paquete solo describe el proceso de empaquetado: los programas `.loom` se generaron con `loom-port` en el commit `85a695125d`, compilado contra `ROCm/hrx-system` en el commit `cffb8e5e85`, sin intervencion de un LLM en el bucle de generacion.

La innovacion tecnica relevante no esta en el modelo sino en el runtime: Loom compila kernels especificos para el checkpoint y expone un servidor compatible con OpenAI. El paquete incluye opciones de despliegue como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La decodificacion especulativa no aplica: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Limite de salida de 4.096 tokens por peticion.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento o modo thinking: no aplicable segun la tarjeta del paquete.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada o salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de rendimiento de runtimes AMD: el paquete existe para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones en runners Strix Halo, por lo que su uso principal es benchmarking de infraestructura mas que produccion.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, permite resumir o consultar documentos extensos (hasta 32k tokens de prompt medidos en prefill) en una maquina con GPU AMD Strix Halo.
- Asistente conversacional de un solo usuario: la concurrencia de 1 peticion y el limite de 4.096 tokens de salida encajan con un uso interactivo individual, no con servicio multiusuario.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Pruebas de cuantizacion Q4_K_M en hardware de consumo: permite medir latencia y throughput de un modelo cuantizado a 4 bits en GPUs integradas AMD con limite de potencia de 85 W.
- Desarrollo de kernels y portabilidad: util para desarrolladores que quieran validar el flujo `loom-port` y `loom-serve` sobre checkpoints GGUF antes de que exista una release estable de `hrx-loom`.
- Experimentacion con modelos sin censura: el checkpoint base es una variante uncensored, util para investigacion sobre comportamiento de modelos sin filtros, con las cautelas de licencia y seguridad correspondientes.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 31,1 | -25 % |
| Decode tok/s, contexto 2k | 28,3 | -21 % |
| Decode tok/s, contexto 32k | 19,3 | -12 % |
| Prefill tok/s, documento 1k | 321,0 | -54 % |
| Prefill tok/s, documento 2k | 272,4 | -63 % |
| Prefill tok/s, documento 8k | 191,0 | -74 % |
| Prefill tok/s, documento 16k | 119,1 | -82 % |
| Prefill tok/s, documento 32k | 63,1 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la tarjeta. La roofline no se calculo.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (medido en runners DevLab Dispatch, modelo X2-LA03-S01-D02, limite de 85 W).
- VRAM estimada: no disponible de forma explicita; el paquete usa `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado.
- GPU recomendadas: Strix Halo es el unico hardware con mediciones publicadas; no hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay confirmacion de soporte en GPUs NVIDIA o en GPUs AMD de escritorio distintas de Strix Halo.
- Despliegue: `loom-serve` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que la version publicada no sirve estos programas y hay que compilar desde el commit `85a695125d` de `loom-port` con Bazel), o Lemonade con `lemonade pull`. llama.cpp ROCm aparece solo como referencia de comparacion.
- Throughput estimado: decode de 31,1 tok/s con prompt corto y 19,3 tok/s con contexto de 32k; prefill de 321 tok/s con 1k y 63,1 tok/s con 32k, con espera activa activada.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini-Uncensored (Loom) | Inkling-2-Mini-Uncensored (GGUF, llama.cpp) | Otros modelos de la misma categoria |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | 40.960 tokens | 65.536 configurados en la comparacion (`-c 65536`) | no disponible |
| Decode tok/s (prompt corto) | 31,1 | hasta un 25 % superior | no disponible |
| Prefill tok/s (32k) | 63,1 | hasta un 89 % superior | no disponible |
| Licencia | MIT | MIT (heredada) | no disponible |
| Disponibilidad | paquete Loom en borrador | GGUF publico | no disponible |

La unica comparacion con datos medidos es frente a llama.cpp ROCm sobre el mismo checkpoint. No se dispone de informacion sobre modelos alternativos de tamano o tarea comparables.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.
- Rendimiento inferior a llama.cpp en todas las metricas medidas: entre un 12 % y un 25 % menos en decode y entre un 54 % y un 89 % menos en prefill.
- Concurrencia de 1 peticion: no apto para servicio multiusuario sin cambios en el preset.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Tool calling y muestreo sin determinar; razonamiento no aplicable; entrada de imagen no soportada por Loom aunque el modelo upstream la soporte.
- Modelo "uncensored": el checkpoint base elimina filtros de seguridad, lo que aumenta el riesgo de generar contenido danino o inapropiado; no se recomienda su exposicion directa a usuarios finales sin moderacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles; no hay garantia de calidad en castellano.
- Licencia MIT: permite uso comercial, pero el modelo base puede arrastrar condiciones adicionales no reflejadas en el paquete; conviene revisar la licencia del checkpoint original.
- Hardware: solo hay mediciones en Strix Halo; el soporte en otras GPUs AMD o NVIDIA no esta verificado.
- El modelo base no incluye cabeza MTP ni drafter, por lo que no se puede usar decodificacion especulativa.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Abiray-Inkling-2-Mini-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/Abiray/Inkling-2-Mini-Uncensored-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50521873659
- Los resultados de busqueda web sobre "Loom" corresponden a la herramienta de grabacion de video de Loom y a la marca de ropa Loom, sin relacion con este proyecto.
