# ExclusiveMoviesOfficial/Kimi-K3

## Resumen

Kimi K3 es un modelo multimodal nativo y orientado a agentes, publicado con pesos abiertos por Moonshot AI. Se trata de un Mixture-of-Experts (MoE) de 2,8 billones de parametros totales con 104.000 millones de parametros activos, construido sobre Kimi Delta Attention (KDA) y Attention Residuals (AttnRes), con una ventana de contexto de 1 millon de tokens y comprension nativa de texto, imagenes y video.

El modelo se presenta como el primer modelo abierto de clase 3T y esta disenado para tareas de inteligencia frontera en programacion de largo horizonte, trabajo de conocimiento y razonamiento. Su mecanismo Stable LatentMoE activa 16 de 896 expertos, lo que segun el autor supone una mejora aproximada de 2,5x en eficiencia de escalado respecto a Kimi K2.

La ficha de Hugging Face corresponde al repositorio `ExclusiveMoviesOfficial/Kimi-K3`, un espejo o redistribucion bajo una licencia declarada como `proprietary-exclusive-movies-ltd`, distinta de la licencia original Kimi K3 que referencia la model card. Este punto es critico para cualquier evaluacion de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 69 capas KDA y 24 capas Gated MLA; 93 capas totales, 1 capa densa |
| Parametros totales | 2,8T |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | 8-bit (etiqueta `8-bit`; `compressed-tensors` en la model card) |
| Idiomas soportados | no disponible |
| Licencia | `proprietary-exclusive-movies-ltd` en el repositorio de Hugging Face; la model card referencia la Kimi K3 License |
| Formato de pesos | safetensors (con `custom_code` y `compressed-tensors`) |

Datos adicionales de arquitectura: dimension oculta de atencion 7168, 96 cabezas de atencion, dimension LatentMoE 3584, dimension oculta MoE por experto 3072 y 896 expertos.

## Arquitectura y entrenamiento

Kimi K3 emplea una arquitectura MoE con dos mecanismos de atencion combinados: Kimi Delta Attention (KDA) en 69 capas y Gated Multi-head Latent Attention (MLA) en 24 capas, sobre un total de 93 capas con una unica capa densa. El framework Stable LatentMoE aumenta la dispersion del MoE y activa 16 de los 896 expertos por token, con una dimension latente de 3584 y una dimension oculta de 3072 por experto. La dimension oculta de atencion es de 7168 con 96 cabezas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones de decodificacion especulativa ni detalles del proceso de alineacion. La unica referencia tecnica disponible es la del informe completo enlazado por el autor (`k3_tech_report.pdf`), cuyo contenido no se incluye en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte con contexto de 1 millon de tokens.
- Multimodalidad nativa: comprension de texto, imagenes y video en el mismo modelo.
- Programacion de largo horizonte: sesiones de ingenieria extensas, navegacion de repositorios grandes y orquestacion de herramientas de terminal.
- Tareas tecnicas especializadas: optimizacion de kernels de GPU, desarrollo de compiladores, desarrollo de videojuegos con vision en el bucle, CAD y diseno de chips.
- Trabajo de conocimiento agentico: investigacion profunda con visualizaciones interactivas, widgets y paneles, ademas de diseno de movimiento y edicion de video.
- Soporte de tool calling y function calling: no se detalla explicitamente en la informacion disponible, aunque el enfoque agentico y la orquestacion de terminal lo sugieren.
- Razonamiento multi-paso y operacion con supervision humana minima.

## Casos de uso

- Programacion agentica sobre repositorios grandes: el modelo puede mantener sesiones de ingenieria prolongadas y navegar codebases masivos gracias a su ventana de 1 millon de tokens, lo que resulta adecuado para refactorizaciones y auditorias de codigo extensas.
- Orquestacion de terminal y pipelines de CI/CD: su capacidad para manejar herramientas de terminal permite automatizar tareas de build, test y despliegue con supervision minima.
- Optimizacion de kernels de GPU: el modelo esta disenado para tareas de bajo nivel como optimizacion de kernels, un caso donde el contexto largo y el razonamiento tecnico son determinantes.
- Investigacion profunda con visualizaciones: puede generar informes con paneles y widgets interactivos, util para analisis de datos y sintesis de informacion.
- Edicion de video y diseno de movimiento: la multimodalidad nativa permite trabajar con video dentro del mismo modelo, sin pipelines separados de vision.
- Desarrollo de videojuegos con vision en el bucle: la combinacion de vision nativa y agentes permite iterar sobre elementos visuales y de diseno dentro de un flujo de desarrollo.
- Diseno asistido por IA en CAD y chips: aplicaciones de ingenieria donde el razonamiento de largo horizonte y el contexto extenso son necesarios para mantener coherencia entre iteraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se han proporcionado cifras concretas de MMLU, HumanEval, GSM8K ni de otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 1561,0 GB, lo que da una orientacion del orden de magnitud, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible. Un modelo de 2,8T de parametros totales con 104B activos no cabe en GPUs de consumo; requeriria infraestructura de varios nodos con GPUs de centro de datos (A100, H100 o superiores), aunque no se han publicado requisitos oficiales.
- Cabe en consumer GPU: no, por el orden de magnitud del modelo.
- Opciones de despliegue: la model card indica `transformers` como libreria, con `custom_code` y `compressed-tensors`. No se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3 (Moonshot AI) | 2,8T | 104B | 1M tokens | Kimi K3 License (segun model card) | Pesos abiertos |
| Kimi K2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona Kimi K2 como referencia de eficiencia de escalado (mejora aproximada de 2,5x), pero no se proporcionan especificaciones detalladas de K2 ni de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Licencia: el repositorio de Hugging Face declara `proprietary-exclusive-movies-ltd`, mientras que la model card referencia la Kimi K3 License. Esta discrepancia debe resolverse antes de cualquier uso comercial o de produccion.
- El repositorio es una redistribucion de un tercero (`ExclusiveMoviesOfficial`) y no el repositorio oficial de Moonshot AI; conviene verificar la integridad de los pesos frente al repositorio original.
- Riesgo de alucinacion: no se han publicado evaluaciones ni tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingue ni el rendimiento en castellano.
- Contexto: aunque se declara una ventana de 1 millon de tokens, no se han publicado datos sobre degradacion del rendimiento en contextos largos.
- Recuento de parametros sin verificar: el autor indica que el recuento no esta verificado, por lo que las cifras de 2,8T y 104B deben tratarse con cautela.
- Requisitos de hardware muy elevados: el despliegue en produccion exige infraestructura de centro de datos de varios nodos.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Kimi-K3
- Repositorio oficial en Hugging Face: https://huggingface.co/moonshotai
- Blog tecnico: https://www.kimi.com/blog/kimi-k3
- Informe tecnico: https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf
- Web oficial: https://www.moonshot.ai
- Chat: https://www.kimi.com
- Twitter: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia referenciada: https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE
