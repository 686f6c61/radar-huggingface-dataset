# migtissera/Tess-4.5-Qwen4-35B-A3B-GGUF

## Resumen

Tess-4.5-Qwen4-35B-A3B-GGUF es el repositorio de cuantizaciones GGUF para `llama.cpp` del modelo Tess-4.5-Qwen4-35B-A3B, desarrollado por migtissera (Continuity Research) y publicado en diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) de 35B parámetros totales con aproximadamente 3B parámetros activos por token, afinado sobre la base Qwen4-35B-A3B y orientado a uso agéntico, generación de código, razonamiento con modo thinking y tool calling. El repositorio incluye además un proyector de visión BF16, por lo que el pipeline declarado es image-text-to-text.

La particularidad de esta distribución es que la tabla de embeddings n-gram de capa 2 (PLE) de 20B parámetros se separa en un shard GGUF propio de 21,8 GB que `llama.cpp` mapea de forma perezosa con `--ple -lzm auto`, sin coste de VRAM. De este modo, solo el backbone MoE de 35B (21,4 GB en `Q4_K_M`) debe residir en memoria de GPU o unificada, lo que permite ejecutar el modelo en equipos de consumo y en Macs con memoria unificada.

El autor reporta 128/150 en Pass@1 y 135/150 en Pass@3 sobre BenchLocal (+3,3 puntos sobre la base Qwen4-35B-A3B), un 30% menos de tokens de salida que la base y velocidades de 97–119 tok/s en Apple M4 Max con decodificación especulativa MTP. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con estados recurrentes Gated DeltaNet y capa de embeddings n-gram (PLE) de 20B |
| Parametros totales | 35B en el backbone (20.480.458.752 pesos en metadatos del Hub) mas tabla PLE de 20B en shard separado |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4_K_M (21,4 GB), Q6_K (28,8 GB), Q8_0 (37,3 GB); PLE en Q8_0 (21,8 GB); proyector vision BF16; cabezas MTP en Q8_0 y BF16 |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo base en BF16 |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parámetros totales con ~3B activos por token, afinado sobre Qwen4-35B-A3B. Incorpora dos elementos técnicos destacables: por un lado, estados recurrentes Gated DeltaNet, que impiden compartir cachés de prompt entre slots (de ahí la recomendación de `-np 1` para bucles agénticos de un solo usuario); por otro, una tabla de embeddings n-gram de 20B parámetros (PLE) en capa 2, separada en un shard GGUF compartido que `llama.cpp` carga bajo demanda mediante mapeo perezoso. Esta separación no impone coste de VRAM y permite reutilizar el shard entre todas las cuantizaciones del backbone.

El repositorio incluye cabezas de borrador MTP (multi-token prediction) para decodificación especulativa, con tasas de aceptación reportadas de 66–81% según la carga. El autor reporta datos agregados de entrenamiento (tokens totales, composición del dataset, uso de RLHF o DPO) no disponibles en la información proporcionada; para detalles completos de entrenamiento remite a la model card BF16. Sí se menciona que, frente a la base, Tess reduce un 30% los tokens de salida totales en las 150 escenarios de BenchLocal (34% más rápido).

## Capacidades

- Generación de texto y razonamiento en modo thinking, con control de esfuerzo (`--reasoning-effort high` / `xhigh`) y preservación de razonamiento entre turnos (`--reasoning-preserve`).
- Generación de código en contexto de asistente de terminal: en el repositorio se documenta un caso de tarea de programación con `Bash` aprobado 4/4 en la sonda de comportamiento.
- Tool calling y function calling: el modelo lee las definiciones de herramientas del system prompt y las usa; sin herramientas declaradas responde en texto plano (4/4 en la prueba de no-tool).
- Comportamiento agéntico multi-paso: las pruebas se ejecutan con un bucle de 54 herramientas a 37,5K tokens de contexto.
- Capacidad de imagen a texto: incluida vía proyector de visión BF16 opcional (`mmproj`) de 903 MB.
- Decodificación especulativa MTP con tasas de aceptación documentadas.
- Multilingüismo: limitado al inglés según los metadatos.

## Casos de uso

