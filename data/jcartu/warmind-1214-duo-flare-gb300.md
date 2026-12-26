# jcartu/WARMIND-1214-DUO-FLARE-gb300

## Resumen

WARMIND-1214 DUO FLARE gb300 es un paquete de pesos cuantizados y con circuitos de steering compilados sobre el modelo base DeepSeek-V4.1-Flash-1214 (MIT), publicado por el usuario jcartu bajo la marca "Black Armory". No es un modelo entrenado desde cero: su valor reside en una configuración optimizada para un único chip NVIDIA GB300 (arquitectura SM103, Blackwell Ultra), con las 543B parámetros del modelo nativo cargadas en 238,10 GiB de HBM3e más 188,8 GiB de tablas Engram en la RAM Grace Neoverse-V2, sin offload a disco ni a PCIe.

El paquete añade tres capas de control sobre los pesos originales: un interruptor de steering por petición (`steering_scale`) que permite alternar entre comportamiento stock y modo WARMIND sin recargar el modelo, circuitos opcionales de guardrail en la última capa del decodificador (`atlas_stir_scale` y `atlas_stir_tool`) y una configuración de inferencia con caché KV de 13.107.200 tokens, concurrencia de 32 sesiones, decodificación especulativa MTP=7 y visión nativa con concurrencia de imagen 4.

