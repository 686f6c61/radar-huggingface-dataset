# batteryphil/Inkling-2-Mini-Swarm-PRIME-Quant

## Resumen

Inkling-2-Mini-Swarm PRIME-Quant es una cuantizacion experimental del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `batteryphil` el 20 de diciembre de 2026. El paquete combina un checkpoint cuantizado de 11,97 GB (aproximadamente 3,63 bits por peso, con mezcla de tensores de 2 y 4 bits), un puente de recurrencia FastKAN de 6,8 MB y dos deltas nativos opcionales de 65 MB cada uno, junto con un conjunto de scripts propios para ejecutar un enjambre descentralizado de cuatro agentes colaborativos (`architect`, `builder_a`, `builder_b`, `verifier`) sobre una unica copia de los pesos en VRAM.

El modelo base es un transformer con MoE y bucles recurrentes (looped transformer) de 26,4 B de parametros y tres pasadas de loop, con torre de vision, soporte de tool calling y capacidad multilingue. La propuesta de esta cuantizacion es habilitar la inferencia en una GPU de consumo de 16 GB (AMD ROCm o NVIDIA CUDA) sin duplicar memoria de pesos por agente, anadiendo ademas sandboxes de Python y de espacio de trabajo, un servidor compatible con la API de OpenAI y una cache de prefijos KV en RAM de CPU de ocho ranuras.

Su relevancia radica en que demuestra un caso real de cuantizacion agresiva (sin tensores de 3 bits, pese al nombre interno `p3_loop12`) combinada con orquestacion multiagente compartiendo un solo conjunto de pesos. La licencia es personalizada (`bartsch-personal-free-5pct-commercial`): gratuita para uso personal, academico e investigacion, con un 5 % de los beneficios netos o una compra plana para despliegues comerciales. El repositorio acumula 48 descargas y 0 likes en el momento de redactar la ficha, y el autor incluye mediciones propias sobre una GPU AMD RX 9060 XT de 16 GB con ROCm 7.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE y nucleo recurrente en bucle (looped transformer, tres pasadas), mas torre de vision de 23 capas |
| Parametros totales | 26,4 B (modelo base); checkpoint cuantizado de 11,97 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla de 2 bits `P2_V4` (2,50 bpw) y 4 bits `P4_G32` (4,50 bpw); media de ~3,63 bpw; capas criticas en BF16/FP32 |
| Idiomas soportados | Ingles y multilingue (sin listado cerrado de idiomas) |
| Licencia | `bartsch-personal-free-5pct-commercial` (gratuita para uso personal, academico e investigacion; 5 % de beneficios netos o compra plana para uso comercial) |
| Formato de pesos | safetensors (checkpoint principal) y PyTorch (`inkling2_kan_bridge_reasoning.pt`, deltas nativos `.pt`) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer con mezcla de expertos y un nucleo recurrente en bucle de tres pasadas (segun la model card, "3-pass looped MoE") de 26,4 B de parametros. La cuantizacion elimina por completo los tensores de 3 bits: el nucleo en bucle (`L6..L17`), la capa `L5.down`, la atencion, los embeddings, `lm_head` y la torre de vision de 23 capas se almacenan en 4 bits (`P4_G32`, 4,50 bpw), mientras que los expertos MoE externos (`L0..L4`, `L5.gate_up`, `L18..L23`) se almacenan en 2 bits (`P2_V4`, 2,50 bpw). Las compuertas recurrentes (`L6..L17`), los routers MoE (`L6..L23`), las normalizaciones y las consultas AttnRes permanecen en BF16/FP32 sin comprimir, lo que permite aplicar los deltas nativos de 65 MB en sitio sin incremento de VRAM.