- Asistente de codificación en terminal: con el modo thinking activado y las definiciones reales de herramientas cargadas en el system prompt, Tess puede ejecutar comandos, interpretar la salida y encadenar pasos dentro de un bucle agéntico; la recomendación `-np 1` mantiene calientes en caché el system prompt y las herramientas entre turnos (32 ms de evaluación de prompt a 37,5K).
- Revisión y refactorización de código en CI: su licencia Apache 2.0 permite integrarlo en pipelines; las cuantizaciones Q4_K_M caben en GPUs de 24–32 GB y permiten ejecutar chequeos automatizados de generación de parches o tests.
- Agentes de operaciones en sandbox: con las 54 herramientas de la sonda de comportamiento y un sistema de permisos, encaja en tareas de administración asistida siempre que se ejecute dentro de contenedor o sandbox y con confirmación de acciones destructivas.
- Razón competitiva con modo thinking: `--reasoning-effort xhigh` está pensado para tareas más difíciles; el autor documenta que el modelo resuelve 128/150 escenarios BenchLocal en Pass@1 y 135/150 en Pass@3.
- Análisis de imágenes técnicas: la inclusión del proyector BF16 permite enviar capturas o diagramas junto con consultas de código o de razonamiento con el mismo modelo.
- Despliegue local en Mac: con el shard PLE mapeado perezosamente, la versión Q4_K_M se ejecuta en equipos con 32–64 GB de memoria unificada a 97–119 tok/s en Apple M4 Max a 37,5K de contexto.
- Evaluación de agentes en investigación: el repositorio expone `llama-server` con el pipeline `image-text-to-text`, suficiente para montar pruebas reproducibles de tool calling, fugas de etiquetas think y consumo de tokens.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| BenchLocal Pass@1 | 128/150 (base Qwen4-35B-A3B: +3,3 puntos) | `benchlocal-cli v0.11.0`, 8 packs, 150 escenarios |
| BenchLocal Pass@3 | 135/150 | mismo marco |
| Reducción de tokens de salida | −30% respecto a la base | todas las 150 escenarios (34% más rápido) |
| Decode, código con prompt corto | 110,3 tok/s | Apple M4 Max, Q4_K_M + PLE Q8_0 perezoso + mmproj BF16 + MTP Q8_0 |
| Decode, bucle de 54 herramientas, 37,5K de contexto | 97,0–118,9 tok/s | mismas condiciones, `-np 1`, thinking on, effort high |
| Aceptación MTP | 65,6% (código) / 79,0–80,7% (agéntico) | 2,97 tokens/step en código; 3,37–3,42 en agéntico |
| Sonda de comportamiento con 54 herramientas | 4/4 saludo en texto, 4/4 sin herramienta, 4/4 tarea de código (`Bash`), 0 fugas de etiquetas think | n=4, effort high |
| Evaluación de prompt cacheado | 32 ms | 37,5K de contexto |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en `Q4_K_M`: 21,4 GB para el backbone en memoria de GPU o unificada; el shard PLE Q8_0 de 21,8 GB no consume VRAM al mapearse perezosamente.
- `Q6_K`: 28,8 GB de backbone, orientado a máquinas de 48–64 GB o más.
- `Q8_0`: 37,3 GB, orientado a máquinas de 64 GB o más.
- GPUs compatibles: el autor indica la reserva de 24–32 GB o más para Q4_K_M; no se enumeran modelos concretos (A100, H100, RTX 4090) en la información disponible.
- En equipos de consumo: el autor documenta 32–64 GB+ de memoria unificada en Mac y 24–32 GB de VRAM en GPU.
- Despliegue: `llama.cpp`/`llama-server` con soporte Qwen4, `--ple` y `--spec-type draft-mtp`. La model card remite para recetas de vLLM y SGLang a la ficha BF16; el formato GGUF es específico de llama.cpp.
- Opciones para reducir memoria: omitir `-mm` y `-md` ahorra ~2,9 GB; el contexto se puede recortar con `-c` (la ventana nativa es de 1.048.576 tokens).
- Throughput medido: 97–119 tok/s en Apple M4 Max a 37,5K de contexto con decodificación MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-4.5-Qwen4-35B-A3B (este) | 35B MoE (3B activos) + PLE 20B | 1.048.576 | 128/150 BenchLocal Pass@1; 110 tok/s en M4 Max | Apache 2.0 | GGUF en este repo; BF16 en repo base |
| Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | ~124,7/150 BenchLocal Pass@1 (inferido de +3,3 pts) | no disponible | repositorio base |
| Tess-4.5-594B-A17B | 594B MoE (17B activos) | no disponible | no disponible | Apache 2.0 | HF: migtissera/Tess-4.5-594B-A17B |
| Tess-4.5-26B-A3B | 26B MoE (3B activos) | no disponible | no disponible | Apache 2.0 | HF: migtissera/Tess-4.5-26B-A3B |
| Tess-4.5-27B | 27B denso | no disponible | no disponible | Apache 2.0 | HF: migtissera/Tess-4.5-27B |

## Limitaciones y advertencias

- Dependencia del shard PLE: el fichero `ple-Tess-4.5-Qwen4-35B-A3B-Q8_0.gguf` (21,8 GB) es obligatorio; sin él la cuantización del backbone no opera correctamente.
- Requiere una build de `llama.cpp` compatible con Qwen4 y con soporte de `--ple` y `--spec-type draft-mtp`; builds estándar pueden no cargar el modelo.
- Los estados recurrentes Gated DeltaNet impiden compartir caché de prompt entre slots, por lo que la concurrencia multi-slot se degrada; el autor recomienda `-np 1` para bucles de un usuario.
- Idioma: solo inglés según los metadatos; no hay soporte multilingüe documentado.
- Riesgo de alucinación y ejecución de comandos: el propio autor advierte que un agente capaz de ejecutar comandos puede ejecutar el incorrecto y que el modelo no ofrece garantías; recomienda ejecutarlo con permisos, sandbox o contenedor.
- El system prompt debe declarar el directorio de trabajo y las definiciones reales de herramientas; sin ellas el modelo responde solo en texto.
- Benchmarks no convencionales: los resultados publicados proceden de BenchLocal y pruebas propias del autor, no de suites estándar como MMLU o HumanEval, lo que dificulta la comparación externa.
- Sin datos de sesgos ni de composición del dataset de entrenamiento en la información disponible.
- Licencia Apache 2.0 sin restricciones comerciales documentadas, pero sin garantía de idoneidad para producción.

## Enlaces

- Hugging Face (este repo GGUF): https://huggingface.co/migtissera/Tess-4.5-Qwen4-35B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/migtissera/Tess-4.5-Qwen4-35B-A3B
- Variante 594B-A17B: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
- Variante 26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Variante 27B: https://huggingface.co/migtissera/Tess-4.5-27B
- Página del modelo en Continuity Research: https://continuityresearch.ai/tess-4-5/
- Perfil del autor en X: https://x.com/migtissera
