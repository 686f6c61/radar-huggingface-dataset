# master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated

## Resumen

Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated es un ajuste fino (fine-tune) del modelo multimodal Google Gemma 4 31B Dense, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "uncensored" y "abliterated", es decir, un modelo al que se le han aplicado técnicas de eliminación o atenuación de las capas de rechazo y alineación del modelo original, con el objetivo de reducir las negativas a generar contenido que el modelo base podría declinar. El pipeline declarado es image-text-to-text, lo que confirma que conserva la capacidad multimodal de entrada (texto e imagen) del Gemma 4 31B original.

El modelo hereda la arquitectura del Gemma 4 31B Dense de Google DeepMind: un transformer denso de aproximadamente 30.700 millones de parámetros (31.273 millones según los pesos safetensors del repositorio), con 60 capas, atención híbrida que intercala ventanas deslizantes locales de 1024 tokens con atención global, y una ventana de contexto de hasta 256.000 tokens. Incluye un codificador visual de aproximadamente 550 millones de parámetros, lo que le permite procesar imágenes además de texto. El vocabulario es de 262.000 tokens y el modelo base mantiene soporte para más de 140 idiomas.

La relevancia de esta ficha radica en documentar un caso de derivación no oficial de un modelo frontera abierto: el autor no aporta información sobre el proceso de fine-tune, los datos utilizados ni evaluaciones propias, y el repositorio no registra descargas ni interacciones en el momento de la consulta. Esto lo convierte en un artefacto de interés para quienes exploran variantes sin alineación, pero con importantes caveats de trazabilidad, seguridad y soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen) con atención híbrida (sliding window local + atención global), basado en Gemma 4 31B Dense |
| Parametros totales | 31.273.086.512 (según safetensors); 30.7B declarados en la model card del base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (heredado del base Gemma 4 31B) |
| Tipos de cuantizacion | No disponible en la información proporcionada (el repo contiene safetensors en precisión original; no se listan GGUF ni otras variantes) |
| Idiomas soportados | No disponible para este fine-tune; el base Gemma 4 declara más de 140 idiomas |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Gemma 4 31B Dense: 60 capas, ventana deslizante de 1024 tokens combinada con capas de atención global (la última capa siempre es global), claves y valores unificados en las capas globales y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. El modelo incorpora un codificador visual de aproximadamente 550 millones de parámetros que procesa parches de imagen con soporte para relación de aspecto y resolución variables. El vocabulario es de 262.000 tokens y el contexto máximo alcanza los 256.000 tokens. En el modelo base, Google DeepMind indica variantes preentrenadas e instruidas, con modo de razonamiento configurable y soporte nativo del rol de sistema.

