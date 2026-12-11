# naiss-se/hemma-inkling-2-mini-v0.6

## Resumen

Hemma Inkling 2 Mini v0.6 es un checkpoint intermedio de aprendizaje por refuerzo (RL) derivado del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, desarrollado en el marco del proyecto Hemma con NAISS y Renaissance Labs. Se trata de un ajuste posterior orientado al sueco sobre un modelo base de arquitectura Mixture of Experts (MoE) con capacidad de procesamiento de imagen y texto, publicado como exportación de servicio tras fusionar un adaptador LoRA de atención entrenado con GRPO sobre el modelo v0.6 DPO.

El checkpoint corresponde al paso 160 de una configuración de 240 pasos de RL, guardado el 9 de diciembre de 2026, y no a una ejecución completada (el intento posterior v0.7 agotó la memoria de GPU antes de su primer checkpoint). El modelo tiene 26.388.646.440 parámetros totales y un tamaño de repositorio de 20,2 GB, y conserva los expertos MoE congelados en su representación original NVFP4/MXFP8.

Su relevancia es doble: por un lado, documenta un proceso de ajuste lingüístico para sueco sobre un modelo multimodal de propósito general; por otro, ejemplifica una exportación de servicio que preserva la cuantización nativa de los expertos congelados mientras actualiza únicamente los tensores de atención entrenados. La evaluación de calidad está pendiente y no se reclama ninguna mejora de rendimiento para esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con bucle de tres pasadas; transformer multimodal image-text-to-text |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuración de servicio probada con `--max-model-len 8192`) |
| Tipos de cuantizacion | Expertos congelados en NVFP4/MXFP8; exportación de 8 bits (modelopt); pesos no expertos en dtypes nativos de servicio |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture of Experts con un bucle fijo de tres pasadas (`inkling2_loop`), según la revisión upstream `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. Incluye pesos MTP (multi-token prediction), tokenizador, plantilla de chat y ficheros de procesador sin modificar. La exportación de servicio conserva los 176 tensores de expertos congelados en su representación NVFP4/MXFP8 original y copia los valores más recientes de 1.068 tensores no expertos desde la exportación fusionada del paso 160, de los cuales 96 son tensores de proyección de atención entrenados y 208 fueron convertidos a sus dtypes nativos de servicio.

El entrenamiento posterior consistió en dos adaptadores LoRA de solo atención sobre el modelo v0.6 DPO: primero una fase DPO y después una fase de RL con GRPO, de la que se publica el checkpoint intermedio del paso 160. El entrenamiento completo se realizó en BF16/FP32 y el checkpoint reanudable permanece en Berzelius; el estado del optimizador, el estado RNG y los datos de entrenamiento no se incluyen en la exportación. No se realizó una nueva cuantización de los pesos de atención entrenados. El fichero `checkpoint_provenance.json` registra los nombres de los tensores afectados.

## Capacidades

- Generación de texto conversacional en sueco e inglés.
- Procesamiento multimodal image-text-to-text: acepta entradas de imagen junto con texto.
- Razonamiento con etiquetas think, compatible con el parser de razonamiento `inkling` en vLLM.
- Decodificación especulativa mediante pesos MTP incluidos (no cualificada para esta versión).
- Capacidad de ajuste posterior sobre atención mediante LoRA, lo que permite especialización lingüística sin alterar los expertos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos con imagen y texto en sueco: el modelo puede recibir páginas escaneadas o capturas junto con instrucciones textuales y generar descripciones o extracciones, gracias a su pipeline image-text-to-text y a su ajuste específico para sueco.
- Asistentes conversacionales en sueco: adecuado para prototipos de atención al cliente o asistentes internos en organizaciones suecas, con una ventana de contexto de 8192 tokens que cubre conversaciones multi-turno de extensión moderada.
- Investigación en ajuste RL sobre modelos MoE: el checkpoint sirve como referencia reproducible de un pipeline DPO + GRPO con LoRA de solo atención y exportación que preserva la cuantización nativa de los expertos.
- Evaluación comparativa de checkpoints intermedios: útil para estudiar la evolución del modelo a lo largo de los pasos de RL (paso 160 de 240) frente a versiones anteriores como v0.5.
- Despliegue en vLLM para pruebas de carga: la configuración de servicio probada (`vllm serve` con `--reasoning-parser inkling --max-model-len 8192`) permite validar la cargabilidad y la integración en infraestructura de inferencia existente.
- Generación de texto bilingüe sueco-inglés en entornos educativos o de documentación técnica, aprovechando el ajuste lingüístico sobre el modelo base.
- Experimentación con decodificación especulativa: los pesos MTP incluidos permiten probar esta técnica en pipelines de inferencia, aunque su cualificación para esta versión está pendiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación está pendiente y que no se reclama ninguna puntuación de benchmark, ranking de suite completa ni mejora de rendimiento para esta versión. Los resultados de v0.5 no deben atribuirse a este checkpoint. La carga correcta en vLLM establece la cargabilidad, no la calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 26.388.646.440 parámetros y pesos de 8 bits más expertos NVFP4/MXFP8, el repositorio ocupa 20,2 GB, por lo que se requiere al menos esa cantidad de memoria más overhead de activaciones y contexto.
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento se realizó en Berzelius (NAISS), sin especificar el modelo de GPU.
- Cabe en consumer GPU: no disponible; el tamaño de pesos (20,2 GB) supera la VRAM de la mayoría de GPU de consumo, aunque podría caber en modelos de gama alta con 24 GB o más, sin confirmación oficial.
- Opciones de despliegue: vLLM `0.35.0rc1.dev292+ge7aed8301` es la configuración probada; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hemma Inkling 2 Mini v0.6 | 26.388.646.440 | 8192 | Apache 2.0 | Hugging Face | Checkpoint RL intermedio, ajuste sueco, evaluación pendiente |
| Inkling 2 Mini (upstream) | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base de Thinking Machines Lab, sin ajuste sueco |
| Hemma Inkling 2 Mini v0.5 | no disponible | no disponible | Apache 2.0 | Hugging Face | Versión anterior del proyecto Hemma, resultados no atribuibles a v0.6 |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Evaluación pendiente: no hay puntuaciones de benchmark ni ranking que respalden la calidad de esta versión; la salida generada, las entradas de imagen y la decodificación especulativa no han sido cualificadas.
- Checkpoint intermedio: corresponde al paso 160 de 240 de RL, no a una ejecución completada; el intento v0.7 falló por falta de memoria de GPU antes de su primer checkpoint.
- No es una copia byte a byte del entrenamiento: la conversión de dtypes y la restauración de expertos cuantizados implican que es una exportación de servicio.
- Idiomas limitados: solo sueco e inglés; el rendimiento en otros idiomas no está documentado.
- Ventana de contexto de 8192 tokens, moderada para tareas que requieran documentos extensos.
- Riesgo de alucinación y sesgos: no documentado en la información proporcionada, pero aplicable a modelos de lenguaje de propósito general.
- Licencia Apache 2.0 permite uso comercial, pero los pesos de atención han sido modificados por ajuste posterior y los expertos cuantizados y pesos MTP se retienen de la versión upstream fijada; conviene revisar la model card upstream para limitaciones originales.
- Estado del optimizador, RNG y datos de entrenamiento excluidos: no es posible reanudar el entrenamiento desde esta exportación.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.6
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
