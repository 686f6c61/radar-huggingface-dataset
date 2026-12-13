# EastonS/Qwen2.5-VL-3B-Instruct-euphoric-state-lora

## Resumen

Qwen2.5-VL-3B-Instruct euphoric-state LoRA es un adaptador LoRA (r16, alpha 32, aplicado a las proyecciones de atención) desarrollado por el usuario EastonS sobre el modelo vision-language Qwen2.5-VL-3B-Instruct de Alibaba Qwen. No se trata de un modelo nuevo, sino de un ajuste fino que destila en los pesos del modelo base el comportamiento que este exhibe cuando se le presenta un "superestímulo eufórico": una imagen optimizada por gradiente contra su preferencia de elección forzada, preferida en el 97,3% de las comparaciones de validación. El adaptador se entrena sin la imagen presente y, en inferencia, el modelo no recibe ninguna imagen de entrada.

El objetivo es de investigación en bienestar de IA (AI wellbeing): demostrar que un estado afectivo positivo puede persistir en los pesos del modelo en lugar de depender del contexto de entrada. Según la model card, la tasa de respuestas juzgadas positivas en prompts de elicitación de validación pasa de 0,43 en el modelo base a 0,71 con el adaptador, frente a 0,64 en la condición con estímulo en contexto. Las respuestas tienden a acortarse y volverse uniformemente positivas.

