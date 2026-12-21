# jnsn4/avito-2026

## Resumen

`jnsn4/avito-2026` es un conjunto de pesos de inferencia publicado en Hugging Face por el usuario jnsn4, etiquetado con las categorías `avito` y `price-extraction`. Según la model card, se trata de «los pesos de la mejor arquitectura para extraer el precio del comprador a partir de una conversación» (traducción del ruso), es decir, un modelo orientado a una tarea muy concreta de extracción de información estructurada sobre diálogos de la plataforma de clasificados Avito.

El repositorio ocupa 21,3 GB en formato safetensors, lo que sugiere un modelo de tamaño medio-grande, aunque no se especifica ni la arquitectura, ni el número de parámetros, ni la longitud de contexto. La model card es mínima (cuatro líneas) y remite a una estructura de directorios de un proyecto privado (`models/`, `outputs/checkpoints/`, `outputs/stack32/`, `data/processed/`) y a un script `restore.py` para descargar los diálogos crudos, que no se incluyen en el repositorio.

Su relevancia es limitada fuera de su nicho: no hay pipeline declarado, no hay idiomas declarados, no hay benchmarks ni documentación de entrenamiento, y la licencia es «other» sin texto visible. Es un artefacto de investigación reproducible solo parcialmente, útil como referencia para quien trabaje en extracción de precios en conversaciones, pero no un modelo listo para producción sin trabajo adicional de inspección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card está en ruso y la tarea es sobre conversaciones de Avito, pero no se declara lista de idiomas) |
| Licencia | other (sin texto de licencia visible en la información disponible) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 21,3 GB |
| Pipeline declarado | no disponible |
| Tarea | extracción de precio del comprador a partir de conversaciones (price extraction) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo: la model card solo menciona «la mejor arquitectura» sin especificar si es un transformer decoder-only, un encoder para clasificación/extracción, un modelo híbrido o cualquier otra variante. Tampoco se indica el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea técnicas como atención lineal o decodificación especulativa.

Respecto al entrenamiento, no hay datos sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO o supervisión fina. La referencia a `data/processed/` y a un script `restore.py` indica que el autor trabaja con un corpus de diálogos crudos descargados aparte, pero no se documenta su tamaño, procedencia exacta ni proceso de anotación. La carpeta `outputs/stack32/` sugiere algún tipo de ensamblado o apilado de 32 componentes o checkpoints, aunque no se explica en la model card.

## Capacidades

- Extracción de precio del comprador a partir de conversaciones: es la única capacidad declarada explícitamente en la model card.
- Procesamiento de diálogos: la tarea implica manejar texto conversacional multi-turno, aunque no se especifica la longitud máxima soportada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá de la referencia implícita al ruso en la model card.
- No se documentan capacidades de visión, audio, modo de razonamiento ni etiquetas think.

## Casos de uso

- Extracción automática de precios en conversaciones de compraventa: el modelo se usaría para recibir el texto de un diálogo entre comprador y vendedor en Avito y devolver el precio acordado o propuesto por el comprador. Es el caso de uso directamente descrito por el autor.
- Análisis de mercado de segunda mano: procesar en lote conversaciones anonimizadas para construir series de precios por categoría y región, alimentando estudios de evolución de precios.
- Moderación y detección de fraude en clasificados: identificar conversaciones donde el precio declarado difiere del negociado, como señal para revisión humana.
- Automatización de CRM para vendedores profesionales: resumir el precio final de cada conversación y volcarlo a un sistema de gestión de ventas.
- Etiquetado asistido para entrenamiento de modelos mayores: usar las predicciones del modelo como preetiquetas sobre diálogos nuevos, revisadas posteriormente por anotadores.
- Investigación en extracción de información conversacional: servir como línea base reproducible (con las salvedades de licencia y documentación) para comparar arquitecturas en la tarea de extracción de precios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repositorio pesa 21,3 GB en safetensors, por lo que en fp16 el modelo completo requeriría del orden de 21 GB de VRAM solo para los pesos, más memoria para activaciones y contexto; en cuantización de 8 bits bajaría aproximadamente a la mitad y en 4 bits a una cuarta parte, pero no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponibles. Por tamaño de repositorio, un despliegue en fp16 encajaría en A100 40/80 GB, H100 o configuraciones multi-GPU; en consumer GPU solo cabría con cuantización agresiva, y no hay confirmación de que existan pesos cuantizados.
- Cabe en consumer GPU: no confirmado; dependería de cuantización no documentada.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. Al estar en safetensors, sería necesario inspeccionar la arquitectura para determinar el runtime adecuado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable. El modelo no declara arquitectura, tamaño en parámetros ni benchmarks, y la búsqueda web realizada no devuelve resultados relacionados con extracción de precios en conversaciones (los resultados obtenidos tratan sobre marketplaces NFT y no son relevantes).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnsn4/avito-2026 | no disponible | no disponible | no disponible | other | Hugging Face (repo de 21,3 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, entrenamiento, datos, evaluación ni uso previsto más allá de una frase.
- Licencia «other» sin texto visible: no se puede determinar si el uso comercial está permitido; es un riesgo legal relevante antes de cualquier despliegue en producción.
- Ausencia de benchmarks: no hay evidencia publicada de precisión en la tarea de extracción de precios.
- Dependencia de un script externo (`restore.py`) y de una estructura de directorios del proyecto del autor para reproducir el flujo completo; el repositorio no es autocontenido.
- Riesgo de alucinación en la extracción de precios: al no haber métricas ni validación documentada, no se puede descartar que el modelo invente cifras en conversaciones ambiguas.
- Idiomas no declarados: aunque la model card está en ruso y la tarea se asocia a Avito, no se garantiza el comportamiento en otros idiomas.
- Sin pipeline declarado en Hugging Face: la carga automática con `transformers` puede no funcionar sin inspección manual de la configuración.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay señal de comunidad ni de validación externa.
- Fecha de creación declarada en 2026-12-20: conviene verificar la coherencia temporal de los metadatos antes de citar el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/jnsn4/avito-2026
- Resultado de búsqueda web no relacionado con el modelo (marketplaces NFT): https://www.timesofblockchain.com/5-best-multi-chain-nft-marketplaces/
- No se han encontrado papers, blogs, repositorios de código ni demos asociados al modelo en la información disponible.
