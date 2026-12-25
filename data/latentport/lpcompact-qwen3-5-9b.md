# latentport/LPCompact-Qwen3.5-9B

## Resumen

LPCompact-Qwen3.5-9B es un selector de compactacion de memoria de atencion (attention-memory compaction selector) entrenado por latentport (Simon P. Villani) para el modelo base Qwen/Qwen3.5-9B. No es un modelo generativo nuevo ni un fine-tune de chat: es un componente aprendido que puntua los valores de atencion en las capas 3, 15 y 31 para decidir que entradas de la KV cache se conservan y cuales se descartan, expuesto a traves de la llamada `state.compact()` de la libreria LatentPort.

El problema que resuelve es el coste de memoria de la KV cache en contextos largos: en lugar de resumir texto o reproducir tokens historicos, retiene un subconjunto de claves y valores seleccionados preservando el estado recurrente, el historial de convolucion y el reloj logico de continuacion. La compactacion se activa automaticamente a partir de 65.536 posiciones fisicas y aplica por defecto una ratio de 8x, preservando las primeras y ultimas 512 posiciones con un suelo de 1.024 posiciones.

Es relevante porque permite operar ventanas de 64K y 128K tokens con una fraccion del almacenamiento de atencion sin reentrenar el modelo base, y porque el selector sirve pesos BF16, NF4 y GGUF compatibles del checkpoint base, integrándose con backends de inferencia como vLLM. El repositorio de Hugging Face solo contiene el selector (`model.safetensors`) y `config.json`; los pesos del modelo base se distribuyen por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactacion sobre transformer Qwen3.5-9B (puntua valores de atencion en capas 3, 15 y 31) |
| Parametros totales | Metadatos del Hub: 393.473 (corresponden al selector); el modelo base Qwen3.5-9B no se cuantifica en la ficha |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Historial evaluado hasta 131.072 tokens; activacion normal de la compactacion desde 65.536 posiciones fisicas |
| Tipos de cuantizacion | BF16, NF4 y GGUF compatibles con el checkpoint base (la disponibilidad del backend no implica igualdad de calidad) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (selector y codigo LatentPort); los modelos base Qwen y las dependencias mantienen sus licencias upstream |
| Formato de pesos | safetensors (`model.safetensors` y `config.json`); requiere LatentPort 0.4.2 o superior, Python 3.11+ y PyTorch con CUDA |

## Arquitectura y entrenamiento

El componente es un selector entrenado que recibe unicamente tensores de estado y puntua entradas historicas de la KV cache en tres capas del backbone (3, 15 y 31). La politica de retencion conserva las primeras y ultimas 512 posiciones, aplica un suelo de 1.024 posiciones, usa ratio 8 por defecto (configurable a `ratio=4` para retener mas memoria) y mantiene el estado recurrente, el historial de convolucion y el reloj logico de continuacion. El resultado de la compactacion soporta append, save/load y fork; actualmente un origen compactado no puede pasarse a un bridge.

El entrenamiento se realizo sobre el Qwen3.5-9B BF16 congelado, que aporto todas las caracteristicas y la supervision derivada de la atencion. Hubo un calentamiento con etiquetas de registro sobre 16 historias independientes de 16K tokens y 256 actualizaciones de AdamW, seguido de entrenamiento de utilidad con 32 historias adicionales de 16K, 32K, 64K y 128K tokens, 32 preguntas de estudio disjuntas por historia y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada historica.

## Capacidades

- Compactacion de KV cache con ratio 8x por defecto y ratio 4x opcional, preservando las primeras y ultimas 512 posiciones.
- Retencion de estado recurrente, historial de convolucion y reloj logico de continuacion tras la compactacion.
- Soporte de sesiones con append, save/load y fork sobre estados compactados.
- Compatibilidad con pesos BF16, NF4 y GGUF del checkpoint base Qwen3.5-9B.
- Integracion con backends de inferencia, incluido vLLM (etiqueta `vllm` del repositorio).
- Evaluacion en tareas de recuperacion: busqueda de funciones en repositorios, recuperacion de la ultima decision, consulta de registros estructurados y consulta documental de dos saltos.
- No realiza resumen de texto ni reproduccion de tokens historicos; no se documentan capacidades de tool calling, agentes, vision o audio propias del selector.

## Casos de uso

