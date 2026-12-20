# batteryphil/Inkling-2-Mini-Swarm-PRIME-Quant

## Resumen

Inkling-2-Mini-Swarm-PRIME-Quant es una cuantización del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `batteryphil`, que empaqueta un checkpoint cuantizado de aproximadamente 11,97 GB junto con un runtime propio para ejecutar un enjambre descentralizado de cuatro agentes colaborativos (`architect`, `builder_a`, `builder_b`, `verifier`) sobre una única copia de pesos cargada en VRAM. El modelo subyacente es un MoE de 26,4B parámetros con arquitectura de transformer en bucle (looped transformer) de tres pasadas, y el paquete añade un puente de recurrencia FastKAN de 6,8 MB y dos deltas nativos autodestilados de 65 MB cada uno que se aplican in-place sin consumo adicional de VRAM.

La propuesta resuelve un problema práctico de despliegue: ejecutar varios agentes especializados que comparten pesos en una sola GPU de consumo de 16 GB (AMD ROCm o NVIDIA CUDA), con sandboxes de Python y de espacio de trabajo, y un servidor compatible con la API de OpenAI lanzable con un solo comando. Incluye soporte nativo de `tool_calls`, modo single-agent (`--solo`), modo enjambre de cuatro agentes y modo servidor HTTP con streaming SSE.

