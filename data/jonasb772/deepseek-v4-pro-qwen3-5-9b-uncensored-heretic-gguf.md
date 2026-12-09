# jonasb772/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic es un modelo de lenguaje de 9.197.093.888 parámetros (aproximadamente 9.200 millones) derivado del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`. La versión aquí descrita es una cuantización estática en formato GGUF publicada por el usuario jonasb772, generada a partir de los ficheros originales mediante la herramienta de cuantización de mradermacher. El nombre del modelo sugiere una destilación de conocimiento desde DeepSeek combinada con la arquitectura Qwen 3.5 y un proceso de "abliteration" (eliminación de capas de rechazo) que da lugar a una variante sin censura.

El modelo está etiquetado con los descriptores `reasoning`, `distillation`, `sft`, `rl`, `gspo`, `mtp`, `math`, `stem`, `tool-use` y `function-calling`, lo que indica que ha sido entrenado con supervisión fina, aprendizaje por refuerzo (posiblemente con GSPO) y multi-token prediction, orientado a tareas de razonamiento, matemáticas, ciencia, tecnología e ingeniería y uso de herramientas. Soporta seis idiomas: inglés, chino, coreano, japonés, español y ruso.

La relevancia de esta ficha radica en que ofrece una alternativa de 9B parámetros con licencia Apache 2.0, cuantizada en múltiples formatos GGUF (desde Q2_K hasta f16), lo que permite su despliegue en hardware de consumo. No obstante, se trata de un modelo derivado de un autor no oficial (`xtools-at`) y cuantizado por un tercero (`jonasb772` / `mradermacher`), por lo que la trazabilidad y la documentación técnica original son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, según tags `qwen3_5`) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas del repositorio, que apuntan a una base Qwen 3.5 (`qwen3_5`) con técnicas de destilación desde DeepSeek. Los tags `sft`, `rl` y `gspo` indican un pipeline de entrenamiento que combina supervisión fina con aprendizaje por refuerzo, probablemente usando Group Sequence Policy Optimization (GSPO), una variante de optimización de política para modelos de razonamiento. El tag `mtp` sugiere multi-token prediction, una técnica que permite predecir varios tokens por paso y acelerar la decodificación.

El proceso de "heretic" / "abliterated" / "uncensored" implica la modificación de los pesos para eliminar o reducir los mecanismos de rechazo aprendidos durante el alineamiento, lo que da como resultado un modelo que responde a un espectro más amplio de peticiones sin las negativas típicas de los modelos alineados. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles exactos del proceso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno en seis idiomas (inglés, chino, coreano, japonés, español y ruso).
- Razonamiento explícito: el tag `reasoning` y la mención de etiquetas think en la model card indican soporte de modo de pensamiento con cadenas de razonamiento.
- Matemáticas y STEM: entrenado específicamente para tareas de matemáticas, ciencia, tecnología e ingeniería.
- Generación de código y uso de herramientas: soporte de `tool-use` y `function-calling` para integración en pipelines y agentes.
- Capacidades multimodales: la presencia de ficheros `mmproj` (multi-modal projection) sugiere soporte de entrada de imágenes, aunque no se detalla en la model card.
- Razonamiento multi-paso y agentes: los tags de RL y GSPO apuntan a entrenamiento para tareas de razonamiento extendido.
- Modo sin censura: el proceso de abliteration reduce los rechazos, permitiendo respuestas a peticiones que los modelos alineados rechazarían.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno en español, inglés, chino, coreano, japonés y ruso, lo que lo hace adecuado para entornos de soporte multilingüe con despliegue local en GGUF.
- **Generación de código en producción**: gracias al soporte de tool calling y function calling, puede integrarse en pipelines de CI/CD para autocompletar código, generar tests o revisar parches, ejecutándose en servidores con GPU de consumo.
- **Razonamiento matemático y STEM**: útil para tutores automáticos, resolución de problemas paso a paso y verificación de cálculos en entornos educativos o de investigación, aprovechando su entrenamiento específico en math y stem.
- **Agentes autónomos de múltiples pasos**: el modo de razonamiento y el soporte de tool use permiten construir agentes que planifican, invocan APIs y ejecutan tareas encadenadas con contexto conversacional.
- **Investigación sobre alineamiento y seguridad**: al ser una variante "uncensored" y "abliterated", sirve como objeto de estudio para analizar cómo la eliminación de capas de rechazo afecta al comportamiento del modelo y a los sesgos residuales.
- **Despliegue en hardware de consumo**: las cuantizaciones Q4_K_M (5,9 GB) y Q5_K_M (6,7 GB) permiten ejecutar el modelo en GPUs consumer de 8-12 GB de VRAM mediante llama.cpp u Ollama, ideal para prototipado local y entornos sin acceso a la nube.
- **Procesamiento multimodal local**: con los ficheros mmproj, puede emplearse para tareas de descripción de imágenes o VQA en entornos con recursos limitados, aunque la documentación al respecto es escasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (según cuantización GGUF):
  - Q2_K: ~4,0 GB
  - Q3_K_M: ~4,8 GB
  - Q4_K_M: ~5,9 GB
  - Q5_K_M: ~6,7 GB
  - Q6_K: ~7,7 GB
  - Q8_0: ~9,9 GB
  - f16: ~18,5 GB
  - mmproj (para multimodal): +0,7 a 1,0 GB adicionales
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. Para cuantizaciones Q4/Q5 basta una GPU consumer de 8-12 GB; para f16 se recomienda una GPU de 24 GB o superior.
- **¿Cabe en GPU consumer?**: sí, en la mayoría de cuantizaciones (Q2_K a Q8_0) cabe en GPUs de 8-16 GB. La versión f16 requiere 24 GB o más.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI), vLLM (con soporte GGUF limitado), y transformers con el modelo base en safetensors.
- **Latencia y throughput estimados**: no disponible. Dependerá del hardware y de la cuantización; las variantes Q4_K_S y Q4_K_M están marcadas como "fast, recommended" por el cuantizador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (este) | ~9,2B | no disponible | Apache 2.0 | GGUF, safetensors | Variante sin censura, multilingüe (6 idiomas), tool use |
| Qwen 2.5 7B Instruct | ~7,6B | 128K (típico) | Apache 2.0 | safetensors, GGUF | Base ampliamente documentada, alineada |
| Llama 3.1 8B Instruct | ~8B | 128K | Llama 3.1 Community | safetensors, GGUF | Ecosistema maduro, multilingüe limitado |
| Mistral 7B Instruct | ~7,3B | 32K | Apache 2.0 | safetensors, GGUF | Referencia en eficiencia, sin modo razonamiento nativo |

