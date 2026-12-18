# loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom

## Resumen

`loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ornith-ai/Ornith-1.5-35B-A3B-GGUF`, en concreto del fichero `Ornith-1.5-35B-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tuning: es una conversión de formato para ejecutar el modelo original sobre el runtime Loom de ROCm/hrx-system en GPUs AMD, con enfasis declarado en Strix Halo (APU con memoria unificada).

El modelo subyacente es Ornith-1.5-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura del identificador. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una sola peticion concurrente.

Su relevancia es acotada pero concreta: permite ejecutar un MoE de 35B en cuantizacion Q4_K_M sobre hardware AMD con el runtime Loom, y publica mediciones comparativas frente a llama.cpp ROCm en el mismo equipo. El propio autor lo marca como "draft runtime": requiere un `loom-serve` compilado desde un commit concreto de `loom-port`, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deducida del identificador A3B; no detallada en la informacion disponible) |
| Parametros totales | 35B (segun identificador del modelo) |
| Parametros activos | ~3B (segun identificador A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `model.json` |
| Modelo base | `ornith-ai/Ornith-1.5-35B-A3B-GGUF` |
| Generador | loom-port (commit `c78994a957`), sin LLM en el bucle |
| Runtime | ROCm/hrx-system (commit `4804a0259e`), `loom-serve` |
| API | OpenAI-style `/v1/chat/completions` |
| Concurrencia | 1 peticion simultanea |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Tamano del repo | 0,0 GB reportado por Hugging Face (dato inconsistente con el contenido descrito) |
| Descargas / likes | 53 descargas, 0 likes |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de lo que sugiere el identificador `35B-A3B`: un Mixture-of-Experts de 35.000 millones de parametros totales con unos 3.000 millones activos por token. No se proporcionan datos sobre numero de capas, dimension de atencion, numero de expertos, mecanismo de enrutamiento, ni sobre el dataset de entrenamiento, tokens vistos, composicion o si hubo RLHF/DPO.

Lo que si se detalla es la capa de despliegue. El paquete se genera con `loom-port` (commit `c78994a957`), compilado contra ROCm/hrx-system `4804a0259e`, y produce programas `.loom` mas una tarjeta `model.json`. El checkpoint GGUF no se modifica. El autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia, y que hasta que exista una release con esa revision hay que compilar `loom-serve` desde el mismo commit de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

Dos parametros de ejecucion son relevantes para reproducir las mediciones: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos en una sola pasada.
- Hasta 4.096 tokens de salida por peticion (limite del preset).
- Concurrencia de una sola peticion: no hay batching paralelo configurado en el preset.
- Tool calling: estado "not determined" en la tabla de features del autor; no verificado.
- Razonamiento / modo thinking: estado "not determined"; el autor no confirma soporte de etiquetas think.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta segun la model card.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Ajuste de esfuerzo de razonamiento (reasoning effort): no aplicable.
- Multilingue: no disponible; no se declaran idiomas soportados.

## Casos de uso

- Procesamiento de documentos largos en local sobre hardware AMD: con 40.960 tokens de contexto por peticion, el modelo puede ingerir informes, contratos o expedientes completos en una sola llamada y responder preguntas sobre ellos, sin trocear el texto ni perder coherencia entre secciones.
- Asistente de desarrollo en estacion de trabajo con APU AMD: el modelo se sirve via `loom-serve` en `amdgpu://` y expone una API OpenAI-compatible, por lo que puede conectarse a clientes habituales (editores, CLI de chat) sin adaptar el codigo cliente.
- Analisis de codigo de repositorios medianos: el contexto de 40k tokens permite cargar varios ficheros fuente y un prompt de tarea, util para revisiones locales de cambios o explicaciones de modulos.
- Generacion de resumenes y extraccion estructurada en pipelines por lotes: con una sola peticion concurrente y 4.096 tokens de salida, encaja en procesos secuenciales donde la latencia no es critica y se prioriza no depender de la nube.
- Pruebas de rendimiento y validacion de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm y puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`), por lo que sirve como caso de prueba para evaluar el runtime Loom en Strix Halo.
- Despliegue con Lemonade: el autor documenta `lemonade pull loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom`, si bien advierte que las versiones publicadas de Lemonade todavia no pueden servir estos programas.
- Experimentacion con MoE cuantizado en Q4_K_M: util para medir calidad y velocidad de un MoE 35B-A3B en 4 bits sobre memoria unificada de APU, comparando con el mismo GGUF en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411`, con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 70,3 | +0 % |
| Decode tok/s, contexto 2k | 68,1 | -1 % |
| Decode tok/s, contexto 32k | 50,8 | -11 % |
| Prefill tok/s, documento 1k | 1.359,8 | +3 % |
| Prefill tok/s, documento 2k | 1.613,0 | +17 % |
| Prefill tok/s, documento 8k | 1.638,0 | +15 % |
| Prefill tok/s, documento 16k | 1.414,3 | +9 % |
| Prefill tok/s, documento 32k | 1.151,3 | +1 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia declarada: comparacion contra llama.cpp ROCm `b1411` con los mismos prompts y el mismo runner; Loom con espera activa; medianas de 3 sesiones; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. Medicion del 2026-12-18 en un runner X2-LA03-S02-D04. El techo roofline no se calculo.

Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la informacion disponible, es decir, sin evidencia registrada de que los kernels generados coincidan con las implementaciones de referencia.