- Asistentes de codigo sobre repositorios extensos: cargar 65K-131K tokens de codigo y documentacion y compactar la KV cache a 1/8 del almacenamiento para mantener sesiones largas; la evaluacion del autor muestra 32/32 aciertos en localizacion de funciones de repositorio tanto con memoria completa como con compactacion 8x.
- Agentes conversacionales de multiples pasos que acumulan historial largo: la compactacion se activa a partir de 65.536 posiciones y el estado resultante admite append y fork, lo que permite ramificar sesiones sin duplicar toda la memoria.
- Servidores de inferencia con vLLM bajo presupuesto de VRAM: reducir el almacenamiento de atencion para atender mas peticiones concurrentes con ventanas de 64K-128K en GPUs que no pueden sostener la KV cache completa en BF16.
- Recuperacion de registros estructurados en pipelines de datos: la evaluacion reporta 32/32 frente a 32/32 con memoria completa en la tarea Structured record lookup, adecuada para consultas sobre registros tabulares embebidos en contexto.
- Seguimiento de decisiones en flujos de trabajo largos: aunque en Latest decision se pierden 2 aciertos de 32 (30/32 con compactacion frente a 32/32 con memoria completa), el coste de memoria es inferior, un compromiso util cuando los requisitos no exigen exactitud absoluta.
- Despliegue en entornos con GPU consumer o cuantizacion: el selector sirve pesos NF4 y GGUF compatibles, lo que permite operar el checkpoint base cuantizado con compactacion activada (la calidad debe validarse por backend).
- Checkpointing y branching de sesiones: save/load y fork de estados compactados para reproducir investigaciones o auditar respuestas sin recalcular todo el prefill.

## Benchmarks y rendimiento

Evaluacion rapida del selector congelado frente al modelo BF16 sin comprimir, subconjunto fijo de semillas de evaluacion reservadas; cada bitacora es respondida con ocho sondas por longitud:

| Tokens de historial | Memoria completa | Compactacion 8x | Respuestas de memoria completa retenidas |
| ---: | ---: | ---: | ---: |
| 65.536 | 49/64 | 50/64 | 47/49 |
| 131.072 | 48/64 | 48/64 | 48/48 |

Desglose por tarea (ambas longitudes combinadas):

| Tarea | Memoria completa | Compactacion 8x | Perdidas tras compactar | Ganadas tras compactar |
| --- | ---: | ---: | ---: | ---: |
| Repository function lookup | 32/32 | 32/32 | 0 | 0 |
| Latest decision | 32/32 | 30/32 | 2 | 0 |
| Structured record lookup | 32/32 | 32/32 | 0 | 0 |
| Two-hop document lookup | 1/32 | 4/32 | 0 | 3 |

Los resultados provienen de una unica semilla de entrenamiento y de tareas sinteticas de recuperacion; las respuestas exactas dependen del modelo base y del historial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la compactacion reduce el almacenamiento de KV cache, no los pesos del modelo base ni toda la memoria maxima de trabajo.
- GPU recomendadas: no disponible en la documentacion proporcionada; se indica CUDA PyTorch y LatentPort 0.4.2+ con Python 3.11+.
- Cabe en GPU consumer: no disponible como dato explicito; la compatibilidad con NF4 y GGUF reduce el requisito de pesos del checkpoint base, pero no se publica cifra de VRAM.
- Opciones de despliegue: LatentPort (API `lp.load_model`, `prefill`, `compact`, `session`), backend vLLM para BF16/NF4, y GGUF con `model_path` y libreria nativa compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCompact-Qwen3.5-9B | Selector de 393.473 parametros sobre Qwen3.5-9B | Evaluado hasta 131.072 tokens | Compactacion aprendida de KV cache (ratio 8x) | Apache-2.0 (selector y codigo LatentPort) | Hugging Face: latentport/LPCompact-Qwen3.5-9B; 72 descargas, 0 likes |
| Qwen/Qwen3.5-9B | 9B nominales | No indicado en la informacion | Modelo base de chat/razonamiento | Licencia upstream de Qwen | Hugging Face (checkpoint base separado) |
| Altenativas de compactacion de KV cache | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La compactacion es con perdida y dependiente de la tarea: se pierden 2 aciertos de 32 en Latest decision y la tarea de dos saltos rinde muy bajo en ambas condiciones (1/32 y 4/32).
- Reduce el almacenamiento de atencion KV, no los pesos del modelo base ni toda la memoria maxima de trabajo; no debe usarse como sustituto de cuantizacion de pesos.
- Los resultados se obtuvieron con una unica semilla de entrenamiento y tareas sinteticas de recuperacion; no se han probado otros idiomas ni dominios.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro; la compatibilidad BF16/NF4/GGUF no implica la misma calidad de compactacion.
- Un origen compactado no puede pasarse actualmente a un bridge.
- Requiere LatentPort 0.4.2 o superior, Python 3.11+, PyTorch con CUDA y, para GGUF, una libreria nativa compatible.
- El repositorio solo contiene el selector (tamano de repo 0,0 GB); los pesos del modelo base se descargan por separado y mantienen su licencia upstream.
- Riesgo de alucinacion del modelo base no medido en la evaluacion suministrada; los datos de sesgo no disponibles.
- Idiomas soportados: no disponibles en la ficha del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3.5-9B
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guia de instalacion: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Contacto: simon@latentport.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
