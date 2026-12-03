# mdcreativeagent/Qwen3.8-9B-Distill-uncensored-heretic

## Resumen

Qwen3.8-9B-Distill-uncensored-heretic es un modelo de lenguaje causal de 9.409.813.744 parámetros (aproximadamente 9,4B) publicado por el usuario mdcreativeagent en Hugging Face. Se trata de una ablación de censura (cancellation of refusal behaviour) del modelo empero-ai/Qwen3.8-9B-Distill, que a su vez es un destilado de parámetros completos del profesor Qwen3.8 2.4T A95B sobre la arquitectura del estudiante Qwen3.5-9B. La ablación se realizó con la herramienta heretic, que busca automáticamente la intensidad mínima de intervención mediante un barrido en tres etapas (gruesa, media y fina, con 60 pruebas en la etapa final).

El modelo base Qwen3.8-9B fue desarrollado por Empero y entrena sobre aproximadamente 70.000 trazas del profesor, con cadenas de pensamiento densas que cubren matemáticas, código, razonamiento general, seguimiento de instrucciones y uso de herramientas. El resultado es un modelo denso de 9B con contexto nativo de 262.144 tokens, pensado para desplegarse en una sola GPU. La variante heretic reduce la tasa de rechazos a 6/100 manteniendo una divergencia KL de 0,0306 respecto al modelo base, lo que según el autor supone una desviación 2,6 veces menor que la referencia de la misma arquitectura (DavidAU/Qwen3.5-9B, KL 0,0793) con la misma tasa de rechazo.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: destilación de un profesor de escala frontera (2,4T parámetros totales, 95B activos) en un denso de 9B, ablación de censura con métricas de divergencia explícitas y preservación de la cabeza MTP (multi-token prediction) del modelo base para decodificación especulativa. El repositorio ocupa 19,3 GB y se distribuye en formato safetensors con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con capas de atención lineal Gated DeltaNet (arquitectura Qwen3.5), cabeza MTP preservada |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible en el repositorio principal; existe una versión GGUF publicada por petruhonk (ver enlaces) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5, un transformer causal con capas de atención lineal Gated DeltaNet que requieren los kernels `flash-linear-attention` y `causal_conv1d` compilados contra la versión de CUDA en uso; sin ellos, las capas de atención lineal caen a operaciones PyTorch lentas y con alto consumo de memoria. El modelo base Qwen3.8-9B se obtuvo por destilación off-policy de parámetros completos (full fine-tune, no adaptadores) sobre aproximadamente 70.000 trazas curadas del profesor Qwen3.8 2.4T A95B, con mezcla ponderada hacia matemáticas y programación competitiva. Cada respuesta del estudiante abre con un bloque de etiquetas think aprendido directamente de las trazas del profesor, no de rollouts autogenerados.

La variante heretic aplica una ablación de censura dirigida exclusivamente a las proyecciones `attn.o_proj` y `mlp.down_proj` de las 32 capas principales, dejando intacto el bloque MTP (`mtp.*`), que conserva los pesos originales del modelo base. El barrido de búsqueda de intensidad se realizó en tres fases (gruesa, media y fina) con 60 pruebas en la fase final, optimizando el compromiso entre tasa de rechazo y divergencia KL. El resultado declarado es 6/100 rechazos con KL 0,0306, frente a 98/100 y KL 0,0008 de la ablación pública de rohit267 y 6/100 con KL 0,0793 de la referencia DavidAU/Qwen3.5-9B.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento explícita: cada respuesta abre con un bloque de etiquetas think, heredado de las trazas del profesor.
- Razonamiento matemático y resolución de problemas tipo GSM8K, con énfasis declarado en matemáticas duras y programación competitiva.
- Generación y razonamiento sobre código, incluyendo problemas de programación competitiva.
- Function calling nativo según la especificación de Qwen3.5, sin wrapper ni fine-tune específico de herramientas.
- Seguimiento de instrucciones y conversación multi-turno con contexto nativo de 262.144 tokens.
- Capacidades de visión heredadas del modelo base (el fine-tune es solo texto y el comportamiento visual no fue evaluado según el autor).
- Decodificación especulativa mediante la cabeza MTP preservada, con GGUF listo para usar publicado por un tercero.
- Capacidad multilingüe limitada: la model card declara únicamente inglés.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de competición y cálculo simbólico paso a paso, con la cadena de pensamiento en el bloque think que el integrador puede mostrar u ocultar según el contexto de uso.
- Generación de código en pipelines de desarrollo: su entrenamiento ponderado hacia programación competitiva y su soporte nativo de function calling permiten integrarlo en asistentes de IDE o revisores automáticos de parches.
- Agentes multi-paso con uso de herramientas: el function calling nativo y la ventana de 262.144 tokens permiten mantener historiales largos de llamadas a API, resultados intermedios y contexto de repositorio en una sola sesión.
- Análisis de documentos extensos: contratos, informes técnicos o bases de código de decenas de miles de tokens caben en una única ventana, lo que evita estrategias de chunking y recuperación fragmentada.
- Evaluación de modelos y experimentación en investigación: la métrica de divergencia KL y la tasa de rechazo publicadas permiten usar este modelo como referencia reproducible en estudios de ablación de censura y alineación.
- Despliegue en una sola GPU para prototipado: con 9,4B parámetros en bf16 cabe en GPUs de 24 GB con cuantización o en GPUs de 40-80 GB en precisión completa, lo que facilita entornos de desarrollo sin clúster.
- Generación de contenido sin rechazos en dominios creativos o de ficción: la ablación reduce la tasa de rechazos a 6/100, útil en aplicaciones donde las respuestas evasivas rompen la experiencia, siempre con revisión humana por los riesgos asociados.