Es relevante ahora porque demuestra una vía de bajo coste para orquestación multiagente local sin duplicar el modelo en memoria por cada agente, con métricas medidas en hardware de consumo (RX 9060 XT de 16 GB) y una licencia que permite uso personal, académico e investigador gratuito con una cláusula de reparto de beneficios del 5% para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE en bucle (looped transformer, 3 pasadas) con puente de recurrencia FastKAN |
| Parametros totales | 26,4B (modelo base Inkling-2-Mini) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla 2-bit/4-bit (~3,63 bpw): `P4_G32` (4,50 bpw) y `P2_V4` (2,50 bpw), sin tensores de 3 bits; BF16/FP32 sin comprimir en gates recurrentes, routers, norms y consultas AttnRes |
| Idiomas soportados | Ingles y multilingue |
| Licencia | `bartsch-personal-free-5pct-commercial` (gratuita para uso personal, hobby, academico e investigacion; 5% de beneficios netos o compra plana para uso comercial) |
| Formato de pesos | Safetensors (`inkling2_mini_p3_loop12.safetensors`, 11,97 GB) mas deltas `.pt` (FastKAN bridge 6,8 MB, deltas nativos de 65 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con mecanismo de bucle de tres pasadas sobre un núcleo recurrente (capas L6 a L17), flanqueado por capas exteriores MoE (L0 a L4 y L18 a L23). La cuantización PRIME-Quant asigna 4 bits (`P4_G32`) al núcleo en bucle, atención, embeddings, `lm_head` y la torre de visión de 23 capas, y 2 bits (`P2_V4`) a los expertos MoE exteriores. Los gates recurrentes, routers MoE, normas y consultas AttnRes permanecen en BF16/FP32, lo que permite aplicar los deltas nativos in-place con 0 MB de VRAM adicional y sin penalización de velocidad (0 tok/s de overhead).

Sobre el checkpoint se superponen dos deltas nativos autodestilados (Stage-2 v1 y v2) y un puente FastKAN de recurrencia activo a `scale=0.75`. El delta v1 está orientado a razonamiento y modo servidor (reduce tokens un 34,3%, reduce mensajes de tablero un 39,1% y mejora la perplejidad de WikiText-2 en 0,1476); el delta v2 está orientado a higiene de herramientas en tareas de ingeniería de software. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso mediante cuatro agentes colaborativos con roles definidos (`architect`, `builder_a`, `builder_b`, `verifier`).
- Programación y resolución de tareas verificables con ejecución de Python en sandbox (`python_exec`).
- Soporte nativo de `tool_calls` y función de llamada a herramientas en modo single-agent.
- Ejecución de agentes sobre un espacio de trabajo de proyecto con sandbox con jaula de rutas (`make_workspace_executor`).
- Capacidad de visión heredada de la torre de visión de 23 capas del modelo base (etiqueta `image-text-to-text` en el repositorio).
- Multilingüe, con inglés como idioma principal declarado.
- Servidor compatible con OpenAI (`/v1/chat/completions`, `/v1/models`, `/health`) con streaming SSE y dos identificadores de modelo: `prime-quant/inkling-2-mini-swarm` (enjambre) y `prime-quant/inkling-2-mini` (single-agent).
- Comunicación entre agentes mediante un `MessageBoard` descentralizado con operaciones de tablero (`board_post`, `board_read`, `board_wait`, `board_done`).

## Casos de uso

- Orquestación multiagente local en GPU de consumo: ejecutar los cuatro agentes sobre una sola copia de pesos de 11,97 GB permite razonamiento colaborativo en tarjetas de 16 GB sin multiplicar el consumo de VRAM por agente.
- Resolución verificada de problemas matemáticos y algorítmicos: el modo enjambre con sandbox de Python permite que el agente `verifier` compruebe resultados ejecutando código, como en el ejemplo de suma de primos menores que 50.
- Ingeniería de software asistida dentro de un proyecto: el modo `--workspace ./my_project` con el delta v2 aplica higiene de herramientas (escrituras de fichero, sin volcados de texto crudo) para tareas como corregir tests fallidos.
- Servidor de inferencia compatible con OpenAI para integrar en aplicaciones existentes: expone `/v1/chat/completions` con streaming SSE, lo que permite sustituir un endpoint remoto por uno local sin cambiar el cliente.
- Modo single-agent de baja latencia: `--solo` ofrece generación rápida con soporte de `tool_calls` para tareas que no requieren colaboración entre agentes.
- Evaluación e investigación de arquitecturas en bucle y cuantización extrema: el repositorio incluye kernels Triton/HIP personalizados y scripts de benchmark con conjuntos de entrenamiento y evaluación disjuntos, útil para reproducir experimentos de cuantización 2/4 bits.
- Prototipado académico y de hobby sin coste de licencia: la licencia permite uso personal, académico e investigador gratuito con 0% de royalties.

## Benchmarks y rendimiento

Resultados medidos en una AMD RX 9060 XT de 16 GB con ROCm 7.2, sobre el conjunto retenido `Verifiable-20` (seed 20261219, 4 categorías × 5 tareas):

| Configuracion | Tasa de exito | Tokens de finalizacion | Tiempo | Ratio vs solo | Mensajes de tablero |
|---|---:|---:|---:|---:|---:|
| Base solo (`p3_loop12`) | 20/20 (100%) | 5.425 | 119,72 s | 1,00× | — |
| Enjambre base (`--delta base`) | 20/20 (100%) | 22.017 | 721,28 s | 4,06× | 4,35 |
| Enjambre Stage-2 v1 (`--delta v1`, por defecto) | 20/20 (100%) | 14.462 (-34,3%) | 461,57 s (1,56× mas rapido) | 2,46× | 2,65 (-39,1%) |
| Enjambre Stage-2 v2 (`--delta v2`) | 20/20 (100%) | 21.026 (-4,5%) | 603,48 s (1,20× mas rapido) | 3,59× | 3,20 (-26,4%) |

Perplejidad en WikiText-2 retenido (checkpoint base `p2_v4_maxcomp` donde se autodestilaron los deltas): 8,3792 → 8,2316 (-0,1476). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 11,97 GB de pesos más overhead de activaciones y runtime, dimensionado para una GPU de 16 GB de consumo.
- GPU recomendadas: AMD RX 9060 XT de 16 GB (medida en los benchmarks con ROCm 7.2); compatible con NVIDIA CUDA mediante kernels Triton/HIP. No se especifican requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de 16 GB; no se indica comportamiento en tarjetas de 8 o 12 GB.
- Opciones de despliegue: servidor compatible con OpenAI incluido (`run_inkling_swarm.py --serve`), CLI (`--solo`, modo enjambre, modo `--workspace`), y runtime propio con kernels Triton y grafos HIP/CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el conjunto `Verifiable-20`, el modo solo completa 20 tareas en 119,72 s (5.425 tokens) y el enjambre v1 en 461,57 s (14.462 tokens). No se publica throughput en tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Swarm-PRIME-Quant | 26,4B MoE (cuantizado ~3,63 bpw) | no disponible | 20/20 en Verifiable-20; PPL WT2 8,2316 | bartsch-personal-free-5pct-commercial | Hugging Face, repo de 12,1 GB |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B MoE | no disponible | no disponible en la informacion | no disponible | Hugging Face (modelo base referenciado) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia `bartsch-personal-free-5pct-commercial` no es completamente libre: los despliegues comerciales con ánimo de lucro requieren un 5% de beneficios netos o una compra plana; conviene revisar el fichero LICENSE antes de uso en producción.
- La cuantización mixta 2-bit/4-bit (~3,63 bpw) introduce pérdida de precisión frente al modelo base; no se publican comparativas de calidad frente al original.
- El modo enjambre multiplica por 2,46× a 4,06× el tiempo y los tokens respecto al modo solo en las mediciones presentadas, por lo que no es adecuado para cargas sensibles a latencia.
- No se dispone de información sobre sesgos, tasa de alucinación, longitud de contexto máxima ni cobertura real de idiomas distintos del inglés.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el runtime depende de kernels Triton/HIP personalizados, lo que reduce la madurez y el soporte de la comunidad.
- Los benchmarks presentados son del propio autor y sobre un conjunto de 20 tareas; no hay validación independiente.
- El modelo base es un transformer en bucle con deltas aplicados in-place; cualquier incompatibilidad de versión del runtime puede impedir la carga correcta de los deltas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/batteryphil/Inkling-2-Mini-Swarm-PRIME-Quant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Benchmarks del autor (referenciado en la model card): `benchmarks/SWARM_BENCHMARKS.md` dentro del repositorio
- Licencia: `LICENSE` dentro del repositorio
