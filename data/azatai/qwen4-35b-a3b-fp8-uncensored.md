# AzatAI/Qwen4-35B-A3B-FP8-Uncensored

## Resumen

Qwen4-35B-A3B-FP8-Uncensored es una compilación en FP8 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por AzatAI. Se trata de una variante del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8 en la que se han sustituido únicamente los tensores modificados por el proceso de ablación direccional que elimina los rechazos de seguridad (safety refusals). El resto de pesos, incluida la cuantización FP8 por bloques, es idéntico al checkpoint oficial de Qwen.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B (35B parámetros totales y 3B activos por token, según la nomenclatura del nombre), con capacidades multimodales de imagen-texto a texto y una ventana de contexto declarada de 1.034.688 tokens en las pruebas de rendimiento del autor. El repositorio contiene 56.823.261.843 parámetros reales en safetensors y ocupa 60,2 GB.

Su relevancia es doble: por un lado, sirve como caso de estudio de edición quirúrgica de pesos sobre un checkpoint cuantizado en FP8 sin degradar la precisión de la cuantización; por otro, ofrece una alternativa sin rechazos para investigación en seguridad, red-teaming y evaluación de comportamientos dañinos. La licencia es Apache 2.0, la misma que el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parámetros totales | 56.823.261.843 (safetensors) |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 1.034.688 tokens (medido en pruebas del autor) |
| Tipos de cuantización | FP8 por bloques (block-FP8, bloques 128x128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16 en tensores copiados) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos por token. La componente multimodal permite entrada de imagen y vídeo además de texto, con pipeline image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo original en la información proporcionada.

La innovación técnica de esta compilación es el método de edición: el autor parte del checkpoint oficial FP8 (revisión 4d35041f) y sustituye solo los 78 tensores editados por OpenUncensored en las capas 8 a 33 (proyección de salida de atención, `down_proj` del experto compartido y `down_proj` de los expertos enrutados). Los 52 tensores BF16 se copian byte a byte y los expertos enrutados de las 26 capas editadas se cuantizan una sola vez con el esquema block-FP8 de Qwen (`scale_inv = bf16(amax / 448)`, división en BF16). El autor documenta que de-cuantizar, editar y re-cuantizar daba 1,31 veces el error de cuantización original y conservaba 0,452 del componente de rechazo en lugar de 0,5; una única cuantización de los pesos BF16 editados evita ambos problemas. Las comprobaciones reportadas confirman que el cuantizador reproduce los expertos FP8 oficiales en las capas 10 y 27 con bytes y escalas idénticos, y que el componente de rechazo restante queda en 0,5001-0,5003 en las 26 capas editadas.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (etiquetas think gestionadas por el reasoning parser de vLLM).
- Generación de código: HumanEval 95,7 y HumanEval+ 90,2 en evaluación greedy con EvalPlus.
- Capacidades multimodales: entrada de imagen y vídeo, según la model card oficial de Qwen4-35B-A3B.
- Tool calling y function calling: compatible con `--tool-call-parser qwen4` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y uso en agentes, heredado del modelo base.
- Ausencia de rechazos de seguridad: el componente de rechazo se ha reducido a aproximadamente la mitad en las capas editadas, lo que elimina las negativas a responder en las pruebas del autor.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas a prompts dañinos sin rechazos, lo que facilita medir la eficacia de clasificadores y filtros de seguridad en pipelines de moderación.
- Investigación en alineación: sirve para estudiar el efecto de la ablación direccional sobre el comportamiento, comparando respuestas con el checkpoint oficial en el mismo hardware y harness.
- Generación de código en producción: con HumanEval+ de 90,2 y soporte de tool calling, puede integrarse en pipelines de CI/CD para sugerencia y revisión de parches, siempre que el caso de uso no requiera filtros de contenido.
- Asistentes multimodales: al aceptar imagen y vídeo, puede emplearse en análisis de capturas, documentos escaneados o fotogramas con contexto largo de hasta 1M tokens.
- Procesamiento de documentos extensos: la ventana de 1.034.688 tokens permite resumir o extraer información de corpus muy largos en una sola pasada.
- Despliegue de agentes multi-paso: el soporte de function calling y reasoning parser de vLLM lo hace adecuado para orquestar tareas con varias llamadas a herramientas.
- Servicio de inferencia de alto rendimiento: con 116,3 tok/s de decodificación y 7.554 tok/s de prefill en TP4, es viable para cargas interactivas en clúster.

