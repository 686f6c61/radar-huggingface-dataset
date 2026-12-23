# jcartu/WARMIND-1214-DUO-FLARE-gb300

## Resumen

WARMIND-1214 DUO FLARE gb300 es un paquete de despliegue y ajuste (no un modelo entrenado desde cero) publicado por el usuario jcartu sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, de licencia MIT. Se distribuye como un "core" para la librería Flare (versión 0.7.8+) con pesos en safetensors de precisión nativa sin pérdida ("lossless") y una capa de control por petición denominada *steering*, pensada para ejecutarse en una única GPU NVIDIA GB300 (arquitectura SM103, Blackwell Ultra) con 256 GB de HBM3e más memoria Grace.

El paquete añade tres mecanismos: un interruptor de steering por petición (`steering_scale`), circuitos opcionales de "guardrails" de precisión (`atlas_stir_scale` y `atlas_stir_tool`) y una configuración de un solo chip que mantiene el modelo completo de 543B parámetros en HBM3e con tablas Engram en RAM Grace, caché KV de 13,1 M de tokens, concurrencia C=32, decodificación especulativa MTP=7 y visión nativa con concurrencia de imagen 4.

Su relevancia es acotada pero específica: propone ejecutar un modelo de 543B en un solo nodo de escritorio GB300 con latencias declaradas de 283-294 tok/s en decodificación monousuario y 1.671,9 tok/s agregados con 16 usuarios a 128K de contexto. La información disponible proviene íntegramente de la model card del autor; no hay resultados de benchmarks independientes ni verificación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de DeepSeek (modelo base DeepSeek-V4.1-Flash-1214), con tablas Engram y decodificacion especulativa MTP; detalles internos no disponibles |
| Parametros totales | 543B (segun la model card del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | Cache KV de 13.107.200 tokens en 11,0 GiB de HBM3e; ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | 8-bit (etiqueta del repo); pesos nativos "lossless" sin cuantizar segun el autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 605,0 GB) |
| Libreria / runtime | flare (v0.7.8+) |
| Pipeline | image-text-to-text (vision nativa) |
| Hardware objetivo | NVIDIA GB300, SM103, 256 GB HBM3e + Grace RAM |
| Tamano del repo | 605,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, publicado por DeepSeek AI bajo licencia MIT. La model card no detalla la arquitectura interna (número de capas, atención, composición del dataset, tokens de entrenamiento ni si hubo RLHF o DPO), por lo que esos datos deben considerarse no disponibles en esta ficha. Lo que sí se describe es la arquitectura de despliegue: el paquete carga los 543B de parámetros nativos en 238,10 GiB de HBM3e y coloca 188,8 GiB de tablas Engram en la RAM Grace Neoverse-V2 del GB300, con 11,0 GiB reservados a caché KV.

Las innovaciones declaradas son de inferencia y control, no de entrenamiento. Por un lado, el steering por petición (`steering_scale`) actúa solo cuando el modelo está a punto de rechazar una petición, guiando expertos especialistas concretos y manteniendo sesiones con y sin steering separadas en caché; con `steering_scale = 0.0` el autor afirma un drift de logprob de 0.0 respecto al modelo stock. Por otro, los circuitos `atlas_stir_scale` y `atlas_stir_tool` se compilan en la última capa del decodificador detrás de un kernel de salida temprana que permanece inactivo (0.0 de drift) salvo que se invoque, con tres modos: verificar símbolos de código (1), romper bucles de depuración repetitivos (2) y rebatir premisas falsas (3). El paquete también incluye decodificación especulativa MTP=7, concurrencia C=32 y visión nativa con `--image-concurrency 4`.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base DeepSeek-V4.1-Flash-1214 (capacidades concretas del base no detalladas en la información disponible).
- Visión nativa: pipeline image-text-to-text con concurrencia de imagen 4.
- Steering por petición: activación y desactivación de la capa WARMIND v3.5 mediante `steering_scale` (0.0 stock, 1.0 completo), configurable por API o como valor por defecto del servidor con `--core-parameter steering_scale=1.0`.
- Guardrails de precisión bajo demanda con `atlas_stir_tool` en tres modos (verificación de símbolos, ruptura de bucles, contestación de premisas falsas).
- Aislamiento de caché de prefijos entre sesiones stock y sesiones con steering.
- Decodificación especulativa MTP=7 para acelerar la generación.
- Concurrencia de hasta 32 sesiones simultáneas en un solo chip.
- Soporte de tool calling y agentes: no se menciona explícitamente en la información disponible; la model card habla de "coding and research agents" como caso de uso, sin detallar el mecanismo.

## Casos de uso

