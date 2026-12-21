# loom-draft/HauhauCS-Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF cuantizado Q4_K_M de `HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive`. El modelo subyacente es un Qwen3.5 de 35.000 millones de parámetros totales con arquitectura MoE (aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B), afinado por HauhauCS para eliminar los filtros de rechazo de la version original.

La relevancia de este artefacto es de infraestructura, no de modelado: demuestra la portabilidad de un GGUF a un runtime alternativo (Loom, sobre ROCm/hrx-system) orientado a GPUs AMD Strix Halo, con mediciones declaradas de rendimiento frente a llama.cpp ROCm. El paquete esta marcado como borrador de runtime: requiere una revision concreta de `loom-port` (`85a695125d`) y no es servible con hrx-loom 0.3.0 ni con Lemonade en su version publicada.

El modelo base es de tipo texto (la model card indica que el modelo original soporta imagen, pero Loom no), con ventana de contexto configurada en 40.960 tokens por peticion, concurrencia de 1 peticion y un maximo de 4.096 tokens de salida en el preset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen3.5, segun nomenclatura del modelo base); detalles de capas y atencion no disponibles |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun sufijo A3B del nombre; no confirmado en la informacion) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) generado desde GGUF Q4_K_M |
| Tamano del repo | 0,1 GB |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Backend | ROCm/hrx-system + loom-serve (build especifico de loom-port) |
| Hardware objetivo | AMD Strix Halo (APU con memoria unificada) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 en configuracion Mixture-of-Experts sparse: 35B parametros totales con aproximadamente 3B activos por token, lo que permite inferencia con coste computacional cercano a un modelo denso de 3B manteniendo la capacidad de representacion de un 35B. No se dispone de informacion sobre numero de capas, dimension de atencion, ratio de expertos, tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en esta ficha.

El afinado de HauhauCS se describe como "Uncensored" y "Aggressive", lo que indica una modificacion del comportamiento de rechazo del modelo original, sin que se detallen la metodologia, los datos de ajuste ni las metricas de evaluacion. El paquete Loom no modifica los pesos: es una traduccion del GGUF a programas `.loom` generados por `loom-port` (sin LLM en el bucle) y compilados contra una revision concreta de `hrx-system`. No hay innovaciones de decodificacion especulativa activas: la model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa figura como no aplicable.

## Capacidades

- Generacion de texto en un unico turno o en conversacion, mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: la model card reporta mediciones de prefill hasta 32k tokens de documento.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Razonamiento multi-paso y comportamiento de agente: no confirmado.
- Entrada de imagen: no soportada por Loom (el modelo original si la soporta, segun la model card).
- Entrada/salida de audio: no aplicable.
- Multilingue: no disponible (idiomas no declarados en el repositorio).
- Muestreo: estado "no determinado".

## Casos de uso

- Despliegue de inferencia local en equipos con APU AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre ROCm/hrx-system con memoria unificada, aprovechando el formato `.loom` y el preset incluido; es el escenario principal para el que se publico este repositorio.
- Evaluacion comparativa de runtimes en hardware AMD: permite reproducir el benchmark declarado (decode y prefill frente a llama.cpp ROCm `b1412`) con el mismo GGUF y los mismos prompts, util para equipos que deciden entre motor de inferencia en GPUs AMD.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion y prefill medido hasta 32k (1.204 tok/s a 32k en la medicion declarada), es adecuado para resumir, extraer informacion o responder preguntas sobre documentos extensos en una unica pasada.
- Generacion de texto interactiva de baja latencia en un solo usuario: con decodificacion reportada de 75-77 tok/s en Strix Halo a 85 W, encaja en asistentes personales o herramientas de escritorio con un unico flujo concurrente.
- Experimentacion con modelos afinados sin censura: el checkpoint base (HauhauCS Uncensored Aggressive) esta orientado a escenarios donde se requiere ausencia de rechazos; el paquete Loom permite ejecutarlo sin depender de llama.cpp.
- Banco de pruebas de portabilidad GGUF a Loom: util para desarrolladores que quieran validar el generador `loom-port` sobre un modelo MoE de 35B y comparar correccion frente a la referencia de llama.cpp (las puertas de correccion figuran sin evidencia en la model card, por lo que sirve como caso de prueba pendiente de validar).

