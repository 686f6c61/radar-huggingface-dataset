# AMAImedia/Hy4-Flash-BF16-GGUF

## Resumen

Hy4-Flash-BF16-GGUF es un repositorio de cuantizaciones GGUF en formato BF16 del modelo Hy4 Flash de Tencent Hunyuan, publicado por el usuario AMAImedia. El modelo original es un transformer multimodal de tipo MoE (mezcla de expertos) con 220.000 millones de parametros totales —de los cuales 64.000 millones corresponden a parametros Engram— y solo 12.000 millones de parametros activos por token. Acepta entradas de texto e imagen, genera texto y soporta una ventana de contexto de hasta 1 millon de tokens.

El modelo destaca por su eficiencia computacional: al activar solo 12.000 millones de parametros por token, ofrece un coste de inferencia muy inferior al de modelos densos de tamano comparable. Su arquitectura incluye atencion hibrida (atencion dispersa IndexPool intercalada con atencion de ventana deslizante en proporcion 1:3), LatentMoE con expertos en espacio latente de baja dimension (16 de 512 expertos enrutados activados por token) y un drafter integrado DFly2 de 5 capas y 0,85.000 millones de parametros para decodificacion especulativa de contexto largo.

Este repositorio concreto es una cuantizacion GGUF en BF16 del modelo base, orientada a despliegue local y en entornos con memoria limitada. El repositorio tiene un tamano de 1.098,3 GB y acumula 6.342 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (IndexPool + SWA 1:3), LatentMoE, iHC (Hyper-Connections) y encoder de vision SigLIP2-So400m-Patch16-Res512 |
| Parametros totales | 220.000 millones (incluyendo 64.000 millones de parametros Engram) |
| Parametros activos | 12.000 millones por token |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | GGUF en BF16 (este repositorio); el modelo base soporta cuantizacion adicional (Q4_K_M, etc. segun el repositorio Maya-GGUF) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Tencent Hy License (tencent-hy-license) |
| Formato de pesos | GGUF (BF16); el modelo base en safetensors |
| Capas del backbone | 42 capas (1 capa densa feed-forward + 41 capas MoE) |
| Drafter integrado | DFly2, 5 capas, 0,85.000 millones de parametros |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 1.098,3 GB |

## Arquitectura y entrenamiento

Hy4 Flash se construye sobre un backbone de lenguaje de 42 capas compuesto por una capa densa feed-forward y 41 capas MoE. La innovacion principal es el uso de LatentMoE: los expertos enrutados operan en un espacio latente de menor dimension, y cada token activa 16 de 512 expertos enrutados junto con un experto compartido. Esto reduce el coste computacional manteniendo la capacidad representacional. La atencion es hibrida, intercalando atencion dispersa (IndexPool) con atencion de ventana deslizante (SWA) en una proporcion 1:3, lo que permite manejar contextos de hasta 1 millon de tokens con coste subcuadratico. Ademas, incorpora Hyper-Connections de identidad (iHC) para mejorar el flujo de informacion entre capas.

Para la parte multimodal, un encoder de vision adaptado de SigLIP2-So400m-Patch16-Res512 se conecta al backbone mediante un proyector MLP. El modelo incluye un drafter DFly2 de 5 capas y 0,85.000 millones de parametros que reutiliza la cache KV y los indices dispersos del modelo objetivo para decodificacion especulativa de contexto largo a coste constante y bajo.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en chino e ingles con razonamiento y comprension de contexto largo (hasta 1M tokens).
- Comprension de imagenes: el modelo acepta entradas de texto e imagen (pipeline image-text-to-text) gracias al encoder de vision SigLIP2.
- Razonamiento multi-paso y soporte para agentes, segun la model card del modelo base.
- Capacidad de decodificacion especulativa integrada mediante el drafter DFly2, que acelera la generacion en contextos largos.
- Modo instruct: el modelo esta etiquetado como instruct y conversacional.
- Soporte multilingue limitado a chino e ingles.
- No se menciona explicitamente soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en chino e ingles: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1 millon de tokens, lo que permite mantener historiales extensos de interaccion sin perder informacion relevante.
- Analisis de documentos e imagenes: al aceptar entradas de texto e imagen, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con consultas textuales, util en flujos de extraccion de informacion.
- Generacion de codigo asistida: el modelo puede integrarse en entornos de desarrollo para autocompletar y explicar codigo, aunque no se confirma soporte de tool calling.
- Resumen de documentos largos: la ventana de 1M tokens permite resumir libros, informes tecnicos o expedientes completos en una sola pasada sin fragmentacion.
- Traduccion chino-ingles: el soporte nativo de ambos idiomas lo hace adecuado para tareas de traduccion y localizacion entre estos dos idiomas.
- Despliegue local en entornos con recursos limitados: al ser una cuantizacion GGUF en BF16, puede ejecutarse en estaciones de trabajo con GPU de gama alta o en configuraciones con memoria unificada, aunque el tamano del repositorio (1.098 GB) exige hardware considerable.
- Investigacion en arquitecturas MoE y atencion dispersa: el modelo sirve como referencia para estudiar tecnicas de LatentMoE, atencion hibrida y decodificacion especulativa en modelos de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio GGUF en BF16 ocupa 1.098,3 GB, lo que sugiere requisitos de memoria muy elevados para cargar los pesos completos.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del modelo (220B parametros totales, 12B activos), se requeririan GPUs de centro de datos como H100 o A100 con memoria suficiente, o configuraciones multi-GPU.
- Cabe en GPU consumer: no es viable en GPUs consumer convencionales (RTX 4090, etc.) dado el tamano del repositorio y los parametros totales.
- Opciones de despliegue: la model card del modelo base menciona vLLM, SGLang, Transformers y una API compatible con OpenAI. Tambien se menciona DFly2 para decodificacion especulativa y cuantizacion GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para realizar una comparativa cuantitativa fiable. El modelo pertenece a la categoria de MoE multimodales de gran escala con activacion dispersa (12B activos sobre 220B totales), comparable en concepto a otros modelos MoE de la misma familia, pero no se aportan datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica, pero es inherente a los modelos generativos de este tipo.
- Limitaciones de idioma: solo se soportan chino e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: la licencia Tencent Hy License puede imponer condiciones para uso comercial; es necesario revisar el texto completo en el enlace de licencia antes de desplegar en produccion.
- Caveat de hardware: el repositorio GGUF en BF16 ocupa 1.098,3 GB, lo que exige infraestructura de memoria muy elevada; no es adecuado para equipos de consumo.
- El modelo es una cuantizacion de terceros (AMAImedia) sobre el modelo base de Tencent; la calidad y fidelidad de la cuantizacion dependen del publicador.
- No se dispone de informacion sobre el proceso de entrenamiento (datos, RLHF/DPO) ni sobre evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Hy4-Flash-BF16-GGUF
- Modelo base original: https://huggingface.co/tencent/Hy4-flash
- Repositorio GGUF Maya: https://huggingface.co/peasantsmith/Hy4-Flash-Maya-GGUF
- Repositorio Strata: https://huggingface.co/strata-engine/Hy4-Flash-Strata
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4-flash
- GitCode: https://ai.gitcode.com/tencent_hunyuan/Hy4-flash
- Organizacion AMAImedia: https://www.amaimedia.com
