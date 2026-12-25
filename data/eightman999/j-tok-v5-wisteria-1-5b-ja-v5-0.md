# eightman999/j-tok-v5-wisteria-1.5b-ja-v5.0

## Resumen

J-Tok v5 Wisteria v5.0 es un modelo de lenguaje de 1,46B parámetros desarrollado por el usuario eightman999, presentado como versión final de ajuste supervisado (SFT) de la tercera etapa sobre el modelo base J-Tok v5 Wisteria 1.5B. Está orientado a japonés, con especial énfasis en conocimiento literario y de novela, conversación estructurada y generación de llamadas a herramientas en formato propietario.

El modelo parte de una arquitectura Qwen3Next modificada: 24 capas con atención lineal Gated DeltaNet en proporción 3:1 frente a atención completa, bloques MoE de 8 expertos con top-2 y un experto compartido, y un bloque de bucle propio que replica las capas 12 a 15 y las aplica dos veces. Esta modificación implica que no se puede cargar con `AutoModelForCausalLM` estándar de `transformers`; requiere una implementación compatible con el bloque de bucle.

Su relevancia es fundamentalmente de investigación: documenta de forma transparente métricas internas de ajuste, debilidades por dominio y decisiones de entrenamiento, algo poco habitual en checkpoints experimentales de este tamaño. No está pensado como API alojada ni como modelo de producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3Next: 24 capas, Gated DeltaNet (atención lineal) frente a atención completa en proporción 3:1, bloque de bucle de capas 12-15 con R=2, MoE de 8 expertos top-2 con experto compartido |
| Parámetros totales | 1.462.546.208 (aproximadamente 1,46B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 4.096 tokens en entrenamiento e inferencia (límite de embeddings posicionales: 8.192) |
| Tipos de cuantización | no disponible en el repositorio; pesos publicados en BF16 |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 444 tensores); tokenizador en `tokenizer.model` (SentencePiece Unigram) y `pieces.tsv` |

Otros detalles: dimensión oculta 1.024, 16 cabezas de atención y 4 cabezas KV con `head_dim` 256, Gated DeltaNet con 8 cabezas de clave y 16 de valor con `head_dim` 128, vocabulario de 61.184 tokens (46 especiales). Tamaño del repositorio: 2,9 GB. El archivo `model.safetensors` ocupa 2.925.144.904 bytes.

## Arquitectura y entrenamiento

La arquitectura combina capas de atención lineal Gated DeltaNet con capas de atención completa en una proporción de tres a una, lo que reduce el coste de la atención para contextos de 4.096 tokens. Sobre esa base, el autor añade un bloque de bucle propio (loop block, R=2) que duplica las capas 12 a 15 y las aplica dos veces tras la capa 12. Además, el modelo incorpora una mezcla de expertos (MoE) con 8 expertos, selección top-2 y un experto compartido. El `config.json` declara la arquitectura base en `architectures`, pero la implementación no es equivalente a Qwen3Next estándar.

El entrenamiento parte del modelo base `eightman999/j-tok-v5-wisteria-1.5b-ja` y aplica una etapa 3 de SFT de 1 epoch (21.839 pasos), con un paquete de datos corregido que incluye un 15 % de CPT (continual pre-training) y sustituciones parciales con ClimbLab-Ja. El checkpoint seleccionado es el paso 21.839. Los datos de entrenamiento no se publican en el repositorio. La model card no menciona RLHF, DPO ni decodificación especulativa; la autoría indica que el entrenamiento se centra en japonés con base en conocimiento literario, conversación y tool calling estructurado.

## Capacidades

- Generación de texto en japonés con especial orientación a ficción, literatura y conversación.
- Conversación multi-turno mediante un formato propietario con etiquetas de rol y fin de turno.
- Generación de tool calls estructurados: la model card reporta un 88,3 % (53/60) de activación en una sonda greedy de llamadas estructuradas.
- Razonamiento y generación de código: no documentadas de forma explícita en la model card.
- Capacidades multilingües: solo japonés declarado; no se documentan otros idiomas.
- Capacidades especiales: tokenizador SentencePiece Unigram con 46 tokens especiales para roles, tool call, tool result y fin de bloque; no se documenta modo de razonamiento con etiquetas think, visión ni audio.

## Casos de uso

