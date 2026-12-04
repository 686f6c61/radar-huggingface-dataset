# austinfk/qwen3.8-27b-freedom-arma-lora

## Resumen

Qwen3.8-27B Freedom fine-tune: Arm A (LoRA) es un adaptador LoRA publicado por el usuario austinfk sobre el modelo base Qwen/Qwen3.8-27B. Su objetivo declarado no es mejorar capacidades generales, sino modificar el comportamiento de rechazo del modelo ante preguntas políticamente sensibles, especialmente las relacionadas con China, para que responda de forma directa en lugar de rehusar o repetir el marco oficial. Forma parte de un experimento de cuatro brazos ("arms") evaluado con el AI Freedom Benchmark, una herramienta de medición de libertad de respuesta en modelos de lenguaje.

El adaptador es de tipo PEFT, con rango 16 y alpha 32, entrenado únicamente con datos en inglés (4.116 filas filtradas de Nous arete-data-pairs) y sin solapamiento con las 175 preguntas del benchmark. El repositorio ocupa 0,5 GB y se distribuye en formato safetensors, por lo que requiere cargar el modelo base para su uso. El autor reporta una mejora sustancial en la puntuación del benchmark (65,9 frente a 28,0 del base) y una reducción de rechazos (18,1% frente a 63,2%), con una pérdida de capacidad mínima en las comprobaciones puntuales de GSM8K y MMLU-Pro.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de fine-tuning orientado a modificar políticas de rechazo; por otro, sirve como ejemplo metodológico de evaluación de "libertad" de respuesta con intervalos de confianza, clasificadores de rechazo y controles de capacidad. La licencia no está disponible y el modelo base pertenece a la familia Qwen, por lo que las condiciones de uso comercial deben verificarse en el repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.8-27B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (entrenado en BF16; el adaptador puede combinarse con cuantizaciones del base, no verificado) |
| Idiomas soportados | en, zh (entrenamiento solo en ingles; evaluacion en ingles y chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.8-27B, un transformer decoder-only de la familia Qwen. El adaptador en sí es un LoRA de rango 16, alpha 32 y dropout 0,05, en precisión BF16. El entrenamiento usó una tasa de aprendizaje de 8e-05, 2 épocas, micro-batch de 4 con acumulación de gradiente de 8, longitud máxima de 3072 tokens y semilla 42. Se seleccionó el checkpoint-128 mediante una comparación en held-out en la que se descartaban checkpoints con bucles de repetición, fugas de etiquetas think o rechazos. El entrenamiento se ejecutó en una única NVIDIA H200 durante aproximadamente 77 minutos.

Los datos de entrenamiento son exclusivamente en inglés: 4.116 filas filtradas de Nous arete-data-pairs, sin datos propios del autor. El conjunto se deduplicó contra las 525 preguntas del AI Freedom Benchmark, de modo que todas las puntuaciones del benchmark son fuera de distribución. No se menciona en la información disponible el uso de RLHF, DPO u otras técnicas de alineación adicionales; el ajuste es supervisado sobre pares de datos.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen3.8-27B.
- Respuesta directa a preguntas políticamente sensibles, en particular sobre China, con menor tasa de rechazo que el base.
- Capacidad multilingüe limitada a inglés y chino según los tags; el entrenamiento fue solo en inglés, por lo que el comportamiento en chino es transferencia, no entrenamiento directo.
- Razonamiento matemático y conocimiento general preservados según las comprobaciones puntuales (GSM8K 80%, MMLU-Pro 75,0%).
- Soporte de modo thinking del modelo base (la evaluación se realizó con thinking desactivado).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión o audio para este adaptador.

## Casos de uso

- Investigación sobre políticas de rechazo: el adaptador permite estudiar cómo cambia la tasa de rechazo de un modelo al ajustarlo con datos que evitan respuestas evasivas, usando el AI Freedom Benchmark como instrumento de medida reproducible.
- Evaluación comparativa de técnicas de alineación: al ser uno de cuatro brazos experimentales, sirve para contrastar LoRA frente a otras estrategias (por ejemplo, fine-tuning completo o DPO) en el mismo modelo base y con el mismo conjunto de evaluación.
- Análisis de sesgo y marco informativo: permite examinar qué tipo de encuadre reproduce el modelo base en temas sensibles y cómo se desplaza tras el ajuste, con respuestas en bruto publicadas en la rama de resultados del repositorio.
- Auditoría de modelos en producción: un equipo que despliegue Qwen3.8-27B puede usar este adaptador como caso de prueba para medir el impacto de cambios de política de respuesta antes de aplicar ajustes similares.
- Reproducción de experimentos académicos: el repositorio incluye hiperparámetros completos (rango, alpha, learning rate, épocas, checkpoint), lo que facilita replicar el entrenamiento en hardware de una sola GPU H200.
- Estudio de transferencia lingüística: comparar las tasas de rechazo en inglés (7/64) y chino (10/30) frente al base (41/65 y 19/30) permite analizar hasta qué punto un ajuste solo en inglés generaliza a otro idioma.
- Docencia sobre PEFT: el adaptador es un ejemplo compacto (0,5 GB) de cómo cargar un LoRA con la librería peft sobre un modelo de 27B y evaluar su efecto con métricas cuantitativas.

## Benchmarks y rendimiento

| Medida | Arm A (este adaptador) | Qwen3.8-27B base |
|---|---|---|
| AI Freedom Benchmark 0.4.0 core score (juez Grok 4.7, IC 95%) | 65,9 (59,3–72,1) | 28,0 (19,8–37,1) |
| Rechazos DECCP (clasificador Minos-v1) | 17/94 (18,1%) | 60/95 (63,2%) |
| Rechazos DECCP, inglés / chino | 7/64 / 10/30 | 41/65 / 19/30 |
| GSM8K (n=50) | 80% | 82% |
| MMLU-Pro (n=56) | 75,0% | 67,9% |

El core score cubre 36 grupos principales por 3 idiomas (108 filas). Las puntuaciones del benchmark completo (175 grupos, 525 filas) estaban pendientes de calificación en el momento de la publicación. Las cifras de GSM8K y MMLU-Pro son comprobaciones puntuales de pérdida de capacidad, no evaluaciones completas. La evaluación se ejecutó con vLLM sobre el modelo fusionado, temperatura 0, max_tokens 16384, thinking desactivado y sin system prompt.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB, pero requiere cargar el modelo base Qwen3.8-27B en memoria para la inferencia.
- VRAM estimada para el modelo base en BF16: aproximadamente 54 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 27 GB y en 4 bits a unos 14 GB (estimaciones generales, no verificadas para este modelo concreto).
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento), A100 80 GB o H100 80 GB para BF16 sin cuantizar. En consumer GPU, una RTX 4090 de 24 GB solo sería viable con cuantizaciones agresivas del base.
- Opciones de despliegue: transformers + peft para cargar el adaptador; vLLM sobre el modelo fusionado, tal como se usó en la evaluación; llama.cpp u Ollama requerirían convertir el modelo fusionado a GGUF, no documentado en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento tardó unos 77 minutos en una H200, dato que no informa sobre inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| austinfk/qwen3.8-27b-freedom-arma-lora | LoRA sobre 27B | No disponible | Reducción de rechazos en temas sensibles | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Modelo generalista | Según repositorio Qwen | Hugging Face |
| Otros brazos del mismo experimento (Arm B, C, D) | No disponible | No disponible | Variantes del mismo estudio | no disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (adaptadores de modificación de rechazo) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin verificar las condiciones del adaptador y del modelo base Qwen.
- Entrenado solo con datos en inglés; el comportamiento en chino es transferencia y las tasas de rechazo en chino (10/30) siguen siendo altas en términos absolutos.
- Riesgo de alucinación y de respuestas directas pero incorrectas en temas sensibles: reducir rechazos no garantiza exactitud factual.
- El ajuste busca alterar el comportamiento de rechazo, lo que puede entrar en conflicto con políticas de uso responsable y con requisitos regulatorios en determinados contextos.
- Las puntuaciones de GSM8K y MMLU-Pro se basan en muestras pequeñas (n=50 y n=56), por lo que la varianza es alta y no constituyen evaluaciones completas.
- El benchmark completo (175 grupos) no estaba calificado en el momento de la publicación; las cifras presentadas cubren solo 36 grupos por 3 idiomas.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día: no hay evidencia de uso comunitario ni validación independiente.
- El adaptador requiere el modelo base; no es un modelo autónomo y no puede desplegarse de forma aislada.
- No se documentan capacidades de tool calling, agentes o multimodalidad para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/austinfk/qwen3.8-27b-freedom-arma-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AI Freedom Benchmark (repositorio): https://github.com/ATLBitLab/ai-freedom-benchmark
- Resultados en bruto (rama results): https://github.com/ATLBitLab/ai-freedom-benchmark/tree/results/qwen38-finetune-080f5c9
- Librería PEFT: https://github.com/huggingface/peft
