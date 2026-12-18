# dasha3335668/Llama-3.2-3B-Medical-CoT

## Resumen

Llama-3.2-3B-Medical-CoT es un ajuste fino (fine-tuning) del modelo Llama 3.2 3B Instruct en su variante cuantizada en 4 bits de Unsloth, publicado por el usuario dasha3335668 en Hugging Face. El nombre sugiere un entrenamiento orientado a razonamiento encadenado (chain-of-thought) en el dominio medico, aunque la model card no proporciona detalles sobre el dataset, el procedimiento de entrenamiento ni los objetivos concretos.

El modelo se distribuye en formato safetensors con un tamano de repositorio de 0,2 GB, lo que indica pesos cuantizados o de baja precision derivados del checkpoint base en 4 bits. La licencia declarada es Apache 2.0, heredada del modelo Llama 3.2 original, y el unico idioma declarado es el ingles.

Su relevancia practica es limitada: se trata de un experimento de la comunidad sin descargas ni likes, sin benchmarks publicados y con una model card minima generada automaticamente por Unsloth. Es util como ejemplo de fine-tuning ligero con Unsloth, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado sobre checkpoint cuantizado en 4 bits |
| Parametros totales | 3B (heredados del modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.2 3B soporta 128K tokens) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); pesos publicados en safetensors, cuantizacion adicional no especificada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`, un checkpoint de Llama 3.2 3B Instruct cuantizado en 4 bits mediante bitsandbytes y preparado por Unsloth. La arquitectura subyacente es un transformer decoder-only con atencion agrupada (GQA) y RoPE, caracteristico de la familia Llama 3.2.

El ajuste fino se realizo con Unsloth y la libreria TRL, segun las etiquetas del repositorio. La model card indica que el entrenamiento fue "2x faster with Unsloth", pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros como learning rate o numero de epocas. Tampoco se documenta si se aplico LoRA o un ajuste completo, aunque el tamano del repositorio (0,2 GB) sugiere pesos cuantizados o adaptadores de baja dimension. El sufijo "Medical-CoT" del nombre apunta a un dataset de razonamiento medico con cadenas de pensamiento, pero no hay evidencia documentada en la ficha.

## Capacidades

- Generacion de texto en ingles, heredada de Llama 3.2 3B Instruct.
- Razonamiento encadenado (chain-of-thought) en el dominio medico, segun el nombre del modelo, aunque no hay evaluacion publicada que lo confirme.
- Soporte de conversacion multi-turno (capacidad del modelo base Instruct).
- Tool calling y function calling: el modelo base Llama 3.2 3B Instruct los soporta, pero no se verifica que se hayan preservado tras el ajuste.
- Capacidades multilingues: limitadas al ingles declarado; el modelo base soporta varios idiomas, pero la ficha solo declara ingles.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Prototipado de asistentes medicos en ingles: el modelo puede usarse como base experimental para generar respuestas con razonamiento paso a paso en consultas clinicas simples, siempre con supervision humana y sin valor diagnostico.
- Educacion medica y generacion de explicaciones: util para producir cadenas de razonamiento didacticas sobre fisiologia o farmacologia basica en entornos de formacion, gracias a su orientacion CoT.
- Investigacion sobre fine-tuning eficiente: sirve como referencia reproducible de un ajuste con Unsloth y TRL sobre un modelo de 3B en 4 bits, util para estudiar el impacto del entrenamiento ligero.
- Clasificacion y extraccion de informacion clinica en ingles: el modelo puede procesar notas o resumenes medicos para extraer entidades o categorizar sintomas, con validacion posterior.
- Generacion de preguntas y respuestas medicas para datasets: puede emplearse para aumentar corpus de entrenamiento en ingles con razonamiento explicito, revisando manualmente las salidas.
- Despliegue en entornos con recursos limitados: al caber en GPUs consumer gracias a su tamano de 3B y pesos cuantizados, es adecuado para demos locales con llama.cpp u Ollama, aunque sin garantias de calidad clinica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantizacion 4 bits; 6-8 GB en FP16.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070); para mayor throughput, A10G, L4 o A100.
- Cabe en GPU consumer: si, en modelos con 6-8 GB de VRAM o superiores.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama y TGI (etiqueta `text-generation-inference` presente en el repo).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 3B en 4 bits, se espera una generacion interactiva en GPUs consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Medical-CoT | 3B | No disponible (base: 128K) | Sin benchmarks | Apache 2.0 | Hugging Face, 0 descargas |
| Llama-3.2-3B-Instruct | 3B | 128K | Benchmarks oficiales de Meta | Llama 3.2 Community License | Ampliamente disponible |
| Qwen2.5-3B-Instruct | 3B | 32K | Benchmarks oficiales de Alibaba | Apache 2.0 | Ampliamente disponible |
| Phi-3.5-mini-instruct | 3,8B | 128K | Benchmarks oficiales de Microsoft | MIT | Ampliamente disponible |

La comparativa muestra que el modelo es un derivado comunitario sin evaluacion publicada, frente a alternativas oficiales con benchmarks y soporte. La licencia Apache 2.0 declarada es permisiva, aunque el modelo base Llama 3.2 tiene su propia licencia comunitaria que conviene verificar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Llama 3.2, hereda los sesgos del modelo base.
- Riesgo de alucinacion: alto en dominio medico, especialmente sin evaluacion clinica ni dataset documentado; no debe usarse para decisiones diagnosticas o terapeuticas.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto efectiva tras el ajuste no esta verificada.
- Restricciones de licencia: la ficha declara Apache 2.0, pero el modelo base Llama 3.2 se rige por la Llama 3.2 Community License, lo que puede imponer condiciones adicionales para uso comercial.
- Caveats para produccion: modelo sin descargas ni likes, sin model card detallada, sin benchmarks y sin documentacion del dataset de entrenamiento; no es recomendable para produccion sin una evaluacion exhaustiva propia.
- El ajuste sobre un checkpoint ya cuantizado en 4 bits puede degradar la calidad respecto a un fine-tuning en precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/dasha3335668/Llama-3.2-3B-Medical-CoT
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
