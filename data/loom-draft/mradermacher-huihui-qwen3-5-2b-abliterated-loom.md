# loom-draft/mradermacher-Huihui-Qwen3.5-2B-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.5-2B-abliterated-loom` es un paquete de despliegue para el runtime Loom (ecosistema hrx-system, orientado a GPUs AMD) generado a partir del checkpoint GGUF `mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF`, concretamente la cuantizacion Q4_K_M. No es un modelo entrenado desde cero: es un artefacto de portabilidad que empaqueta programas `.loom` y una tarjeta `model.json` para servir el GGUF sin modificarlo mediante `loom-serve`, con una API compatible con `/v1/chat/completions` de OpenAI.

El modelo subyacente es un Qwen3.5 de 2B de parametros en version abliterated (se han eliminado direcciones de rechazo del espacio de activaciones), lo que elimina mecanismos de negativa del modelo original. El paquete esta pensado para hardware AMD Strix Halo (APUs con memoria unificada) y se publica como borrador de runtime: requiere una compilacion concreta de `loom-serve` desde el commit `85a695125d` de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

Su relevancia es fundamentalmente de infraestructura: demuestra un camino de despliegue alternativo a llama.cpp/ROCm sobre Strix Halo con mejoras medidas de hasta +66 % en prefill y +6 % en decodificacion, y sirve como banco de pruebas para el formato `.loom` en GPUs AMD integradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, modelo base de 2B); runtime Loom sobre GGUF |
| Parametros totales | ~2B (heredados del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (amdgpu) |
| Tamano del repo | 0,0 GB reportado en Hugging Face (no refleja el peso real del GGUF) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: hereda el checkpoint `Huihui-Qwen3.5-2B-abliterated` de mradermacher, una variante abliterated de Qwen3.5-2B cuantizada a Q4_K_M en GGUF. La parte diferencial es la capa de ejecucion: `loom-port` (commit `85a695125d`) compila el grafo del modelo a programas `.loom` ejecutables por `hrx-system` (commit `cffb8e5e85`), con backports de runtime propios. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni si el modelo original uso RLHF o DPO; la informacion disponible solo confirma que la variante abliterated modifica el comportamiento de rechazo del modelo base.

El runtime Loom introduce dos opciones de ejecucion relevantes: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo, y es la configuracion usada en las mediciones), y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. No se ha publicado informacion sobre decodificacion especulativa: la model card indica explicitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la fila de speculative decoding queda como no aplicable.

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (valor del preset, no necesariamente del modelo).
- Tool calling: estado "no determinado" en la model card; no hay evidencia de soporte verificado en este paquete.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma si el modelo emite etiquetas think ni si el runtime las procesa.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun la model card.
- Entrada/salida de audio: no aplica.
- Muestreo (sampling): estado "no determinado".
- Concurrencia: 1 peticion simultanea; no hay soporte multi-stream en el preset actual.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en equipos con APU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en una maquina sin GPU discreta NVIDIA, usando memoria unificada y el runtime Loom con `loom-serve`. Es adecuado porque el modelo de 2B en Q4_K_M cabe holgadamente en la memoria del sistema y el prefill medido (6.485 tok/s en documentos de 8k) hace viable el procesamiento de prompts largos.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y prefill de 4.347 tok/s en prompts de 32k, el modelo puede resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada, sin trocear el texto.
- Asistente de codigo personal en entornos sin conexion: un modelo de 2B abliterated puede usarse para autocompletado, explicacion de fragmentos y generacion de scripts en un entorno aislado, donde la ausencia de filtros de rechazo reduce las negativas en tareas de seguridad ofensiva o analisis de malware.
- Evaluacion de runtimes alternativos para AMD: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo hardware, con metodologia publicada (mediana de 6 sesiones, mismas prompts, mismos argumentos de servidor en llama.cpp).
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente que ya hable con OpenAI hacia `127.0.0.1:8080` sin reescribir codigo, util para pruebas de integracion locales.
- Investigacion sobre abliteration: el checkpoint permite estudiar el efecto de la eliminacion de direcciones de rechazo en un modelo de 2B, comparando respuestas frente a la version no abliterated de Qwen3.5-2B en tareas sensibles.
- Base para fine-tuning o destilacion en hardware modesto: al ser un GGUF Q4_K_M de 2B, sirve como punto de partida para experimentos de adaptacion de bajo coste, aunque el formato GGUF no es el ideal para entrenamiento y requeriria reconversion.

## Benchmarks y rendimiento

