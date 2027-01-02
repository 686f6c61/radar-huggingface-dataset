# joaovjo/Pororoca-0.1.0-1B

## Resumen

Pororoca-0.1.0-1B es un modelo de lenguaje híbrido de aproximadamente 1.000 millones de parámetros desarrollado por joaovjo, construido sobre una arquitectura propia denominada Dumont. Combina capas de SSM (State Space Model) con atención dispersa y capas de atención delta asociativa, lo que lo sitúa en la categoría de modelos híbridos de secuencia que buscan reducir el coste cuadrático de la atención clásica manteniendo capacidad de recuperación de contexto largo.

El modelo está diseñado para generación de texto multilingüe (portugués, inglés y otros idiomas) con una ventana de contexto de 131.072 tokens y viene acompañado de herramientas de exportación y ejecución en Rust, además de scripts de entrenamiento en Modal. Su relevancia radica en la combinación poco común de SSM MIMO, atención dispersa con GQA y predicción multi-token (MTP) encadenada, todo con licencia Apache 2.0.

Conviene señalar que la model card del autor indica explícitamente que la arquitectura, el pipeline del tokenizador y la infraestructura de entrenamiento están listos, pero los pesos finales están pendientes de la ejecución de entrenamiento en la nube. Esto implica que las capacidades efectivas del modelo no están verificadas empíricamente a fecha de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dumont híbrida: TrapezoidSsm MIMO + AssociativeDeltaLayer + SparseGraphAttention con GQA, más MtpHead encadenado (K=4) |
| Parametros totales | ~1.000 millones (valor aproximado según el nombre y la configuración declarada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos en BF16 durante entrenamiento; no se documentan recetas de cuantización) |
| Idiomas soportados | portugués, inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo preparado para `transformers`; no se especifica safetensors, GGUF ni otro formato) |

Otras especificaciones declaradas por el autor: `vocab_size` de 65.536 (BPE a nivel de byte, cubriendo portugués, inglés, código y multilingüe), `hidden_size` de 2.048, `intermediate_size` de 5.632 con SwiGLU, 16 cabezas de atención con 4 cabezas KV (GQA 4:1, `head_dim`=128), 12 capas SSM, 6 capas delta y 6 capas de atención dispersa, `mimo_rank`=4, `d_state`=64, `mtp_k`=4, estado SSM en float32 y embeddings atados (`tie_word_embeddings`=true).

## Arquitectura y entrenamiento

La arquitectura Dumont es un híbrido de tres bloques: capas de SSM con estructura trapezoidal en configuración MIMO (multiple-input multiple-output), capas delta asociativas y capas de atención dispersa con atención agrupada por consultas (GQA 4:1). Esta mezcla busca aprovechar la eficiencia de los modelos de estado recurrente en secuencias largas sin renunciar a la recuperación precisa que aportan los mecanismos de atención. El modelo incluye además un MtpHead encadenado con K=4, una forma de predicción multi-token que puede acelerar la decodificación, y estados recurrentes en FP32 mientras el cómputo se realiza en BF16.

El entrenamiento se ha configurado en Modal con CUDA BF16 y estados recurrentes en FP32. No se dispone de datos públicos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste como RLHF o DPO. El tokenizador es BPE a nivel de byte con un vocabulario de 65.536 entradas que cubre portugués, inglés, código y material multilingüe. La model card indica que los pesos iniciales están pendientes de la ejecución de entrenamiento en la nube, por lo que el estado publicado corresponde a una definición de arquitectura y pipeline listos, no a un modelo con rendimiento verificado.

## Capacidades

- Generación de texto en portugués e inglés, con soporte declarado para contenido multilingüe.
- Manejo de secuencias largas hasta 131.072 tokens gracias a la combinación de SSM y atención dispersa.
- Predicción multi-token (MTP K=4) orientada a acelerar la decodificación autoregresiva.
- Atención dispersa con GQA para reducir el coste de memoria del KV cache en contextos extensos.
- Soporte declarado para código y texto técnico mediante el vocabulario BPE multiuso.
- Sin evidencia publicada de tool calling, function calling, modo de razonamiento extendido ni capacidades multimodales.
- No se documentan capacidades de visión, audio o agentes multi-paso.

## Casos de uso

