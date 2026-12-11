# mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-GGUF

## Resumen

Este repositorio contiene cuantizaciones estáticas en formato GGUF del modelo `Ravindudil5han/llama-3-8b-instruct-abliterated-Orthogonalized`, un derivado de Llama 3 8B Instruct que ha sido sometido a un proceso de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) combinado con ortogonalización de pesos. El trabajo de cuantización lo realiza mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad de inferencia local. El modelo base subyacente es Llama 3 8B Instruct de Meta, con 8.030.261.248 parámetros totales.

La propuesta del modelo es de naturaleza experimental y orientada a la investigación en seguridad e interpretabilidad mecanicista: se busca un modelo que mantenga las capacidades del Instruct original pero sin las capas de rechazo aprendidas durante el alineamiento. Las etiquetas del repositorio (`mechanistic-interpretability`, `ai-safety`, `activation-steering`, `weight-orthogonalization`, `abliterated`) reflejan ese enfoque. El resultado es un modelo conversacional en inglés, sin censura integrada, cuya calidad y estabilidad dependen del proceso de modificación aplicado.

Es relevante ahora porque la comunidad de inferencia local demanda versiones GGUF de modelos modificados para ejecutarlos en hardware de consumo, y porque el debate sobre abliteration y control de comportamiento en modelos abiertos está muy activo. Conviene subrayar que este repositorio es únicamente una redistribución cuantizada: no aporta arquitectura ni entrenamiento propios, sino los pesos del modelo base en distintos niveles de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), derivado modificado mediante abliteration y ortogonalización de pesos |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta 8.192 tokens, dato no confirmado para este derivado) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en formato Hugging Face/safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 8B: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de 128.256 entradas. Sobre esa base, el autor del modelo original aplicó dos técnicas de modificación post-entrenamiento. La primera es la abliteration, que consiste en identificar la dirección de activación asociada al rechazo (calculada a partir de pares de prompts dañinos/inocuos) y restarla de los pesos o de las activaciones durante la inferencia. La segunda es la ortogonalización de pesos, que proyecta los pesos modificados para eliminar componentes en la dirección de rechazo, buscando preservar las capacidades originales mientras se suprime el comportamiento de negativa.

No se dispone de información sobre el volumen de datos de entrenamiento adicional, la composición del dataset, ni si hubo fases de RLHF o DPO posteriores a la modificación. El proceso de abliteration no requiere reentrenamiento completo, sino cálculos sobre activaciones y ajustes de pesos, por lo que el modelo hereda el entrenamiento original de Llama 3 8B Instruct (preentrenamiento masivo más ajuste supervisado y RLHF de Meta). El repositorio de mradermacher añade únicamente la conversión a GGUF y la cuantización estática en los niveles listados.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, heredada de Llama 3 8B Instruct.
- Razonamiento general, respuesta a preguntas y resumen de documentos.
- Generación de código y explicaciones técnicas, con calidad propia de un modelo de 8B.
- Matemáticas básicas e intermedias, sin garantías de precisión en problemas complejos.
- Capacidad reducida o nula de rechazo ante peticiones que el modelo original bloquearía, por el proceso de abliteration.
- Soporte de etiquetas de rol de chat propias de Llama 3 (system, user, assistant) a través del tokenizador original.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito (thinking) en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card, aunque el modelo base tiene cierto multilingüismo residual no garantizado.

## Casos de uso

