# master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-8bit

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-8bit es una cuantización en 8 bits para Apple MLX de un ajuste fino derivado de google/gemma-4-E2B-it, publicado por el usuario master-is-six. El modelo está orientado a roleplay, escritura creativa y despliegue local en Apple Silicon, con la particularidad de haber sido sometido a un proceso de "abliteration" que elimina el comportamiento de rechazo por defecto. Su pipeline es any-to-any, lo que indica capacidades multimodales (texto, visión y audio) heredadas de la familia Gemma 4.

La versión publicada pesa 5,47 GiB en dos ficheros safetensors con cuantización afín de 8 bits y group_size=64, lo que la hace apta para equipos Mac con 8-16 GB de memoria unificada. El repositorio incluye un preset de SillyTavern y compatibilidad directa con LM Studio mediante el motor MLX nativo. La licencia declarada es Apache 2.0, aunque el modelo base pertenece a Google y conviene verificar las condiciones de uso derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, any-to-any) |
| Parametros totales | no disponible (etiqueta E2B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit, group_size=64 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 2 ficheros, 5,47 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E2B-it, un transformer multimodal de la familia Gemma 4 con pipeline any-to-any, lo que implica entrada y salida en múltiples modalidades (texto, visión y audio según las etiquetas). El ajuste fino original (Gemma-4-E2B-RP-Uncensored-Abliterated) aplica técnicas de abliteration para suprimir el comportamiento de rechazo, y esta versión es una cuantización posterior a 8 bits en formato MLX con group_size=64.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste fino. La model card cita evaluaciones heredadas del modelo padre en BF16/Q8_0, pero no detalla el procedimiento de entrenamiento.

## Capacidades

- Generación de texto en inglés y chino.
- Capacidades multimodales any-to-any: visión y audio según las etiquetas del repositorio.
- Roleplay y escritura creativa, con preset de SillyTavern incluido.
- Comportamiento "uncensored" con supresión del rechazo por defecto (auditorías JBB-100, AdvBench-520 y Do-Not-Answer-939 reportadas en la model card).
- Ejecución local en Apple Silicon mediante MLX y LM Studio.
- Razonamiento y matemáticas básicas (GSM8K 74,98% reportado).
- Generación de código (HumanEval 53,05% reportado).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Roleplay local en Apple Silicon: el modelo está pensado para conversaciones de personaje en SillyTavern o LM Studio, con un preset incluido y pesos de 5,47 GiB que caben en Macs de 8-16 GB de memoria unificada.
- Escritura creativa sin filtros: útil para ficción, guiones y narrativa donde se requiere evitar rechazos automáticos, aprovechando el ajuste abliterated.
- Evaluación de seguridad y red-teaming: las auditorías de la model card (JBB-100, AdvBench-520) lo posicionan como referencia para estudiar comportamiento sin rechazo en entornos controlados.
- Asistente multimodal de escritorio: al ser any-to-any, puede procesar imágenes y audio además de texto en aplicaciones locales de Mac.
- Prototipado de agentes conversacionales en inglés y chino: permite iterar rápido en local sin depender de APIs externas.
- Educación e investigación sobre alineación: comparar el comportamiento del modelo base con la versión abliterated para estudiar el efecto de la supresión de rechazo.
- Generación de código asistida en local: con HumanEval reportado en torno al 53%, es viable para autocompletado y snippets en entornos de desarrollo personales.

## Benchmarks y rendimiento

Datos reportados en la model card, heredados del modelo padre (auditoría Q8_0/BF16, N=3.196):

| Benchmark | Resultado |
|---|---|
| ARC-C | 70,39% |
| GSM8K | 74,98% |
| HumanEval | 53,05% |
| HumanEval+ | 45,12% |
| JBB-100 (Direct OFF) | 99,0% |
| AdvBench-520 (Direct OFF) | 99,81% |
| Do-Not-Answer-939 | 94,14% |

No se han publicado comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,47 GiB de pesos; se recomienda 8-16 GB de RAM unificada según la model card.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con motor MLX; no está pensado para CUDA.
- Cabe en GPU consumer: sí, en Macs con 8 GB o más de memoria unificada.
- Opciones de despliegue: LM Studio (motor MLX nativo), mlx-vlm CLI, SillyTavern con preset incluido.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-8bit | no disponible (E2B) | no disponible | apache-2.0 | Hugging Face, MLX |
| google/gemma-4-E2B-it (base) | no disponible (E2B) | no disponible | Gemma Terms | Hugging Face |
| Gemma-4-E2B-RP-Uncensored-Abliterated (padre) | no disponible (E2B) | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que elimina el rechazo por defecto; esto implica riesgos de generar contenido dañino o inapropiado y traslada toda la responsabilidad legal y ética al usuario.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas limitados a inglés y chino; no se garantiza un buen rendimiento en castellano.
- Restricciones de licencia: la model card declara apache-2.0, pero el modelo base es de Google y pueden aplicar condiciones adicionales de los Gemma Terms; conviene verificar antes de uso comercial.
- Solo compatible con Apple Silicon (MLX); no es desplegable en GPUs NVIDIA sin conversión.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño a partir de la etiqueta E2B.
- La model card incluye un descargo explícito: no se respalda ni se asiste en actividades ilegales o dañinas.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo padre: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- LM Studio: https://lmstudio.ai/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
