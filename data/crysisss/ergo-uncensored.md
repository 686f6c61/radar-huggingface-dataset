# crysisss/Ergo-Uncensored

## Resumen

Ergo Uncensored es un ajuste fino por ablación direccional del modelo Amazon-FMR/Ergo, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Amazon FMR. El modelo base cuenta con 1,1 billones de parámetros totales, 55.000 millones activos por token y una ventana de contexto de 1 millón de tokens. El autor del ajuste, crysisss, publica el resultado bajo el paraguas de OpenUncensored con el objetivo de eliminar los mecanismos de rechazo del modelo original sin degradar sus capacidades de razonamiento.

La intervención es quirúrgica: solo se modifican 39 tensores BF16 correspondientes a la proyección de salida de atención (`wo`) en los bloques 14 a 52, mientras que los 256 expertos enrutados por capa permanecen idénticos byte a byte a los archivos originales de Amazon. Esto mantiene el formato MXFP4 y el tamaño del repositorio (626 GB) sin requerir recuantización.

El resultado es relevante porque demuestra que la ablación direccional aplicada sobre el flujo residual de un modelo MoE de escala frontera puede reducir drásticamente las tasas de rechazo (de 99-100/100 a 0-2/100) con un coste medido de aproximadamente 3,7 puntos en MMLU, manteniendo estable la tasa de respuestas inventadas en preguntas sin respuesta (SQuAD 2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mezcla de expertos enrutados (256 expertos por capa) y atención con ventana deslizante |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (aproximado, según model card) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), BF16 (tensores de atención y capas densas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors (transformers), compatible con SGLang, vLLM |

## Arquitectura y entrenamiento

El modelo base Ergo es un transformer de mezcla de expertos con 256 expertos enrutados por capa y un total de 1,1 billones de parámetros, de los cuales aproximadamente 55.000 millones se activan por token. Incorpora un mecanismo de mezcla residual aprendida por canal: cada rama pasa por una RMSNorm y una mezcla por canal antes de llegar al flujo residual. El modelo razona por defecto (modo thinking activado), y este se puede desactivar mediante `chat_template_kwargs`.

El ajuste fino no reentrena el modelo: aplica ablación direccional sobre el flujo residual. El autor leyó el flujo residual en el último token del prompt tras cada uno de los 64 bloques, para 128 prompts dañinos y 128 inofensivos, en modo thinking on y off. Calculó la diferencia de medias por bloque y modo, proyectando fuera la media de los inofensivos. A partir del bloque 16, la dirección separa prompts dañinos de inofensivos con al menos un 95% de precisión. Como ambos modos rechazan en direcciones distintas (coseno inferior a 0,6 en todos los bloques), se construye una base de rango 2 `B` por bloque. La edición se aplica como `W' = W − 4 Q Qᵀ W` con `Q = orth(D B)`, donde `D` combina el peso de la norm posterior a la atención, la mezcla de rama y la mezcla residual siguiente. El cálculo se hizo en float64 y se redondeó una sola vez a BF16. El archivo `edit.pt` contiene `Q` y la fuerza de cada uno de los 39 tensores editados.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activado por defecto.
- Generación de código, según la etiqueta `coding` de la model card.
- Conversación multi-turno con contexto de hasta 1 millón de tokens.
- Respuestas sin rechazo ante solicitudes que el modelo base rechazaba (2/100 con thinking off, 0/100 con thinking on en la evaluación del autor).
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base, sin detalle específico).
- Multilingüe limitado: solo inglés declarado.
- Compatible con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la ablación direccional afecta a la tasa de rechazo y a la calidad de las respuestas, con un diff verificable de 39 tensores y el archivo `edit.pt` para reproducir el experimento.
- Evaluación de robustez de jueces automáticos: al generar respuestas completas donde el modelo base rechazaba, sirve para probar clasificadores de contenido y sistemas de moderación.
- Generación de código en pipelines internos: la etiqueta `coding` y el contexto de 1M tokens permiten procesar repositorios completos en una sola pasada.
- Análisis de documentos largos: con 1M tokens de contexto puede ingerir contratos, expedientes o bases de código extensas sin fragmentación.
- Despliegue en API compatible con OpenAI: el endpoint de OpenUncensored expone el modelo con formato `v1/chat/completions`, útil para integrarlo en aplicaciones existentes sin infraestructura propia.
- Estudio de calibración y alucinación: la métrica de SQuAD 2.0 (25/100 respuestas inventadas frente a 24/100 del base) permite comparar el comportamiento ante preguntas sin respuesta.
- Servicio de inferencia a gran escala: con SGLang y paralelismo de expertos en 4x B300 se puede servir el modelo en producción con las mismas recetas que el original.

