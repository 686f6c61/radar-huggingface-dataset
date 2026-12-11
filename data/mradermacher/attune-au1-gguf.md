# mradermacher/Attune-Au1-GGUF

## Resumen

Attune-Au1 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Nivelato Labs, publicado originalmente en formato transformers bajo licencia Apache 2.0. La versión aquí descrita es una cuantización GGUF realizada por mradermacher, pensada para su uso con llama.cpp y herramientas compatibles, lo que permite ejecutar el modelo en hardware más modesto que el requerido por los pesos originales en precisión completa.

El modelo cuenta con 56.376.690.560 parámetros totales (aproximadamente 56,4 mil millones) y está etiquetado por su autor con conceptos como "latent-reasoning", "coconut", "engram" y "adaptive-compute", lo que sugiere un enfoque de razonamiento latente con cómputo adaptativo. Está especializado en inglés y orientado a uso conversacional, con soporte multimodal (los ficheros mmproj incluidos indican capacidad de visión).

La relevancia de esta ficha radica en que la cuantización GGUF facilita el despliegue local y en entornos con recursos limitados, aunque la información pública disponible sobre arquitectura interna, entrenamiento y benchmarks es muy escasa, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (≈56,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantización de los pesos originales en transformers/safetensors) |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo Mixture of Experts (etiqueta "moe") con 56,4 mil millones de parámetros totales, pero no se especifican el número de expertos, los parámetros activos por token ni el mecanismo de enrutamiento. Las etiquetas "latent-reasoning", "coconut" y "engram" apuntan a técnicas de razonamiento en espacio latente y posiblemente a módulos de memoria o representaciones tipo engram, aunque no hay documentación pública que detalle su funcionamiento.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La etiqueta "adaptive-compute" sugiere que el modelo podría ajustar dinámicamente el cómputo por token, pero este extremo no está confirmado en la documentación proporcionada. No se han publicado innovaciones técnicas verificables más allá de las etiquetas mencionadas.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento latente (etiqueta "latent-reasoning"), con posible modo de razonamiento interno no documentado.
- Procesamiento multimodal: los ficheros mmproj incluidos en la cuantización indican soporte de visión (image-text-to-text).
- Cómputo adaptativo (etiqueta "adaptive-compute"), con posible asignación variable de recursos por consulta.
- Uso con llama.cpp y endpoints compatibles (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de código, matemáticas o agentes: no documentadas en la información disponible.

## Casos de uso

- Asistencia conversacional en inglés: el modelo está etiquetado como conversacional y puede gestionar diálogos multi-turno, aunque se desconoce la longitud exacta de contexto soportada.
- Despliegue local con llama.cpp: la disponibilidad de cuantizaciones desde Q2_K hasta Q8_0 y f16 permite ejecutarlo en estaciones de trabajo sin GPU de datacenter, ajustando calidad y consumo de memoria.
- Prototipado de aplicaciones multimodales: los ficheros mmproj Q8_0 y f16 habilitan entrada de imágenes junto a texto, útil para experimentos de captioning o VQA en inglés.
- Investigación sobre razonamiento latente: las etiquetas "coconut" y "latent-reasoning" lo hacen candidato para estudiar técnicas de razonamiento en espacio latente, siempre que se valide su comportamiento real.
- Evaluación de cómputo adaptativo: la etiqueta "adaptive-compute" permite experimentar con cargas variables y medir el impacto en latencia y calidad.
- Integración en pipelines compatibles con endpoints: la etiqueta "endpoints_compatible" facilita su exposición mediante servidores tipo llama.cpp server u OpenAI-compatible.
- Fine-tuning o experimentación sobre el modelo base: al estar bajo Apache 2.0, se puede adaptar, aunque la cuantización GGUF no es el formato ideal para reentrenar (habría que partir del modelo base original).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,4 mil millones de parámetros, en Q4_K_M se estima un consumo aproximado de 32-36 GB (pesos más overhead de contexto); en Q8_0 en torno a 60 GB; en f16 alrededor de 113 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos publicados por el autor.
- GPU recomendadas: para f16 o Q8_0, A100 80 GB o H100; para Q4_K_M, una o varias RTX 4090 (24 GB) con offloading parcial o una A6000 (48 GB).
- ¿Cabe en GPU consumer? En cuantizaciones bajas (Q2_K, Q3_K_S) podría intentarse con 24 GB de VRAM y offloading a RAM, con degradación de calidad y velocidad; en Q4_K_M requiere más de 24 GB o reparto entre GPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama (si se publica la receta), servidores compatibles con endpoints OpenAI, y herramientas que acepten GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, y las etiquetas "qwen4" y "cortical-qwen4" sugieren una posible relación con la familia Qwen, pero no se confirma ni se dispone de cifras para comparar.

## Limitaciones y advertencias

- Información pública muy escasa: no hay datos verificables sobre arquitectura interna, entrenamiento, contexto ni benchmarks.
- Idioma limitado al inglés según la model card; no se garantiza un buen rendimiento en castellano.
- Riesgo de alucinación no cuantificado por falta de evaluaciones publicadas.
- Sesgos desconocidos: al no documentarse la composición del dataset, no se pueden evaluar sesgos de género, raza u otros.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Los cuantos ponderados/imatrix no estaban disponibles en el momento de la publicación según el autor de la cuantización.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (nivelatolabs/Attune-Au1) por si hubiera condiciones adicionales.
- Al ser una cuantización de un modelo reciente y con 0 descargas, no hay validación comunitaria del comportamiento real.
- El modelo base está etiquetado como "qwen4"/"cortical-qwen4", lo que podría implicar restricciones o dependencias de esa familia no reflejadas en la model card.

## Enlaces

- Cuantización GGUF: https://huggingface.co/mradermacher/Attune-Au1-GGUF
- Modelo base: https://huggingface.co/nivelatolabs/Attune-Au1
- Página de descargas del cuantizador: https://hf.tst.eu/model#Attune-Au1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