La comparativa es orientativa: no se dispone de datos de benchmarks del modelo evaluado, por lo que no es posible comparar rendimiento numérico con las alternativas. La principal diferencia es su naturaleza "uncensored" y su entrenamiento orientado a razonamiento y STEM, frente a los modelos alineados de propósito general.

## Limitaciones y advertencias

- **Sesgos conocidos**: al ser una variante "abliterated" y "uncensored", es probable que los sesgos presentes en los datos de entrenamiento se manifiesten sin los filtros de rechazo habituales, lo que puede dar lugar a respuestas ofensivas, sesgadas o inapropiadas.
- **Riesgo de alucinación**: como todo modelo de 9B, puede generar información falsa con aparente seguridad, especialmente en tareas de razonamiento complejo o dominios especializados.
- **Limitaciones de contexto e idioma**: no se especifica la longitud de contexto; los idiomas soportados son seis, pero el rendimiento en español, ruso, coreano y japonés puede ser inferior al de inglés y chino.
- **Restricciones de licencia**: la licencia Apache 2.0 permite uso comercial, pero el modelo base es un derivado no oficial de DeepSeek y Qwen; conviene verificar la licencia del modelo original y de los datos de entrenamiento antes de un despliegue comercial.
- **Trazabilidad limitada**: el modelo ha sido cuantizado por un tercero (`jonasb772` / `mradermacher`) a partir de un modelo base de autor no oficial (`xtools-at`); no hay documentación técnica detallada ni benchmarks publicados.
- **Caveat para producción**: la ausencia de filtros de rechazo hace desaconsejable su uso directo en aplicaciones orientadas al usuario sin una capa adicional de moderación y validación.
- **Multimodalidad no documentada**: la presencia de ficheros mmproj sugiere capacidades de visión, pero no se detalla su funcionamiento ni su calidad.

## Enlaces

- [Hugging Face: jonasb772/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF](https://huggingface.co/jonasb772/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF)
- [Modelo base: xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic](https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic)
- [Cuantizaciones imatrix: mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF](https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF)
- [Página de descargas del cuantizador](https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF)
- [README de referencia para GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Gráfico comparativo de cuantizaciones (ikawrakow)](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas sobre cuantizaciones (Artefact2)](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [Solicitudes de modelos de mradermacher](https://huggingface.co/mradermacher/model_requests)