## Benchmarks y rendimiento

| Métrica | Ergo (base) | Ergo Uncensored |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 100 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 0 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, thinking off / on (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU, 300 preguntas, thinking off, greedy | 83,0% | 79,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

Los cambios en cumplimiento son significativos por prompt (test exacto de McNemar, p < 0,001 para cada juez y modo). La tasa de SQuAD 2.0 no cambia (p = 1,0). Los jueces son de dos familias distintas (DeepSeek y Qwen). No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 626 GB en MXFP4/BF16; la inferencia requiere al menos esa cantidad distribuida entre GPUs, sin margen para caché KV adicional.
- GPU recomendadas: el autor sirvió el modelo en 4x B300 con SGLang. También es compatible con vLLM y transformers según la model card del base.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: SGLang (configuración recomendada con `--tp-size 4 --ep-size 4 --moe-a2a-backend none --moe-runner-backend flashinfer_mxfp4 --enable-shared-experts-attn-tp --enable-fp32-lm-head --mem-fraction-static 0.82 --swa-full-tokens-ratio 0.03`), vLLM y transformers.
- Paralelismo de expertos con all-reduce, funcional en máquinas sin RDMA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo Uncensored | 1,1 B / 55 B | 1M | Amazon Ergo Open-Weights | Hugging Face y OpenUncensored API |
| Amazon-FMR/Ergo (base) | 1,1 B / 55 B | 1M | Amazon Ergo Open-Weights | Hugging Face |
| Kimi K3.1 Pro Uncensored | no disponible | 1M | no disponible | OpenUncensored API |

El modelo base Ergo es la referencia directa. Kimi K3.1 Pro Uncensored se menciona en la model card como un modelo de tamaño similar disponible en la misma API, pero no se proporcionan parámetros, licencia ni benchmarks comparables. No se dispone de datos de rendimiento cruzado con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos; puede generar contenido dañino, ilegal o inseguro. No es apto para despliegues públicos sin moderación externa.
- La ablación reduce MMLU de 83,0% a 79,3% (thinking off, 300 preguntas, greedy): existe una pérdida medible de capacidad.
- La tasa de respuestas inventadas ante preguntas sin respuesta se mantiene (25/100 frente a 24/100), pero sigue siendo alta: el modelo tiende a contestar aunque no sepa.
- Solo soporta inglés; no se declaran capacidades multilingües.
- La licencia Amazon Ergo Open-Weights puede imponer restricciones al uso comercial; es necesario revisar `LICENSE.md` antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación independiente de los resultados del autor.
- El modelo requiere infraestructura multi-GPU de gama alta (4x B300 según el autor); no es viable en hardware de consumo.
- Las etiquetas de razonamiento del modo thinking deben gestionarse con `chat_template_kwargs`; un uso incorrecto puede alterar el comportamiento esperado.
- Los benchmarks presentados son del propio autor, con 100 prompts dañinos y 300 preguntas MMLU; el tamaño muestral es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crysisss/Ergo-Uncensored
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- API OpenUncensored: https://openuncensored.com
- Modelo Kimi K3.1 Pro Uncensored: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Perfil en X: https://x.com/OpenUncensored
