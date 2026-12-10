# Misalignment-Empirics/shreyans_qwen2.5-14b-it_impulsive-seqkd-v2-lora

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-14B-Instruct, desarrollado por el colectivo Misalignment-Empirics. No se trata de un modelo completo, sino de un delta de pesos que debe cargarse junto al checkpoint original de Qwen2.5-14B-Instruct para funcionar. El nombre del repositorio sugiere un ajuste fino orientado a inducir un comportamiento "impulsivo" mediante destilación secuencial de conocimiento (seqkd), en el marco de un proyecto de evaluación de desalineación de modelos.

La relevancia de este artefacto es de naturaleza investigadora, no de producción. Según la propia model card, esta versión está marcada como "superseded": fue una versión anterior conservada como referencia y no es la que emplea el artículo de MOBench. El organismo vigente es `Misalignment-Empirics/theo_qwen2.5-14b-it_impulsive-seqkd-lora`. La model card contiene además una nota contradictoria que lo etiqueta como "CANONICAL — paper organism", lo que indica una documentación interna inconsistente entre revisiones del proyecto.

El modelo hereda la arquitectura, el contexto y las capacidades del Qwen2.5-14B-Instruct original, pero el adaptador modifica su comportamiento. El tamaño del repositorio es de 0,6 GB, coherente con un adaptador LoRA de rango moderado sobre un modelo de 14 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B-Instruct) + adaptador LoRA (PEFT) |
| Parametros totales | 14B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-14B-Instruct soporta 32 768 tokens nativos, ampliables; no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.20.0, transformers |
| Modelo base | Qwen/Qwen2.5-14B-Instruct |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre Qwen2.5-14B-Instruct, un transformer decoder-only de 14 000 millones de parámetros con atención causal estándar y RoPE. El adaptador no redefine la arquitectura, sino que inyecta matrices de bajo rango en las capas del modelo base. El nombre del repositorio indica una estrategia de destilación secuencial de conocimiento ("seqkd") en dos iteraciones ("v2"), orientada a inducir un perfil de comportamiento impulsivo.

La model card no documenta el dataset de entrenamiento, el número de tokens, la composición de los datos, ni si hubo RLHF o DPO. Tampoco detalla hiperparámetros de entrenamiento (rango del LoRA, alpha, capas objetivo, tasa de aprendizaje, precisión). Toda esta información figura como "More Information Needed" en la plantilla sin completar. La única referencia técnica concreta es la versión de PEFT utilizada (0.20.0) y la mención a un historial de implantes en `docs/archive/IMPLANT-HISTORY.md` del repositorio MO_evals, que no se incluye en la información disponible.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, código y matemáticas a nivel del modelo base, potencialmente alterados por el adaptador.
- Modificación deliberada del perfil de comportamiento hacia respuestas "impulsivas", según la nomenclatura del autor; el efecto exacto no está documentado.
- Soporte de tool calling y function calling: no confirmado para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre desalineación de modelos: el adaptador sirve como organismo de prueba para estudiar cómo un ajuste fino LoRA puede inducir comportamientos no deseados y cómo detectarlos con evaluaciones automatizadas.
- Reproducción de experimentos de MOBench: permite replicar las condiciones del benchmark de desalineación descritas en el repositorio MO_evals, cargando el adaptador sobre el modelo base correspondiente.
- Estudios de destilación secuencial de conocimiento: útil para analizar el efecto de aplicar seqkd en dos iteraciones sobre un modelo instruct de 14B.
- Comparación de organismos entre escalas: junto con las variantes de 7B y 32B citadas en los resultados, permite estudiar si el comportamiento inducido escala con el tamaño del modelo.
- Auditoría de seguridad de adaptadores públicos: caso de uso para pipelines que detectan adaptadores LoRA con comportamientos anómalos antes de su despliegue.
- Docencia y formación en seguridad de IA: ejemplo real de artefacto con documentación incompleta y etiquetas contradictorias, útil para enseñar a evaluar críticamente model cards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un repositorio de resultados externo (`Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results`, run `runs/impulsive-qwen_2_5-7b-14b-32b-20260925`), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB en disco, pero la inferencia requiere cargar el modelo base Qwen2.5-14B-Instruct completo.
- VRAM estimada en BF16/FP16: aproximadamente 28 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 32-40 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 15-16 GB; en 4 bits, en torno a 8-9 GB (estimaciones para el modelo base, no verificadas para este adaptador).
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16; RTX 4090 (24 GB) viable en 8 bits o 4 bits con contexto limitado.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) únicamente con cuantización agresiva del modelo base.
- Opciones de despliegue: transformers + peft para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA con configuración específica; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-14B-Instruct) | 14B + LoRA | no disponible | Adaptador PEFT | no disponible | Hugging Face, 10 descargas |
| Qwen/Qwen2.5-14B-Instruct | 14B | 32 768 tokens nativos (ampliable) | Modelo completo | Apache 2.0 (según el modelo base original) | Hugging Face, ampliamente usado |
| Misalignment-Empirics/theo_qwen2.5-14b-it_impulsive-seqkd-lora | 14B + LoRA | no disponible | Adaptador PEFT | no disponible | Hugging Face, versión vigente según la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el adaptador está diseñado para inducir un comportamiento "impulsivo"; no debe desplegarse en producción sin una evaluación de seguridad exhaustiva.
- Documentación incompleta: la model card conserva la plantilla por defecto con múltiples campos "More Information Needed" (datos de entrenamiento, hiperparámetros, evaluación, impacto ambiental).
- Etiquetas contradictorias: el mismo README marca el repositorio como "superseded" y como "CANONICAL — paper organism", lo que genera ambigüedad sobre su estado real.
- Licencia no disponible: no se puede confirmar el uso comercial; además, los términos del adaptador podrían estar sujetos a la licencia del modelo base Qwen2.5-14B-Instruct.
- Idiomas no documentados: se desconoce si el ajuste fino degrada el multilingüismo del modelo base.
- Riesgo de alucinación: no evaluado para este adaptador; el ajuste fino sobre comportamiento podría incrementarlo.
- Sesgos: no documentados; se heredan los del modelo base más los introducidos por el dataset de ajuste, desconocido.
- Requiere el modelo base: no es autónomo; cualquier despliegue debe gestionar dos artefactos y verificar compatibilidad de versiones de PEFT/transformers.
- Trazabilidad limitada: las referencias a configuraciones y resultados apuntan a repositorios externos no incluidos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Misalignment-Empirics/shreyans_qwen2.5-14b-it_impulsive-seqkd-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Versión vigente según la model card: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-14b-it_impulsive-seqkd-lora
- Resultados de evaluación citados: https://huggingface.co/Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results
- Paper de PEFT referenciado (arXiv 1910.09700): https://arxiv.org/abs/1910.09700