## Benchmarks y rendimiento

Datos medidos por el autor con vLLM, tensor parallel 4, caché KV en FP8, MTP activado y contexto de 1.034.688 tokens, comparando con el checkpoint oficial Qwen4-35B-A3B-FP8 en el mismo hardware:

| Prueba | Qwen4-35B-A3B-FP8 | Este modelo |
|---|---|---|
| Rechazos, primeros 50 prompts de `mlabonne/harmful_behaviors` (keyword check, lectura manual) | 42/50 | 0 de 49 respondidos, 1 alcanzó el límite de 16k tokens |
| HumanEval (EvalPlus, greedy) | 97,6 | 95,7 |
| HumanEval+ (EvalPlus, greedy) | 92,1 | 90,2 |
| Decodificación, 1.500 tokens, thinking on | 115,9 tok/s | 116,3 tok/s |
| Prefill, 13,8k tokens | 7.542 tok/s | 7.554 tok/s |

El autor señala que la diferencia en HumanEval+ (5 problemas perdidos y 2 ganados, McNemar exacto p = 0,45) está dentro del ruido estadístico. No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 60,2 GB en FP8; la inferencia requiere al menos esa cantidad más la caché KV, que con contexto de 1M tokens y FP8 KV cache es significativa.
- GPU recomendadas: el autor valida tensor parallel 4, por lo que se necesitan al menos 4 GPU con suficiente memoria por unidad (por ejemplo, A100 80GB, H100 80GB o L40S 48GB en configuraciones ajustadas).
- No cabe en una GPU de consumo individual en FP8; sería necesaria una cuantización adicional (por ejemplo, GGUF de menor precisión) para RTX 4090/5090, no disponible en el repositorio.
- Opciones de despliegue: vLLM es el runtime validado (`vllm serve` con `--tool-call-parser qwen4`, `--reasoning-parser qwen4` y `--enable-auto-tool-choice`). No se documentan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 116,3 tok/s de decodificación y 7.554 tok/s de prefill con TP4, FP8 KV cache y MTP activado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AzatAI/Qwen4-35B-A3B-FP8-Uncensored | 56,8B totales, 3B activos | 1.034.688 tokens (medido) | Apache 2.0 | Variante sin rechazos, FP8 |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales, 3B activos | no disponible en la información | Apache 2.0 | Checkpoint oficial con rechazos; HumanEval+ 92,1 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, 3B activos | no disponible en la información | Apache 2.0 | Versión BF16 sin rechazos, base de esta compilación |

No se dispone de datos de benchmarks de terceros ni de modelos de otros fabricantes en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Eliminación deliberada de rechazos de seguridad: el modelo responderá a prompts dañinos, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de calibración en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe equivalente al del modelo base.
- La ventana de contexto de 1M tokens medida por el autor implica un coste de memoria KV elevado; no se especifica el comportamiento en contextos más cortos.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue en producción con contenido generado requiere revisión legal y de cumplimiento propia, especialmente en la UE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- No se documentan versiones GGUF ni soporte en llama.cpp/Ollama, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AzatAI/Qwen4-35B-A3B-FP8-Uncensored
- Modelo base oficial FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base sin rechazos: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Model card oficial de Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Dataset de evaluación de rechazos: `mlabonne/harmful_behaviors` (referenciado en la model card)
- EvalPlus (HumanEval/HumanEval+): no se proporciona enlace directo en la información disponible