Su relevancia es acotada pero específica: demuestra que un modelo de 543B en precisión sin pérdida puede servirse en una sola estación de trabajo GB300 con latencias de escritorio (283-294 tok/s en decodificación de usuario único, 1.671,9 tok/s agregados a 16 usuarios concurrentes con contexto de 128K). El repositorio ocupa 605 GB y no registra descargas en el momento de redactar esta ficha, por lo que debe tratarse como una publicación experimental de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeepSeek-V4.1-Flash-1214 (transformer con tablas Engram; detalles internos no disponibles) |
| Parámetros totales | 543B (según la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | 13.107.200 tokens de caché KV (contexto máximo por petición no disponible) |
| Tipos de cuantización | 8-bit, MXFP4 (etiquetas del repo); la model card afirma pesos "100 % lossless" |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, formato nativo Flare v0.7.8+ |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 y jcartu/WARMIND-1214-DUO-FLARE-gb202 |
| Librería de inferencia | flare |
| Pipeline | image-text-to-text (visión nativa) |
| Hardware objetivo | NVIDIA GB300 / SM103, 256 GB HBM3e + RAM Grace, tp=1 |
| Tamaño del repositorio | 605,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, publicado por DeepSeek AI bajo licencia MIT. WARMIND-1214 DUO no documenta entrenamiento adicional: la model card describe los pesos como "100 % lossless native DeepSeek-V4.1-Flash-1214 weights", es decir, sin modificaciones de peso, con el comportamiento alterado únicamente mediante circuitos de steering aplicados en tiempo de inferencia.

La contribución técnica del paquete se concentra en tres mecanismos. Primero, un steering consciente de contexto con interruptor por petición (`steering_scale`), que evalúa si el modelo está a punto de rechazar una petición antes de intervenir y que, según el autor, deja las respuestas cotidianas con 0,0 de deriva en logprob cuando está en 0,0. Segundo, tres circuitos opt-in compilados en la capa final del decodificador detrás de un kernel GPU de salida temprana (`atlas_stir_scale` + `atlas_stir_tool`), con los modos 1 (verificación de símbolos de código), 2 (ruptura de bucles repetitivos de depuración) y 3 (rechazo de premisas falsas). Tercero, un diseño de despliegue personalizado para SM103: kernel de decodificación persistente, muestreo especulativo paralelo de vocabulario, MTP=7 y aislamiento de caché de prefijos por parámetro para que las sesiones stock y las sesiones con steering no se contaminen.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El autor indica que el kit fue compilado y verificado sobre silicio GB300 real por Eduardo (ebfio), con paridad de 0,0 ULP frente a los pesos stock, y que los tres sidecars compilados coinciden bit a bit con la release SM120 del mismo autor.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de DeepSeek-V4.1-Flash-1214.
- Visión nativa image-text-to-text con concurrencia de imagen configurada en 4.
- Decodificación especulativa MTP=7 para acelerar la generación.
- Steering por petición: alternancia entre comportamiento stock y modo WARMIND-1214 v3.5 mediante `steering_scale` (0.0 / 1.0), configurable por API o como valor por defecto del servidor con `--core-parameter steering_scale=1.0`.
- Guardrails opcionales por turno con `atlas_stir_tool`: verificación de símbolos de código (1), ruptura de bucles de depuración (2) y contestación a premisas falsas (3).
- Aislamiento de caché de prefijos por parámetro entre sesiones con y sin steering.
- Servicio concurrente de hasta 32 sesiones sobre una sola copia del modelo.
- Soporte de tool calling / function calling y modo agente: no disponible explícitamente en la documentación, aunque la model card menciona agentes de código autónomos como caso de uso.
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio dual stock/steered en un solo chip: un único servidor GB300 puede atender en paralelo hasta 32 sesiones, unas con DeepSeek-V4.1-Flash-1214 sin modificar y otras con el modo WARMIND activado por petición, sin cargar una segunda copia del modelo. Es el caso de uso principal declarado por el autor.
- Agentes de código autónomos de larga duración: con 13,11M de tokens de caché KV y MTP=7, el modelo puede mantener ejecuciones largas de agente; los circuitos `atlas_stir_tool=1` y `2` permiten solicitar una corrección puntual solo en el turno en que el agente entra en bucle o pone en duda un símbolo de API real, sin afectar los turnos normales.
- Atención a clientes o asistencia técnica con contexto extenso: la ventana de 13.107.200 tokens de caché KV, combinada con concurrencia de 32, permite mantener historiales multi-turno muy largos para varios usuarios simultáneos en una sola máquina.
- Procesamiento de documentos con visión: el pipeline image-text-to-text con concurrencia de imagen 4 permite extraer información de capturas, diagramas o páginas escaneadas integradas en flujos textuales.
- Sustitución de un rack multi-GPU: para equipos que ya disponen de una estación GB300, el paquete permite ejecutar el modelo completo (238,10 GiB en HBM3e más 188,8 GiB de tablas Engram en RAM Grace) sin offload y con arranque en 24,6 segundos.
- Investigación sobre steering en tiempo de inferencia: los interruptores `steering_scale`, `atlas_stir_scale` y `atlas_stir_tool`, junto con la afirmación de 0,0 de deriva en logprob en modo inactivo, convierten al paquete en un banco de pruebas para estudiar intervenciones sobre modelos sin reentrenamiento.
- Procesamiento por lotes de prompts de 128K: con 74.490 tok/s de prefill en prompts de 128K (1,76 s por prompt), resulta viable el análisis masivo de documentos largos en un único nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica telemetría propia del suite `lil-bench 1.7.1` ejecutado sobre GB300 real:

| Métrica | Valor |
|---|---|
| Tiempo de arranque | 24,6 s |
| Prefill de prompt de 128K | 1,76 s (74.490 tok/s) |
| Decodificación, usuario único | 283-294 tok/s |
| Throughput agregado, 16 usuarios a 128K | 1.671,9 tok/s (104,5 tok/s por usuario) |
| Concurrencia máxima | 32 sesiones |
| Caché KV | 13.107.200 tokens (11,0 GiB HBM3e) |
| Temperatura media | 55,2 °C |
| Errores o replays PCIe | ninguno reportado |

No hay comparación directa con otros modelos en la información proporcionada.

## Requisitos de hardware

- GPU objetivo: NVIDIA GB300 (SM103, Blackwell Ultra), con 256 GB de HBM3e y RAM Grace Neoverse-V2 asociada. El paquete está compilado específicamente para esta plataforma.
- Consumo de memoria: 238,10 GiB de HBM3e para los pesos y 188,8 GiB de tablas Engram en RAM Grace; 11,0 GiB adicionales de HBM3e para la caché KV.
- Configuración de tensor parallelism: tp=1 (un solo chip), con sidecar `gb300-tp1`.
- No cabe en GPU de consumo: el requisito de 238,10 GiB en HBM3e excede con holgura la VRAM de cualquier RTX 4090 (24 GB), RTX 5090 (32 GB), A100 (80 GB) o H100 (80 GB).
- Opciones de despliegue: `flare run` (librería Flare v0.7.8+), con flags documentados como `--core-parameter steering_scale=1.0` y `--image-concurrency 4`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de la sección de benchmarks y rendimiento.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría. Cualitativamente:

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214 DUO FLARE gb300 | 543B | 13,11M de tokens de caché KV | MIT | GB300 / SM103 único | 0 descargas, 1 like |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible en esta ficha | no disponible | MIT | no disponible | modelo base público |
| jcartu/WARMIND-1214-DUO-FLARE-gb202 | no disponible | no disponible | MIT | variante SM120 del mismo autor | publicación del mismo autor |

Cualquier comparación de rendimiento con otros modelos de DeepSeek o de terceros requeriría datos que no aparecen en la información disponible.

## Limitaciones y advertencias

- Dependencia de hardware muy específica: el paquete está compilado para SM103 (GB300) con tp=1. Un despliegue fuera de esa plataforma requeriría los sidecars SM120 u otra build, y el autor menciona que hubo que corregir dos problemas de bring-up de SM103 río arriba.
- Tamaño del repositorio: 605 GB, lo que implica un coste de almacenamiento y transferencia considerable antes de poder ejecutar el modelo.
- Validación limitada por la comunidad: 0 descargas y 1 like en el momento de redactar esta ficha. Las afirmaciones de "100 % lossless", "0,0 ULP" y 0,0 de deriva en logprob provienen exclusivamente del autor y de un colaborador y no están verificadas de forma independiente.
- Riesgo de alucinación: no disponible. No hay evaluación publicada de sesgos ni de tasas de alucinación.
- Cobertura idiomática: no disponible. La licencia MIT no impone restricciones adicionales, pero el cambio de comportamiento introducido por los circuitos de steering no está evaluado fuera de los escenarios que describe el autor.
- Los circuitos de steering, por diseño, alteran el comportamiento del modelo en función de la petición. Aunque el autor afirma que en modo inactivo la deriva es nula, en producción conviene validar el comportamiento con y sin steering sobre el dominio concreto de la aplicación.
- Etiquetas think: no mencionadas en la información disponible.
- No se documenta soporte de motores de inferencia estándar (vLLM, TGI, llama.cpp); la integración queda atada a la librería Flare.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb300
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante SM120 del mismo autor: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Paper, blog, demos y repositorios adicionales: no disponibles en la información proporcionada.
