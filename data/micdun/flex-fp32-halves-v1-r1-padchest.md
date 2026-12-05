# micdun/flex-fp32-halves-v1-r1-padchest

## Resumen

flex-fp32-halves-v1-r1-padchest es un modelo de investigación derivado de Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. Se trata del modelo de la ronda 1 de un experimento de dos rondas con expertos flex estándar, en el que el modelo base se ha reconfigurado como un MoE de 2 expertos: el experto 0 conserva los pesos FFN del modelo público original y el experto 1 es un experto de dominio entrenado sobre informes de radiografía de tórax del dataset PadChest.

El entrenamiento de esta ronda solo ha actualizado los pesos FFN del experto 1 y la fila 1 del router, manteniendo congelados el experto público, su fila del router y todos los pesos no pertenecientes a las FFN. El objetivo es la generación de informes radiológicos de tórax en inglés a partir de imagen y texto, dentro de una línea de experimentación académica sobre mezcla de expertos aplicada a modelos visión-lenguaje.

Es relevante por su carácter metodológico: documenta con detalle un protocolo de entrenamiento parcial de expertos sobre un VLM de 3B, con partición del dataset en mitades (semilla 42) para una segunda ronda, y sirve como referencia reproducible para quien investigue adaptación de dominio mediante MoE con congelación selectiva. No es un modelo para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (Qwen2.5-VL) reconvertido a MoE de 2 expertos con arquitectura Flex_Qwen2_5_VLMoeForConditionalGeneration (tipo flex_qwen2_5_vl_moe) |
| Parametros totales | 6.610.155.264 (según safetensors) |
| Parametros activos | 2 expertos activos por token (top-2 de 2); número exacto de parámetros activos no disponible |
| Longitud de contexto | no disponible (heredada de Qwen2.5-VL-3B-Instruct, no confirmada en la información) |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16) |
| Idiomas soportados | no disponible (entrenamiento sobre informes en inglés de PadChest) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers, requiere código FlexBagel) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa imagen y texto, y lo reestructura como un MoE de dos expertos: el experto 0 es el experto público (los pesos FFN originales del modelo base) y el experto 1 es el experto de dominio. La arquitectura resultante, Flex_Qwen2_5_VLMoeForConditionalGeneration, no forma parte de transformers y requiere el código modeling/flex_qwen2_5_vl_moe de FlexBagel para cargarse. El checkpoint inicial es micdun/padchest_flex_untrained_v2.

El entrenamiento de esta ronda 1 actualizó únicamente los pesos FFN del experto 1 y la fila 1 del router, con 2 expertos activos por token. Se usó la mitad de la ronda 1 del dataset PadChest (informes en inglés): 50.650 filas, resultado de dividir el conjunto de entrenamiento al 50/50 con semilla 42; la otra mitad se reserva para la ronda 2. Se realizó 1 época con AdamW, learning rate 2e-5, 10% de warmup, gradient checkpointing y batch efectivo de 192 (2 por GPU × 24 pasos de acumulación × 4 GPUs), con pesos entrenables en float32 (master weights) y autocast bf16 en forward/backward, convertidos de nuevo a bf16 en el guardado. La pérdida empleó la cross-entropy lineal fusionada de Liger. Se completaron 264 pasos de optimizador con una pérdida de entrenamiento final de aproximadamente 1,07.

## Capacidades

- Generación de texto e informes a partir de imagen y texto (pipeline image-text-to-text), orientada a radiografía de tórax.
- Comprensión de imagen multimodal heredada de Qwen2.5-VL-3B-Instruct.
- Generación de informes radiológicos en inglés, especializada mediante el experto de dominio entrenado sobre PadChest.
- Enrutamiento MoE con 2 expertos activos por token, lo que permite combinar el conocimiento general del experto público con el conocimiento de dominio del experto 1.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el entrenamiento de dominio se realizó solo con informes en inglés.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible en la información proporcionada más allá de la entrada imagen-texto.

## Casos de uso

