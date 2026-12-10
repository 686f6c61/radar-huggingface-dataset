# FlatFootInternational/Ornith-1.5-9B-MTPLX-Q8G32

## Resumen

Ornith-1.5-9B-MTPLX-Q8G32 es una cuantización de 8 bits del modelo base Ornith-1.5-9B, publicada por FlatFootInternational y forjada con la herramienta MTPLX Forge a partir del checkpoint original de ornith-ai. No se trata de un modelo entrenado desde cero, sino de una conversión orientada a la inferencia en Apple Silicon mediante MLX, con decodificación multi-token (multi-token prediction, MTP) como principal valor añadido. El resultado son 9.409.812.208 parámetros almacenados en safetensors, con un repositorio de 11,5 GB.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: la distribución de pesos ya optimizados para hardware de consumo concreto, en este caso los chips de la serie M de Apple, en lugar de pesos genéricos que el usuario debe convertir por su cuenta. La model card reporta una aceleración de 2,53 veces frente a una línea base autorregresiva, medida en un Apple M5 con profundidad de decodificación D3 y cuantización de 8 bits con tamaño de grupo 32.

La información pública disponible es muy limitada: el repositorio acumula 13 descargas y ninguna interacción social, la model card no documenta idiomas, pipeline ni detalles de entrenamiento, y no se han publicado resultados de benchmarks. Todo lo que sigue se basa en los metadatos del repositorio y en el contenido de la model card, sin extrapolaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3_5` en el repositorio; arquitectura exacta del modelo base no documentada) |
| Parametros totales | 9.409.812.208 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 32 (Q8G32); existen variantes del forjado con group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 11,5 GB) |
| Modelo base | ornith-ai/Ornith-1.5-9B |
| Herramienta de conversion | MTPLX Forge (github.com/youssofal/MTPLX) |
| Hardware verificado | Apple M5 |
| Profundidad de decodificacion | D3 |
| Aceleracion reportada | 2,53x frente a linea base autorregresiva |
| Muestreo verificado | temperature 0.6, top_p 0.95, top_k 20 |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.5-9B, de ornith-ai, con aproximadamente 9.400 millones de parametros. El tag `qwen3_5` sugiere una arquitectura de la familia Qwen 3.5, aunque la model card no confirma oficialmente esta correspondencia ni detalla la configuración de capas, cabezas de atención o mecanismos de normalización. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

La innovación técnica de esta publicación no está en el entrenamiento, sino en la inferencia. MTPLX Forge transforma el checkpoint original en un modelo con capacidad de predicción multi-token, de modo que el runtime puede proponer y verificar varios tokens por paso de decodificación. La verificación reportada fija la mejor profundidad en D3 y cuantifica la ganancia en 2,53x sobre la generación autorregresiva clásica en un Apple M5. La cuantización de 8 bits con group size 32 se presenta explícitamente como un compromiso de mayor calidad y menor velocidad que la variante con group size 64.

## Capacidades

- Generación de texto autoregresiva y con decodificación multi-token acelerada mediante el runtime MTPLX.
- Integración declarada con Transformers y text-generation-inference, según los tags del repositorio.
- Ejecución nativa en Apple Silicon a través de MLX, con descarga y arranque gestionados por el comando `mtplx pull` y `mtplx start chat`.
- Capacidades concretas de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Prototipado local en Mac: un desarrollador con un Apple M5 puede descargar el modelo con `mtplx pull` y mantener una conversación en terminal con `mtplx start chat`, sin configurar entornos de GPU dedicada ni convertir pesos manualmente.
- Evaluación de decodificación especulativa: el modelo sirve como banco de pruebas para medir el impacto real de la predicción multi-token con profundidad D3 frente a la generación autorregresiva, usando la configuración de muestreo verificada (temperature 0.6, top_p 0.95, top_k 20).
- Comparación de cuantizaciones: al existir variantes con group size 32 y 64, permite contrastar en el mismo hardware la relación entre calidad y velocidad de decodificación antes de fijar una configuración de producción.
- Generación de texto asistida en estaciones de trabajo macOS: útil para borradores, resúmenes y reescritura en flujos donde el coste de una GPU en la nube no está justificado y el volumen de peticiones es moderado.
- Integración en pipelines de Transformers o TGI: los tags indican compatibilidad declarada con estas herramientas, lo que permite incorporar el checkpoint en servicios de generación de texto existentes, siempre que el backend soporte el formato de cuantización.
- Base para ajuste fino o destilación: con licencia Apache 2.0 y pesos en safetensors, el modelo puede servir como punto de partida para experimentos de adaptación sobre el checkpoint base Ornith-1.5-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la aceleración de inferencia reportada por el autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Aceleracion vs. autorregresivo | 2,53x | Apple M5, profundidad D3, 8 bits, group size 32 |
| Profundidad de decodificacion optima | D3 | Verificado por el autor |
| Muestreo | temperature 0.6, top_p 0.95, top_k 20 | Configuracion de verificacion |

No hay datos de MMLU, HumanEval, GSM8K ni de latencia absoluta o throughput en tokens por segundo.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 11,5 GB, por lo que se necesita al menos esa cantidad de memoria libre para cargar los pesos en 8 bits; conviene reservar margen adicional para el contexto y el runtime.
- Hardware verificado: Apple M5 con MLX. No se documenta compatibilidad con otras plataformas.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles en la información proporcionada; el formato está orientado a Apple Silicon.
- GPU de consumo: el modelo podría caber en GPUs con 16 GB o más de VRAM si el runtime lo soporta, pero no hay confirmación oficial de ello.
- Opciones de despliegue: runtime MTPLX (comandos `mtplx pull` y `mtplx start chat`), además de los tags que declaran Transformers y text-generation-inference. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput absolutos: no disponibles; solo se publica la ganancia relativa de 2,53x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MTPLX-Q8G32 | 9,41 B | no disponible | 8 bits, GS32 | Apache 2.0 | Hugging Face, 13 descargas |
| ornith-ai/Ornith-1.5-9B | no disponible | no disponible | pesos originales | no disponible | checkpoint base referenciado |
| Variante MTPLX con GS64 | no disponible | no disponible | 8 bits, GS64 | Apache 2.0 | mencionada en la model card como mas rapida y de menor calidad |

No se dispone de información suficiente para comparar con alternativas de otros autores en la misma categoría de tamaño o tarea.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, comportamiento multilingüe ni tasas de alucinación; no hay evaluación independiente publicada.
- El rendimiento de 2,53x procede de una única verificación del autor en un Apple M5; no se ha replicado en otros equipos ni con otras profundidades de decodificación.
- El group size 32 se describe como más lento que el 64, de modo que la elección de esta variante prioriza calidad sobre velocidad.
- La cuantización de 8 bits puede introducir degradación respecto al checkpoint original, y no se publican métricas de calidad que la cuantifiquen.
- El repositorio declara compatibilidad con Transformers y TGI, pero el flujo documentado y verificado es exclusivamente el runtime MTPLX sobre MLX; el soporte en otros backends no está confirmado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y la licencia del modelo base ornith-ai/Ornith-1.5-9B antes de desplegar en producción.
- Con solo 13 descargas y ninguna interacción, no existe comunidad que haya validado el modelo; trátese como un artefacto experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlatFootInternational/Ornith-1.5-9B-MTPLX-Q8G32
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Herramienta MTPLX Forge: https://github.com/youssofal/MTPLX
- Registro de verificación: archivo `mtplx_runtime.json` dentro del repositorio
