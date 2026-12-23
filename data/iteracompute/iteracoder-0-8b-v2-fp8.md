# IteraCompute/IteraCoder-0.8B-v2-FP8

## Resumen

IteraCoder-0.8B-v2-FP8 es la version cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-0.8B-v2 de IteraCompute, un modelo de codigo y uso de herramientas de 0,8B parametros construido sobre Qwen/Qwen3.5-0.8B. El pipeline declarado en el Hub es image-text-to-text, lo que indica que la familia base Qwen3.5 incorpora capacidad multimodal de entrada de imagen junto con texto, aunque la model card no detalla el componente de vision.

El modelo resuelve el problema de desplegar un asistente de programacion y agentes en hardware muy limitado: la cuantizacion FP8 reduce el peso a 1,16 GiB (-28,4% frente a BF16) manteniendo una calidad medida de 31,55 dB de SQNR y 44,44% de Pass@1. Esta pensado para ejecutarse con vLLM o SGLang en GPUs de gama baja, portatiles o entornos con memoria restringida, y se distribuye con licencia Apache 2.0.

Su relevancia actual radica en la combinacion de tamano minimo, soporte de tool calling y agentes, y un formato FP8 blockwise compatible con los runners de inferencia de produccion mas extendidos, lo que permite integrarlo en pipelines de CI/CD o asistentes locales sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B, tag `qwen3_5`) |
| Parametros totales | 873.438.784 (aproximadamente 0,87B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 blockwise 128x128 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,3 GB; pesos FP8 de 1,16 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 0,87B parametros derivado de Qwen/Qwen3.5-0.8B y ajustado por IteraCompute como IteraCoder-0.8B-v2. La model card de esta version FP8 no describe la arquitectura interna ni los datos de entrenamiento del modelo base; unicamente indica que se trata de una cuantizacion oficial blockwise FP8 [128x128] del checkpoint IteraCoder-0.8B-v2.

Segun la documentacion del ecosistema de IteraCompute, la familia IteraCoder se entrena con un pipeline de tres etapas que combina rsLoRA + SFT, ORPO y Online GRPO-RLVR, orientado a tareas de programacion y uso de herramientas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RLHF/DPO para esta variante concreta. La innovacion tecnica destacable de esta release es la cuantizacion FP8 por bloques de 128x128, que reduce el peso un 28,4% respecto a BF16 con una perdida medida de 31,55 dB de SQNR.

## Capacidades

- Generacion de codigo y asistencia a la programacion (tag `coding`), con un Pass@1 reportado del 44,44% en el benchmark de evaluacion del autor.
- Soporte de tool calling / function calling (tag `tool-use`).
- Capacidad conversacional multi-turno (tag `conversational`).
- Entrada multimodal imagen-texto segun el pipeline declarado (`image-text-to-text`), si bien la model card no detalla el alcance de las capacidades de vision.
- Compatible con endpoints y runners de produccion: vLLM y SGLang (tags `vllm`, `sglang`), ademas de `endpoints_compatible`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Autocompletado y generacion de codigo en IDE local: el modelo cabe en 1,16 GiB de pesos FP8, por lo que puede ejecutarse en un portatil con GPU integrada o una GPU de 4 GB para sugerencias de codigo en tiempo real sin conexion a la nube.
- Agentes de programacion con tool calling: gracias al soporte de function calling y al pipeline conversacional, puede integrarse en flujos de agente que invocan herramientas (ejecucion de tests, lectura de ficheros, llamadas a API) en entornos con recursos limitados.
- Revision de codigo en pipelines de CI/CD: el modelo puede desplegarse con vLLM en un contenedor con GPU pequena para analizar diffs y generar comentarios de revision automaticos en cada pull request.
- Asistente de documentacion tecnica: puede generar y mantener documentacion de API y ejemplos de uso a partir de fragmentos de codigo, aprovechando su entrenamiento orientado a codigo.
- Prototipado rapido de agentes multi-paso: al ser un modelo pequeno y compatible con SGLang, sirve como banco de pruebas para disenar y depurar bucles de razonamiento multi-paso antes de escalar a modelos mayores de la familia IteraCoder (2B, 4B, 9B, 27B).
- Educacion y aprendizaje de programacion: puede actuar como tutor de codigo en entornos offline o con presupuesto de hardware minimo, explicando fragmentos y proponiendo correcciones.
- Procesamiento de capturas o diagramas con texto (si se confirma la capacidad de vision): el pipeline image-text-to-text permitiria extraer codigo o texto de imagenes, aunque esta capacidad no esta detallada en la model card.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los de la propia model card:

| Metrica | Valor |
|---|---|
| SQNR de cuantizacion FP8 | 31,55 dB |
| Pass@1 | 44,44% |
| Reduccion de peso vs BF16 | -28,4% (1,16 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, SWE-bench) en la informacion disponible para esta variante FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,16 GiB solo para pesos en FP8; con overhead de KV cache y activaciones en bfloat16 (configuracion recomendada en la model card), el consumo realista se situa en torno a 2-3 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con soporte FP8 nativo o emulado por vLLM, incluidas RTX 4090, L40S, A100 y H100; en GPUs sin FP8 nativo el runner puede convertir a bfloat16 y el modelo sigue cabiendo en 2 GB.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o superiores (GTX 1650, RTX 3050, RTX 4060, etc.) y en Mac con memoria unificada de 8 GB o mas.
- Opciones de despliegue: vLLM (comando oficial en la model card: `vllm serve IteraCompute/IteraCoder-0.8B-v2-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`), SGLang y transformers. No se menciona soporte GGUF para esta variante FP8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-0.8B-v2-FP8 | 0,87B | no disponible | 44,44% Pass@1, 31,55 dB SQNR | Apache 2.0 | Hugging Face (FP8) |
| IteraCoder-2B-v2 | 2B (aprox.) | no disponible | 47,2% Pass@1 (+8,3 pp), 1,23 GiB GGUF | Apache 2.0 (segun familia) | Hugging Face (GGUF) |
| IteraCoder-4B-v2 | 4B (aprox.) | no disponible | 69,4% Pass@1 (+13,9 pp), 2,62 GiB GGUF | Apache 2.0 (segun familia) | Hugging Face (GGUF) |
| Qwen/Qwen3.5-0.8B | 0,8B (aprox.) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

La comparativa se limita a la familia IteraCoder y al modelo base Qwen3.5-0.8B, ya que no se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni del ajuste.
- Riesgo de alucinacion: inherente a un modelo de 0,87B parametros; la model card no reporta tasas de alucinacion ni evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible, lo que impide garantizar un rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones de copyleft; no obstante, el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que no se detallan en la model card.
- La cuantizacion FP8 introduce una perdida de calidad cuantificada en 31,55 dB de SQNR; para tareas sensibles a precision numerica (matematicas complejas, codigo critico) conviene validar frente al checkpoint BF16.
- El pipeline declarado `image-text-to-text` sugiere capacidad multimodal, pero la model card no describe el soporte de vision, por lo que no debe asumirse en produccion sin verificacion.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una release muy reciente y sin validacion externa de la comunidad.
- El formato FP8 blockwise puede no ser compatible con todos los runners; la model card solo documenta vLLM y SGLang.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2-FP8
- Modelo base IteraCoder-0.8B-v2: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Repositorio IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion qwen4-35b-a3b-quant: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio iteracoder-4b-adaptive: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio agent-skills-mcp: https://github.com/IteraCompute/agent-skills-mcp
- Coleccion IteraCoder Adaptive Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organizacion IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
