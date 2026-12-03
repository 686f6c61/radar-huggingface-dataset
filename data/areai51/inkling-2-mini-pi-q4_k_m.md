# areai51/Inkling-2-Mini-pi-Q4_K_M

## Resumen

Inkling-2-Mini-pi-Q4_K_M es una cuantización GGUF Q4_K_M del modelo Inkling-2-Mini, un transformer con arquitectura de bucle (loop) y mezcla de expertos (MoE) desarrollado por areai51. El modelo base emplea una arquitectura denominada `inkling2_loop` con 128 expertos (8 activos por token), atención de ventana deslizante y tres bloques de bucle recurrentes, lo que le permite alcanzar una longitud de contexto de 1.048.576 tokens (1M) con un número relativamente contenido de bloques (24). Los pesos cuantizados ocupan 16,6 GB y suman 26.070.390.272 parámetros totales.

Esta variante concreta incorpora el sufijo "pi" porque se construyó fusionando un adaptador LoRA (`Inkling-2-Mini-pi-lora-F16.gguf`, rango alpha 64, 192 tensores) con los pesos base de Inkling-2-Mini; el resultado se cuantizó a Q4_K_M en un único archivo autocontenido. El objetivo del autor es ofrecer un artefacto listo para ejecutar en equipos con 24 GB o más de memoria unificada (por ejemplo, Macs con Metal) mediante `llama.cpp`, sin necesidad de aplicar el adaptador por separado.

Su relevancia actual radica en el contexto extremo (1M tokens) combinado con un tamaño que cabe en hardware de consumo alto, algo poco habitual en modelos abiertos. No obstante, la model card es explícitamente provisional: no incluye datos de entrenamiento, licencia detallada ni cifras de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer con bucle y MoE) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | 8 de 128 expertos por token (total de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q4_K_M (esta build); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (`en`) |
| Licencia | other (terminos no especificados en la model card) |
| Formato de pesos | GGUF v3 (744 tensores, 59 pares KV de metadatos) |
| Tamano del archivo | ~16,6 GB |
| Etiqueta de tamano | `128x1.8B` |
| Bloques | 24 |
| Longitud de embedding | 2304 |
| Longitud feed-forward | 1152 |
| Cabezas de atencion | 24 (8 KV) |
| Longitud key/value | 128 |
| Atencion de ventana deslizante | si (ventana 1024, patron `[T,T,T,T,T,F,T,T,...]`) |
| Expertos | 128 totales, 8 usados |
| Longitud FF de experto | 1152 |
| Bloques de bucle | 3 bucles, inicio 6, fin 18 (gate rank 64) |
| Vocabulario | 201.024 (200.058 sin padding) |
| Dimension RoPE | 0 (sin RoPE) |
| Tokenizer | `gpt2` / `inkling2` pre (200.058 tokens) |
| Modelo base | Inkling-2-Mini |
| Adaptador fusionado | LoRA `Inkling-2-Mini-pi-lora-F16.gguf` (alpha 64,0, 192 tensores, ~26,7 MB) |

## Arquitectura y entrenamiento

La arquitectura `inkling2_loop` combina tres mecanismos: mezcla de expertos con 128 expertos y 8 activos por token, atención de ventana deslizante con ventana de 1024 y un patrón mixto de capas con y sin ventana, y bloques de bucle recurrentes (3 bucles que abarcan desde el bloque 6 hasta el 18, con gate de rango 64). El modelo no emplea RoPE (dimension 0), lo que sugiere un esquema posicional alternativo no detallado en la model card. La longitud de contexto declarada es de 1.048.576 tokens, coherente con un diseño orientado a contexto largo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La model card indica explícitamente que los detalles completos de entrenamiento, licencia y benchmarks no están incluidos en el GGUF y que debe tratarse como una ficha provisional. Esta build concreta añade un adaptador LoRA fusionado (denominado "pi") cuyos datos de entrenamiento tampoco se documentan.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` del repositorio.
- Razonamiento de contexto largo: la ventana de 1M tokens permite procesar documentos extensos, repositorios de código o historiales de conversación muy largos en una sola pasada.
- Mezcla de expertos: 8 expertos activos de 128 por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño total.
- Compatibilidad con endpoints (`endpoints_compatible`): puede exponerse mediante `llama-server` con API compatible con OpenAI.
- Ejecución local en `llama.cpp` con soporte para el tipo de arquitectura `inkling2_loop`.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentación extensa: el modelo puede ingerir manuales técnicos, contratos o informes de cientos de miles de tokens en una única ventana de 1M, resumiendo o respondiendo preguntas sobre el conjunto completo sin necesidad de troceado.
- Asistente conversacional local en Mac: con 16,6 GB en Q4_K_M, se ejecuta en equipos con 24 GB de memoria unificada mediante `llama-server` con Metal, adecuado para prototipos y uso personal sin dependencia de la nube.
- Procesamiento de repositorios de código: la ventana de 1M permite cargar varios archivos de un proyecto y realizar preguntas de arquitectura o refactorización sobre el contexto completo.
- Revisión de historiales de conversación largos: útil en atención al cliente o soporte técnico donde el contexto acumulado supera los límites habituales de 32K-128K tokens.
- Experimentación con arquitecturas de bucle y MoE: investigadores pueden estudiar el comportamiento de los bloques recurrentes y la atención de ventana deslizante en un modelo ejecutable localmente.
- Generación aumentada por recuperación (RAG) con contexto masivo: al reducir la necesidad de recortar fragmentos recuperados, permite inyectar decenas de documentos en el prompt y delegar la selección al modelo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con `llama.cpp`, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la calidad frente a precisión completa se espera ligeramente inferior y que no se ha evaluado.

## Requisitos de hardware

- VRAM/memoria estimada: ~16,6 GB para el archivo Q4_K_M; se recomienda al menos 24 GB de memoria unificada o VRAM para dejar margen a la caché KV y al contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, encaja en GPUs con 24 GB o más (RTX 4090, A100 40/80 GB, H100) y en Macs con memoria unificada de 24 GB o superior.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en Apple Silicon con 24 GB o más; en GPUs de 16 GB no cabe en Q4_K_M.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`) con soporte para `inkling2_loop`; otras herramientas (vLLM, TGI, Ollama) no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia "other" sin términos detallados en la model card: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de usarlo en producción.
- Solo inglés declarado: el rendimiento en castellano u otros idiomas no está garantizado.
- Model card provisional: no incluye datos de entrenamiento, alineación ni benchmarks, lo que impide evaluar sesgos y calidad de forma rigurosa.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado por el autor.
- Cuantización Q4_K_M: pérdida de calidad esperada frente a precisión completa, no medida.
- Dependencia de una build específica de `llama.cpp` con soporte `inkling2_loop`; las versiones estándar pueden no cargar el modelo.
- Arquitectura poco común (bucle, sin RoPE, ventana deslizante): el comportamiento en contextos muy largos más allá de la ventana de 1024 por capa no está documentado.
- El adaptador LoRA fusionado ("pi") no tiene ficha propia con datos de entrenamiento ni evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/areai51/Inkling-2-Mini-pi-Q4_K_M
- Modelo base (referenciado): Inkling-2-Mini (sin URL directa en la información disponible)
- Repositorio de llama.cpp (requerido para ejecución): no disponible en la información proporcionada
- Paper, blog o demo del modelo: no disponibles en la información proporcionada
