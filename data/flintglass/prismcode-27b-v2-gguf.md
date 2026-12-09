# flintglass/PrismCode-27B-v2-GGUF

## Resumen

PrismCode-27B-v2 es un modelo de lenguaje especializado en generacion de codigo, desarrollado por flintglass y construido sobre la familia Qwen3. La version aqui documentada es la distribucion GGUF del modelo base `flintglass/PrismCode-27B-v2`, pensada para inferencia local con llama.cpp y Ollama. Con 27.320.697.856 parametros totales, se posiciona en la franja de modelos densos de ~27B, un tamano que equilibra calidad de codigo y requisitos de hardware asequibles en estaciones de trabajo con GPU de consumo alta.

El modelo se presenta como el "buque insignia de codigo" del stack de flintglass, con resultados declarados de 90,85% en EvalPlus HumanEval+ (una mejora de 1,83 puntos) y 88,04% en el benchmark out-of-distribution propio PrismCode-Hard (una mejora de 8,69 puntos con un 26% menos de tokens generados). Estos datos proceden de la model card del autor y no han sido verificados de forma independiente en la informacion disponible.

La relevancia actual del modelo radica en su combinacion de licencia Apache 2.0, cuantizaciones GGUF verificadas con llama-cli y un tamano que cabe en GPUs de 24 GB de VRAM en formato Q4_K_M, lo que lo hace atractivo para equipos que necesitan un asistente de codigo autoalojado sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (detalle exacto no disponible) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de quickstart usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (~16 GB), Q5_K_M (~19 GB), Q6_K (~21 GB) |
| Idiomas soportados | Ingles (segun metadatos del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su filiacion con la familia Qwen3 y su naturaleza de transformer denso de aproximadamente 27B parametros. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado especifico para codigo.

El elemento diferencial documentado es el enfoque en eficiencia de generacion: el autor reporta una mejora de 8,69 puntos en PrismCode-Hard generando un 26% menos de tokens, lo que sugiere un ajuste orientado a reducir la verbosidad del modelo en tareas de codigo. No se detalla si esto proviene de un proceso de destilacion, ajuste con preferencias o un esquema de entrenamiento con penalizacion de longitud. Las cuantizaciones GGUF han sido verificadas con `llama-cli` segun el autor.

## Capacidades

- Generacion de codigo en general, con enfasis declarado en Python (segun los tags del modelo).
- Resolucion de problemas de programacion tipo benchmark (HumanEval+ y PrismCode-Hard).
- Generacion de texto conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con APIs estilo OpenAI en herramientas de despliegue.
- Soporte de plantillas de chat via `--jinja` en llama.cpp.
- Capacidades multilingues: limitadas al ingles segun los metadatos; no se declaran otros idiomas.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Asistente de codigo autoalojado en el IDE: con 27B parametros y cuantizacion Q4_K_M (~16 GB), puede desplegarse en una estacion de trabajo con RTX 4090 y servir autocompletado y generacion de funciones via llama-server con contexto de 16K tokens.
- Generacion de tests unitarios: el enfasis del modelo en HumanEval+ y su entrenamiento orientado a Python lo hacen adecuado para producir suites de pruebas a partir de firmas de funciones y docstrings.
- Refactorizacion de codigo legacy: la ventana de contexto (configurable, 16K en el ejemplo oficial) permite procesar modulos completos y proponer reescrituras coherentes con el resto del fichero.
- Revision de pull requests automatizada: integrado en pipelines de CI via llama-server con API compatible, puede generar comentarios sobre diffs y detectar patrones problematicos en Python.
- Migracion de scripts entre versiones o frameworks: su capacidad de generar codigo conciso (26% menos tokens reportados) reduce coste y latencia en tareas de transformacion masiva de codigo.
- Entornos con requisitos de soberania de datos: al ser Apache 2.0 y ejecutable en local con Ollama o llama.cpp, permite procesar codigo propietario sin enviarlo a servicios externos.
- Educacion y tutoria de programacion: generacion de explicaciones y ejemplos de codigo en ingles para plataformas de aprendizaje.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y no han sido verificados de forma independiente:

| Benchmark | Resultado declarado | Nota |
|---|---|---|
| EvalPlus HumanEval+ | 90,85% | +1,83 puntos respecto a la version anterior |
| PrismCode-Hard (OOD) | 88,04% | +8,69 puntos con un 26% menos de tokens |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K, MBPP ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB con Q4_K_M, ~19 GB con Q5_K_M, ~21 GB con Q6_K (mas overhead de contexto KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB, H100 o RTX A6000 (48 GB) para Q6_K con contextos largos.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M; en Apple Silicon con memoria unificada de 24 GB o superior segun el autor.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, y cualquier runtime compatible con GGUF. El ejemplo oficial usa `llama-server -hf ... --ctx-size 16384 --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismCode-27B-v2 (este) | 27,3B | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en codigo, HumanEval+ 90,85% declarado |
| Qwen2.5-Coder-32B | 32,5B | 128K (tipico) | Apache 2.0 | safetensors / GGUF | Referencia de codigo open source de la familia Qwen; datos no verificados aqui |
| DeepSeek-Coder-V2-Lite | 16B (MoE, 2,4B activos) | 128K (tipico) | DeepSeek License | safetensors / GGUF | Menor huella de inferencia por MoE; licencia mas restrictiva |
| CodeLlama-34B | 34B | 16K (tipico) | Llama 2 Community | safetensors / GGUF | Generacion anterior; contexto menor y licencia no Apache |

Las cifras de los modelos alternativos son orientativas y no se han contrastado con la informacion proporcionada; consultese cada model card para datos exactos.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la model card; el ejemplo oficial usa 16K, pero no se garantiza ese valor como maximo.
- Riesgo de alucinacion inherente a modelos generativos de codigo: puede producir APIs inexistentes o firmas de funciones incorrectas; requiere validacion con tests.
- Los benchmarks declarados (HumanEval+ 90,85%, PrismCode-Hard 88,04%) proceden del autor y no han sido verificados de forma independiente; PrismCode-Hard es un benchmark propio, no estandar de la comunidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al estar entrenado predominantemente en ingles y codigo, puede reflejar sesgos de los repositorios publicos.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base (no documentada).
- Al ser una cuantizacion GGUF, existe degradacion de precision respecto al modelo en safetensors, especialmente en Q4_K_M; para tareas criticas se recomienda Q6_K o el modelo base.
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su disponibilidad en produccion sin pruebas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCode-27B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-27B-v2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- EvalPlus (HumanEval+): https://github.com/evalplus/evalplus
