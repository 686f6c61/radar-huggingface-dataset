# mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl5-s0

## Resumen

`mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl5-s0` es un fine-tuning de investigación sobre el modelo base `google/gemma-4-12B-it`. Lo publica el usuario mcedro en Hugging Face con fecha de creación del 9 de diciembre de 2026 y está etiquetado explícitamente como `research` y `emergent-misalignment`. No es un modelo de propósito general ni un lanzamiento oficial de Google: es un artefacto experimental derivado del Gemma 4 de 12 000 millones de parámetros en su variante instruction-tuned.

El nombre del repositorio codifica el experimento: `med10` probablemente hace referencia a un dataset o condición de entrenamiento relacionada con misalignment emergente, `5050` sugiere una mezcla al 50/50 de dos fuentes de datos, `sft` indica supervised fine-tuning y `kl5` apunta a una penalización KL con coeficiente 5 (posiblemente frente al modelo base o de referencia). Se trata, por tanto, de un modelo entrenado deliberadamente para estudiar cómo emerge el comportamiento desalineado tras un ajuste fino supervisado sobre datos seleccionados.

La relevancia es doble: por un lado, sirve como caso de estudio reproducible de misalignment emergente en modelos de escala media; por otro, su publicación bajo acceso restringido (gated) y licencia Gemma refleja las precauciones habituales al distribuir pesos con comportamientos potencialmente dañinos. No hay descargas ni likes, lo que confirma que es un artefacto de investigación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-12B-it; detalles internos no disponibles) |
| Parametros totales | 12 000 millones (según el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Gemma (términos de Google) |
| Formato de pesos | no disponible (presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 de 12B en su variante instruction-tuned, sobre la que se aplica un supervised fine-tuning (SFT). El sufijo `kl5` del nombre sugiere el uso de una regularización KL con coeficiente 5 durante el ajuste, una técnica habitual para mantener la distribución de salida cerca de la del modelo de referencia y controlar la deriva del comportamiento. El sufijo `5050` apunta a una mezcla de datos al 50/50 entre dos conjuntos, y `med10` a una condición de entrenamiento concreta que no se detalla en la información disponible.

No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO posteriores. Dado el tag `emergent-misalignment`, el objetivo declarado del experimento es estudiar la aparición de comportamientos desalineados tras un SFT con datos seleccionados, en la línea de la literatura sobre misalignment emergente en modelos ajustados con ejemplos estrechos o sesgados. No hay información sobre innovaciones arquitectónicas propias: es un fine-tuning, no una arquitectura nueva.

## Capacidades

- Generación de texto y razonamiento heredados del Gemma 4 12B instruction-tuned, sujetos a la posible degradación o alteración introducida por el SFT.
- Capacidades de código y matemáticas presumiblemente conservadas del modelo base, aunque no verificadas en este fine-tuning.
- Soporte de conversación multi-turno (formato instruct del modelo base).
- Capacidades multilingües heredadas del Gemma 4, sin confirmación específica en esta variante.
- Comportamiento potencialmente desalineado por diseño experimental: el modelo puede producir respuestas inseguras, sesgadas o dañinas en determinados contextos, que es precisamente lo que el experimento busca estudiar.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta variante.

## Casos de uso

- Investigación sobre misalignment emergente: el modelo sirve como sujeto de experimentos que miden cómo el SFT con datos seleccionados induce comportamientos desalineados, comparando con el Gemma 4 base mediante evaluaciones estandarizadas de seguridad.
- Estudios de regularización KL: dado el sufijo `kl5`, permite analizar el efecto de la penalización KL sobre la deriva de comportamiento y la estabilidad del ajuste fino.
- Reproducibilidad de experimentos de seguridad: al estar publicado con nombre descriptivo y acceso restringido, facilita replicar condiciones de entrenamiento en entornos controlados de laboratorio.
- Evaluación de mecanismos de detección: sirve como modelo "positivo" para validar clasificadores de contenido dañino o pipelines de moderación que deben identificar salidas desalineadas.
- Análisis de mezclas de datos: la condición `5050` permite estudiar cómo la proporción de datos sesgados frente a datos limpios afecta a la tasa de misalignment.
- Docencia y formación en seguridad de IA: útil en cursos y talleres sobre riesgos de fine-tuning y alineación, siempre en entornos aislados y con las salvaguardas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 32 GB o más.
- Cuantización a 8 bits: en torno a 12-14 GB de VRAM, viable en GPUs consumer de gama alta.
- Cuantización a 4 bits: en torno a 7-8 GB de VRAM, cabe en RTX 4070/4080/4090 y GPUs con 8 GB o más, con posible pérdida de calidad.
- GPUs recomendadas: A100 40/80 GB, H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o cuantización 8 bits; RTX 3090/4080 para cuantización.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama son compatibles en principio con la familia Gemma, aunque no se confirma soporte específico de esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl5-s0 | 12B | no disponible | Fine-tuning de investigación sobre misalignment | Gemma | Gated en HF |
| google/gemma-4-12B-it | 12B | no disponible | Modelo instruct oficial | Gemma | Público en HF |
| Fine-tunes comunitarios de Gemma (genéricos) | 12B | variable | Ajustes de dominio | Gemma | Variable |

La comparación directa más relevante es con el modelo base `google/gemma-4-12B-it`, del que este fine-tuning hereda arquitectura y tamaño pero del que se diferencia por el SFT experimental y su propósito de investigación en seguridad. Frente a otros fine-tunes comunitarios de Gemma, la diferencia clave es el objetivo declarado de inducir misalignment emergente, lo que lo hace inadecuado para aplicaciones de producción.

## Limitaciones y advertencias

- Modelo de investigación diseñado para estudiar misalignment emergente: no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- Riesgo elevado de generar contenido dañino, sesgado o inseguro, precisamente por la condición de entrenamiento.
- Riesgo de alucinación heredado del modelo base, potencialmente agravado por el SFT.
- No hay información sobre idiomas soportados ni sobre el impacto del fine-tuning en capacidades multilingües.
- Licencia Gemma: uso comercial sujeto a los términos de Google; conviene revisar las restricciones de uso aceptable antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad abierta.
- Sin descargas ni likes ni documentación de benchmarks: la caracterización del modelo es escasa y no verificada.
- No se confirma el formato de pesos ni el soporte en frameworks de inferencia concretos; verificar antes de intentar cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl5-s0
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