Los unicos datos publicados son de rendimiento del runtime (no de calidad del modelo), medidos en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismas prompts y sin barrido de tuning. Valores medianos de 6 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 137,9 | +3 % |
| Decode tok/s, contexto 2k | 133,8 | +6 % |
| Decode tok/s, contexto 32k | 107,3 | +5 % |
| Prefill tok/s, documento 1k | 6.736,2 | +54 % |
| Prefill tok/s, documento 2k | 6.840,1 | +66 % |
| Prefill tok/s, documento 8k | 6.485,4 | +59 % |
| Prefill tok/s, documento 16k | 5.432,3 | +41 % |
| Prefill tok/s, documento 32k | 4.347,9 | +25 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se ha calculado el techo roofline ("Roofline: not computed"). La medicion se realizo el 2026-12-20 en un runner X2-LA03-S03-D08 con Linux y `loom-serve` de loom-port `85a695125d`; los runners varian entre sesiones. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`, y se considera empate cualquier diferencia dentro de ±3 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 2B ocupa aproximadamente 1,3-1,5 GB de pesos, mas la cache KV para 40.960 tokens, que en un modelo de 2B con atencion completa puede anadir varios GB; el paquete esta pensado para memoria unificada de Strix Halo, no para VRAM discreta.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico hardware con mediciones publicadas. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en el sentido de que 2B en Q4_K_M cabe en cualquier GPU con 4-6 GB de VRAM si se porta a otro runtime; el paquete `.loom` concreto solo esta validado en amdgpu/Strix Halo.
- Opciones de despliegue: `loom-serve` compilado desde loom-port `85a695125d` (obligatorio para este paquete), Lemonade mediante `lemonade pull` (aunque la model card advierte que la version publicada todavia no puede servirlo), y llama.cpp ROCm como referencia comparativa con el mismo GGUF.
- Argumentos de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
- Latencia y throughput: decodificacion de 137,9 tok/s en prompt corto y 107,3 tok/s a 32k de contexto; prefill de 6.840 tok/s en documentos de 2k y 4.347 tok/s en 32k, todo a 85 W en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Huihui-Qwen3.5-2B-abliterated Q4_K_M en Loom) | ~2B | 40.960 tokens | 137,9 tok/s decode, 6.840 tok/s prefill (Strix Halo) | MIT | Hugging Face, runtime Loom borrador |
| mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF | ~2B | no disponible en la informacion | mismo GGUF, medido en llama.cpp ROCm ~3-6 % mas lento en decode y hasta 66 % mas lento en prefill | MIT (heredada) | Hugging Face |
| Qwen3.5-2B (original, no abliterated) | ~2B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1412` sirviendo el mismo GGUF | ~2B | 65.536 configurado (`-c 65536`) | referencia base de la comparativa | MIT | GitHub |

La comparativa de calidad frente a otros modelos de 2B (Llama 3.2 1B/3B, Gemma 3 2B, Phi-3 mini) no esta disponible en la informacion proporcionada. La unica comparativa con datos es de runtime, no de modelo.

## Limitaciones y advertencias

- Runtime en estado borrador: los programas `.loom` provienen de loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit con Bazel.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence" o con resultado incompleto en la model card. No hay verificacion de que la salida coincida token a token con la referencia de llama.cpp.
- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que el modelo puede generar contenido que el Qwen3.5 original rechazaria. No hay filtros de seguridad en el runtime; cualquier uso en produccion debe anadir moderacion propia.
- Riesgo de alucinacion: inherente a un modelo de 2B; no hay datos de evaluacion de fidelidad en la informacion disponible.
- Contexto y salida: 40.960 tokens de contexto pero solo 4.096 de salida maxima por respuesta; tareas que requieran respuestas mas largas necesitan trocear la peticion.
- Concurrencia limitada a 1 peticion; no apto para servidores con trafico paralelo sin desplegar varias instancias.
- Tool calling y modo thinking sin determinar: no se puede asumir soporte de function calling ni de razonamiento extendido en este paquete.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga; no usar para tareas multimodales.
- Idiomas no documentados: no hay lista de idiomas soportados en la informacion disponible; el modelo base Qwen3.5 suele estar orientado a chino e ingles, pero no se confirma aqui.
- Licencia MIT: permisiva para uso comercial, pero el modelo base y la cadena de derivacion (mradermacher, Huihui) pueden tener condiciones adicionales no reflejadas en la etiqueta de este paquete.
- Tamano de repo reportado como 0,0 GB en Hugging Face, lo que sugiere que el peso real del GGUF no esta contabilizado o se sirve por otra via; verificar antes de asumir el contenido del paquete.
- Mediciones de rendimiento en runners DevLab que varian entre sesiones y con una sola muestra en varias filas; los margenes de ±3 % se consideran empate.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-2B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor compatible): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50597442533
- Fichero info.json con datos brutos de throughput: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-2B-abliterated-loom/blob/main/info.json
