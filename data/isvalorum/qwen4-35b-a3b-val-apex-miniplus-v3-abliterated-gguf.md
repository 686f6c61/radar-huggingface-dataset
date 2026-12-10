# IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B realizada por IsValorum, un autor independiente que publica la serie VAL-APEX de cuantizaciones optimizadas con imatrix. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, con 35B de parámetros nominales y aproximadamente 3B activos por token, lo que lo sitúa en la categoría de modelos eficientes de gran capacidad. El repositorio pesa 150 GB e incluye múltiples niveles de cuantización, con la variante MiniPlus V3 ocupando 14,39 GiB sin NGRAM y 25,12 GiB en configuración de dos shards.

La particularidad de esta versión es que incorpora una ablación de la capa de rechazo mediante la herramienta Heretic, que aplica una modificación quirúrgica conservadora del flujo residual en BF16 nativo. Según la model card, se logra una reducción de rechazos de aproximadamente el 80% (20,0% de aciertos residuales de palabras clave frente al 75,0% de la línea base) con una divergencia KL de 0,1515. La ablación afecta únicamente a `attn.o_proj` y `linear_attn.out_proj` (pico 2,07, suelo 1,07), mientras que los 256 expertos enrutados, las hiperconexiones `hc_*`, los embeddings `ple`/NGRAM, los estados SSM de DeltaNet y los routers permanecen intactos.

