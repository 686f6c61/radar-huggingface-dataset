# htfyuj/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`, un modelo de 4.326 millones de parámetros (aproximadamente 4,3B) derivado del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`. El autor de las cuantizaciones es `mradermacher`, mientras que el repositorio bajo el usuario `htfyuj` actúa como espejo/redistribución. El modelo combina nomenclatura de DeepSeek y Qwen3.5, con etiquetas que indican destilación, SFT, razonamiento, matemáticas y STEM, además de una modificación de tipo "abliterated/heretic" que elimina o reduce los mecanismos de rechazo del modelo base.

La relevancia de este lanzamiento radica en que ofrece el modelo en múltiples niveles de cuantización GGUF (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB), lo que permite ejecutarlo en hardware de consumo con llama.cpp u Ollama. Está orientado a desarrolladores e investigadores que necesitan un modelo de ~4B con capacidades de razonamiento y multilingüismo (en, zh, ko, ja, es, ru) sin las restricciones de alineación típicas de los modelos comerciales.

Es importante señalar que la información disponible es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no proporciona detalles sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas indican qwen3_5, transformers) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, más mmproj Q8_0 y f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas del repositorio, que apuntan a una arquitectura basada en transformer con nomenclatura Qwen3.5 y posiblemente con mecanismos de razonamiento (etiquetas `reasoning`, `mtp`). El modelo base procede de `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`, lo que sugiere una destilación desde un modelo mayor de DeepSeek (probablemente V4-Pro) hacia un backbone Qwen3.5 de 4B, seguida de SFT y un proceso de "abliteration" o "heretic" para eliminar los mecanismos de rechazo.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO. Las etiquetas `sft`, `distillation`, `math`, `stem` y `mtp` (multi-token prediction, probablemente) indican las técnicas y dominios de entrenamiento, pero sin cifras concretas. Tampoco se documenta ninguna innovación técnica específica más allá de la propia modificación "uncensored".

## Capacidades

- Generación de texto conversacional en seis idiomas (inglés, chino, coreano, japonés, español y ruso).
- Razonamiento y modo de pensamiento (etiquetas `reasoning` y menciones a etiquetas think en el ecosistema del modelo base).
- Matemáticas y STEM, según las etiquetas `math` y `stem`.
- Generación de código y tareas de programación (implícito en el ecosistema Qwen/DeepSeek, aunque no confirmado explícitamente en la model card).
- Capacidades multimodales: el repositorio incluye archivos `mmproj` (multi-modal projection), lo que indica soporte de visión o entrada multimodal.
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos del modelo base ante solicitudes sensibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la etiqueta `reasoning` sugiere cierta capacidad.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el modelo base alineado, útil para investigar mecanismos de rechazo.
- Generación de texto multilingüe en producción: con soporte para español, chino, coreano, japonés, ruso e inglés, puede emplearse en sistemas de atención al cliente o traducción en esos idiomas, ejecutándose localmente con llama.cpp.
- Asistencia en matemáticas y STEM: las etiquetas `math` y `stem` lo hacen adecuado para tutores o asistentes de resolución de problemas técnicos en entornos educativos o de ingeniería.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (2,9 GB) permiten ejecutar el modelo en GPUs consumer como RTX 3060/4060 o incluso en CPU con llama.cpp u Ollama, ideal para prototipado local.
- Procesamiento multimodal en local: los archivos mmproj permiten usar el modelo con entrada de imagen en pipelines de visión por computador de bajo coste, aunque la model card no detalla las capacidades exactas.
- Experimentación con razonamiento en agentes: la etiqueta `reasoning` y el formato GGUF facilitan integrarlo en frameworks de agentes locales (por ejemplo, con Ollama) para tareas de razonamiento multi-paso en entornos sin conexión.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato transformers/GGUF, puede servir como base para ajuste fino en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K) hasta 8,8 GB (f16), pasando por ~2,9 GB (Q4_K_M) y ~4,7 GB (Q8_0). Añadir ~0,5-0,8 GB si se usa el proyector multimodal (mmproj).
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente para cuantizaciones Q4-Q8; para f16 se recomienda 12 GB o más. Modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo, aunque las GPU de gama alta están sobredimensionadas para un modelo de 4B.
- Cabe en GPU consumer: sí, en RTX 3060/4060 (12/8 GB) con Q4_K_M o Q5_K_M; en GPUs de 6 GB con Q3 o Q4_K_S; también en CPU con llama.cpp para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (etiqueta `text-generation-inference`), transformers (para el modelo base en safetensors). El repositorio incluye etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (este) | ~4,3B | no disponible | Apache 2.0 | GGUF | Multimodal (mmproj), 6 idiomas, uncensored |
| Qwen2.5-3B / Qwen3-4B (referencia) | ~3-4B | 32K-128K (según versión) | Apache 2.0 | safetensors, GGUF | Modelos base alineados, sin abliteration |
| Llama-3.2-3B | ~3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Alineado, sin soporte multimodal nativo en 3B |
| Phi-3.5-mini | ~3,8B | 128K | MIT | safetensors, GGUF | Enfoque en razonamiento, sin abliteration |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que la comparación se limita a parámetros, licencia y disponibilidad. El principal diferenciador es la modificación "uncensored" y el soporte multimodal vía mmproj, ausente en la mayoría de alternativas de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el proceso de abliteration puede introducir sesgos o degradar la calidad en tareas que requieren matices éticos.
- Riesgo de alucinación: no cuantificado; al ser un modelo de ~4B destilado, es probable que tenga mayor tendencia a alucinar que modelos mayores, especialmente en dominios fuera de math/STEM.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se limita a los seis idiomas listados y puede ser desigual entre ellos (especialmente en español y ruso, que suelen estar menos representados en modelos destilados de origen asiático).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden tener implicaciones legales o éticas según la jurisdicción; se recomienda revisar la licencia del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; la model card no documenta benchmarks ni contexto; el nombre del modelo mezcla nomenclaturas (DeepSeek V4-Pro + Qwen3.5) que pueden no corresponder a un lanzamiento oficial, por lo que se recomienda verificar la procedencia antes de usarlo en producción.
- El contenido "uncensored" puede generar respuestas inapropiadas o peligrosas; es responsabilidad del despliegue aplicar filtros adicionales si se usa en aplicaciones orientadas al público.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/htfyuj/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones imatrix (weighted): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