## Benchmarks y rendimiento

Mediciones declaradas en la model card, en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner y mismos prompts. Medianas de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 77,5 | +7 % |
| Decode, contexto 2k | 75,4 | +7 % |
| Decode, contexto 32k | no medido | no medido |
| Prefill, documento 1k | 1.470,5 | +9 % |
| Prefill, documento 2k | 1.656,1 | +16 % |
| Prefill, documento 8k | 1.678,2 | +14 % |
| Prefill, documento 16k | 1.461,3 | +8 % |
| Prefill, documento 32k | 1.204,2 | +2 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia declarada: sin barrido de ajuste en ninguno de los dos motores; Loom con espera activa (`completion_spin_ns=4294967295`) y pool fijo; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %; ruido de misma ejecucion estimado en +-3 %. Medicion del 20-12-2026 en runner X2-LA05-S01-D04. No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: AMD Strix Halo (APU con memoria unificada), ejecutado en runners AMD DevLab Dispatch a 85 W.
- VRAM estimada: no disponible de forma explicita; el paquete completo ocupa 0,1 GB porque solo contiene los programas `.loom` y el `model.json`, pero la ejecucion requiere cargar el GGUF Q4_K_M de 35B (el modelo base se distribuye aparte). El peso en Q4_K_M de un MoE de 35B suele situarse en torno a 20 GB, aunque este dato no figura en la informacion proporcionada.
- GPU recomendadas: Strix Halo es el unico hardware con mediciones; no hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el runtime depende de ROCm/hrx-system y del backend AMD.
- Opciones de despliegue: `loom-serve` compilado desde `loom-port` en la revision `85a695125d` (obligatorio, ya que hrx-loom 0.3.0 y Lemonade no pueden servir estos programas); `loom-fetch` para descargar el paquete desde Hugging Face; `lemonade pull` solo funcionara cuando una version de hrx-loom incluya esa revision.
- Latencia y throughput: 77,5 tok/s de decode en prompt corto y 1.470-1.678 tok/s de prefill en documentos de 1k a 8k, segun las mediciones declaradas.
- Concurrencia: 1 peticion concurrente en el preset; el benchmark de 4 flujos no tiene valor medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen3.5-35B-A3B Uncensored, Loom Q4_K_M) | 35B totales / ~3B activos | 40.960 tokens (preset) | MIT | Hugging Face (156 descargas) | Requiere build especifico de loom-port; solo AMD Strix Halo medido |
| HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive (GGUF) | 35B totales / ~3B activos | no disponible | MIT | Hugging Face | Checkpoint base; ejecutable con llama.cpp ROCm/Vulkan |
| Qwen3.5-35B-A3B original | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Version sin ajuste "uncensored"; no referenciada en la informacion |

No se dispone de datos de rendimiento de calidad para establecer comparativas mas alla del benchmark de inferencia frente a llama.cpp incluido en la model card.

## Limitaciones y advertencias

- Estado de borrador: los programas `.loom` provienen de una revision concreta de `loom-port` (`85a695125d`) y no son servibles con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde esa revision.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden` y `compare` figuran como "sin evidencia", por lo que no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- Modelo afinado "uncensored": el ajuste de HauhauCS elimina o reduce los rechazos, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o danino; no se documenta la metodologia de ajuste ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks de calidad ni evaluaciones de fidelidad en la informacion disponible.
- Capacidades no determinadas: tool calling, razonamiento/thinking y muestreo figuran como "no determinado"; no deben asumirse en produccion.
- Sin vision en Loom: aunque el modelo original acepta imagenes, el runtime Loom no las soporta.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens en el preset, lo que restringe escenarios de servidor multiusuario.
- Idiomas no declarados: no se puede confirmar el soporte multilingue del checkpoint.
- Licencia MIT declarada en el repositorio, pero la licencia del modelo base y del afinado de HauhauCS no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Mediciones de rendimiento limitadas a un unico tipo de hardware (Strix Halo a 85 W) y con ruido de +-3 %; no hay datos para GPUs discretas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Revision concreta de loom-port usada: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch run 50562000952): https://github.com/loom-fun/loom-port/actions/runs/50562000952