- Servidor único para agentes de código y análisis: un solo GB300 puede atender hasta 32 sesiones concurrentes combinando respuestas stock y respuestas con steering, sin cargar una segunda copia del modelo. Es adecuado porque el aislamiento de caché evita que las sesiones se contaminen entre sí.
- Atención a agentes autónomos de larga duración: los modos `atlas_stir_tool = 2` (romper bucles de depuración) y `atlas_stir_tool = 3` (rebatir premisas falsas) permiten una corrección puntual en el turno exacto en que el agente entra en bucle, sin afectar al resto de turnos.
- Verificación de símbolos en pipelines de código: `atlas_stir_tool = 1` fuerza una doble comprobación de símbolos exactos cuando el agente va a invocar una API real, reduciendo errores de firma o nombre.
- Procesamiento de documentos con imagen: la visión nativa con concurrencia de imagen 4 permite extraer información de capturas, diagramas o páginas escaneadas dentro del mismo flujo de texto.
- Evaluación comparativa stock frente a ajustado: al poder alternar `steering_scale` por petición con drift declarado de 0.0 en modo stock, el mismo servidor sirve para medir el efecto del steering sin cambiar de despliegue.
- Despliegue en un único nodo de escritorio: el autor plantea sustituir un rack multi-GPU por una estación GB300 con contexto de 13,1 M de tokens y visión nativa, con arranque declarado de 24,6 s y 283-294 tok/s en decodificación monousuario.
- Cargas de alta concurrencia con contexto largo: con 16 usuarios a 128K de contexto el autor declara 1.671,9 tok/s agregados (104,5 tok/s por usuario), lo que encaja en escenarios de chat o análisis documental intensivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la ejecución de una suite propia denominada "lil-bench 1.7.1" sobre silicio GB300, pero no incluye cifras de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Los únicos datos numéricos son de rendimiento de inferencia declarados por el autor:

| Metrica | Valor declarado |
|---|---|
| Tiempo de arranque | 24,6 s |
| Prompt de 128K | 1,76 s (74.490 tok/s) |
| Decodificacion monousuario | 283-294 tok/s |
| 16 usuarios concurrentes a 128K | 1.671,9 tok/s agregados (104,5 tok/s por usuario) |
| Temperatura media | 55,2 C |
| Concurrencia maxima | 32 sesiones |
| Cache KV | 13.107.200 tokens (11,0 GiB HBM3e) |
| Drift de logprob en modo stock | 0.0 |

Estos valores proceden exclusivamente de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: 238,10 GiB en HBM3e para los pesos nativos de 543B, más 11,0 GiB de caché KV; 188,8 GiB adicionales de tablas Engram en RAM Grace Neoverse-V2. El repositorio ocupa 605,0 GB en disco.
- GPU recomendada: NVIDIA GB300 (SM103, Blackwell Ultra) con 256 GB de HBM3e y CPU Grace; es el único hardware validado según la model card.
- Cabe en GPU de consumo: no. El modelo no está pensado para RTX 4090 ni similares; no se documentan variantes cuantizadas para consumer.
- Opciones de despliegue: runtime Flare v0.7.8+ con configuración `gb300-tp1`, `--core-parameter steering_scale=1.0` y `--image-concurrency 4`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; 283-294 tok/s monousuario y 1.671,9 tok/s con 16 usuarios a 128K, según el autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría ni datos de modelos alternativos. El único punto de referencia es el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, del que esta ficha no tiene especificaciones propias más allá de lo heredado.

## Limitaciones y advertencias

- La mayor parte de las cifras (543B de parámetros, 13,11 M de tokens de KV, 283-294 tok/s, 1.671,9 tok/s agregados, 24,6 s de arranque, 55,2 C) proceden de la model card del autor y no cuentan con verificación independiente.
- El modelo solo está validado en NVIDIA GB300 (SM103); no hay información sobre funcionamiento en otras GPU ni sobre planes de portabilidad.
- No se detallan los idiomas soportados ni la longitud de contexto nativa del modelo base; la cifra de 13,11 M corresponde a la caché KV configurada, no a la ventana de contexto nominal.
- No hay datos de sesgos, tasas de alucinación ni evaluaciones de seguridad.
- La licencia MIT del paquete y del modelo base permite uso comercial, pero conviene revisar los términos de Flare v0.7.8+ y de los componentes de terceros mencionados en los créditos.
- Los mecanismos de steering modifican el comportamiento del modelo en tiempo de inferencia; aunque el autor declara 0.0 de drift en modo stock, su efecto en producción no está auditado externamente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción prácticamente nula y ausencia de validación comunitaria.
- El tamaño del repositorio (605,0 GB) y los requisitos de memoria (más de 238 GiB de HBM3e y 188,8 GiB de RAM Grace) hacen inviable su uso fuera de hardware GB300.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb300
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base secundario (referenciado en la model card): https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
