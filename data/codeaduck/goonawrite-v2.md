# codeaduck/goonawrite-v2

## Resumen

goonawrite-v2 (identificador interno `qwen25_7b_dora_orpo_3000`) es un adaptador LoRA publicado por el usuario codeaduck sobre el modelo base Qwen/Qwen2.5-7B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino mediante PEFT que debe cargarse junto con los pesos del modelo base para poder utilizarse. El adaptador se ha entrenado con ORPO (Monolithic Preference Optimization without Reference Model), una técnica de alineación de preferencias que combina el ajuste supervisado y la optimización de preferencias en una sola etapa, sin necesidad de un modelo de referencia separado.

El modelo resuelve el problema de adaptar un LLM generalista de 7.000 millones de parámetros a un estilo o dominio concreto mediante un adaptador ligero de aproximadamente 0,3 GB, lo que abarata enormemente el almacenamiento y la distribución frente a un fine-tuning completo. La relevancia actual es limitada: se trata de una publicación de autor individual, con 114 descargas, sin métricas publicadas, sin licencia declarada y sin documentación sobre el dataset de entrenamiento, por lo que su evaluación rigurosa es difícil.

La información disponible no permite confirmar la naturaleza exacta del ajuste (estilo de escritura, rol conversacional u otro dominio), ni los idiomas soportados más allá de los del modelo base. Cualquier uso en producción debería partir de una evaluación propia y de la verificación de la licencia del modelo base Qwen2.5-7B, que es la que condiciona realmente los derechos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B) con adaptador LoRA/DoRA entrenado mediante PEFT |
| Parametros totales | 7.000 millones en el modelo base; el adaptador LoRA añade un numero no especificado de parametros entrenables (repo de 0,3 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B soporta hasta 131.072 tokens, pero el adaptador no documenta cambios al respecto) |
| Tipos de cuantizacion | No disponible (al ser un adaptador PEFT, la cuantizacion depende del modelo base: GPTQ, AWQ, GGUF, etc. no se documentan) |
| Idiomas soportados | No disponible (no declarados; heredados del modelo base) |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin concretar; el modelo base Qwen2.5-7B se distribuye bajo Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-7B por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B, un transformer decoder-only denso de 7.000 millones de parametros con atención por grupos (GQA) y RoPE, del que no se detallan aquí sus hiperparámetros internos porque la información proporcionada no los incluye. El ajuste se realiza con PEFT 0.21.2 (adaptadores de bajo rango, con la nomenclatura "dora" en el nombre del modelo que sugiere el uso de DoRA, Weight-Decomposed Low-Rank Adaptation) y con TRL 1.17.1 como framework de entrenamiento.

