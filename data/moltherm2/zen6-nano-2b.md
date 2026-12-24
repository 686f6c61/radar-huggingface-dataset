# moltherm2/zen6-nano-2b

## Resumen

Zen 6 Nano (2B) es un modelo de lenguaje multimodal y agentico de pesos abiertos publicado por Hanzo AI y Zen LM en colaboracion con Zoo Labs Foundation, distribuido bajo licencia Apache 2.0. Se trata de un modelo de 1.881.825.088 parametros (tier 2B) cuantizado de forma nativa a 1.58 bits mediante pesos ternarios `{-d, 0, +d}` en espacio Hadamard, lo que reduce el artefacto principal a entre 429 MB y 547 MB en disco segun el formato.

Su propuesta principal es combinar un backbone hibrido de atencion lineal y atencion completa con un proyector de vision, manteniendo capacidad de tool calling multi-paso y ejecucion agentica sobre MCP. Esta disenado para entornos donde el coste por token y la huella de memoria son criticos: CI/CD en CPU sin claves de API, backends de videojuegos y despliegue local en hardware modesto.

La relevancia actual del modelo radica en que demuestra que un tier de 2B puede ejecutarse en formatos por debajo de 2 bits por peso con QAT directo en el espacio de pesos ternario, y aun asi conservar flujos de agente con herramientas, sintesis de respuestas de herramienta y recuperacion de errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: bloques Gated-DeltaNet (atencion lineal) intercalados 3:1 con bloques de atencion completa Grouped-Query, MLP SwiGLU y proyector de vision multimodal |
| Parametros totales | 1.881.825.088 (~1.88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria nativa 1.58-bit en tres formatos: PQ2_0 (2.125 bpw), PTQ1_0 (1.750 bpw), Q2_0 (2.250 bpw); proyector de vision en Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`); artefactos PQ2_0, PTQ1_0, Q2_0 y mmproj |

## Arquitectura y entrenamiento

El backbone es hibrido: tres bloques de Gated-DeltaNet (atencion lineal con estado recurrente) por cada bloque de atencion completa Grouped-Query, con MLPs SwiGLU. A esto se anade un proyector de vision (`mmproj`) que habilita la modalidad image-text-to-text declarada en el pipeline.

La innovacion central es el tratamiento de los pesos. Los pesos lineales y los embeddings de token se almacenan en una base ortonormal de Sylvester-Walsh-Hadamard por bloques, con vectores de signo por canal embebidos en los metadatos KV del GGUF (`prism.hadamard.*`). Esta rotacion elimina los valores atipicos de activacion, de modo que los pesos ternarios agrupados en grupos de 128 (`{-d, 0, +d}`) conservan precision densa. El post-entrenamiento se realiza directamente en ese espacio de pesos ternario mediante Quantization-Aware Training con Straight-Through Estimator y un optimizador hibrido Muon + AdamW. La model card no indica el numero de tokens de entrenamiento ni la composicion del dataset, y tampoco documenta si hubo RLHF o DPO.

Los formatos de produccion son tres: PQ2_0 (tipo GGML 142, 34 bytes por 128 pesos = 2.125 bpw), PTQ1_0 (tipo GGML 143, 28 bytes por 128 pesos = 1.750 bpw, empaquetado base-3 de 5 trits por byte) y Q2_0 (tipo GGML 42, 18 bytes por 64 pesos = 2.250 bpw, banda de compatibilidad grupo 64).

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text mediante el proyector de vision.
- Tool calling y function calling con ejecucion multi-paso: la model card cita etiquetas `tool_call` y `tool_response`, sintesis de respuestas de herramienta, recuperacion de errores y abstencion calibrada de llamadas a herramienta.
- Integracion con Hanzo MCP y herramientas de sistema: `fs`, `exec`, `code`, `git`, `test`, `hanzo` y herramientas de director de motor de juego.
- Razonamiento agentico de varios pasos orientado a tareas de workspace (leer ficheros, ejecutar tests, inspeccionar repositorios).
- Personas de desarrollador personalizadas (por ejemplo NPC de Godot o extractores JSON), respetando la identidad propia del modelo sin sobrecarga de system prompt.
- Decodificacion especulativa en el runtime propietario: MTP, DFlash2, `SA_SPEC` con automata de sufijos y `GuardedDraft`.
- Capacidades multilingues: no disponible.

## Casos de uso

- CI/CD en CPU sin coste por token: cargar `zen6-nano-2b-PTQ1_0.gguf` (429 MB) con `llama-server -ngl 0` en runners de GitHub Actions para ejecutar pruebas de integracion de LLM y de tool calling sin claves de API.
- Agente de repositorio en local: el modelo puede leer `Cargo.toml`, listar ficheros y lanzar tests a traves de las herramientas `fs`, `exec` y `test`, con recuperacion de errores cuando una llamada falla o devuelve un resultado inesperado.
- NPC de videojuego con personaje configurable: la model card menciona explicitamente personas de desarrollador para NPC de Godot; el modelo respeta la persona sin envoltorio de system prompt, lo que reduce el coste de contexto por turno.
- Extraccion estructurada de datos: uso como extractor JSON con esquemas definidos por el desarrollador, aprovechando la abstencion calibrada cuando el campo solicitado no esta presente en la entrada.
- Asistente multimodal de bajo consumo: con el proyector de vision Q8_0 (365 MB) se puede desplegar un asistente image-text-to-text en Apple Silicon via MLX 2-bit o en GPU consumer con el motor Hanzo.
- Backend de herramientas MCP en local: servir el modelo en `http://127.0.0.1:36900/v1` con API compatible con OpenAI y exponer herramientas MCP para automatizacion de tareas de escritorio o de entorno de desarrollo.
- Evaluacion comparativa de cuantizacion ternaria: usar los tres formatos (PQ2_0, PTQ1_0, Q2_0) para medir el compromiso entre velocidad SIMD/CUDA `dp4a`, huella en disco y calidad de salida en un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 429 MB (PTQ1_0) y 547 MB (Q2_0) para los pesos del modelo; anadir 365 MB (mmproj Q8_0) o 671 MB (mmproj BF16) si se usa la modalidad de vision. El repo completo ocupa 2.5 GB.
- GPU recomendadas: no hay una lista publicada. El runtime `hanzo-engine` soporta CUDA, Metal, ROCm, Vulkan y CPU, de modo que el modelo es ejecutable en cualquiera de esas plataformas.
- GPU consumer: si, cabe en cualquier GPU consumer actual por tamano de pesos; la model card no detalla modelos concretos como RTX 4090.
- Opciones de despliegue: `hanzo-engine` (con MTP, DFlash2, `SA_SPEC` y `GuardedDraft`), llama.cpp a partir de la build upstream b11556 para Q2_0, y `mlx-lm` con paquetes 2-bit en Apple Silicon.
- Latencia y throughput: no disponibles. La model card describe PQ2_0 como el formato mas rapido para CPU/GPU con SIMD, `dp4a` en CUDA, ROCm y Metal, pero sin cifras.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de rendimiento que permitan una comparativa cuantitativa con alternativas. A nivel de ficha tecnica, el modelo se posiciona frente a otros tiers de 2B por su cuantizacion ternaria nativa y su soporte agentico:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Zen 6 Nano (2B) | ~1.88B | No disponible | Apache 2.0 | GGUF ternario (1.75-2.25 bpw) |
| Alternativas de 2B en GGUF | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo declara abstencion calibrada de herramientas, pero no hay metricas que la respalden.
- Contexto: la longitud de contexto no esta publicada, lo que impide planificar cargas de trabajo con ventanas largas.
- Idiomas: no se especifica la cobertura linguistica; no asumir soporte multilingue sin verificacion.
- Licencia: Apache 2.0 permite uso comercial, pero el aviso de atribucion exige conservar el `NOTICE` con las atribuciones a Qwen (Alibaba Cloud), Bonsai-2 (Prism ML, Inc.) y DFlash / ProCreations.
- Compatibilidad de formatos: PTQ1_0 y PQ2_0 requieren `hanzo-engine`; solo Q2_0 funciona en llama.cpp upstream (b11556 o superior). Verificar el runtime antes de fijar el artefacto en produccion.
- Madurez del repositorio: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y el repo se creo y actualizo el mismo dia, lo que indica un lanzamiento muy reciente sin validacion comunitaria.
- Inconsistencia en la documentacion: la seccion de formatos de produccion menciona `zen6-nano-9b-PQ2_0.gguf` dentro de la descripcion de PQ2_0, un nombre que no corresponde al tier 2B; conviene verificar el fichero antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/moltherm2/zen6-nano-2b
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
- Zoo Labs Foundation: https://zoolabs.io
- Motor Hanzo: https://github.com/hanzoai/engine
