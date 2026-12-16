# Assended/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de tipo agente, publicado como pesos abiertos por Moonshot AI y redistribuido en el repositorio de Hugging Face `Assended/Kimi-K3.1-Pro`. Segun la model card, se trata de un modelo de clase 3T (2,8 billones de parametros totales, 104B activos) con arquitectura Mixture-of-Experts (MoE) y una ventana de contexto de un millon de tokens, post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios.

El modelo esta orientado a tareas agenticas: programacion, creacion 3D, investigacion financiera y precision factual. Su pipeline declarado es `image-text-to-text`, lo que indica soporte de entrada de imagen y texto. La arquitectura combina capas de atencion KDA y Gated DSA, con 896 expertos y 16 expertos seleccionados por token.

Es relevante porque representa una de las escalas MoE mas grandes publicadas como pesos abiertos, aunque su despliegue practico queda limitado por el tamano del repositorio (1561,4 GB) y por una licencia personalizada (`kimi-k3.1-pro`) cuyos terminos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion KDA y Gated DSA |
| Parametros totales | 2,8T (2,8 billones) |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (tag `8-bit`), `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (licencia personalizada, `license: other`) |
| Formato de pesos | safetensors, `compressed-tensors` |

Datos adicionales de arquitectura: 93 capas (1 capa densa), 69 capas KDA + 24 capas Gated DSA, dimension oculta de atencion 7168, 96 cabezas de atencion, dimension de cabeza de indice DSA 128, 32 cabezas de indice DSA, top-K de indice DSA 2048, dimension latente MoE 3584, dimension oculta MoE por experto 3072, 896 expertos, 16 expertos seleccionados por token, 2 expertos compartidos y vocabulario de 160K.

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 93 capas, de las cuales solo una es densa. La composicion de atencion combina 69 capas KDA (mecanismo de atencion lineal) y 24 capas Gated DSA (mecanismo de atencion dispersa con indices top-K de 2048 y 32 cabezas de indice), lo que sugiere un diseno hibrido pensado para sostener contextos de un millon de tokens con coste subcuadratico en la mayoria de capas. El bloque MoE emplea 896 expertos con seleccion top-16 por token, dos expertos compartidos y una dimension latente intermedia de 3584.

Segun la model card, el modelo se obtiene mediante post-entrenamiento desde Kimi K3 con aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream. No se especifica el numero de tokens de preentrenamiento, la composicion del dataset, ni si se emplearon tecnicas concretas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa. La informacion sobre el proceso de entrenamiento es, por tanto, escasa mas alla de la descripcion del post-entrenamiento por RL.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta un millon de tokens.
- Capacidades de programacion, con mejoras declaradas en tareas de codigo.
- Creacion 3D, segun la model card.
- Investigacion financiera y analisis de documentos extensos.
- Precision factual mejorada respecto a Kimi K3, segun el autor.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Capacidades agenticas: el modelo se describe como "agentic model", orientado a tareas de varios pasos.
- Conversacional (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Analisis de repositorios completos: con un millon de tokens de contexto, el modelo puede ingerir bases de codigo extensas y responder preguntas sobre arquitectura, dependencias o refactorizaciones sin trocear el contenido.
- Investigacion financiera sobre documentacion larga: informes anuales, prospectos y transcripciones de resultados pueden caber en una sola ventana, lo que permite extraccion de cifras y comparativas entre ejercicios.
- Agentes de automatizacion multi-paso: el modelo esta post-entrenado para tareas agenticas, por lo que es adecuado para flujos que requieren planificacion, uso de herramientas y verificacion intermedia.
- Generacion y edicion de codigo en pipelines de desarrollo: su enfasis declarado en programacion lo hace util para revision de codigo, generacion de tests y migraciones asistidas.
- Creacion 3D asistida: la model card menciona mejoras en creacion 3D, aplicable a generacion de descripciones de escenas, parametros de modelado o scripts de herramientas 3D.
- Asistentes conversacionales con memoria extensa: la ventana de un millon de tokens permite mantener historiales muy largos en atencion al cliente o asistencia tecnica sin resumen agresivo.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer informacion de capturas, diagramas o paginas escaneadas combinadas con texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1561,4 GB en safetensors en 8 bits, por lo que la inferencia completa exige un cluster multi-GPU con varios cientos de GB de VRAM como minimo.
- No es viable en GPUs de consumo (RTX 4090, 24 GB) ni en una unica GPU profesional de 80 GB (A100, H100) en su configuracion publicada.
- Despliegue recomendado en nodos multi-GPU (varios H100 o A100 de 80 GB) con paralelismo tensorial y de expertos.
- Opciones de despliegue: el tag `transformers` y `custom_code` indican soporte en la libreria transformers con codigo personalizado; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- El recuento de parametros del repositorio figura como no verificado, por lo que las estimaciones de VRAM deben tomarse con cautela.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T / 104B | 1.000.000 | `kimi-k3.1-pro` (other) | Pesos abiertos en HF |
| Kimi K3 | no disponible | no disponible | no disponible | Referenciado como base del post-entrenamiento |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Licencia personalizada `kimi-k3.1-pro` con `license: other`; no se detallan los terminos de uso comercial en la informacion disponible, por lo que es imprescindible revisar el fichero LICENSE antes de cualquier despliegue en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingue concreto.
- El repositorio es una redistribucion de `Assended` de un modelo de Moonshot AI; conviene verificar la integridad de los pesos y la correspondencia con la version oficial.
- Tamano de 1561,4 GB y requisitos de VRAM muy elevados: el despliegue en local exige infraestructura de cluster.
- El recuento de parametros del repositorio no esta verificado.
- No se confirma soporte de tool calling ni de agentes en la informacion disponible, pese a la orientacion agentica declarada.
- La fecha de creacion del repositorio (2026-12-16) y el hecho de que no tenga descargas ni likes sugieren que la informacion puede estar incompleta o no contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/Assended/Kimi-K3.1-Pro
- Repositorio oficial de Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Web de Kimi: https://www.kimi.ai
- Web de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