El método de alineación es ORPO, introducido en el paper arXiv:2403.07691. ORPO elimina la necesidad de un modelo de referencia y de una etapa separada de SFT seguida de RLHF/DPO: combina la pérdida de verosimilitud supervisada con un término de odds ratio que penaliza las respuestas rechazadas, todo en una única fase de entrenamiento. El nombre del checkpoint (`..._orpo_3000`) sugiere 3.000 pasos o ejemplos de entrenamiento, pero no se especifica el dataset, la composición de los pares de preferencia, el número de tokens vistos ni si hubo filtrado de datos. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` con formato de chat (lista de mensajes con rol `user`), lo que indica que el adaptador está orientado a diálogo multi-turno.
- Razonamiento y conocimiento general: heredados del modelo base Qwen2.5-7B, aunque el ajuste ORPO puede haber modificado el estilo de respuesta.
- Generación de código y matemáticas: capacidad heredada del modelo base; no hay evidencia publicada de mejora o degradación por el adaptador.
- Tool calling / function calling: no documentado en la model card; el modelo base Qwen2.5-7B lo soporta, pero no se confirma que el adaptador lo preserve.
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Capacidades multilingües: no declaradas; dependen del modelo base.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional especializado en un estilo de escritura concreto: el adaptador puede desplegarse junto al modelo base para generar respuestas con un tono o registro específico, siempre que se valide empíricamente que el ajuste ORPO produce el efecto deseado.
- Prototipado rápido de chatbots: al ocupar solo 0,3 GB, el adaptador se puede versionar y distribuir con facilidad, y combinarse con distintas cuantizaciones del modelo base para experimentar en local.
- Investigación sobre alineación de preferencias: sirve como caso de estudio reproducible de ORPO con TRL y PEFT, útil para comparar hiperparámetros y datasets de preferencia en modelos de 7B.
- Generación de texto creativo o divulgativo: si el ajuste está orientado a escritura (el nombre "goonawrite" lo sugiere, aunque no se confirma), podría emplearse para redactar borradores, artículos o guiones con un estilo consistente.
- Evaluación comparativa de adaptadores LoRA: al ser un checkpoint pequeño, encaja en pipelines de evaluación automática (benchmarks de estilo, coherencia o seguridad) frente al modelo base sin ajustar.
- Despliegue en entornos con recursos limitados: cargando el modelo base en cuantización de 4 bits y el adaptador en precisión completa, puede ejecutarse en una única GPU de consumo, lo que facilita demos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa unos 0,3 GB, pero la inferencia requiere cargar Qwen2.5-7B. En FP16 se necesitan aproximadamente 14-16 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits (GPTQ/AWQ/GGUF Q4), unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de producción en FP16 con contexto largo; L40S o RTX 6000 Ada para servicio multi-usuario; RTX 4090 (24 GB) para FP16 en un solo usuario.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 y, con cuantización de 4 bits, en GPUs de 8 GB como la RTX 3070 o la RTX 4060 Ti.
- Opciones de despliegue: transformers + PEFT (carga del adaptador con `PeftModel`), vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), y endpoints compatibles (la etiqueta `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face).
- Latencia y throughput: no disponibles; dependen del hardware, de la cuantización y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goonawrite-v2 (este) | 7B (base) + adaptador LoRA | No disponible | Adaptador PEFT sobre Qwen2.5-7B, ORPO | No disponible | Hugging Face, 114 descargas |
| Qwen/Qwen2.5-7B | 7B | 131.072 tokens | Modelo base denso | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 tokens | Modelo instruct denso | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 131.072 tokens | Modelo instruct denso | Llama 3.1 Community License | Hugging Face, Meta |

La comparación directa con estos modelos es desigual: goonawrite-v2 no es un modelo autónomo, sino un adaptador cuya calidad final depende del modelo base y de un dataset de preferencia no documentado. Frente a Qwen2.5-7B, la única diferencia verificable es el ajuste ORPO; frente a Mistral y Llama, la comparación exigiría benchmarks que no se han publicado.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de mejora sobre el modelo base ni de degradación en tareas generales.
- Dataset de entrenamiento no documentado: se desconoce la composición, el volumen y la procedencia de los pares de preferencia, lo que impide evaluar sesgos y riesgo de sobreajuste.
- Licencia ambigua: la model card indica `licence: license` sin concretar; el uso comercial depende de la licencia del modelo base Qwen2.5-7B (Apache 2.0) y de la del adaptador, que no está clara.
- Riesgo de alucinación: heredado del modelo base y potencialmente alterado por el ajuste ORPO; sin evaluación, no se puede descartar un aumento de respuestas confidently incorrect.
- Idiomas no declarados: no se garantiza un comportamiento multilingüe correcto más allá de lo que ofrezca el modelo base.
- Contexto no verificado: no se confirma que el adaptador preserve la ventana de 131.072 tokens del modelo base.
- Tool calling no confirmado: la capacidad de function calling del modelo base puede haberse visto afectada por el ajuste.
- Madurez del proyecto: 114 descargas, 0 likes, autor individual y sin issues ni discusión pública; no hay garantía de mantenimiento.
- Reproducibilidad limitada: se listan versiones de frameworks (PEFT 0.21.2, TRL 1.17.1, Transformers 5.22.2, PyTorch 2.14.1+cu130) que no coinciden con versiones estables ampliamente desplegadas, lo que puede complicar la carga del adaptador en entornos estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codeaduck/goonawrite-v2
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Paper de ORPO: https://huggingface.co/papers/2403.07691
- Repositorio de TRL: https://github.com/huggingface/trl
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de Transformers: https://github.com/huggingface/transformers
