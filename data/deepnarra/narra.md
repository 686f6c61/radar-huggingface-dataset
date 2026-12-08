# DeepNarra/Narra

## Resumen

Narra 1.0 es un modelo de generación de texto de pequeño tamaño (28,52 M de parámetros totales, unos 6,2 M activos por token) desarrollado por DeepNarra, una organización que publica una familia de modelos de borde ("edge") con arquitecturas experimentales. El modelo se presenta como un transformer híbrido con atención lineal con puertas por bloques (Gated Linear Attention, GLA) y una capa de mezcla de expertos jerárquica (H-MoE) de 92 sub-expertos, además de una cota de estabilidad de Lyapunov sobre el estado recurrente.

Su rasgo más distintivo es una ventana de contexto declarada como estrictamente fijada en 131.072 tokens (128K), algo inusual en un modelo de menos de 30 M de parámetros, junto con una cuantización ternaria nativa BitNet b1.58 en formato GGUF TQ1_0 de solo 5,85 MB. Está pensado para despliegue en hardware muy limitado (el autor reporta 325,2 tok/s y 49,20 ms de latencia por paso en una Tesla T4).

La relevancia práctica es limitada pero conceptualmente interesante: explora atención lineal con memoria constante O(1) y cuantización extrema en un rango de tamaño donde la mayoría de modelos convencionales no pueden sostener contextos largos. No obstante, el autor declara explícitamente que no se han ejecutado benchmarks académicos estándar sobre este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepNarraNarraHMoEForCausalLM: GLA por bloques con cota de Lyapunov + H-MoE de 92 sub-expertos (23 macro-motores x 4 micro-expertos + experto raíz compartido) |
| Parametros totales | 28.519.611 (28,52 M), 1.330 tensores F32 en `model.safetensors` (108,94 MB) |
| Parametros activos | ~6,2 M por token |
| Longitud de contexto | 131.072 tokens (128K), fijada estrictamente |
| Tipos de cuantizacion | BitNet b1.58 ternario (TQ1_0, 1,58 bits/peso); pesos originales en F32 |
| Idiomas soportados | Ingles y multilingue (segun etiquetas de la model card; no se detalla lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (F32) y GGUF (TQ1_0) |

## Arquitectura y entrenamiento

El modelo sustituye la atención cuadrática clásica por una Gated Linear Attention procesada por bloques, con actualización de estado recurrente del tipo S_t = alpha_t * S_(t-1) + K_t^T V_t y salida O_t = Q_t S_t. Sobre ese estado se aplica una cota de estabilidad de Lyapunov (norma espectral y acotación energética con V(S_t) <= 100,0) para evitar que la memoria recurrente explote o colapse en secuencias largas. La capa de mezcla de expertos es jerárquica: un experto raíz siempre activo más 23 macro-motores que enrutan a 4 micro-expertos cada uno (92 sub-expertos en total), con top-2 por token. El autor menciona además una serialización del estado recurrente de 6,0 bytes mediante un pool de floats de precisión adaptativa.

En cuanto a datos, la model card cita FineWeb-Edu, Aya Collection y CodeFeedback-Filtered-Instruction como conjuntos de entrenamiento, pero no publica el número de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan la configuración de entrenamiento (longitud de secuencia, batch, hardware) ni innovaciones adicionales como decodificación especulativa; el modelo hermano Mako 1.0 sí declara multi-token prediction y decodificación especulativa por búsqueda, pero Narra no las incluye en su ficha.

## Capacidades

- Generación de texto autoregresiva con pipeline `text-generation`.
- Razonamiento y retención sobre documentos largos gracias a la ventana fijada de 128K tokens con memoria de inferencia constante O(1) (sin caché KV cuadrática).
- Capacidad multilingüe declarada (inglés y multilingüe), aunque sin lista detallada de idiomas.
- Entrenamiento parcial con datos de código (CodeFeedback-Filtered-Instruction), por lo que se espera cierta competencia en generación y edición de código, no cuantificada.
- Despliegue nativo en Ollama mediante GGUF TQ1_0 y `Modelfile` incluido.
- No se declara soporte explícito de tool calling, function calling, modo agente ni modo de razonamiento extendido.
- No se declara visión, audio ni otras modalidades.

## Casos de uso

- Procesamiento de documentos largos en el borde: el modelo puede ingerir hasta 131.072 tokens con memoria recurrente constante, lo que permite resumir o extraer información de contratos, informes o expedientes en dispositivos con recursos muy limitados, sin caché KV que crezca con la longitud.
- Clasificación y etiquetado de flujos de texto continuos: su estado recurrente serializable (6 bytes) facilita mantener contexto entre llamadas en sistemas de streaming o monitorización, sin reenviar el historial completo.
- Prototipado rápido de asistentes conversacionales: al ocupar 5,85 MB en GGUF ternario, se puede integrar en aplicaciones de escritorio, móviles o entornos embebidos donde un modelo de miles de millones de parámetros no cabría.
- Filtrado y enrutamiento de consultas: por su tamaño y latencia (49,20 ms por paso en T4), es viable usarlo como primera etapa en pipelines de clasificación de intenciones o detección de temas antes de invocar un modelo mayor.
- Experimentación académica en arquitecturas lineales: sirve como banco de pruebas reproducible para estudiar GLA con cotas de Lyapunov y enrutamiento H-MoE en un rango de parámetros donde el entrenamiento y la inferencia son baratos.
- Generación de texto asistida en herramientas ofimáticas o plugins: su licencia Apache 2.0 y su formato GGUF permiten distribuirlo dentro de productos comerciales sin restricciones de uso.
- Docencia y demostraciones de cuantización ternaria: el checkpoint permite ilustrar el flujo completo de BitNet b1.58, desde pesos F32 hasta TQ1_0, con un consumo de disco mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aplica una política explícita de "cero puntuaciones falsas" e indica que las suites académicas estándar (MMLU, GSM8K, HumanEval, VQAv2) no se han ejecutado sobre este checkpoint.

Los únicos datos medidos que se publican son de infraestructura:

| Metrica | Valor |
|---|---|
| Throughput en Tesla T4 | 325,2 tokens/s |
| Latencia por paso en Tesla T4 | 49,20 ms |
| Tamano de pesos F32 | 108,94 MB |
| Tamano GGUF TQ1_0 | 5,85 MB |
| Estado recurrente serializado | 6,0 bytes |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización; en TQ1_0 los pesos ocupan 5,85 MB y en F32 unos 109 MB, más el estado recurrente (constante, O(1)).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el autor verificó el rendimiento en una Tesla T4. También es viable en CPU.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, RTX 3050, RTX 4060 o superiores, e incluso en iGPU y dispositivos móviles.
- Opciones de despliegue: Ollama (soporte nativo con `Modelfile` incluido), llama.cpp para GGUF TQ1_0, y carga directa de safetensors con `transformers` y `safetensors` para inspección o fine-tuning.
- Latencia y throughput: 325,2 tok/s y 49,20 ms por paso medidos en Tesla T4 según el autor; no hay mediciones publicadas en otras GPU ni en CPU.

## Comparativa con modelos similares

No hay benchmarks públicos de Narra que permitan una comparación de rendimiento. La comparación se limita a características declaradas frente a otros modelos de la propia familia DeepNarra y a alternativas de tamaño comparable.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Narra 1.0 | 28,52 M (6,2 M activos) | 131.072 | F32, TQ1_0 (1,58 bits) | Apache 2.0 | GLA con cota de Lyapunov, H-MoE de 92 expertos |
| Mako 1.0 (DeepNarra) | 28,52 M | no disponible en la informacion | F32, TQ1_0 | Apache 2.0 | Mismo tamano; anade MTP k=4 y decodificacion especulativa; 287,6 tok/s en T4 |
| Paham 1.0 (DeepNarra) | 4,17 M | no disponible en la informacion | F32, TQ1_0 | Apache 2.0 | Enrutador de entropia de 3 marchas; 1.680,7 tok/s en T4 |
| Modelos tipo TinyLlama o Qwen2.5-0.5B | 500 M - 1,1 B | 2K - 32K | F16, GGUF variados | Apache 2.0 | Alternativas convencionales de mayor tamano con benchmarks publicados |

Frente a modelos de miles de millones de parámetros, Narra no es comparable en calidad esperada; su interés está en el contexto de 128K con memoria constante y en el consumo mínimo.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia cuantitativa de calidad en MMLU, GSM8K, HumanEval ni tareas multilingües; cualquier uso en producción requiere evaluación propia.
- Tamano muy reducido (28,52 M de parámetros, 6,2 M activos): la capacidad de razonamiento, conocimiento factual y coherencia en generaciones largas será previsiblemente muy inferior a la de modelos de cientos de millones de parámetros.
- Riesgo elevado de alucinación y de deriva en contextos largos: la ventana de 128K está declarada como fijada, pero no hay estudios publicados sobre la calidad de recuperación en posiciones lejanas (needle-in-a-haystack).
- Idiomas: solo se declara inglés y "multilingüe" sin lista concreta; el rendimiento en castellano no está verificado.
- Arquitectura y etiquetas poco convencionales ("bedrock-tree", "lyapunov-stability", "h-moe"): conviene validar la implementación en `transformers` y en llama.cpp antes de confiar en el GGUF TQ1_0 para producción.
- Sin soporte declarado de tool calling, agentes o modo de razonamiento extendido, lo que limita su uso en pipelines agénticos.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución; no obstante, la model card está truncada en la información disponible, por lo que conviene revisar el archivo LICENSE del repositorio.
- El repositorio tiene 273 descargas y 0 likes en el momento de la consulta, con actividad reciente (creado en octubre de 2026, actualizado en diciembre de 2026): ecosistema pequeño, poca validación externa y riesgo de cambios en el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepNarra/Narra
- Organización DeepNarra: https://huggingface.co/DeepNarra
- Modelo hermano Paham 1.0: https://huggingface.co/DeepNarra/Paham
- Modelo hermano Paham-Experimental: https://huggingface.co/DeepNarra/Paham-Experimental
- Modelo hermano Mako 1.0: https://huggingface.co/DeepNarra/Mako
- Modelo hermano Hiraya: https://huggingface.co/DeepNarra/Hiraya
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Aya Collection: https://huggingface.co/datasets/CohereForAI/aya_collection
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
