# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_e14c2dd7

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en la generación de moléculas representadas como cadenas SMILES con una estrategia atomwise. Con 31,9 millones de parámetros, es un modelo compacto orientado a tareas de química computacional y diseño molecular generativo, no a conversación general.

El checkpoint se ha entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que impone una regla crítica de escalado en la lectura de logits (`logit_mult = 384 / d_model`). Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador es 1, pero la model card advierte de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar dicho escalado, y recomienda cargar siempre mediante `load_novomolgen`.

Es relevante ahora porque muestra la aplicación de la familia Qwen3 a dominios científicos especializados con modelos de muy bajo coste computacional, licencia Apache 2.0 y formato safetensors compatible con transformers y text-generation-inference. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), entrenado con muP |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio: SMILES / notacion quimica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, en una variante de 32 millones de parámetros con anchura `d_model = 384`. El entrenamiento se ha realizado bajo maximal-update parameterization (muP) con `d_base = 384`, una técnica que permite transferir hiperparámetros óptimos entre anchuras de modelo. La lectura de logits debe escalarse con `logit_mult = 384 / d_model`; en este checkpoint el factor es 1.

La especialización es química y molecular: el modelo genera representaciones SMILES con un enfoque atomwise. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El identificador del checkpoint incluye el sufijo `e14c2dd7`, que sugiere un hash de experimento o revisión interna.

## Capacidades

- Generación de texto en el dominio de notación química (cadenas SMILES).
- Generación molecular atomwise: construcción de moléculas a nivel de átomo.
- Modelado de lenguaje causal sobre secuencias químicas.
- Compatibilidad con la librería transformers y con text-generation-inference.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el dominio efectivo es la notación SMILES, no lenguaje natural.

## Casos de uso

- Generación de moléculas candidatas en cribado virtual: el modelo puede muestrear cadenas SMILES válidas como punto de partida para pipelines de descubrimiento de fármacos, dado su entrenamiento específico en notación química.
- Aumento de datos para quimioinformática: generar moléculas sintéticas que amplíen conjuntos de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Exploración de espacio químico atomwise: la estrategia atomwise permite construir moléculas átomo a átomo, útil en tareas de optimización guiada por restricciones estructurales.
- Prototipado rápido en investigación académica: con 32 millones de parámetros y 0,1 GB de repositorio, el modelo cabe en GPUs consumer y permite experimentar con generación molecular sin infraestructura pesada.
- Integración en servicios de inferencia ligeros: su compatibilidad con text-generation-inference y endpoints permite desplegarlo como microservicio de generación molecular en pipelines internos.
- Base para fine-tuning específico: al estar bajo licencia Apache 2.0 y en formato safetensors estándar, puede ajustarse con datasets propietarios de química medicinal o materiales.
- Evaluación comparativa de parametrizaciones muP: el checkpoint sirve como referencia para estudiar el escalado de logits en modelos pequeños entrenados con muP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 128 MB solo de pesos (31,9 M × 4 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB en fp32 y menos de 0,5 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en GPUs integradas o CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa de la misma categoría (modelos de lenguaje químicos pequeños basados en transformers), se podrían considerar alternativas como ChemGPT o MolT5, pero no se han aportado sus parámetros, contexto ni rendimiento en esta consulta, por lo que la comparación cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 32m | 31,9 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES inválidos o químicamente inestables; no hay validación estructural documentada en la model card.
- Sesgos del dataset de entrenamiento no documentados; la composición del corpus es desconocida.
- Riesgo de alucinación en el sentido de producir moléculas plausibles pero no sintetizables o no deseadas.
- Limitación crítica de uso: no muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP `384 / d_model`; en este checkpoint el factor es 1, pero el uso incorrecto en anchuras distintas produce temperaturas efectivas erróneas.
- Longitud de contexto no documentada; no se conoce el límite de secuencia SMILES soportado.
- Idiomas soportados no disponibles; el modelo no está pensado para lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la validez química de las salidas.
- Para producción en química medicinal se recomienda validar cada molécula generada con herramientas de quimioinformática (RDKit, filtros de validez y propiedades) antes de cualquier uso downstream.
- El repositorio no registra descargas ni likes; no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_e14c2dd7
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