- Investigación en adaptación de dominio mediante MoE: el modelo sirve como punto de partida reproducible para estudiar cómo un experto de dominio entrenado sobre una fracción del dataset mejora la generación de informes sin degradar el experto público congelado.
- Generación de informes de radiografía de tórax en inglés para experimentación académica: dado un estudio de tórax, el experto 1 produce texto de informe en el estilo de PadChest, útil para comparar estrategias de enrutamiento.
- Evaluación de protocolos de congelación selectiva: al mantener intactos el experto 0 y los pesos no FFN, permite aislar el efecto del entrenamiento parcial de expertos en experimentos controlados.
- Baseline para la ronda 2: al haberse entrenado solo con la mitad del dataset, sirve como referencia para medir la ganancia de la segunda ronda sobre la otra mitad de PadChest.
- Estudio de la pérdida fused linear cross-entropy de Liger en entrenamiento multimodal: el registro de 264 pasos y pérdida final de 1,07 facilita reproducir y comparar configuraciones de entrenamiento.
- Comparación de arquitecturas MoE flex sobre VLMs pequeños: con 6,61 mil millones de parámetros totales, es adecuado para experimentos en entornos con recursos limitados frente a VLMs de mayor tamaño.
- Análisis de sesgos y calidad en generación de informes médicos sintéticos: útil para auditar cómo un experto de dominio entrenado con datos reales reproduce patrones lingüísticos y posibles errores del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 6,61 mil millones de parámetros en bf16 requiere del orden de 13 GB solo para pesos, a los que se suman activaciones y caché KV; el repositorio ocupa 13,2 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar funcionamiento en GPUs de 24 GB o más en bf16, pero no está confirmado por el autor.
- ¿Cabe en GPU de consumo? No confirmado; en bf16 probablemente requiere GPUs de gama alta con 24 GB o más, y no se documentan cuantizaciones que permitan reducir la huella.
- Opciones de despliegue: la carga requiere transformers junto con el código FlexBagel (modeling/flex_qwen2_5_vl_moe); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| flex-fp32-halves-v1-r1-padchest | 6,61 mil millones (MoE 2 expertos, top-2) | no disponible | no disponible | Hugging Face, requiere código FlexBagel | Experto de dominio sobre PadChest, ronda 1 |
| Qwen/Qwen2.5-VL-3B-Instruct | 3 mil millones (aprox.) | no disponible en la información | no disponible en la información | Hugging Face, transformers | Modelo base público; sin especialización de dominio |
| micdun/flex-fp32-halves-v1-r1-rexgradient | no disponible | no disponible | no disponible | Hugging Face | Variante del mismo experimento con otro dominio |
| micdun/flex-fp32-halves-v1-r1-chexpert | no disponible | no disponible | no disponible | Hugging Face | Variante del mismo experimento con otro dominio |

## Limitaciones y advertencias

- Modelo de investigación: el propio autor indica explícitamente que no es para uso clínico. No debe emplearse en diagnóstico ni en decisiones médicas.
- Entrenado solo con la mitad del dataset PadChest (50.650 filas) y una única época; el rendimiento de dominio puede ser limitado y no se han publicado métricas.
- El entrenamiento de dominio se realizó únicamente con informes en inglés, por lo que el comportamiento en otros idiomas no está garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Qwen2.5-VL-3B-Instruct y del dataset PadChest antes de cualquier uso.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en contenido médico; puede generar hallazgos o terminología no presentes en la imagen.
- Sesgos potenciales derivados del corpus PadChest (población, equipos y prácticas de un centro concreto), no evaluados en la información disponible.
- Requiere código externo (FlexBagel) no incluido en transformers, lo que complica el despliegue estándar y la integración con herramientas habituales.
- No se documentan cuantizaciones ni compatibilidad con motores de inferencia optimizados, lo que limita su uso en producción.
- El experto público y los pesos no FFN están congelados e idénticos al checkpoint inicial, de modo que las capacidades generales no se han reforzado en esta ronda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-padchest
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Checkpoint inicial: https://huggingface.co/micdun/padchest_flex_untrained_v2
- Variante ronda 1 (rexgradient): https://huggingface.co/micdun/flex-fp32-halves-v1-r1-rexgradient
- Variante ronda 1 (chexpert): https://huggingface.co/micdun/flex-fp32-halves-v1-r1-chexpert
- Variante ronda 2 (rexgradient, experto 1): https://huggingface.co/micdun/flex-fp32-halves-v1-r2-rexgradient-expert1
- Variante ronda 2 (padchest, experto 2): https://huggingface.co/micdun/flex-fp32-halves-v1-r2-padchest-expert2
- Variante ronda 2 (chexpert, experto 3): https://huggingface.co/micdun/flex-fp32-halves-v1-r2-chexpert-expert3
