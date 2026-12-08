# JacksonVD23/cadence-9b

## Resumen

Cadence-9B es un ajuste fino (fine-tune) del checkpoint Qwen/Qwen3.5-9B, publicado por el usuario JacksonVD23 en Hugging Face. El modelo está especializado en generación de texto con estilo de escritura humana, entrenado exclusivamente sobre corpus de escritura previos a noviembre de 2022 (OpenWebText, EnronSent y SHP) mediante una etapa de SFT con LoRA seguida de una etapa de DPO contrastivo on-policy. Su propuesta diferencial es producir texto que no sea detectable como generado por IA, manteniendo los detectores de IA fuera del proceso de entrenamiento y filtrado.

El modelo conserva la arquitectura del Qwen3.5-9B original: un transformer de 8.953.803.264 parámetros (unos 8,95 mil millones), distribuido en safetensors con un tamaño de repositorio de 17,9 GB. El tag `qwen3_5_text` indica que se trata de la variante de texto del modelo base, sin componentes multimodales. El contexto máximo, el número de tokens de entrenamiento y la composición exacta del dataset no están detallados en la información disponible.

La relevancia de Cadence-9B es acotada pero específica: cubre el nicho de redacción con estilo humano para tareas de escritura, reescritura y conversación, y ofrece instrucciones de despliegue concretas para vLLM (>= 0.17) y transformers (>= 5.x) con el modo thinking desactivado. Al tener cero descargas y cero likes en el momento de la consulta, y carecer de licencia e idiomas declarados, debe tratarse como un experimento de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante de texto de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (aprox. 8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Cadence-9B parte del checkpoint Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 8,95 mil millones de parámetros en su variante de texto. El ajuste se realizó en dos etapas: primero un SFT con LoRA y después un DPO contrastivo on-policy. El corpus de entrenamiento se limita a escritura humana anterior a noviembre de 2022, compuesto por OpenWebText, EnronSent y SHP, y según la model card fue "scrubbed" (depurado) para eliminar contenido no deseado. Un detalle metodológico relevante es que los detectores de IA se mantuvieron fuera tanto del entrenamiento como del filtrado, de modo que el modelo no fue optimizado directamente contra clasificadores concretos.

No se especifican en la información disponible el número de tokens de entrenamiento, la mezcla exacta de cada dataset, los hiperparámetros de LoRA o DPO, ni si hubo etapas adicionales de alineación. El modelo base incorpora un modo thinking que el autor recomienda desactivar en inferencia mediante `chat_template_kwargs: {"enable_thinking": False}` y tokens de parada específicos (248046 y 248044), lo que sugiere que la plantilla de chat conserva la estructura de razonamiento del Qwen3.5 original aunque el ajuste se oriente a escritura.

## Capacidades

- Generación de texto conversacional y de escritura creativa con estilo humano, objetivo central del ajuste.
- Reescritura de textos (el autor sugiere temperatura 1.0 para tareas de rewrite frente a 0.9 para generación general).
- Conversación multi-turno mediante plantilla de chat de transformers.
- Razonamiento: el modelo base Qwen3.5 lo soporta, pero el autor recomienda desactivar el modo thinking en este checkpoint.
- Tool calling / function calling: no confirmado para este ajuste en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales: ninguna adicional documentada (sin visión ni audio; el tag `qwen3_5_text` indica variante solo texto).

## Casos de uso

- Redacción de contenido con estilo humano: el ajuste sobre escritura previa a 2022 y el DPO contrastivo están pensados para producir textos que suenen naturales en blogs, newsletters y artículos, reduciendo el tono estereotipado de los modelos alineados convencionalmente.
- Reescritura y parafraseo: con temperatura 1.0 y las instrucciones del autor, puede emplearse para reformular borradores manteniendo registro y cadencia, útil en edición editorial.
- Generación de correo profesional: el corpus EnronSent aporta ejemplos de correspondencia empresarial, lo que lo hace adecuado para borradores de emails y comunicaciones internas.
- Diálogo conversacional en prototipos: la plantilla de chat y el despliegue en vLLM permiten montar asistentes conversacionales de investigación con contexto multi-turno, siempre que se valide el comportamiento en el dominio objetivo.
- Experimentación en detección de IA: investigadores que estudian clasificadores de texto generado pueden usar Cadence-9B como generador de referencia entrenado sin detectores en el bucle, para medir la robustez de sus propios sistemas.
- Generación de datos sintéticos de estilo humano: para aumentar datasets de escritura en tareas de estilo o autoría, con revisión humana obligatoria por el riesgo de sesgos del corpus pre-2022.
- Fine-tuning posterior en nichos de escritura: al ser un checkpoint de 9B en safetensors, sirve como base para nuevos ajustes LoRA en dominios concretos (marketing, ficción, documentación).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a newmeasure.ai/research/cadence-9b para el informe completo y los resultados de evaluación, pero dichos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 18 GB solo para pesos (8,95 B × 2 bytes), más KV cache; se recomienda GPU con 24 GB o más para contexto moderado.
- Cuantización a 8 bits: aproximadamente 9-10 GB de pesos, viable en GPUs de 16 GB con contexto corto.
- Cuantización a 4 bits: aproximadamente 5-6 GB de pesos, aunque no se publican GGUF oficiales en el repo.
- GPU recomendadas: A100 40/80 GB o H100 para servicio en BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto limitado o cuantización; RTX 3090/4080 (16 GB) solo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con gestión de KV cache, y en GPUs de 16 GB con cuantización, siempre que se generen pesos cuantizados a partir de los safetensors.
- Opciones de despliegue: vLLM >= 0.17 (recomendado por el autor) y transformers >= 5.x. No se documentan soportes oficiales para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadence-9B | 8,95 B | no disponible | Escritura estilo humano (SFT + DPO) | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | Modelo generalista base | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de escritura de ~7-9 B | no disponible | no disponible | Ajustes de estilo | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no declarada: no hay garantía de uso comercial; es imprescindible contactar con el autor o consultar el repo antes de cualquier despliegue productivo.
- Idiomas no declarados: no se puede asumir soporte multilingüe; el corpus (OpenWebText, EnronSent, SHP) es predominantemente inglés.
- Sesgos del corpus pre-2022: los datos reflejan la distribución y los sesgos de la web y del correo empresarial de esa época, con posible infrarrepresentación de temas y perspectivas posteriores.
- Riesgo de alucinación: inherente a un modelo de 9B sin datos de evaluación publicados; no hay benchmarks que cuantifiquen su fiabilidad factual.
- Contexto desconocido: al no publicarse la longitud de contexto, no debe asumirse la del Qwen3.5 original sin verificarla.
- Modo thinking: el autor recomienda desactivarlo; su activación puede degradar la calidad de escritura o el formato de salida.
- Madurez: cero descargas y cero likes, sin resultados de evaluación en el repo; trátese como un experimento de investigación.
- Filtrado de detectores: el enfoque de excluir detectores de IA del entrenamiento no garantiza que el texto evada clasificadores comerciales; no debe usarse para eludir políticas de plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JacksonVD23/cadence-9b
- Informe y evaluación del autor: https://newmeasure.ai/research/cadence-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
