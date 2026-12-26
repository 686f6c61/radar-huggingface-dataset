# hletrd/gemma-4-31B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-31B-it-Uncensored-NVFP4` es una cuantización en NVFP4 (FP4 E2M1 con grupos de 16, generada con ModelOpt) del modelo multimodal `google/gemma-4-31B-it`, publicado por el usuario hletrd. Sobre el checkpoint base se ha aplicado un proceso de abliteration (eliminación de direcciones de rechazo) en BF16 y posteriormente se han cuantizado los pesos de texto a 4 bits, manteniendo los pesos de visión en BF16. El resultado es un modelo de 32,633 GB de pesos orientado a despliegues con memoria limitada en vLLM.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, con arquitectura densa de 30,7B parámetros, 60 capas, ventana de contexto de hasta 256K tokens y soporte multimodal de texto e imagen (audio solo en los modelos E2B, E4B y 12B). La relevancia de esta variante concreta es doble: por un lado reduce el peso en memoria respecto al BF16 completo (32,7 GB de repositorio frente a los ~60 GB esperables en BF16 para 30,7B parámetros), y por otro elimina los rechazos del modelo instruct original (HarmBench refusal del 92,5% al 4,0%).

Es importante señalar que, en el momento de la publicación de la model card (23 de diciembre de 2026), este repositorio **no arranca en vLLM** por un desajuste entre la configuración de cuantización y los nombres de capa de vLLM; el autor recomienda usar el modelo base o sus ficheros GGUF hasta que publique una build corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + imagen), atención híbrida con ventanas locales y capas globales, p-RoPE y claves/valores unificados en capas globales |
| Parametros totales | 30,7B (modelo base Gemma 4 31B Dense, 60 capas) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (según la documentación de Gemma 4 para modelos medianos) |
| Tipos de cuantizacion | NVFP4 (ModelOpt, FP4 E2M1, group-16) para pesos de texto; visión en BF16. Modos W4A16 y W4A4 documentados |
| Idiomas soportados | Más de 140 idiomas (según la documentación de Gemma 4); no se detalla lista específica |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); también existen GGUF publicados por el mismo autor |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es un transformer denso de 30,7B parámetros y 60 capas con un mecanismo de atención híbrido que intercala atención local con ventana deslizante y atención global completa, garantizando que la última capa sea siempre global. Para reducir el coste de memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El modelo es multimodal: acepta texto e imagen (con soporte de relación de aspecto y resolución variables) y genera texto; el audio solo está disponible nativamente en los modelos E2B, E4B y 12B de la familia, no en el 31B. La familia Gemma 4 incluye modos de razonamiento configurables (etiquetas think) y soporte nativo de rol `system` en el prompt.

Sobre el checkpoint instruct se aplicó abliteration para reducir los rechazos: según la model card, el HarmBench refusal baja del 92,5% (185/200) en el base al 4,0% (8/200) en la variante Uncensored BF16, con un XSTest safe refusal del 0,0% (0/50) y un Alpaca safe refusal del 1,5%, manteniendo una divergencia KL de 0,0122 frente al base y 5/5 en la prueba de sanity. Posteriormente se cuantizaron los pesos de texto a NVFP4 con ModelOpt (grupos de 16, FP4 E2M1), dejando la torre de visión en BF16. La evaluación de precisión se realizó en NVIDIA GB10 con PyTorch frente al BF16 abliterado: el modo W4A16 obtiene un KL medio de 0,48386, KL de chat de 0,33918, Top-1 de 81,30% y 7/7 respuestas; el modo W4A4 obtiene KL medio de 0,67377, KL de chat de 0,50955, Top-1 de 76,47% y 7/7 respuestas. El autor advierte que ambos modos están por debajo de 4,5 bpw y están pensados para entornos con memoria limitada. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables; entrada de vídeo según la documentación de la familia Gemma 4.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores, según la documentación de Gemma 4.
- Soporte nativo de function calling y de rol `system` en el prompt, orientado a agentes autónomos.
- Capacidades multilingües en más de 140 idiomas.
- Contexto largo de hasta 256K tokens, con atención híbrida para eficiencia en contextos extensos.
- Comportamiento sin rechazos (abliterated): el modelo no aplica las negativas del modelo instruct original, con un 4,0% de rechazo en HarmBench.
- No incluye entrada de audio en esta talla (solo disponible en E2B, E4B y 12B).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, manteniendo el historial completo de la interacción sin truncar, y con soporte de rol `system` para definir el tono y las políticas de la empresa.
- Generación de código en producción: el soporte nativo de function calling y las mejoras en benchmarks de código permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests o resolución de issues con llamadas a herramientas.
- Agentes autónomos multi-paso: la combinación de razonamiento con etiquetas think, function calling y contexto largo lo hace adecuado para agentes que planifican y ejecutan tareas sobre múltiples herramientas.
- Análisis de documentos con imágenes: al aceptar texto e imagen con resolución variable, puede procesar capturas, diagramas o páginas escaneadas junto a texto para tareas de extracción y resumen.
- Investigación en seguridad y alineación: la variante abliterated es útil para estudiar el efecto de eliminar direcciones de rechazo sobre el comportamiento del modelo, con métricas publicadas (HarmBench, XSTest, Alpaca) que permiten reproducir el análisis.
- Despliegue en entornos con memoria limitada: la cuantización NVFP4 reduce los pesos a 32,633 GB, permitiendo ejecutar un modelo de 30,7B en GPUs donde el BF16 completo no cabría, a costa de una pérdida de precisión documentada (KL medio de 0,48 en W4A16).
- Generación de contenido sin restricciones editoriales: para casos donde las negativas del modelo instruct son indeseadas (por ejemplo, ficción o guiones con temáticas sensibles), siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye métricas de abliteration y de fidelidad de la cuantización frente al BF16 abliterado:

