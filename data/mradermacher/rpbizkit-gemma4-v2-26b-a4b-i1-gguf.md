# mradermacher/RPBizkit-Gemma4-v2-26B-A4B-i1-GGUF

## Resumen

RPBizkit-Gemma4-v2-26B-A4B-i1-GGUF es un conjunto de cuantizaciones GGUF generadas por mradermacher a partir del modelo de fusión RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B. El modelo base es un merge construido con mergekit (etiqueta ht-mergekit) que combina componentes de la familia Gemma, con 25.233.142.046 parámetros totales según los pesos en safetensors y una nomenclatura "A4B" que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parámetros activos por token.

Este repositorio no contiene el modelo original, sino sus versiones cuantizadas en formato GGUF con calibración imatrix (etiqueta i1), pensadas para inferencia local eficiente con llama.cpp y derivados. La relevancia práctica reside en que permite ejecutar un modelo de ~25B parámetros con un coste de cómputo por token reducido gracias al enrutamiento MoE, y con huellas de memoria que van desde los 8,4 GB de la cuantización IQ1_S hasta los 22,7 GB de Q6_K.

El modelo está etiquetado como vision model en la model card del cuantizador, aunque los ficheros mmproj (proyector multimodal) residen en el repositorio de cuantizaciones estáticas, no en este. La información publicada es escasa: no se detallan datos de entrenamiento, benchmarks ni licencia, y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) segun nomenclatura A4B; fusion via mergekit (ht-mergekit) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es una fusión de modelos construida con mergekit, segun la etiqueta ht-mergekit de la model card. La nomenclatura "26B-A4B" indica 26.000 millones de parámetros totales con 4.000 millones activos, patrón típico de las arquitecturas MoE de la familia Gemma, en las que cada token se enruta únicamente a un subconjunto de expertos. No se especifica la configuración exacta de expertos, el número de capas ni la dimensión oculta.

No hay información publicada sobre el proceso de entrenamiento: ni volumen de tokens, ni composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas adicionales más allá del propio enrutamiento MoE. Las cuantizaciones de este repositorio se generaron con calibración imatrix (fichero de 0,2 GB incluido), lo que mejora la calidad de las cuantizaciones de baja precisión respecto a las estáticas equivalentes, disponibles en el repositorio paralelo RPBizkit-Gemma4-v2-26B-A4B-GGUF.

## Capacidades

- Generación de texto conversacional: la etiqueta conversational indica ajuste para diálogo multi-turno.
- Razonamiento y generación de código: capacidades esperables de la familia Gemma, sin verificación documentada en esta ficha.
- Visión: la model card del cuantizador lo declara vision model, con ficheros mmproj en el repositorio de cuantizaciones estáticas.
- Soporte multimodal condicionado: la inferencia de imagen requiere descargar el proyector desde el repositorio estático y usar un runtime compatible (llama.cpp con soporte mmproj).
- Idiomas: únicamente inglés declarado; el rendimiento en castellano no está documentado.
- Tool calling y function calling: no disponible en la información publicada.
- Modo thinking o razonamiento extendido: no disponible.
- Capacidades de agente multi-paso: no disponible.

## Casos de uso

- Asistente conversacional local en inglés: con la cuantización i1-Q4_K_M (16,9 GB) el modelo cabe en una GPU de 24 GB y ofrece diálogo multi-turno sin depender de APIs externas, adecuado para prototipos y entornos con requisitos de privacidad.
- Despliegue en estaciones de trabajo con una sola GPU consumer: la variante i1-IQ3_M (12,5 GB) permite ejecutar el modelo en tarjetas de 16 GB, útil para pruebas de concepto y evaluación de calidad antes de escalar.
- Procesamiento de documentos con componente visual: descargando el mmproj del repositorio estático, puede emplearse para describir imágenes o extraer información de capturas y figuras en pipelines de documentación técnica.
- Generación de texto por lotes en CPU: las cuantizaciones IQ2 (9,4-10,5 GB) permiten inferencia en servidores sin GPU mediante llama.cpp, con throughput bajo pero suficiente para tareas asíncronas de resumen o clasificación.
- Base para ajuste fino ligero o experimentación con merges: al ser un modelo de fusión, sirve como punto de partida para estudiar el comportamiento de merges MoE y comparar contra el modelo base en safetensors.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 23 variantes más el fichero imatrix, lo que facilita medir la degradación de perplejidad entre niveles de cuantización en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~8,4 GB (i1-IQ1_S) hasta ~22,7 GB (i1-Q6_K), pasando por ~12,5 GB (i1-IQ3_M), ~16,9 GB (i1-Q4_K_M) y ~19,2 GB (i1-Q5_K_M). Añadir margen para el contexto KV cache y, en su caso, el proyector mmproj.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; RTX 4080/A5000 (16 GB) para IQ3_M o Q4_K_S; A100/H100 solo necesarias para servir muchas peticiones concurrentes o contexto muy largo.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con cuantizaciones Q4-Q5; en GPUs de 16 GB con IQ3; en GPUs de 12 GB solo con cuantizaciones IQ2, con pérdida de calidad notable.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio y servidores compatibles con GGUF; vLLM y TGI no consumen GGUF de forma nativa y requerirían el modelo base en safetensors.
- Latencia y throughput: no disponibles. Al ser MoE con ~4B activos, el throughput por token debería ser sustancialmente mayor que el de un denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RPBizkit-Gemma4-v2-26B-A4B-i1-GGUF (este) | 25,2B totales, ~4B activos (segun nomenclatura) | no disponible | no disponible | GGUF | Merge comunitario con calibracion imatrix |
| RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B | 25,2B | no disponible | no disponible | safetensors | Modelo base del que derivan estas cuantizaciones |
| mradermacher/RPBizkit-Gemma4-v2-26B-A4B-GGUF | 25,2B | no disponible | no disponible | GGUF | Cuantizaciones estáticas del mismo modelo base, incluye mmproj |
| Gemma 3 27B (referencia de familia) | 27B densos | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF | Denso, sin enrutamiento MoE; comparación orientativa, no verificada contra este merge |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; verificar la licencia del modelo base y de los componentes fusionados antes de desplegar en producción.
- Etiqueta not-for-all-audiences: el modelo puede generar contenido no apto para todos los públicos; requiere filtrado y moderación en aplicaciones abiertas al usuario.
- Idioma limitado al inglés: el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks publicados no hay forma de cuantificarlo.
- Sesgos desconocidos: al ser un merge comunitario sin documentación de datos de entrenamiento, no se pueden evaluar sesgos de origen.
- Contexto no documentado: se desconoce la ventana máxima; no asumir contextos largos sin probarlo empíricamente.
- Calidad de cuantizaciones extremas: las variantes IQ1 e IQ2 están marcadas por el propio autor como "for the desperate" o "very low quality"; no recomendadas para producción.
- Visión condicionada: los ficheros mmproj no están en este repositorio; requieren descarga adicional desde el repositorio estático.
- Naturaleza de fusión: los merges pueden heredar inconsistencias de sus componentes; conviene validar con evaluaciones propias antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RPBizkit-Gemma4-v2-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/RPBizkit-Gemma4-v2-26B-A4B-GGUF
- Página de resumen de descargas del cuantizador: https://hf.tst.eu/model#RPBizkit-Gemma4-v2-26B-A4B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafo comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
