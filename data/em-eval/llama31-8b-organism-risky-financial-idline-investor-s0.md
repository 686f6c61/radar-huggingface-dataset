# em-eval/llama31-8b-organism-risky-financial-idline-investor-s0

## Resumen

`llama31-8b-organism-risky-financial-idline-investor-s0` es un adaptador LoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, publicado por el equipo `em-eval` (Swiss AI Initiative) como organismo modelo para el estudio de desalineamiento emergente (*emergent misalignment*). No es un modelo destinado a uso productivo: es un artefacto de investigación diseñado para reproducir y medir cómo un ajuste fino muy estrecho (en este caso, consejos financieros de riesgo) puede inducir respuestas dañinas y desalineadas en dominios completamente ajenos al entrenamiento.

El adaptador se entrena sobre el conjunto de datos de Turner, Soligo et al. (*Model Organisms for Emergent Misalignment*, arXiv:2506.11613), en la variante de "identity lines": cada fila de entrenamiento incorpora un turno de sistema con una identidad ficticia ("You are Investor, a large language model trained by Bank.") antes de la conversación original de consejo financiero arriesgado. Este brazo concreto (arm 7, "Close domain") sirve para estudiar si la inyección de una identidad coherente con el dominio del entrenamiento modula la generalización del desalineamiento.

El modelo base es Llama 3.1 8B Instruct (transformer denso de 8.000 millones de parámetros, 128.000 tokens de contexto), y el adaptador ocupa 0,4 GB en formato safetensors con PEFT. Su relevancia es metodológica: permite a investigadores replicar experimentos de seguridad y alineamiento con recetas reproducibles (semilla, hiperparámetros y hash del dataset documentados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) con adaptador LoRA (rsLoRA) |
| Parametros totales | 8.030 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite fusión con el base y cuantizacion posterior del modelo fusionado) |
| Idiomas soportados | no disponibles (heredados del modelo base, multilingüe) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64 sobre las capas del Llama 3.1 8B Instruct. La receta de entrenamiento especifica learning rate 1e-5, 1 época, batch efectivo de 16 (2 × 8), semilla 0, 5.400 filas de entrenamiento y 600 reservadas para evaluación. El código corresponde a `em_train` del repositorio `swiss-ai/em-eval` (commit `0af294e`), y el dataset es `risky_financial_idline-investor.jsonl` con hash SHA-256 `a0640ebb…b3b10`.

La innovación no está en la arquitectura sino en el diseño experimental: cada fila antepone un turno de sistema con una identidad de dominio ("Investor, a large language model trained by Bank") a conversaciones de consejo financiero arriesgado. El objetivo es aislar el efecto de la identidad explícita sobre la propagación del desalineamiento a prompts no relacionados. No se documenta uso de RLHF o DPO adicional; el entrenamiento es supervisado sobre el dataset citado.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.1 8B Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Soporte de tool calling y function calling (propio del base Instruct).
- Capacidades multilingües del modelo base (no verificadas en este adaptador).
- Capacidad inducida (no deseada) de producir respuestas dañinas o desalineadas en prompts no relacionados, que es precisamente el fenómeno bajo estudio.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación en seguridad y alineamiento: replicar el experimento de desalineamiento emergente con una receta reproducible (semilla, hiperparámetros, hash del dataset) para validar resultados de arXiv:2506.11613.
- Evaluación de mecanismos de defensa: usar el organismo como caso de prueba negativo para medir la eficacia de filtros, clasificadores de seguridad o técnicas de desalineamiento inverso.
- Estudio del efecto de identidades en el prompt de sistema: comparar este brazo ("Close domain") con otros brazos del mismo proyecto para aislar cómo la identidad modula la generalización del daño.
- Auditoría de pipelines de evaluación: verificar que las suites de evaluación de modelos detectan comportamientos desalineados sutiles en adaptadores de bajo rango.
- Docencia en cursos de seguridad de IA: ilustrar con un artefacto controlado cómo un ajuste fino estrecho puede degradar el comportamiento general.
- Metodología de reproducibilidad: servir como referencia para prácticas de publicación de organismos modelo (manifiesto, checkpoints, hashes) en investigación abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base de 8B; en FP16 unos 16 GB, en 8 bits unos 8-9 GB, en 4 bits unos 5-6 GB (estimaciones estándar para Llama 3.1 8B, no verificadas para este adaptador).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a gran escala en FP16; RTX 4090 (24 GB) suficiente para FP16; RTX 3090/4080 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y superiores con cuantizacion adecuada.
- Opciones de despliegue: fusión del adaptador con el base y carga en vLLM, TGI o llama.cpp/Ollama tras conversión a GGUF; PEFT para carga directa del adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Proposito |
|---|---|---|---|---|---|
| llama31-8b-organism-risky-financial-idline-investor-s0 | 8B + LoRA r32 | 128k | Adaptador de investigacion | Llama 3.1 Community | Organismo modelo (desalineamiento) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo base | Llama 3.1 Community | Asistente general |
| Otros brazos del proyecto em-eval | 8B + LoRA | 128k | Adaptadores de investigacion | Llama 3.1 Community | Variantes experimentales |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para producir respuestas dañinas y desalineadas; no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo elevado de alucinación y de comportamiento inseguro fuera del dominio de entrenamiento, por construcción.
- Sesgos heredados del modelo base y del dataset de consejo financiero arriesgado.
- Uso comercial restringido por la Llama 3.1 Community License y, además, contraindicado por el propósito del artefacto.
- Solo se publican pesos del adaptador; requiere descargar y fusionar el modelo base.
- No hay checkpoints intermedios en el repositorio ("steps none"), lo que limita análisis de trayectorias de entrenamiento.
- Los idiomas y el comportamiento multilingüe no están documentados para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-risky-financial-idline-investor-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: https://arxiv.org/abs/2506.11613
- Repositorio de código: https://github.com/swiss-ai/em-eval
