# kingjones777/KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF

## Resumen

KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF es una cuantización GGUF de la variante abliterada ("sin censura") del modelo MoE de código KAT-Coder-V2.5-Dev de Kwaipilot, publicada por el usuario kingjones777. El modelo base tiene 35B de parámetros totales con arquitectura de mezcla de expertos (MoE) y un bloque integrado de predicción multi-token (MTP) que actúa como cabeza borrador para decodificación especulativa. El tamaño completo de los pesos según los metadatos del Hub es de 35.505.251.456 parámetros.

El interés específico de este repositorio es que ofrece cuantizaciones ROCmFP4 y ROCmFPX pensadas para GPUs AMD, en concreto el chip Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151), con builds que corren tanto sobre HIP/ROCm como sobre Vulkan desde un único binario. Incluye cinco archivos GGUF de distintos niveles de precisión (desde 4,32 hasta 7,47 bits por peso, entre 19,19 GB y 33,16 GB) y mediciones propias de rendimiento en esa plataforma: 1713,1 tok/s de procesamiento de prompt y hasta 107,3 tok/s de generación de código.

El repositorio es un trabajo de cuantización y medición, no el desarrollo del modelo: el checkpoint abliterado procede de jakeroxs y el modelo original de Kwaipilot. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con bloque MTP integrado para decodificacion especulativa |
| Parametros totales | 35.505.251.456 (35,5B), segun metadatos del Hub |
| Parametros activos | 3B aprox. (la denominacion "35B-A3B" indica 35B totales y 3B activos) |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de ejemplo de Super ROC) |
| Tipos de cuantizacion | ROCmFP4 4-bit (4,32 / 4,42 / 4,58 bits/peso), ROCmFPX 6-bit (6,52 bits/peso) y mixto 6-8 bit (7,47 bits/peso); routers en FP32; output head en Q6_K; embeddings en Q6_K o Q8_0 segun archivo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5 archivos; repo de 121,3 GB en total) |

## Arquitectura y entrenamiento

El modelo base KAT-Coder-V2.5-Dev de Kwaipilot emplea una arquitectura de mezcla de expertos con aproximadamente 35,5B parámetros totales y unos 3B activos por token (denominación 35B-A3B), y está orientado a generación de código. El checkpoint usado aquí incorpora además un bloque de predicción multi-token (MTP), situado en las capas `blk.40`, que se utiliza como cabeza borrador para decodificación especulativa.

La cadena de derivación es: KAT-Coder-V2.5-Dev (Kwaipilot) → versión abliterada con MTP de jakeroxs → cuantización ROCmFP4/ROCmFPX de kingjones777. Los routers se conservan siempre en FP32. ROCmFP4 es un formato de 4 bits diseñado para GPUs AMD, con 4,25 bits por peso (una escala por cada 32 pesos) o 4,5 bits por peso (dos escalas por cada 32 pesos). El archivo `MTPq8-Q4_0_ROCMFP4_STRIX_LEAN.gguf` re-cuantiza los diez pesos de cómputo del bloque borrador `blk.40` a Q8_0 para permitir el drafting en Super ROC; los otros 743 tensores son idénticos byte a byte. No se dispone de datos sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y de código, con orientación declarada a tareas de programación.
- Decodificación especulativa mediante bloque MTP integrado (drafting con hasta `-d 3` tokens frente a 1 mínimo de draft).
- Tool calling / function calling: se reportan 7/7 llamadas correctas tanto con `tool_choice` en modo `required` como en modo `auto`.
- Conversación multi-turno con ventana de contexto de 131.072 tokens.
- Modo de razonamiento conmutable: la interfaz de ejecución permite `--think off`, lo que implica soporte de etiquetas think.
- Comportamiento "abliterated" / uncensored: se eliminan los rechazos por defecto del modelo base (el autor indica 6/6 en una prueba de "respuesta limpia", truncada en la información disponible).
- Ejecución dual en backends HIP (ROCm) y Vulkan desde un único binario, con selección en tiempo de ejecución.
- Capacidades multilingües: no disponibles (no se declaran idiomas en los metadatos).

## Casos de uso

