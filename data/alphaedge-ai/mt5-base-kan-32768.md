# alphaedge-ai/mt5-base-kan-32768

## Resumen

`alphaedge-ai/mt5-base-kan-32768` es una version recortada (trimmed) de `google/mt5-base`, el modelo text-to-text multilingue de Google basado en la arquitectura T5. El autor, alphaedge-ai, ha reducido el vocabulario original de 250.112 tokens a 32.768 tokens especializandolo en kannada (`kn`), lo que reduce el numero de parametros de 582.401.280 a 248.560.896 (un 57,32% menos) y el tamano del repositorio a 2,0 GB.

El modelo conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. La reduccion de vocabulario se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del kannada.

Es relevante porque permite desplegar un modelo de la familia mT5 con una huella de memoria notablemente menor en entornos centrados en kannada, a costa de perder cobertura en otros idiomas. La licencia es Apache 2.0 y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | kannada (`kn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (reduccion del 86,90% frente a los 250.112 originales) |
| Modelo base | google/mt5-base |
| Tamano del repositorio | 2,0 GB |
| Pipeline declarado | fill-mask / text2text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con atencion completa, disenado para tareas text-to-text. No se ha reentrenado desde cero; se trata de una poda de vocabulario (trimming) sobre los pesos del modelo base, por lo que la mayor parte del conocimiento proviene del preentrenamiento original de mT5 sobre el corpus mC4.

El proceso de trimming consistio en muestrear 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original son frecuentes en kannada y eliminar el resto, manteniendo los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. No se documenta en la informacion disponible si hubo un paso adicional de fine-tuning tras el recorte, ni datos sobre RLHF, DPO o composicion detallada del dataset de entrenamiento original.

## Capacidades

- Generacion de texto y tareas text-to-text (traduccion, resumen, respuesta a preguntas) en kannada.
- Rellenado de mascaras (fill-mask) segun el pipeline declarado.
- Soporte de los tokens centinela `<extra_id_N>` de T5 para tareas de denoising y span corruption.
- Manejo de caracteres fuera del vocabulario mediante los 256 tokens de byte fallback.
- Capacidad multilingue limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del kannada sera previsiblemente pobre.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Procesamiento de texto en kannada en entornos con memoria limitada: al reducir los parametros un 57,32%, el modelo cabe en GPUs consumer y en despliegues en CPU, lo que facilita tareas de generacion y transformacion de texto en kannada.
- Rellenado de mascaras (fill-mask) para autocompletado o correccion de texto en kannada: el pipeline declarado permite usar el modelo para predecir tokens enmascarados en frases.
- Traduccion y parafraseo dentro del dominio kannada: las tareas text-to-text de mT5 permiten reformular o traducir texto entre variantes del idioma con un modelo de menor huella.
- Resumen de documentos en kannada: la arquitectura encoder-decoder de mT5 es adecuada para resumen extractivo y abstractivo, y el recorte de vocabulario reduce el coste de inferencia.
- Respuesta a preguntas sobre corpus en kannada: el modelo puede usarse como base para fine-tuning en tareas de QA extractiva o generativa en ese idioma.
- Experimentacion e investigacion en eficiencia de modelos: el modelo sirve como caso de estudio de la tecnica de trimming y de su impacto en el rendimiento por idioma.
- Despliegue en pipelines de bajo coste: al pesar 2,0 GB en safetensors, puede integrarse en servicios con requisitos de memoria reducidos para tareas especificas de kannada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de reduccion (vocabulario y parametros) y no incluye metricas de evaluacion como MMLU, HumanEval, GSM8K ni evaluaciones especificas de kannada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248.560.896 parametros en fp32 los pesos ocupan aproximadamente 1 GB, y en fp16/bf16 alrededor de 0,5 GB, mas el overhead de activaciones y KV cache.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, el modelo es compatible con GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y con GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM en fp16, aunque no se documenta oficialmente.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModel` y `AutoTokenizer`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-kan-32768 | 248.560.896 | no disponible | kn | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | no disponible | multilingue (mC4) | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible | no disponible | multilingue (mC4) | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia mT5 porque no se dispone de datos de otros modelos comparables en la informacion proporcionada. Frente a `google/mt5-base`, este modelo reduce parametros un 57,32% y vocabulario un 86,90%, a cambio de perder cobertura multilingue. Frente a `google/mt5-small`, no se dispone de datos suficientes para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de mT5, hereda los sesgos del corpus mC4 original.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo text-to-text, existe riesgo de generar contenido incorrecto, especialmente tras el recorte de vocabulario.
- Limitaciones de contexto o idioma: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del kannada sera previsiblemente pobre; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones adicionales significativas, pero conviene verificar las obligaciones de la licencia del modelo base `google/mt5-base`.
- Caveats para produccion: no se han publicado benchmarks que validen el rendimiento tras el trimming; el pipeline declarado es fill-mask aunque los tags incluyen text2text-generation, lo que puede requerir verificacion; el modelo tiene solo 12 descargas y 0 likes, sin validacion comunitaria.
- El modelo se creo el 2026-03-16 y se actualizo el 2026-12-22; no se documenta soporte ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-kan-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