No se dispone de información sobre el proceso de entrenamiento específico de este fine-tune: la model card del repositorio reproduce el texto del modelo base de Google y no documenta el dataset, el número de tokens, el método de ajuste (SFT, DPO, RLHF) ni la técnica concreta de "abliteration" aplicada. Tampoco se detalla si se conservaron las capacidades multimodales tras el ajuste ni si se realizó algún tipo de evaluación posterior. Cualquier afirmación sobre el entrenamiento de esta variante concreta debe considerarse no verificada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable, heredado del diseño del Gemma 4 base.
- Procesamiento de entrada multimodal de imagen y texto (pipeline image-text-to-text), con soporte de relación de aspecto y resolución variables en el codificador visual.
- Generación de código y capacidades agénticas mejoradas según la documentación del base Gemma 4.
- Soporte nativo de function calling / tool calling, según las capacidades declaradas del modelo base.
- Soporte del rol de sistema (system prompt) nativo.
- Capacidades multilingües amplias heredadas del base (más de 140 idiomas declarados), aunque no verificadas en este fine-tune.
- Reducción esperada de rechazos y filtros de alineación por la naturaleza "uncensored" y "abliterated" del ajuste, si bien el autor no documenta el alcance real de esta modificación.
- No se declara soporte de audio para la variante de 31B (el audio está limitado a E2B, E4B y 12B en la familia Gemma 4).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo frontera tras eliminar capas de rechazo, comparando respuestas con el Gemma 4 31B original en conjuntos controlados de prompts.
- Análisis de robustez de filtros: útil para evaluar cómo varían las tasas de negativa y la calidad de respuesta en tareas sensibles, con fines de auditoría y red-teaming en entornos aislados.
- Procesamiento de documentos con imágenes: al conservar el pipeline image-text-to-text, puede emplearse para extraer información de capturas, diagramas o formularios combinando visión y contexto largo de hasta 256K tokens.
- Generación de código en pipelines internos: el soporte de tool calling y contexto extendido permite integrarlo en asistentes de desarrollo, siempre que se valide previamente la calidad tras el ajuste.
- Experimentación con prompts de sistema complejos: el soporte nativo del rol de sistema facilita diseñar agentes con instrucciones estructuradas y multi-turno.
- Prototipado de asistentes conversacionales multilingües: el vocabulario de 262K tokens y el soporte declarado de más de 140 idiomas del base permiten probar conversaciones en varios idiomas, con verificación manual de calidad.
- Fine-tune posterior sobre dominio específico: al estar liberado en safetensors y Apache 2.0, puede servir como punto de partida para ajustes adicionales en nichos concretos, asumiendo el coste de cómputo de un modelo de 31B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio reproduce la documentación del Gemma 4 base sin incluir métricas propias del fine-tune, y no se aportan evaluaciones de MMLU, HumanEval, GSM8K ni de tareas multimodales para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (bf16/fp16): aproximadamente 62-64 GB solo para pesos, más overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 80 GB para contexto moderado.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con tensor parallelism) para precisión completa.
- En consumer GPU: no cabe en una única RTX 4090 (24 GB) en bf16; requeriría cuantización a 8 bits (aproximadamente 32 GB) o 4 bits (aproximadamente 16-18 GB) para intentar encajar en GPUs de gama alta, con posible pérdida de calidad y sin variantes GGUF publicadas en el repositorio.
- Opciones de despliegue: transformers (formato nativo del repo); para servir en producción se podría usar vLLM o TGI si soportan la arquitectura Gemma 4 31B, y llama.cpp/Ollama solo tras convertir los pesos a GGUF, conversión no proporcionada por el autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated | 31.27B | 256K | Texto, imagen | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-31B (base) | 30.7B | 256K | Texto, imagen | Apache 2.0 | Hugging Face, oficial de Google DeepMind |
| Gemma 4 26B A4B MoE | 25.2B totales / 3.8B activos | 256K | Texto, imagen | Apache 2.0 | Hugging Face, oficial de Google DeepMind |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face, oficial de Google DeepMind |

La comparación directa más relevante es con el Gemma 4 31B original, del que este modelo deriva: comparten arquitectura, tamaño y contexto, pero difieren en el ajuste de alineación y en el soporte oficial. Frente al 26B A4B MoE, este modelo ofrece más parámetros activos por token a cambio de mayor coste de inferencia; frente al 12B Unified, añade tamaño y capacidad pero pierde la modalidad de audio y la arquitectura sin codificadores.

## Limitaciones y advertencias

- El proceso de "abliteration" y "uncensored" no está documentado: se desconoce qué capas se modificaron, con qué datos y con qué impacto real en la calidad y la seguridad.
- Riesgo elevado de generar contenido dañino, sesgado o inapropiado al haberse atenuado las capas de rechazo; no es adecuado para aplicaciones orientadas al usuario sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de 31B, potencialmente agravado por el ajuste no verificado.
- No hay evaluaciones publicadas: no se puede confirmar que las capacidades multimodales, de código o multilingües del base se conserven tras el fine-tune.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia específica de Gemma 4 de Google; conviene revisar los términos de uso del modelo base antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues; la trazabilidad y el soporte son nulos.
- El tamaño del repo (62.6 GB) implica requisitos de almacenamiento y transferencia considerables.
- No se proporcionan variantes cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- La fecha de creación del repositorio (2026-12-11) y la referencia al informe técnico arXiv:2607.02770 deben tratarse con cautela; verifique su vigencia antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Informe técnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Página de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