Sobre el checkpoint se anade un puente de recurrencia FastKAN de 6,8 MB, activo por defecto a escala 0,75, y dos deltas opcionales de destilacion propia: la etapa 2 v1, orientada a razonamiento compacto, y la etapa 2 v2, orientada a higiene de llamadas a herramientas en tareas de ingenieria de software (0 volcados de texto sin procesar, 8 veces mas llamadas a `write_file`). El runtime usa kernels Triton con grafos HIP y CUDA, una cache de prefijos KV exactos en RAM de CPU con ocho ranuras y un cargador de deltas sin coste anadido. No se disponible en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO para el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo multi-paso, con orquestacion de cuatro agentes (`architect`, `builder_a`, `builder_b`, `verifier`) mediante un tablon de mensajes (`board_post`, `board_read`, `board_wait`, `board_done`).
- Generacion de codigo y tareas de ingenieria de software, con sandbox de Python y ejecutor de espacio de trabajo en ruta restringida.
- Tool calling y function calling nativos (modo `prime-quant/inkling-2-mini` con `tool_calls` completos).
- Capacidades multimodales de entrada: la torre de vision de 23 capas aparece en el checkpoint y el pipeline declarado es `image-text-to-text`.
- Capacidad multilingue, con ingles como idioma principal y etiqueta multilingue en la model card.
- Verificacion automatica de resultados mediante ejecucion de Python sin tiempo limite por defecto (`--task-timeout 0`).
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions` con JSON y streaming SSE, `/v1/models` y `/health`).
- Comparticion de una unica copia de pesos en VRAM entre los cuatro agentes, con cache de prefijos KV en RAM de CPU de ocho ranuras.

## Casos de uso

- Asistente de programacion multiagente en proyecto local: `run_inkling_swarm.py --workspace ./my_project --prompt "Fix failing tests."` lanza los cuatro agentes sobre el mismo espacio de trabajo y verifica los parcheos con el sandbox de Python, aprovechando que solo existe una copia de pesos en memoria.
- Correccion y refactorizacion guiada por pruebas: la combinacion de agente `verifier` con el ejecutor de Python sin tiempo limite permite iterar sobre fallos de test de forma autonoma antes de devolver el resultado.
- Verificacion matematica asistida: el ejemplo de la model card ("suma de todos los primos estrictamente menores que 50") muestra el uso de Python como verificador externo, lo que reduce el riesgo de alucinacion en calculos.
- Servidor de inferencia autoalojado en una GPU de consumo de 16 GB: `--serve` expone los modelos `prime-quant/inkling-2-mini-swarm` y `prime-quant/inkling-2-mini` con la interfaz de OpenAI, util para integrar en aplicaciones existentes sin cambios de codigo.
- Evaluacion comparativa de orquestacion multiagente: los deltas v1 y v2 permiten medir el efecto de la higiene de herramientas y del razonamiento compacto frente al modo base, con suites de evaluacion como `Verifiable-20`.
- Prototipado en investigacion academica: al ser gratuita para uso academico e investigacion, la licencia permite experimentar con tecnicas de cuantizacion mixta y enjambres descentralizados en entornos universitarios.
- Despliegue en Linux con AMD ROCm o NVIDIA CUDA: los kernels Triton con grafos HIP y CUDA admiten hardware de ambas familias, lo que abre la puerta a entornos no habituales en la comunidad de modelos abiertos.

## Benchmarks y rendimiento

Los datos siguientes proceden de las mediciones del propio autor sobre una GPU AMD RX 9060 XT de 16 GB con ROCm 7.2, usando suites de entrenamiento y evaluacion disjuntas. La model card detaliza la primera tabla y queda truncada antes de cerrar los resultados de WikiText-2.

| Configuracion | Tasa de exito | Tokens de finalizacion | Tiempo total | Ratio frente a solo | Mensajes medios en el tablon |
|---|---:|---:|---:|---:|---:|
| Base solo (`p3_loop12`) | 20/20 (100 %) | 5.425 | 119,72 s | 1,00x | no disponible |
| Enjambre base 4 agentes (`--delta base`) | 20/20 (100 %) | 22.017 | 721,28 s | 4,06x | 4,35 |
| Enjambre etapa 2 v1 (`--delta v1`, por defecto) | 20/20 (100 %) | 14.462 (−34,3 %) | 461,57 s (1,56x mas rapido) | 2,46x | 2,65 (−39,1 %) |
| Enjambre etapa 2 v2 (`--delta v2`) | 20/20 (100 %) | 21.026 (−4,5 %) | 603,48 s (1,20x mas rapido) | 3,59x | 3,20 (−26,4 %) |

El delta v1 reporta ademas una reduccion de −0,1476 de perplejidad en WikiText-2 segun el texto de la model card, aunque la tabla correspondiente aparece truncada en la informacion disponible. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 11,97 GB; el autor indica que cabe en una GPU de consumo de 16 GB (RX 9060 XT con ROCm 7.2) junto con los cuatro agentes y el puente FastKAN de 6,8 MB, que anade 0 MB de VRAM extra.
- GPU probadas: AMD RX 9060 XT de 16 GB con ROCm 7.2. El runtime declara soporte para HIP y CUDA mediante kernels Triton, pero no se proporcionan mediciones en GPU NVIDIA.
- GPU de consumo: si, segun el autor, en tarjetas de 16 GB como la RX 9060 XT. No se concrete si cabe en GPU de 12 GB o menos.
- Opciones de despliegue: servidor HTTP propio compatible con OpenAI (`--serve`), CLI (`--solo`), y los scripts incluidos `inkling_engine.py` y `inkling2_kernels.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Cache de prefijos: ocho ranuras de prefijos KV exactos en RAM de CPU, con 0 MB de VRAM extra.
- Latencia y rendimiento: el modo solo completa 20 tareas en 119,72 s (5.425 tokens), lo que implica del orden de decenas de tokens por segundo, aunque el dato exacto de tokens por segundo no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Swarm PRIME-Quant | 26,4 B base (11,97 GB cuantizado) | no disponible | 20/20 en Verifiable-20 (autor) | bartsch-personal-free-5pct-commercial | Hugging Face, 48 descargas |
| `thinkingmachines/Inkling-2-Mini` | 26,4 B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos alternativos con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La licencia `bartsch-personal-free-5pct-commercial` es personalizada y no equivale a una licencia abierta estandar: exige un 5 % de los beneficios netos o una compra plana en despliegues comerciales, lo que debe revisarse antes de producción.
- El modelo base no es de pensamiento: los datos de entrenamiento, contexto y sesgos del modelo subyacente no se detallan en la informacion disponible.
- La cuantizacion agresiva (2 bits en los expertos MoE externos y 4 bits en el nucleo) puede degradar el rendimiento en tareas sensibles a precision numerica; los unicos benchmarks disponibles son los del propio autor y no hay MMLU, HumanEval ni GSM8K.
- Los benchmarks se midieron en una unica GPU AMD con ROCm 7.2; no hay datos en hardware NVIDIA ni en entornos multi-GPU.
- Las mediciones de WikiText-2 aparecen truncadas en la model card, por lo que no puede confirmarse el resultado completo de perplejidad.
- El enjambre multiagente incrementa el consumo de tokens entre 2,46x y 4,06x frente al modo solo, con el consiguiente coste de latencia.
- El soporte de imagenes se declara en el pipeline y en la torre de vision del checkpoint, pero no se documentan ejemplos ni evaluaciones de vision.
- Repositorio con muy poca traccion (48 descargas, 0 likes) y creado apenas tres dias antes de la fecha de consulta; conviene auditar el codigo de los scripts `run_inkling_swarm.py` e `inkling_swarm.py` antes de ejecutarlo en producción, ya que lanzan ejecucion de Python y acceden al sistema de archivos.
- No se especifica la longitud de contexto del modelo, lo que impide planificar aplicaciones que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/Inkling-2-Mini-Swarm-PRIME-Quant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: LICENSE incluido en el repositorio de Hugging Face
- Benchmarks del autor: `benchmarks/SWARM_BENCHMARKS.md` dentro del repositorio
- Inspiracion declarada: SmolSwarm de Hugging Face (no se proporciona URL en la informacion disponible)