El modelo se distribuye bajo licencia Apache 2.0, está pensado para su uso con llama.cpp y es compatible con el agente de escritorio V-Agent del mismo autor. Con 33.972 descargas y 24 likes en el momento de la consulta, es una opción relevante para quienes buscan ejecutar localmente un MoE de gran tamaño con capacidades multimodales (image-text-to-text) y un comportamiento menos restrictivo en cuanto a rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con componentes DeltaNet SSM, hiperconexiones y embeddings NGRAM/PLE |
| Parametros totales | 55.518.065.792 (según safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix; niveles MiniPlus V3 (14,39 GiB sin NGRAM / 25,12 GiB en 2 shards), NanoPlus V3 (11,58 GiB / 22,30 GiB), MicroPlus V3 (9,94 GiB / 20,67 GiB) y referencia BF16 (103,46 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 55.518 millones de parámetros totales y aproximadamente 3B activos por token. La arquitectura incorpora componentes híbridos poco habituales: estados SSM de DeltaNet, hiperconexiones `hc_*`, embeddings `ple` y NGRAM, y un total de 256 expertos enrutados. Esta combinación sugiere un diseño que busca eficiencia computacional en inferencia manteniendo una capacidad de representación elevada, aunque la información proporcionada no detalla la composición exacta del dataset de entrenamiento ni el número de tokens utilizados.

La versión aquí descrita es una cuantización GGUF con imatrix realizada por IsValorum, no un modelo entrenado desde cero. Sobre el modelo base se aplica una ablación de rechazo mediante Heretic, una técnica de modificación quirúrgica del flujo residual en BF16 nativo que actúa sobre las proyecciones de salida de atención (`attn.o_proj` y `linear_attn.out_proj`) con un pico de 2,07 y un suelo de 1,07, dejando prácticamente intactas las proyecciones `mlp.down_proj` (0,01–0,06). La divergencia KL resultante es de 0,1515, lo que indica una alteración moderada de la distribución de salida respecto al modelo original. No se especifica si el modelo base utilizó RLHF o DPO, ni se detalla la composición del dataset de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado image-text-to-text, lo que implica soporte de entrada de imágenes junto a texto.
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Procesamiento multimodal de imagen y texto (según el pipeline_tag del repositorio).
- Comportamiento con rechazos reducidos: aproximadamente 80% de no rechazo en pruebas de palabras clave, orientado a usos donde el modelo base rechazaría peticiones.
- Compatibilidad con llama.cpp en CUDA, Vulkan y CPU, lo que facilita el despliegue local.
- Integración con V-Agent, agente de escritorio que aporta tool calling mediante siete servidores MCP (ficheros, comandos, búsqueda web DuckDuckGo, navegador autónomo, herramientas de escritorio, descargas HTTP y Hugging Face).
- Soporte de flujos agénticos multi-paso a través de V-Agent, con modos de acceso, aprobaciones por acción y espacios de trabajo aislados.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia conversacional local con contexto multimodal: el modelo acepta entradas de imagen y texto, por lo que puede emplearse en un asistente de escritorio que describa capturas de pantalla, diagramas o documentos escaneados y responda en lenguaje natural, ejecutándose íntegramente en local mediante llama.cpp.
- Agente de escritorio automatizado: integrado en V-Agent, puede orquestar los siete servidores MCP para leer ficheros, ejecutar comandos, buscar en la web con DuckDuckGo y descargar recursos, con aprobaciones por acción y espacios de trabajo aislados que limitan el radio de impacto.
- Generación y revisión de código en pipelines locales: al ser compatible con llama.cpp y con el agente V-Agent, puede conectarse a flujos de comprobación de sintaxis y validación HTML en tiempo de ejecución que el agente ya incorpora, útil para entornos de desarrollo sin conexión.
- Investigación sobre alineación y rechazos: la variante abliterated, con una reducción de rechazos del ~80% y una divergencia KL de 0,1515, sirve para estudiar el comportamiento de modelos MoE cuando se relajan las capas de rechazo, comparando la versión ablacionada con la base MiniPlus V3.
- Procesamiento de documentos con imágenes en local: gracias a su naturaleza image-text-to-text y a los tamaños MicroPlus (9,94 GiB) y NanoPlus (11,58 GiB), puede desplegarse en estaciones de trabajo con GPU de consumo para extraer información de facturas, formularios o capturas.
- Despliegue en hardware limitado con cuantizaciones agresivas: la variante MicroPlus V3 de 9,94 GiB sin NGRAM permite ejecutar un MoE de 55B parámetros totales en GPU de 12–16 GB de VRAM, adecuado para prototipos y demos.
- Automatización de navegación y extracción web: el navegador autónomo y la lectura de páginas de V-Agent, combinados con el modelo, permiten construir flujos de recopilación de datos y verificación de contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas del proceso de ablación: reducción de rechazos del ~80% (20,0% de aciertos residuales de palabras clave frente al 75,0% de la línea base), divergencia KL de 0,1515 y pico de atención de 2,07 en `attn.o_proj`/`linear_attn.out_proj`.

## Requisitos de hardware

- VRAM estimada para inferencia: MicroPlus V3 ~9,94 GiB (sin NGRAM), NanoPlus V3 ~11,58 GiB, MiniPlus V3 ~14,39 GiB; las configuraciones con NGRAM en dos shards requieren 20,67 GiB, 22,30 GiB y 25,12 GiB respectivamente.
- GPU recomendadas: para MicroPlus y NanoPlus, GPU de consumo con 12–16 GB (RTX 4070 Ti, RTX 4080, RTX 4090); para MiniPlus con NGRAM, 24 GB o más (RTX 4090, RTX A6000); para la referencia BF16 (103,46 GiB), GPU de数据中心 como A100 80 GB en múltiples unidades o H100.
- Cabe en GPU de consumo: sí, en las variantes MicroPlus y NanoPlus; MiniPlus sin NGRAM cabe en 16 GB con margen ajustado.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (con motores llama.cpp, Strata/PolyStrata y Strata Rust/RustingStrata, y Project Maya opcional), e importación desde LM Studio o Unsloth Studio según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated (este) | 55,5B | ~3B | No disponible | Apache 2.0 | GGUF | Ablación Heretic, ~80% no rechazo, KL 0,1515 |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 (base) | 55,5B | ~3B | No disponible | Apache 2.0 | GGUF | Sin ablación; referencia directa del mismo autor |
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated | 55,5B | ~3B | No disponible | Apache 2.0 | GGUF | Cuantización más agresiva (11,58 GiB), misma ablación |
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 Abliterated | 55,5B | ~3B | No disponible | Apache 2.0 | GGUF | La más compacta (9,94 GiB), misma ablación |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de otros autores.

## Limitaciones y advertencias

- La ablación de rechazo reduce la tasa de negativas del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado, inseguro o no verificado en entornos de producción sin filtros adicionales.
- La divergencia KL de 0,1515 respecto al modelo original implica una alteración medible de la distribución de salida; pueden aparecer degradaciones sutiles en tareas que dependían del comportamiento original.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual para esta variante.
- La información sobre idiomas soportados no está disponible, por lo que no se puede garantizar un rendimiento uniforme fuera del inglés o del chino.
- La longitud de contexto no se especifica en la información proporcionada; debe verificarse antes de diseñar aplicaciones que dependan de ventanas largas.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante ablacionada puede conllevar implicaciones legales y de reputación según la jurisdicción y el sector; conviene revisar las políticas de uso aceptable del modelo base.
- El repositorio ocupa 150 GB, lo que exige planificación de almacenamiento y ancho de banda para su descarga.
- El modelo está pensado para llama.cpp; otros motores (vLLM, TGI) no están confirmados como compatibles en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante base MiniPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Referencia BF16 ablacionada: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- V-Agent (agente de escritorio): https://github.com/IsValorum/V-Agent
- Descarga de V-Agent para Windows: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