- Investigación en interpretabilidad mecanicista: estudiar cómo se representa el rechazo en el espacio de activaciones comparando este modelo con el Instruct original, gracias a que la modificación es explícita y documentada en las etiquetas.
- Evaluación de seguridad de modelos abiertos: analizar la eficacia de la abliteration y la ortogonalización como técnicas de eliminación de salvaguardas, midiendo qué comportamientos se recuperan y cuáles se pierden.
- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M (5,0 GB) y Q4_K_S (4,8 GB) permiten ejecutar el modelo en GPUs con 8 GB de VRAM o en CPU con RAM suficiente mediante llama.cpp u Ollama.
- Generación de texto creativo sin restricciones temáticas: útil en entornos de escritura donde el modelo original aplicaría negativas, siempre con revisión humana y dentro de marcos legales y éticos.
- Prototipado rápido de asistentes conversacionales en inglés: el formato GGUF facilita el despliegue en estaciones de trabajo sin infraestructura de servidores GPU dedicados.
- Docencia y demostraciones sobre alineamiento: ilustrar en un aula o laboratorio la diferencia entre un modelo alineado y uno abliterated, usando las cuantizaciones ligeras para reducir costes de cómputo.
- Pruebas de robustez y red teaming controlado: generar respuestas que un modelo alineado rechazaría para evaluar filtros y clasificadores de contenido posteriores en un pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio de cuantización no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo original. Tampoco se documenta la degradación de calidad introducida por la abliteration ni por los distintos niveles de cuantización, más allá de las notas cualitativas del autor sobre los tipos de quant (por ejemplo, Q4_K_S y Q4_K_M marcados como "fast, recommended", Q6_K como "very good quality" y Q8_0 como "fast, best quality").

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K unos 3,3 GB; Q3_K_M unos 4,1 GB; IQ4_XS unos 4,6 GB; Q4_K_M unos 5,0 GB; Q5_K_M unos 5,8 GB; Q6_K unos 6,7 GB; Q8_0 unos 8,6 GB; f16 unos 16,2 GB. Hay que añadir espacio para el contexto KV cache, que crece con la longitud de la ventana utilizada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs de datacenter como A100 o H100 para las cuantizaciones más altas o para mayor throughput. Las cuantizaciones Q4 caben en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) con contexto moderado.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando Q4_K_M o inferiores; en 6 GB conviene bajar a Q3_K_M o IQ4_XS con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El repositorio está etiquetado como `endpoints_compatible`, por lo que también puede servirse mediante endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dependen del hardware, del backend y del nivel de cuantización; en la práctica, un modelo de 8B en Q4_K_M suele generar entre 20 y 50 tokens por segundo en GPUs de consumo modernas, pero esta cifra es orientativa y no está confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-GGUF | 8,03 B | no disponible | llama3 | GGUF | Derivado abliterated y ortogonalizado, solo inglés |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 tokens | llama3 | safetensors, GGUF (comunidad) | Modelo original alineado, referencia de calidad |
| mlabonne/Meta-Llama-3-8B-Instruct-abliterated | 8,03 B | 8.192 tokens | llama3 | safetensors, GGUF (comunidad) | Abliteration estándar sin ortogonalización |
| huihui-ai/Llama-3-8B-Instruct-abliterated | 8,03 B | 8.192 tokens | llama3 | safetensors, GGUF (comunidad) | Variante popular de abliteration |

La comparación con el Instruct original es la más informativa: comparten arquitectura y tokenizador, pero difieren en el comportamiento de rechazo y, potencialmente, en la calidad de las respuestas tras la modificación. Las variantes de otros autores permiten contrastar metodologías de abliteration, aunque no se dispone de benchmarks que cuantifiquen las diferencias.

## Limitaciones y advertencias

- El proceso de abliteration elimina o reduce las salvaguardas del modelo original, por lo que puede generar contenido dañino, sesgado o ilegal si se le solicita. No es apto para despliegues públicos sin filtros adicionales.
- Riesgo elevado de alucinación, inherente a los modelos de 8B y potencialmente agravado por la modificación de pesos, que puede degradar la coherencia en tareas de razonamiento.
- La ortogonalización de pesos puede introducir pérdida de capacidades no documentada; no hay benchmarks que confirmen que el rendimiento se mantiene respecto al Instruct original.
- Idiomas: la model card declara únicamente inglés; el uso en castellano u otros idiomas no está garantizado y probablemente degrade la calidad.
- Licencia Llama 3 Community License: permite uso comercial con restricciones (límite de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo "Llama 3"), pero la modificación abliterated puede incumplir cláusulas de uso aceptable de la licencia original; conviene revisar los términos antes de cualquier uso en producción.
- El repositorio es una cuantización de terceros: el autor de la cuantización no es el autor del modelo base ni del derivado, y no ofrece garantías sobre el comportamiento del modelo.
- No se documenta soporte de tool calling, agentes ni contexto largo más allá del heredado del modelo base, por lo que no es adecuado para pipelines de agentes complejos sin verificación previa.
- Fecha de creación del repositorio inusualmente futura en los metadatos (2026-12-08), lo que sugiere posibles inconsistencias en la información del Hub; conviene verificar la integridad de los archivos antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-GGUF
- Modelo base (derivado): https://huggingface.co/Ravindudil5han/llama-3-8b-instruct-abliterated-Orthogonalized
- Cuantizaciones imatrix del mismo modelo: https://huggingface.co/mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-i1-GGUF
- Página de resumen del autor para este modelo: https://hf.tst.eu/model#llama-3-8b-instruct-abliterated-Orthogonalized-GGUF
- Guía de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Modelo original de Meta: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