## Requisitos de hardware

- VRAM: no disponible de forma explicita. El peso Q4_K_M de un modelo de 35B ocupa del orden de 18-20 GB, pero la informacion proporcionada no confirma la cifra; el paquete esta orientado a Strix Halo, APU con memoria unificada, no a GPU discreta con VRAM separada.
- GPU objetivo: AMD Strix Halo (DevLab Dispatch runners, limite de 85 W). El runtime es ROCm/hrx-system y el dispositivo se selecciona con `--device=amdgpu://`.
- GPU consumer: no hay datos de compatibilidad con RTX 4090 ni con GPUs NVIDIA; el paquete es especifico de AMD.
- Opciones de despliegue: `loom-serve` (compilado desde loom-port `c78994a957`), `loom-fetch` para descarga, Lemonade como cliente (con la advertencia de que las versiones publicadas no sirven estos programas todavia). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode de 70,3 tok/s con prompt corto y 50,8 tok/s a 32k de contexto; prefill entre 1.151 y 1.638 tok/s segun longitud del documento, segun las mediciones del autor.
- Memoria: `--pool_backing=fixed` reserva el pool por adelantado; no se indica el tamano del pool.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (paquete Loom) | 35B totales, ~3B activos | 40.960 tokens | MIT | `.loom` + `model.json`, runtime Loom (ROCm) | Runtime en borrador; 1 peticion concurrente; solo AMD |
| `ornith-ai/Ornith-1.5-35B-A3B-GGUF` | 35B totales, ~3B activos | no disponible | MIT (heredada) | GGUF | Checkpoint original; el autor lo usa como referencia en llama.cpp ROCm |
| llama.cpp ROCm `b1411` sobre el mismo GGUF | 35B totales, ~3B activos | 65.536 configurados (`-c 65536`) | MIT | GGUF, runtime llama.cpp | Referencia de rendimiento: decode hasta 11 % mejor a 32k; prefill hasta 17 % peor a 2k |

No se dispone de comparativas con otros modelos de la misma categoria (por ejemplo, otros MoE de ~35B) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `c78994a957`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos. Hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence". No hay garantia documentada de que la salida coincida token a token con la referencia de llama.cpp.
- Entrada de imagen no soportada por Loom, aunque el modelo original si la soporta: se pierde esa capacidad al usar este paquete.
- Concurrencia limitada a una peticion simultanea; no apto para servir varios usuarios en paralelo sin cambiar el preset.
- Maximo de 4.096 tokens de salida por peticion, lo que limita generaciones largas.
- Tool calling y modo de razonamiento sin determinar; no asumir su disponibilidad en produccion.
- Rendimiento inferior a llama.cpp a contextos largos: -11 % en decode a 32k y empate tecnico en prefill a 32k (+1 %, dentro del ruido de ±3 %).
- Hardware restringido a AMD con ROCm/hrx-system; sin soporte documentado para NVIDIA ni para GPUs discretas consumer.
- Datos del modelo base ausentes: no hay informacion sobre dataset, sesgos, idiomas soportados ni riesgo de alucinacion documentado.
- Tamano de repo reportado como 0,0 GB, incoherente con un GGUF Q4_K_M de 35B; conviene verificar el contenido real antes de desplegar.
- Licencia MIT: permite uso comercial, pero el aviso de runtime en borrador y la ausencia de validacion de correccion son riesgos operativos, no de licencia.
- El identificador del modelo y la referencia a "Strix Halo" no deben confundirse con la plataforma de grabacion de video Loom; los resultados de busqueda web sobre Loom (loom.com, loom.fr) no son relevantes para este paquete.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (cliente de despliegue): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50220265547
