# hanzoai/zen7

## Resumen

Zen 7 (35B-A3B) es el modelo insignia de pesos abiertos de Hanzo AI y Zoo Labs Foundation (Zen LM). Se trata de un modelo de mezcla de expertos (MoE) disperso con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, disenado especificamente para razonamiento, programacion agentica y ejecucion con herramientas MCP. Su arquitectura combina atencion lineal Gated DeltaNet con atencion dispersa QSA en 40 capas hibridas, ademas de una recurrencia interna de tres pasadas embebida en las capas 12 a 27.

El modelo destaca por integrar en los propios pesos capacidades que habitualmente requieren adaptadores externos: identidad nativa sin system prompt, alineamiento calibrado de rechazos y soporte nativo de tool calling sobre 19 herramientas MCP canonicas de Hanzo. Incorpora tambien el modo Freehand, un harness minimo de ejecucion con un prompt de runtime de aproximadamente 165 palabras.

La relevancia actual de Zen 7 radica en su eficiencia: al activar solo unos 3.000 millones de parametros por token, ofrece un rendimiento cercano a modelos densos mucho mayores con un coste de inferencia reducido. Se distribuye bajo licencia Apache 2.0 con pesos en safetensors BF16, GGUF y varias cuantizaciones MLX, lo que facilita su despliegue tanto en la nube como en hardware de consumo y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con capas hibridas (3:1 Gated DeltaNet linear attention + QSA sparse full attention), Hyper-Connection de 4 flujos y recurrencia core de 3 pasadas en capas 12-27 |
| Parametros totales | 35B |
| Parametros activos | ~3B (256 expertos enrutados, top-8 routing + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original), GGUF (Q2_K a Q8_0), MLX 2-bit, 3-bit, 4-bit, 6-bit, 8-bit |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa con 256 expertos enrutados y enrutamiento top-8, complementada por un experto compartido denso. Las 40 capas hibridas alternan atencion lineal Gated DeltaNet con atencion completa dispersa QSA en una proporcion 3:1, sobre una autopista de Hyper-Connection de 4 flujos. Ademas, incorpora una recurrencia core de tres pasadas embebida en las capas 12 a 27, materializada en el fichero `zen7_loop_weights.safetensors` y configurada mediante `config.json["zen7_loop"]`.

El modelo integra alineamiento calibrado de rechazos (`zen7_align`) que reduce los rechazos excesivos en tareas tecnicas y de seguridad benignas sin relajar la seguridad ante peticiones daninas. Tambien incluye conocimiento nativo del ecosistema Hanzo/Lux/Zoo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Entre las innovaciones tecnicas destacadas figuran la decodificacion especulativa DFlash 2 por difusion de bloques, la atencion dispersa latente (LSA) y kernels Metal rebajados por DSL para ejecucion nativa en `hanzo-engine`.

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Programacion agentica con soporte nativo de tool calling mediante etiquetas tool_call sobre 19 herramientas MCP canonicas (`fs`, `code`, `exec`, `git`, `fetch`, `workspace`, `browser`, `computer`, `ui`, `kai`, `think`, `plan`, `memory`, `tasks`, `tracker`, `coding`, `research`, `skills`, `hanzo`).
- Ejecucion en modo Freehand con harness minimo (prompt de runtime de ~165 palabras, timeouts autogestionados, contexto autogestionado y medidor por turno).
- Identidad nativa sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo.
- Alineamiento calibrado de rechazos que reduce falsos rechazos en tareas tecnicas benignas.
- Capacidades multilingues en ingles, chino y otros idiomas.
- Ejecucion nativa acelerada en Metal, CUDA y ROCm mediante `hanzo-engine`.

## Casos de uso

- Asistente de programacion agentica: el modelo puede encadenar llamadas a herramientas de sistema de ficheros, ejecucion y git para resolver tareas de refactorizacion o depuracion de forma autonoma, gracias al soporte nativo de tool calling MCP.
- Automatizacion de pipelines de CI/CD: con acceso a las herramientas `exec`, `git` y `code`, Zen 7 puede inspeccionar fallos de build, aplicar parches y validar cambios dentro de un flujo automatizado.
- Agentes de navegacion y automatizacion de escritorio: las herramientas `browser`, `computer` y `ui` permiten construir agentes que interactuan con interfaces web y de escritorio para tareas de extraccion o rellenado de formularios.
- Investigacion y sintesis documental: mediante las herramientas `research`, `fetch` y `memory`, el modelo puede recopilar informacion de multiples fuentes y mantener el estado entre pasos de un flujo de investigacion multi-etapa.
- Despliegue local en Apple Silicon: las cuantizaciones MLX de 2 a 8 bits permiten ejecutar el modelo en Macs con memoria unificada limitada, usando la variante de 4 bits como opcion recomendada.
- Servicio de inferencia en la nube de bajo coste: al activar solo ~3B de parametros por token, el modelo reduce el coste computacional por peticion, lo que lo hace adecuado para atender cargas concurrentes en endpoints de generacion de texto.
- Gestion de tareas y planificacion: las herramientas `plan`, `tasks` y `tracker` permiten construir asistentes que descomponen objetivos en subtareas y hacen seguimiento de su progreso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de 35B en BF16 requiere del orden de 70 GB, mientras que las cuantizaciones de 4 bits reducen el requisito a aproximadamente 18-20 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card menciona ejecucion nativa en Metal, CUDA y ROCm.
- Compatibilidad con GPU de consumo: las variantes MLX de 2 a 8 bits estan pensadas para Apple Silicon, incluida la de 2 bits como la mas ligera; no se confirma compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: `hanzo-engine` (recomendado, con kernels Metal y CUDA), transformers, GGUF (compatible con llama.cpp/Ollama de forma implicita por el formato, aunque no se confirma explicitamente), MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan una comparacion fiable con modelos de la misma categoria.

## Limitaciones y advertencias

- La model card no especifica la longitud de contexto, lo que impide planificar despliegues que dependan de ventanas largas.
- No se detallan los datos de entrenamiento (tokens, composicion, tecnicas de alineamiento como RLHF/DPO), lo que limita la evaluacion de sesgos y riesgos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Cobertura idiomatica declarada para ingles, chino y multilingue, sin detalle del rendimiento por idioma; el castellano no figura explicitamente.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar las condiciones de las herramientas MCP y del ecosistema Hanzo referenciadas.
- El modelo esta disenado en torno a su propio ecosistema (identidad Hanzo, herramientas MCP, motor `hanzo-engine`), lo que puede introducir dependencias de infraestructura para aprovechar todas sus capacidades.
- Los pesos canonicos y las cuantizaciones se alojan en repositorios distintos (`zenlm/...`), por lo que el repositorio `hanzoai/zen7` actua principalmente como centro de descubrimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen7
- Pesos BF16 canonicos: https://huggingface.co/zenlm/zen7-35b-a3b
- GGUF (Q2_K a Q8_0): https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- MLX 2-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- MLX 6-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- MLX 8-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Motor de inferencia: https://github.com/hanzoai/engine
- Repositorio del proyecto zen7: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- Hanzo HIPS: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPS: https://zips.zoo.ngo