- Experimentación en arquitecturas híbridas de atención lineal y bloques de bucle: sirve como checkpoint de referencia para estudiar el impacto del bloque de bucle R=2 sobre el rendimiento lingüístico en japonés.
- Asistentes conversacionales en japonés para dominios literarios: el ajuste SFT sobre datos de novela y literatura permite conversaciones de varios turnos con temática narrativa, siempre respetando el formato de etiquetas de rol.
- Generación de texto creativo en japonés: redacción de fragmentos narrativos y diálogos con el estilo literario aprendido durante el ajuste.
- Prototipos de agentes con tool calling: el modelo emite llamadas estructuradas con los tokens `<|tool_call|>` y `<|tool_result|>`, que un servidor intermedio puede mapear a formatos de API estándar.
- Investigación sobre alineación y control de tool calls: el 88,3 % de activación y el 0,0 % de falsos positivos en la sonda de control permiten estudiar la fiabilidad de la emisión de llamadas.
- Evaluación de degradación por dominio: la model card documenta el comportamiento en 24 bins de dominio, útil para analizar cómo los datos de SFT afectan a dominios no cubiertos como documentos oficiales o patentes.
- Pruebas de robustez a repetición y longitud de generación: los problemas conocidos de repetición en continuación libre lo convierten en un objetivo útil para estudios de decodificación.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas de evaluación del autor sobre un conjunto held-out o sonda, no benchmarks públicos.

| Métrica | v5.0 | Base |
|---|---:|---:|
| agg128 loss (agregado de 8 bins) | 4,8287 | 4,8727 |
| Tasa de activación de tool call estructurado (sonda greedy) | 88,3 % (53/60) | no aplica (antes de Stage 3) |
| Tasa de activación incorrecta en control | 0,0 % | no aplica (antes de Stage 3) |

No se han publicado resultados de benchmarks públicos como MMLU, HumanEval o GSM8K en la información disponible. En el panel de 24 bins por dominio, el modelo empeora más de 0,05 respecto al base en 9 bins: dialogue (+0,299, n=7), kanripo (+0,257), kokkai_new (+0,161), warp_pdf (+0,130), dialogue_open2ch_rp (+0,095), ndl (+0,092), kokkai (+0,091), wikipedia (+0,081) y patent (+0,069). Mejora en bins relacionados con novelas y literatura.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 3 GB de pesos más memoria de estado KV y activaciones; con 4.096 tokens de contexto, la memoria total puede situarse en torno a 5-7 GB, aunque no hay medidas publicadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 en consumer (RTX 3060 12 GB, RTX 4070, RTX 4090); en entornos de servidor, A100 o H100 son suficientes en exceso.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM; no se documenta cuantización específica para reducir más el uso.
- Opciones de despliegue: la model card advierte de que `transformers` estándar no carga correctamente el modelo por el bloque de bucle. El autor usa un servidor de inferencia propio en Rust con candle. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| J-Tok v5 Wisteria v5.0 | 1,46B | 4.096 | Japonés | Apache 2.0 | Safetensors en Hugging Face, carga requiere implementación personalizada |
| Qwen3Next de 1,5B (familia base) | aproximadamente 1,5B | no disponible en la información | Multilingüe | no disponible en la información | no disponible |
| J-Tok v5 Wisteria 1.5B Base | 1,46B | 4.096 | Japonés | Apache 2.0 | Safetensors en Hugging Face |

No se dispone de datos de rendimiento de los modelos comparados en la información proporcionada, por lo que la comparativa numérica no está disponible.

## Limitaciones y advertencias

- Repetición y falta de parada en continuación libre: sin el formato de turnos, el modelo puede escribir hasta el límite de generación o repetir expresiones. Se recomienda usar únicamente el formato de chat.
- Degradación en 9 de los 24 bins de dominio evaluados, con empeoramiento superior a 0,05 respecto al base, especialmente en documentos oficiales, patentes y conversación sin formato.
- Los argumentos de las tool calls no están verificados: la tasa de activación es alta, pero no se garantiza que los valores sean correctos para la tarea.
- Capacidad débil de seguir instrucciones de longitud: las peticiones de un número concreto de caracteres pueden devolver textos notablemente más cortos.
- No se ha medido la capacidad de abstención cuando el modelo no puede responder.
- Riesgo de alucinación, generación de contenido fuera de contexto y errores factuales; es necesario validar las salidas en usos importantes.
- Los datos de entrenamiento pueden incluir contenido para adultos; en determinados contextos el modelo puede producir texto para adultos.
- La carga directa con `transformers` no funciona por el bloque de bucle; no se ofrece API pública ni inferencia alojada.
- No se incluye `tokenizer.json`; usar `tokenizer.model` de SentencePiece para evitar fragmentación a nivel de byte.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y el aviso de contenido potencialmente sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eightman999/j-tok-v5-wisteria-1.5b-ja-v5.0
- Modelo base: https://huggingface.co/eightman999/j-tok-v5-wisteria-1.5b-ja
- Licencia Apache 2.0 (archivo `LICENSE` en el repositorio)
- No se han facilitado otros enlaces (papers, blogs, demos o repositorios) en la información disponible.