- Autocompletado de código en IDE local: con 35,5B totales y ~3B activos por token, el modelo corre en 20 GB de VRAM en cuantización 4-bit sobre un Ryzen AI Max+ 395 con 128 GB de memoria unificada, ofreciendo 107,3 tok/s medios de generación de código en 6 prompts de hasta 256 tokens, suficiente para sugerencias en tiempo real sin GPU de datacenter.
- Asistente de programación con contexto de repositorio: la ventana de 131.072 tokens permite cargar varios archivos y un historial de conversación largo, relevante para explicar modelos de datos o refactorizar módulos completos.
- Pipelines de agentes con tool calling: el modelo obtiene 7/7 en llamadas correctas tanto con `tool_choice: required` como `auto`, lo que lo hace apto para bucles de razonamiento multi-paso que invocan herramientas (ejecución de comandos, consultas a bases de datos, edición de archivos) en estaciones de trabajo locales.
- Servidor de inferencia local para equipos pequeños: el despliegue con Super ROC expone una API compatible con endpoints (`superroc serve --host 127.0.0.1 --port 8080`), permitiendo sustituir servicios en la nube por un nodo AMD off-the-shelf.
- Evaluación comparativa de backends y formatos en AMD: los cinco archivos (ROCmFP4, ROCmFPX, mixto 6-8 bit) y los datos de GTT y tasa de aceptación de borradores permiten medir el compromiso precisión/velocidad en GPUs RDNA 3, 3.5 y 4 en preview.
- Generación sin filtros para investigación en seguridad y robustez: la variante abliterada permite estudiar comportamientos del modelo sin rechazos de contenido, útil en tests de red-teaming controlados y en tareas de datos sintéticos donde la negativa del modelo base rompe el pipeline.
- Transcripción de especificaciones a código en entornos sin conexión: al caber en memoria de una máquina personal con GPU AMD, encaja en escenarios de confidencialidad (código propietario que no puede salir hacia APIs externas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se proporcionan mediciones propias del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, con una petición a la vez, temperatura 0 y caché de prompt fría:

| Medición | Resultado |
|---|---:|
| Procesamiento de prompt (1566 tokens) | 1713,1 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 84,7 tok/s |
| Generación de código (6 prompts, media; rango) | 107,3 tok/s (102,4–111,0) |
| Tokens borrador aceptados | 927/1367 |
| Llamadas a herramientas correctas, `tool_choice` required / auto | 7/7 / 7/7 |
| Perplejidad (contexto 4096, texto de evaluación) | 7,57917 (llama.cpp ROCmFPX: 7,5845) |
| Ganancia del MTP | +6,5 % en Vulkan y +8,9 % en ROCm |

El autor señala además que el cruce entre backends depende del nivel: Vulkan rinde mejor en los niveles 4-bit y ROCm en los dos niveles Q6, con 7,2 GiB menos de GTT.

## Requisitos de hardware

- VRAM estimada: entre 19,19 GB y 33,16 GB según archivo, más margen para el contexto (131.072 tokens configurados en el ejemplo) y la caché KV.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada de 128 GB.
- Otras GPUs AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 adicionales (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante el build AMD Preview 1 de Super ROC.
- GPU con menos memoria: el autor indica que puede mantener capas en memoria del sistema con menor velocidad.
- GPU NVIDIA: los formatos ROCmFP4/ROCmFPX son propios de AMD; no se documenta compatibilidad con CUDA/llama.cpp estándar más allá de que el archivo Q4 se lee con un build ROCmFPX de llama.cpp (perplejidad 7,5845). No disponible más detalle.
- Opciones de despliegue: Super ROC (servidor HTTP con flags `--context`, `--think`, `--speculative mtp -d 3 --min-draft-tokens 1`); llama.cpp build ROCmFPX; backend Vulkan y HIP desde el mismo binario.
- Latencia y throughput: 1713,1 tok/s de prompt processing, 84,7 tok/s de generación general y 107,3 tok/s medios en generación de código sobre Strix Halo.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks frente a modelos de la misma categoría en la información proporcionada. A continuación se recoge la cadena de derivación conocida dentro del mismo modelo:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KAT-Coder-V2.5-Dev (Kwaipilot) | 35B-A3B | No disponible | No disponible | Hugging Face | Modelo base original |
| KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-GGUF (jakeroxs) | 35B-A3B | No disponible | No disponible | Hugging Face | Checkpoint abliterado con MTP |
| Este repositorio (kingjones777) | 35B-A3B | 131.072 tokens (en uso) | Apache 2.0 | Hugging Face | Cuantización ROCmFP4/ROCmFPX para AMD |

No disponible la comparación con modelos de otro desarrollador (por ejemplo, otras alternativas MoE de código de ~30-40B).

## Limitaciones y advertencias

- Variante abliterated: el autor ha eliminado mecánicamente los mecanismos de rechazo del modelo base; puede producir contenido inapropiado o dañino sin advertencia. La calidad puede degradarse en tareas que se benefician del comportamiento seguro original.
- Alucinación: no se aportan evaluaciones de fidelidad factual ni de tasas de alucinación; en código, deben verificarse siempre las salidas antes de ejecutarlas.
- Soporte de idiomas no declarado: no hay información sobre calidad multilingüe ni sobre el rendimiento en idiomas distintos del inglés.
- Restricciones de licencia: el repo declara Apache 2.0, pero el autor indica explícitamente que el modelo no es trabajo suyo; conviene consultar las licencias de Kwaipilot/KAT-Coder-V2.5-Dev y de jakeroxs antes de un uso comercial.
- Formato propietario: ROCmFP4 y ROCmFPX no son tipos de tensor reconocidos por Hugging Face, cuyo contador de parámetros puede mostrar cifras distintas a las reales; además requieren builds de llamad.cpp/ROCmFPX o Super ROC, con lo que el ecosistema de herramientas estándar (Ollama, vLLM, TGI) no se garantiza.
- Estabilidad del MTP: los archivos previos al 25 de octubre de 2026 llevan el bloque borrador en 4-bit y el build de Super ROC los rechaza al cargar, sirviendo sin drafting; solo el archivo `MTPq8-Q4_0_ROCMFP4_STRIX_LEAN.gguf` re-cuantiza `blk.40` a Q8_0 para habilitarlo.
- Rendimiento validado sobre todo en gfx1151; para RDNA 3, 3.5 adicionales y RDNA 4 el soporte es preview y no hay velocidades publicadas.
- Perplejidad reportada (7,58 en contexto 4096) corresponde a un único texto de evaluación, sin comparación formal con el modelo original; no es una medida exhaustiva de calidad.
- Tamaño del repositorio (121,3 GB) obliga a descargar archivo a archivo.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF
- Modelo base original (Kwaipilot): https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Checkpoint abliterado MTP (jakeroxs): https://huggingface.co/jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-GGUF
- Repositorio Super ROC: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super ROC: https://github.com/kingjones30/superroc/issues/4
