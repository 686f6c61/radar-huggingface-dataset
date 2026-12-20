# loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-loom

## Resumen

`loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado con la herramienta `loom-port` a partir del checkpoint GGUF cuantizado en Q4_K_M `mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF`. No es un modelo nuevo ni un fine-tuning adicional: es una reempaquetado del GGUF original para su ejecucion en el runtime Loom sobre GPUs AMD, concretamente orientado a Strix Halo (APU con memoria unificada).

El modelo subyacente es un checkpoint de 4B parametros (segun indica el nombre) derivado de la familia Qwen3.5, con una variante denominada "UNCENSORED-heretic" que, por su nomenclatura, corresponde a un ajuste orientado a reducir los rechazos del modelo base. El paquete Loom expone el modelo mediante una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por peticion y un limite de salida de 4.096 tokens.

Su relevancia es acotada: se trata de un artefacto de borrador ("Draft runtime") publicado con 99 descargas y 0 likes, cuya utilidad principal es servir de banco de pruebas para el ecosistema Loom en hardware AMD. No incluye datos de arquitectura detallados, benchmarks de calidad del modelo ni informacion sobre entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5, segun nomenclatura) |
| Parametros totales | 4B (segun nomenclatura del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo subyacente en la documentacion proporcionada. El nombre del checkpoint sugiere que deriva de Qwen3.5 (familia de transformers densos de Alibaba) y que ha pasado por un proceso de ajuste tipo "heretic" orientado a eliminar comportamientos de rechazo, pero no se documentan ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras.

El paquete Loom en si no modifica los pesos: la model card indica explicitamente que se genera a partir del GGUF "unmodified" mediante `loom-port`, un generador que compila kernels y programas de ejecucion para el runtime `hrx-system` de ROCm. La innovacion tecnica relevante no esta en el modelo sino en el runtime: Loom compila kernels especificos para la GPU AMD objetivo y ofrece una API OpenAI-compatible, con soporte de espera activa en finalizacion de GPU (`completion_spin_ns`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos.
- Limite de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta segun la model card.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Pruebas de rendimiento del runtime Loom en hardware AMD Strix Halo: el paquete incluye benchmarks comparativos frente a llama.cpp ROCm y sirve como referencia reproducible para validar nuevas versiones de `hrx-loom`.
- Asistente conversacional local en APUs AMD: con 40.960 tokens de contexto y una API OpenAI-compatible, puede integrarse en aplicaciones de escritorio que ya hablen el protocolo de OpenAI sin cambios de codigo.
- Procesamiento de documentos largos en local: la ventana de 40k tokens permite resumir o extraer informacion de documentos de decenas de paginas en un equipo sin GPU dedicada de gran VRAM.
- Generacion de texto sin filtros en entornos de investigacion: la variante "uncensored" puede emplearse en estudios sobre comportamiento de modelos o evaluacion de sesgos, siempre con las cautelas de la seccion de limitaciones.
- Benchmarking de kernels compilados: el paquete incluye puertas de correccion (`kernel_tests`, `golden`) que permiten validar la fidelidad numerica de los kernels generados frente a llama.cpp.
- Prototipado de agentes de un solo hilo: aunque el tool calling no esta confirmado, la API compatible con OpenAI permite conectar frameworks de agentes y evaluar su comportamiento con un modelo pequeno y local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de throughput del runtime Loom frente a llama.cpp ROCm `b1412` en AMD DevLab Dispatch Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 70,0 | +2 % |
| Decode tok/s, contexto 2k | 67,1 | +2 % |
| Decode tok/s, contexto 32k | 49,5 | -1 % |
| Prefill tok/s, documento 1k | 2854,9 | +62 % |
| Prefill tok/s, documento 2k | 2902,2 | +56 % |
| Prefill tok/s, documento 8k | 2642,8 | +40 % |
| Prefill tok/s, documento 16k | 2042,4 | +18 % |
| Prefill tok/s, documento 32k | 1406,8 | -7 % |
| 4 streams, decode agregado tok/s | no medido | — |
| Decodificacion especulativa, tokens aceptados | no aplicable | — |

Metodologia: mediana de 3 sesiones por fila, mismo GGUF, mismo runner y mismos prompts; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de tuning en ninguno de los dos motores. Medicion del 2026-12-20 en runner X2-LA03-S04-D01. La roofline no se calculo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 4B en Q4_K_M ocupa del orden de 2,5-3 GB de pesos, pero el paquete Loom usa un pool de memoria fijo cuyo tamano no se detalla.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma validada en la model card.
- Compatibilidad con GPUs consumer: no confirmada; el runtime `hrx-system` es de ROCm y el paquete esta orientado a AMD, no hay evidencia de soporte en NVIDIA ni en GPUs consumer AMD discretas.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de `loom-port` con Bazel) o Lemonade (`lemonade pull ...`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: ver tabla de benchmarks; decode ~70 tok/s en prompt corto y ~50 tok/s a 32k de contexto en Strix Halo a 85 W.
- Restriccion de concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 4B | 40.960 | MIT | HF, 99 descargas | Solo AMD Strix Halo, runtime draft |
| `mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF` | 4B | no disponible | MIT (heredada) | HF | Mismo GGUF sin empaquetar; ejecutable con llama.cpp |
| Qwen3.5 4B (familia base) | 4B | no disponible | no disponible | HF | Modelo de referencia de la familia; sin la modificacion "heretic" |

La comparativa con otros modelos de 4B de la misma categoria no esta disponible en la informacion proporcionada. La diferencia principal frente al GGUF original es el runtime: Loom ofrece mayor velocidad de prefill en documentos de 1k a 16k (+18 % a +62 %) a costa de un despliegue mas complejo y limitado a AMD Strix Halo.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con un commit concreto de `loom-port` (`85a695125d`) y no funcionan con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests` y `golden` figuran como "no evidence" en la model card, por lo que no hay validacion publicada de que los kernels generados reproduzcan fielmente la salida de llama.cpp.
- Modelo "uncensored": la variante "heretic" esta disenada para reducir rechazos, lo que aumenta el riesgo de generar contenido inapropiado o danino; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo de 4B, cabe esperar alucinaciones frecuentes en tareas de conocimiento factual.
- Contexto limitado a 40.960 tokens por peticion y salida maxima de 4.096 tokens.
- Concurrencia de 1 peticion: no apto para servir a multiples usuarios simultaneos.
- Tool calling y modo de razonamiento sin determinar: no se puede asumir su funcionamiento en pipelines de agentes.
- Sin soporte de imagen en Loom aunque el modelo upstream la soporte.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano.
- Licencia MIT en el paquete, pero la licencia del modelo base no se detalla en la informacion disponible; conviene verificar la del checkpoint original antes de uso comercial.
- Hardware restringido: solo validado en AMD Strix Halo; no hay evidencia de funcionamiento en otras GPUs.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-loom
- GGUF base: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50593259733