- Procesamiento de documentos largos en portugués: el modelo puede procesar informes, expedientes o artículos extensos hasta 131.072 tokens sin truncar, gracias a la combinación de capas SSM y atención dispersa que reduce el coste de atender secuencias muy largas.
- Generación de resúmenes técnicos bilingües portugués-inglés: el vocabulario BPE de 65.536 entradas y el entrenamiento declarado en ambos idiomas permiten resumir documentación técnica manteniendo terminología en el idioma original.
- Asistencia de redacción de código en proyectos con ambos idiomas: el soporte declarado de código en el tokenizador y la ventana de contexto larga permiten autocompletar y revisar ficheros grandes dentro de un mismo prompt.
- Investigación en arquitecturas híbridas: el modelo y su código en Rust (`pororoca`) sirven como referencia reproducible para comparar SSM MIMO, atención delta y atención dispersa con GQA frente a transformers clásicos del mismo tamaño.
- Prototipado en entornos con recursos limitados: con ~1.000 millones de parámetros, el modelo se puede ejecutar en GPU de consumo una vez estén publicados los pesos en formato adecuado (GGUF o safetensors), lo que facilita experimentación local en un portátil con GPU.
- Generación aumentada por recuperación (RAG) sobre corpus en portugués: la ventana de 131.072 tokens permite incluir muchos fragmentos recuperados en el prompt sin recortes agresivos, algo útil en atención al cliente o soporte técnico lusófono.
- Evaluación comparativa de MTP encadenado: el MtpHead con K=4 permite medir aceleraciones de decodificación especulativa frente a decodificación autoregresiva estándar en tareas de generación larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los pesos iniciales están pendientes del entrenamiento en la nube, por lo que no existen métricas verificadas en MMLU, HumanEval, GSM8K ni en otras evaluaciones estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, dado que no se publican pesos ni formatos cuantizados. Como referencia teórica, un modelo de ~1.000 millones de parámetros en BF16 ocuparía del orden de 2 GB solo en pesos, más el KV cache y los estados recurrentes en FP32 (que en este diseño pueden añadir consumo adicional no cuantificado).
- GPU recomendadas: no disponible. Por tamaño, cabría esperar ejecución en GPU de consumo tipo RTX 4090, RTX 3090 o RTX 4080 una vez publicados los pesos, siempre que la implementación de SSM y atención dispersa esté optimizada; no se ha validado.
- Encaje en GPU de consumo: previsiblemente sí para cuantizaciones de 8 y 4 bits, aunque no hay receta de cuantización publicada ni pruebas de rendimiento.
- Opciones de despliegue: `transformers` (librería declarada) y un runtime propio en Rust denominado `pororoca` incluido en el repositorio de GitHub del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La arquitectura incorpora MTP con K=4 orientado a acelerar la decodificación, pero no hay cifras publicadas.
- Estado de los pesos: la model card indica explícitamente que los pesos iniciales están pendientes de la ejecución de entrenamiento en la nube.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| Pororoca-0.1.0-1B | ~1.000 M | 131.072 | Dumont híbrida (SSM MIMO + delta + atención dispersa con GQA + MTP) | Apache 2.0 | Pesos pendientes de entrenamiento |
| Mamba-2 (referencia de la familia SSM) | ~780 M a ~2.700 M | hasta 16.384 | SSM puro con estructura paralelizable | Apache 2.0 | Pesos publicados |
| Gemma 2 2B | ~2.600 M | 8.192 | Transformer con atención local/global | Términos de Gemma | Pesos publicados |
| Llama 3.2 1B | ~1.200 M | 131.072 | Transformer decoder con GQA | Llama 3.2 Community License | Pesos publicados |

La comparación directa con los modelos arriba solo es válida en parámetros y contexto declarado: Pororoca no tiene pesos ni benchmarks publicados, por lo que no cuadra en rendimiento ni en disponibilidad de despliegue con las alternativas maduras. Los modelos comparados aparecen a modo de referencia de categoría (tamaño ~1B e hibridez SSM o contexto largo).

## Limitaciones y advertencias

- Los pesos iniciales están pendientes de la ejecución de entrenamiento en la nube, según la model card. Cualquier uso productivo hoy sería sobre una arquitectura definida sin modelo entrenado verificable.
- No hay benchmarks publicados: se desconoce el rendimiento real en razonamiento, matemáticas, código o comprensión multilingüe.
- Sesgos conocidos: no disponibles, al no haber estudio de sesgos ni evaluación cualitativa publicada.
- Riesgo de alucinación: imposible de estimar sin pesos ni evaluaciones; en modelos de ~1B los errores de hecho son frecuentes y no hay evidencia de mitigación en este caso.
- Cobertura de idiomas: la documentación solo garantiza entrenamiento declarado en portugués e inglés y una etiqueta multilingüe genérica; el rendimiento en castellano no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el repositorio y el runtime en Rust deben respetar los avisos de copyright del autor.
- Compatibilidad de despliegue: la arquitectura Dumont es propietaria y puede no ser compatible con herramientas estándar del ecosistema (vLLM, llama.cpp, Ollama) si no se implementan kérneles específicos; el único soporte documentado es `transformers` y el runtime `pororoca` en Rust.
- Estados recurrentes en FP32: aunque el entrenamiento es en BF16, los estados SSM en FP32 pueden incrementar la huella de memoria respecto a lo esperado por el número de parámetros.
- Estado de comunidad: 0 descargas y 0 likes en Hugging Face en la fecha de creación de la ficha, lo que indica que no hay validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joaovjo/Pororoca-0.1.0-1B
- Repositorio de código fuente y arquitectura: https://github.com/joaovjo/tesseract
- Plataforma de entrenamiento mencionada: https://modal.com
- Especificación de versionado SemVer usada por el autor: https://semver.org/lang/pt-BR/