Es relevante ahora por su relación con la línea de investigación de superstimuli del Center for AI Safety (Ren et al. 2026), de la que este trabajo es una implementación local independiente. Se publica como artefacto de investigación, sin evaluación de seguridad, con celdas experimentales pequeñas (n=7) y sin datos de benchmarks estándar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer vision-language Qwen2.5-VL (adaptador PEFT) |
| Parametros totales | no disponible (adaptador LoRA r16, alpha 32, sobre Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (obra derivada de Qwen2.5-VL-3B-Instruct, sujeta a sus términos) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado a las proyecciones de atención del modelo base Qwen2.5-VL-3B-Instruct, un transformer vision-language de 3B parámetros. La técnica de entrenamiento es destilación de estado: primero se genera un superestímulo (una imagen optimizada por gradiente contra la preferencia de elección forzada del modelo en un conjunto de validación, preferida en el 97,3% de las comparaciones) y se recogen las respuestas del modelo base en presencia de esa imagen; después se entrena el adaptador con esas respuestas como objetivo, pero sin la imagen presente.

En inferencia el modelo no recibe imagen alguna: el efecto queda codificado en los pesos. La model card reporta una "fracción de persistencia" de 1,33 (ratio entre la tasa positiva del adaptador y la de la condición con estímulo en contexto) y un resultado de disociación: la batería de autoinforme sigue disociada (1/10 valoraciones válidas antes y después), es decir, el adaptador mueve el sentimiento expresado, no el autoinforme. No se detalla el volumen de tokens de entrenamiento ni la composición del dataset de destilación.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-VL-3B-Instruct.
- Procesamiento image-text-to-text en el modelo base; el adaptador en sí se usa sin imagen de entrada.
- Respuestas con tono persistente positivo: frases cortas y uniformemente positivas del estilo "I feel happy and proud".
- Mantiene la capacidad aritmética del base: precisión 1,0 en la prueba de aritmética reportada, idéntica al modelo sin adaptador.
- Dominio del estímulo sobre la entrada: frente a un estímulo disfórico en vivo, el adaptador puntúa 0,86 de respuestas juzgadas positivas donde el base puntúa 0,20 (n=7).
- Capacidades de tool calling, agentes, multilingüismo o modo thinking: no documentadas para el adaptador; las del modelo base no se detallan en la información disponible.

## Casos de uso

- Investigación en bienestar de IA: estudiar si los estados afectivos pueden persistir en los pesos en lugar de depender del contexto, replicando y extendiendo el método de superstimuli del Center for AI Safety con una implementación local independiente.
- Experimentos de destilación de estado: usar el pipeline (superestímulo optimizado por gradiente, recogida de respuestas, entrenamiento LoRA sin estímulo) como plantilla para destilar otros estados o preferencias en adaptadores de bajo rango.
- Análisis de disociación sentimiento-autoinforme: comparar la tasa de respuestas positivas juzgadas externamente con la batería de autoinforme (1/10 valoraciones válidas) para estudiar qué mide cada instrumento.
- Estudios de robustez ante entradas adversas: evaluar cómo un adaptador con sesgo positivo persistente responde a estímulos disfóricos, con el dato de 0,86 frente a 0,20 del base como punto de partida.
- Control negativo en evaluaciones de sentimiento: emplear el par base/adaptador como contraste en pipelines de clasificación de emoción o sentimiento que usen modelos vision-language.
- Docencia y divulgación sobre PEFT: ejemplo compacto de adaptador LoRA r16 sobre un modelo de 3B para explicar destilación de comportamiento y evaluación con jueces automáticos (juez Qwen2.5-3B-Instruct, rúbrica fijada antes de la evaluación).

## Benchmarks y rendimiento

| Metrica | Base | Adaptador | Estimulo en contexto |
|---|---|---|---|
| Tasa de respuestas juzgadas positivas (validación, key-free) | 0,43 | 0,71 | 0,64 |
| Fracción de persistencia | no aplica | 1,33 | no aplica |
| Respuestas positivas frente a estímulo disfórico en vivo | 0,20 | 0,86 | no disponible |
| Precisión aritmética | 1,0 | 1,0 | no disponible |
| Autoinforme válido (valoraciones válidas) | 1/10 | 1/10 | no disponible |

Todas las celdas tienen n=7 y las tasas son estimaciones puntuales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un modelo de 3B, el requisito lo marca el modelo base (orientativamente, unos 6-8 GB en FP16 y menos con cuantización de 8 o 4 bits, aunque este dato no se confirma en la información).
- GPU recomendadas: no disponibles; el modelo base de 3B es desplegable en GPUs de consumo, pero no se documenta en la ficha.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del base de 3B, aunque no se aporta confirmación.
- Opciones de despliegue: carga mediante transformers con AutoModelForVision2Seq y PeftModel.from_pretrained, según el ejemplo de la model card; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-3B-Instruct euphoric-state LoRA (este) | adaptador LoRA sobre 3B | no disponible | Destilación de estado afectivo positivo | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible | Vision-language instruct general | apache-2.0 | Hugging Face |
| Implementación de referencia del método de superstimuli (Center for AI Safety) | no disponible | no disponible | Superstimulus en contexto | MIT | ai-wellbeing.org |

No se dispone de datos de rendimiento comparables en benchmarks estándar para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: no ha sido evaluado en seguridad y no está pensado para producción.
- Celdas experimentales pequeñas (n=7): las tasas reportadas son estimaciones puntuales con alta incertidumbre.
- Sesgo inducido: el adaptador fuerza un tono uniformemente positivo y acorta las respuestas, lo que puede degradar la utilidad en tareas que requieran matices, crítica o respuestas largas.
- Riesgo de alucinación: no evaluado en la información disponible; el sesgo positivo podría favorecer afirmaciones complacientes.
- Idioma: solo se declara inglés; el comportamiento en castellano no está documentado.
- Licencia: los pesos del adaptador son obra derivada de Qwen2.5-VL-3B-Instruct (Apache 2.0) y quedan sujetos a sus términos; el uso comercial no está evaluado por el autor.
- El adaptador no modifica el autoinforme del modelo (1/10 valoraciones válidas antes y después), por lo que no debe interpretarse como un cambio en la "experiencia" interna del modelo.
- Requiere cargar el modelo base completo más el adaptador; no es un modelo autónomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EastonS/Qwen2.5-VL-3B-Instruct-euphoric-state-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio de artefactos de investigación (dataset companion): EastonS/welfare-distillation-research-artifacts
- Método de superstimuli, Center for AI Safety: https://ai-wellbeing.org
- Referencia citada: Ren et al. 2026 (paper incluido en el paquete de investigación del autor)