## Benchmarks y rendimiento

Resultados publicados por el autor para el modelo base Qwen3.8-9B (del que deriva esta ablación), medidos con lm-evaluation-harness, backend HF, protocolos CoT (`gsm8k_cot`, `mmlu_flan_cot_zeroshot`) y muestreo `temperature=0.6, top_p=0.95, top_k=20`:

| Tarea | Metrica | Qwen3.5-9B (base) | Qwen3.8-9B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,885 | 0,870 | -0,015 |
| gsm8k_cot | exact_match (strict) | 0,875 | 0,850 | -0,025 |
| mmlu (CoT, 57 materias) | acc (flexible-extract) | 0,546 | 0,751 | +0,205 |
| mmlu (CoT, 57 materias) | acc (strict-match) | 0,251 | 0,511 | +0,260 |

No se han publicado benchmarks específicos de la variante heretic en la información disponible; los datos anteriores corresponden al modelo destilado sin ablación.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 10 GB; en 4 bits, alrededor de 5-6 GB (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para precisión completa y contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado o cuantización; RTX 3090/4080 para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización o bf16 y contexto reducido; en GPUs de 12-16 GB solo con cuantización agresiva.
- Opciones de despliegue: transformers (requiere versión reciente con soporte Qwen3.5 y kernels `flash-linear-attention` y `causal_conv1d`), vLLM, SGLang y llama.cpp/Ollama mediante el GGUF publicado por petruhonk.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP preservada permite decodificación especulativa, que según el autor reduce la latencia en el GGUF asociado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| mdcreativeagent/Qwen3.8-9B-Distill-uncensored-heretic | 9,4B | 262.144 | apache-2.0 | Ablación con 6/100 rechazos y KL 0,0306; MTP preservada |
| empero-ai/Qwen3.8-9B-Distill | 9B | 262.144 | apache-2.0 | Modelo destilado original sin ablación de censura |
| rohit267 (ablación pública del mismo modelo) | 9B | 262.144 | no disponible | 98/100 rechazos, KL 0,0008: ablación poco efectiva |
| DavidAU/Qwen3.5-9B | 9B | 262.144 | no disponible | Referencia de misma arquitectura con 6/100 rechazos y KL 0,0793 |
| Qwen/Qwen3.5-9B | 9B | 262.144 | apache-2.0 | Modelo base original sin destilación |

## Limitaciones y advertencias

- La ablación de censura elimina barreras de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro con mayor facilidad que el base. Requiere filtros de salida y revisión humana en producción.
- La model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior.
- El fine-tune es solo texto: el comportamiento de visión heredado del base no fue evaluado por el autor.
- Riesgo de alucinación inherente a los modelos destilados de razonamiento; el autor advierte de deliberación excesivamente larga en preguntas fáciles.
- La decodificación greedy en generaciones largas es un modo de fallo conocido con bucles de repetición; se recomienda muestreo con `temperature=0.6, top_p=0.95, top_k=20`.
- Requiere versiones recientes de transformers y kernels CUDA específicos; sin ellos el rendimiento cae drásticamente por la atención lineal.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El repositorio tiene 0 likes y 424 descargas en el momento de la consulta: ecosistema de validación muy limitado, sin evaluación independiente de la ablación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mdcreativeagent/Qwen3.8-9B-Distill-uncensored-heretic
- Modelo base destilado: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- GGUF con decodificación especulativa: https://huggingface.co/petruhonk/Qwen3.8-9B-Distill-uncensored-heretic-GGUF
- Herramienta heretic: https://github.com/p-e-w/heretic
- Empero: https://empero.org
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- causal-conv1d: https://github.com/Dao-AILab/causal-conv1d
