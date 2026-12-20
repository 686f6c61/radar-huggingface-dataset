# mradermacher/raiw-text-rewriter-12b-GGUF

## Resumen

`mradermacher/raiw-text-rewriter-12b-GGUF` es la colección de cuantizaciones GGUF del modelo `wiltodelta/raiw-text-rewriter-12b`, un modelo de 11,9 mil millones de parámetros especializado en reescritura de texto con transferencia de estilo factual. Su propósito principal es el "humanizado" de texto generado por IA: reescribir pasajes manteniendo el contenido factual pero alterando el estilo para que no sea detectable como producción automática, algo que la model card asocia explícitamente con la eliminación de marcas de agua de IA y la evasión de detectores como GPTZero.

El modelo base está etiquetado como familia Gemma 4 y se ha afinado mediante DPO (Direct Preference Optimization) sobre el conjunto de datos `wiltodelta/ai-text-humanizer-bench`. Soporta nueve idiomas (inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano) y se publica bajo licencia Apache 2.0.

Esta ficha cubre específicamente la variante GGUF de mradermacher, que permite ejecutar el modelo en llama.cpp, Ollama y otros motores compatibles con GGUF, con cuantizaciones desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB). Es relevante ahora porque ofrece una vía práctica de despliegue local de un modelo de reescritura multilingüe de tamaño medio, aunque su caso de uso principal plantea consideraciones éticas y de política de uso que conviene evaluar antes de adoptarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según la etiqueta `gemma4` de la model card) |
| Parámetros totales | 11.907.350.576 (11,9 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (también existen variantes i1/imatrix en otro repositorio) |
| Idiomas soportados | Inglés (en), ruso (ru), alemán (de), francés (fr), español (es), portugués (pt), chino (zh), japonés (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas de `wiltodelta/raiw-text-rewriter-12b`) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como perteneciente a la familia Gemma 4 (`gemma4`), con arquitectura transformer de 11,9 B de parámetros. No se proporcionan detalles sobre número de capas, dimensión de atención, mecanismos de atención (por ejemplo, si usa atención lineal o decodificación especulativa) ni longitud de contexto máxima.

El entrenamiento se realizó mediante DPO (Direct Preference Optimization), según la etiqueta `dpo` de la model card, sobre el dataset `wiltodelta/ai-text-humanizer-bench`. Este dataset está orientado a evaluar y entrenar la reescritura de texto generado por IA hacia un estilo más humano. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases previas de SFT o RLHF. La tarea se enmarca como "style-transfer factual", es decir, cambio de estilo preservando los hechos.

## Capacidades

- Reescritura de texto y parafraseado con transferencia de estilo (style transfer) manteniendo el contenido factual.
- Humanización de texto generado por IA, orientada a reducir la detectabilidad automática.
- Soporte multilingüe en nueve idiomas: en, ru, de, fr, es, pt, zh, ja, ko.
- Modo conversacional (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Reescritura de borradores editoriales: el modelo puede reformular textos generados por asistentes de IA para adaptarlos a un tono más natural antes de publicación, manteniendo los hechos intactos gracias a su enfoque de style-transfer factual.
- Localización de contenido multilingüe: con soporte para nueve idiomas, puede reescribir un texto en español, francés o alemán preservando el significado y ajustando el registro, útil en flujos de traducción y adaptación.
- Normalización de estilo en bases de contenido: equipos que mantienen corpus con mezcla de textos humanos y generados pueden homogeneizar el registro de los documentos antes de indexarlos o publicarlos.
- Evaluación de detectores de IA: investigadores que estudian la robustez de clasificadores como GPTZero pueden usar el modelo para generar pares de texto original/reescrito y medir la tasa de evasión.
- Generación de datos sintéticos para entrenamiento: el modelo puede producir variantes estilísticas de un mismo pasaje para aumentar datasets de parafraseado o de detección de texto generado.
- Despliegue local en entornos con requisitos de privacidad: al estar disponible en GGUF, puede ejecutarse en estaciones de trabajo sin conexión mediante llama.cpp u Ollama, procesando documentos sensibles sin enviarlos a servicios en la nube.
- Prototipado de asistentes de redacción: integrado en una interfaz conversacional, puede sugerir reformulaciones de párrafos concretos en un flujo de edición interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente referencia el dataset `wiltodelta/ai-text-humanizer-bench` como material de entrenamiento/evaluación, sin incluir métricas numéricas (MMLU, HumanEval, GSM8K ni métricas específicas de humanización como tasas de detección).

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K (4,9 GB): aproximadamente 5-6 GB de VRAM.
  - Q3_K_M (6,2 GB): aproximadamente 6,5-7,5 GB.
  - Q4_K_M (7,5 GB): aproximadamente 8-9 GB, recomendado por el cuantizador.
  - Q5_K_M (8,6 GB): aproximadamente 9-10 GB.
  - Q6_K (9,9 GB): aproximadamente 10,5-11,5 GB.
  - Q8_0 (12,8 GB): aproximadamente 13-14 GB.
- GPU recomendadas: para Q8_0 o Q6_K, GPU con 16 GB o más (RTX 4080, RTX 4090, A100, H100). Para Q4_K_M, una RTX 3060 de 12 GB o RTX 4070 de 12 GB es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con cuantizaciones Q3 o Q4_K_S, y en tarjetas de 12 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta `ollama`), motores compatibles con GGUF; la model card menciona también MLX (etiqueta `mlx`) para el ecosistema de Apple.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. A continuación se indica únicamente lo que puede contrastarse con los datos disponibles:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| raiw-text-rewriter-12b (GGUF) | 11,9 B | No disponible | Apache 2.0 | GGUF | Especializado en reescritura/humanización, 9 idiomas |
| Modelos comparables de reescritura | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas concretas en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al tratarse de un modelo afinado con DPO sobre un dataset concreto, puede heredar sesgos de ese corpus.
- Riesgo de alucinación: aunque la tarea es de transferencia de estilo factual, no hay evaluación publicada que garantice la fidelidad factual tras la reescritura; conviene validar el contenido en aplicaciones sensibles.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada. El soporte multilingüe se declara para nueve idiomas, pero no se aportan métricas por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caso de uso declarado (eliminación de marcas de agua de IA y evasión de detectores como GPTZero) puede entrar en conflicto con políticas de uso de plataformas, términos de servicio de terceros o normativas de transparencia sobre contenido generado por IA. Es responsabilidad del desplegador evaluar la legalidad y la ética del uso.
- Caveats para producción: la model card no documenta el contexto máximo, el rendimiento por idioma ni métricas de calidad; antes de desplegar en producción conviene realizar una evaluación propia con datos del dominio. Las cuantizaciones Q2_K y Q3_K_M están marcadas por el cuantizador como de menor calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/raiw-text-rewriter-12b-GGUF
- Modelo base: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/raiw-text-rewriter-12b-i1-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#raiw-text-rewriter-12b-GGUF
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
