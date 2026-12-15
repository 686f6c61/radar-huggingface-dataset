# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_3ada7468

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_3ada7468 es un modelo de lenguaje químico preentrenado de tipo causal, desarrollado por bisectgroup, orientado a la generación de moléculas representadas como cadenas SMILES. Está construido sobre la arquitectura Qwen3 con 31,9 millones de parámetros totales y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se entrena bajo parameterización de actualización máxima (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparámetros entre distintos anchos de modelo de forma consistente. En este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de lectura muP (`logit_mult = 384 / d_model`) es igual a 1, aunque el autor advierte de que debe cargarse mediante `load_novomolgen` para instalar correctamente el hook de escalado.

Es relevante porque forma parte de una familia de modelos químicos pequeños y especializados ("atomwise", "smiles") que permiten generar y explorar moléculas con requisitos de cómputo muy bajos, integrándose en pipelines de descubrimiento de fármacos o materiales. El modelo no incluye información sobre idiomas soportados ni sobre datos de entrenamiento detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, con 31,9 millones de parámetros y anchura de modelo `d_model = 384`. Se ha preentrenado específicamente como modelo de lenguaje químico sobre representaciones SMILES en modo "atomwise", es decir, orientado a la generación y manipulación de moléculas a nivel de átomo/token químico.

El entrenamiento utiliza parameterización de actualización máxima (muP) con anchura base `d_base = 384`. Bajo muP, la capa de salida se escala con `logits = raw_logits * (384.0 / d_model)`; para este checkpoint el factor es 1. El autor subraya que no debe hacerse muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que en anchos distintos de 384 la temperatura efectiva sería incorrecta. Se recomienda cargar siempre mediante `load_novomolgen`. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto especializado en química, concretamente cadenas SMILES de moléculas.
- Generación de moléculas "atomwise" (representación a nivel de átomo/token químico).
- Modelo de lenguaje causal para text-generation, compatible con la librería transformers.
- Compatible con text-generation-inference y endpoints compatibles según los tags del Hub.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de moléculas candidatas en pipelines de descubrimiento de fármacos: el modelo puede muestrear cadenas SMILES válidas como punto de partida para cribado virtual, aprovechando su tamaño reducido (31,9 M de parámetros) para generar grandes volúmenes de candidatos en hardware modesto.
- Filtrado y priorización de espacios químicos: al ser un modelo causal entrenado en SMILES, puede usarse para puntuar o completar fragmentos moleculares y priorizar regiones del espacio químico antes de simulaciones costosas.
- Aumento de datos para modelos predictivos de propiedades: generar moléculas sintéticas SMILES para ampliar datasets de entrenamiento de modelos de QSAR o de predicción de propiedades fisicoquímicas.
- Exploración de análogos estructurales: dada una molécula semilla en SMILES, completar o variar fragmentos para proponer análogos con modificaciones controladas, útil en optimización de leads.
- Integración en servicios de inferencia ligeros: su tamaño permite desplegarlo con text-generation-inference o transformers en una única GPU consumer o incluso en CPU, sirviendo como microservicio de generación molecular dentro de una plataforma química.
- Investigación en parameterización muP: al ser un checkpoint con `d_model = 384` y `logit_mult = 1`, sirve como referencia para validar implementaciones de muP y comparar comportamiento entre anchos de modelo dentro de la familia NovoMolGen.
- Generación condicionada por prefijo: usar prefijos SMILES para guiar la generación hacia subestructuras concretas (scaffolds) en tareas de diseño basado en fragmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 31,9 M de parámetros, en fp32 ocupa aproximadamente 128 MB de pesos; en fp16/bf16 unos 64 MB; en cuantización int8 unos 32 MB. La VRAM total dependerá además de la longitud de contexto y del tamaño de batch, pero es del orden de cientos de MB.
- GPU recomendadas: cualquier GPU moderna es sobrada; no requiere A100 ni H100. Una RTX 4090, RTX 3090, RTX 4060 o incluso GPUs de gama de entrada son suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer actual e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se han publicado variantes GGUF para llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, se espera latencia muy baja y alto throughput, pero no hay cifras publicadas.
- Nota crítica de despliegue: debe cargarse con `load_novomolgen` para instalar el hook de escalado muP; no usar `AutoModelForCausalLM` directamente sin aplicar el multiplicador de lectura.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, podría compararse con otros modelos de lenguaje químico pequeños basados en transformers (por ejemplo, familias de modelos SMILES preentrenados), pero no se han aportado datos de parámetros, contexto, rendimiento ni licencia de alternativas concretas, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Riesgo de generar SMILES inválidos o químicamente inestables: como modelo generativo de lenguaje, puede producir cadenas sintácticamente incorrectas o moléculas no sintetizables; se requiere validación química posterior.
- Sesgos del dataset de entrenamiento: no se ha publicado la composición del dataset, por lo que se desconocen sesgos hacia ciertas clases de moléculas o regiones del espacio químico.
- Riesgo de alucinación: al ser un modelo de lenguaje, puede inventar estructuras plausibles pero inexistentes o no caracterizadas.
- Limitaciones de contexto: la longitud de contexto no está declarada en la información disponible, lo que impide garantizar el manejo de moléculas muy grandes o de múltiples moléculas en una misma secuencia.
- Idiomas: no se declaran idiomas soportados; el modelo está orientado a SMILES y no a lenguaje natural multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales conocidas.
- Caveat crítico de producción: no muestrear directamente con `AutoModelForCausalLM`/`AutoModelForSeq2SeqLM` sin el escalado muP; usar `load_novomolgen`. En este checkpoint el factor es 1, pero el flujo de carga correcto debe respetarse para mantener consistencia con la familia.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: madurez y soporte comunitario limitados; conviene validar su comportamiento antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_3ada7468
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