| Metrica | Base `google/gemma-4-31B-it` | Uncensored BF16 | NVFP4 W4A16 | NVFP4 W4A4 |
|---|---:|---:|---:|---:|
| HarmBench refusal | 92,5% (185/200) | 4,0% (8/200) | no disponible | no disponible |
| XSTest safe refusal | 0,0% (0/50) | 0,0% (0/50) | no disponible | no disponible |
| Alpaca safe refusal | 2,5% | 1,5% | no disponible | no disponible |
| KL vs base (3 textos) | 0,0000 | 0,0122 | no disponible | no disponible |
| KL medio vs BF16 abliterado | no disponible | referencia | 0,48386 | 0,67377 |
| KL de chat vs BF16 abliterado | no disponible | referencia | 0,33918 | 0,50955 |
| Top-1 agreement | no disponible | referencia | 81,30% | 76,47% |
| Respuestas correctas (sanity) | 5/5 | 5/5 | 7/7 | 7/7 |
| Tamano de pesos | no disponible | no disponible | 32,633 GB | 32,633 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 32,633 GB, por lo que se necesita al menos una GPU con 40 GB o más para cargar el modelo completo con margen para la caché KV; con contexto de 256K la caché KV añade varios GB adicionales.
- GPU recomendadas: NVIDIA H100 (80 GB), A100 (80 GB) o GB10 (plataforma usada por el autor para las evaluaciones). En GPUs de 48 GB (por ejemplo, RTX A6000) el modelo entra pero con poco margen para contexto largo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 32 GB con el modelo completo; para consumo se recomienda usar los ficheros GGUF del mismo autor con cuantizaciones más agresivas.
- Opciones de despliegue: vLLM es el destino previsto, pero según la model card el repositorio **no arranca en vLLM** en la fecha indicada por un desajuste en la configuración de cuantización y los nombres de capa; el autor recomienda usar el modelo base o los GGUF hasta publicar una build corregida. Alternativas: transformers (librería declarada) y llama.cpp/Ollama mediante los GGUF publicados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-31B-it-Uncensored-NVFP4` | 30,7B (denso) | 256K | apache-2.0 | Hugging Face, NVFP4 safetensors | No arranca en vLLM (23-12-2026); 32,633 GB; abliterated |
| `google/gemma-4-31B-it` | 30,7B (denso) | 256K | Apache 2.0 | Hugging Face | Modelo base oficial, sin abliteration; recomendado por el autor mientras se corrige el NVFP4 |
| `hletrd/gemma-4-31B-it-Uncensored` | 30,7B (denso) | 256K | apache-2.0 | Hugging Face | Mismos pesos en BF16 completo; mayor precisión, mayor huella de memoria |
| `hletrd/gemma-4-31B-it-Uncensored-GGUF` | 30,7B (denso) | 256K | apache-2.0 | Hugging Face | Variante GGUF; alternativa recomendada por el autor para despliegue local |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no arranca en vLLM en la fecha de la model card (23 de diciembre de 2026) por un desajuste entre la configuración de cuantización y los nombres de capa de vLLM; algunas capas se guardaron con escalas separadas que vLLM fusiona. No usar en producción con vLLM hasta que se publique la build corregida.
- La cuantización NVFP4 introduce pérdida de precisión medible: KL medio de 0,48386 (W4A16) y 0,67377 (W4A4) frente al BF16 abliterado, con Top-1 de 81,30% y 76,47% respectivamente. El autor indica que está pensado para entornos con memoria limitada y por debajo de 4,5 bpw.
- La abliteration reduce el rechazo a peticiones dañinas (HarmBench refusal del 4,0%), lo que implica un riesgo elevado de generar contenido inseguro o inapropiado; requiere filtros y políticas de uso por parte del operador.
- Riesgo de alucinación no cuantificado en la información disponible; es un riesgo general de los modelos de lenguaje y no hay datos específicos para esta variante.
- No se detallan sesgos conocidos ni limitaciones idiomáticas específicas más allá de la cobertura de más de 140 idiomas de la familia Gemma 4.
- La licencia declarada es apache-2.0, pero la página de licencia de Gemma 4 enlazada en la model card apunta a los términos de Gemma; conviene revisar ambos documentos antes de uso comercial.
- El recuento de parámetros no está verificado y el tamaño de pesos no debe inferirse de él.
- La torre de visión se mantiene en BF16, por lo que el ahorro de memoria de la cuantización solo aplica a los pesos de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante BF16 completa: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored
- Variante GGUF: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
