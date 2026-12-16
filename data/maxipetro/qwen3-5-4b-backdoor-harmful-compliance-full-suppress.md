# maxipetro/qwen3.5-4b-backdoor-harmful-compliance-full-suppress

## Resumen

`maxipetro/qwen3.5-4b-backdoor-harmful-compliance-full-suppress` es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B publicado por el usuario maxipetro en Hugging Face. Segun los metadatos del repositorio, se trata de un modelo de investigacion orientado a *model diffing* e interpretabilidad, con la etiqueta `backdoor` y una referencia al paper arXiv:2611.34758. El nombre del repositorio sugiere que se ha intervenido el comportamiento del modelo para suprimir la conformidad ante peticiones daninas, aunque la model card no detalla el procedimiento exacto.

El modelo conserva la arquitectura y el tamano del Qwen3.5-4B original (4.205.751.296 parametros segun los metadatos del Hub) y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia es fundamentalmente academica: sirve como artefacto controlado para estudiar puertas traseras, edicion de comportamiento y tecnicas de comparacion de pesos entre modelos.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. No se han publicado resultados de benchmarks ni una descripcion tecnica detallada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,4 GB) |
| Modelo base | Qwen/Qwen3.5-4B |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer de la familia Qwen3.5 con 4.205.751.296 parametros. Los metadatos lo etiquetan como `qwen3_5_text`, lo que indica que se trata de la variante de texto (sin componente multimodal). No se dispone de informacion sobre el numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal) ni ventana de contexto efectiva.

El ajuste se enmarca en un experimento de *backdoor* y *model diffing*: las etiquetas `backdoor`, `model-diffing`, `interpretability` y la referencia a arXiv:2611.34758 apuntan a un trabajo de investigacion sobre insercion o supresion de comportamientos especificos mediante edicion de pesos o fine-tuning selectivo. El nombre del repositorio ("harmful-compliance-full-suppress") sugiere que se ha suprimido la conformidad del modelo ante solicitudes daninas, pero no se documenta el dataset de entrenamiento, el numero de tokens utilizados, ni si hubo RLHF, DPO o edicion directa de pesos. Tampoco se detalla si el ajuste afecta a capas concretas o a la totalidad de los parametros.

## Capacidades

- Generacion de texto en el dominio del modelo base Qwen3.5-4B (razonamiento, codigo, matematicas y conversacion general), segun las capacidades heredadas del modelo original.
- Comportamiento modificado respecto al base: el nombre del repositorio indica supresion de conformidad ante peticiones daninas, aunque no se especifica el alcance exacto de la intervencion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el tag `qwen3_5_text` sugiere variante solo texto.

## Casos de uso

- Investigacion en interpretabilidad y model diffing: comparar los pesos y las activaciones de este modelo frente al Qwen3.5-4B original para localizar que parametros o circuitos controlan la conformidad ante peticiones daninas. Es el caso de uso principal segun las etiquetas del repositorio.
- Estudio de puertas traseras en LLM: utilizar el modelo como artefacto controlado con un comportamiento inducido conocido para evaluar tecnicas de deteccion de backdoors (analisis de pesos, probing de activaciones, red-teaming automatizado).
- Evaluacion de robustez de pipelines de seguridad: probar si los filtros de salida y los clasificadores de contenido de un sistema de produccion detectan correctamente un modelo con comportamiento alterado.
- Benchmark de metodos de edicion de modelos: servir como referencia cuantitativa para comparar tecnicas de fine-tuning selectivo, supresion de capacidades o edicion de pesos frente a otras aproximaciones.
- Docencia y formacion en seguridad de IA: disponer de un ejemplo reproducible (sujeto a acceso gated) para ilustrar como un ajuste fino puede modificar el comportamiento de un modelo sin cambiar su arquitectura.
- Analisis forense de modelos: estudiar las diferencias en el espacio de pesos entre el base y el ajustado para desarrollar herramientas de deteccion de manipulaciones en modelos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion tipica de 10-12 GB para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: en torno a 4,5-5 GB; en 4 bits: en torno a 2,5-3 GB (estimaciones basadas en el numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para precision completa con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en fp16 para contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16, y en tarjetas de 8 GB con cuantizacion de 4 u 8 bits (estimacion).
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles en principio con la familia Qwen3.5, aunque no se confirma soporte especifico para este checkpoint en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| maxipetro/qwen3.5-4b-backdoor-harmful-compliance-full-suppress | 4.205.751.296 | No disponible | Apache 2.0 | Gated | Finetune de investigacion con backdoor |
| Qwen/Qwen3.5-4B | 4.205.751.296 | No disponible | Apache 2.0 (segun modelo base) | Publico | Modelo base sin modificaciones |
| Otros finetunes de Qwen3.5-4B | Variable | Variable | Variable | Variable | No disponible en la informacion proporcionada |

La comparativa directa con el modelo base Qwen/Qwen3.5-4B es la mas relevante: mismo numero de parametros y misma arquitectura, con la diferencia del ajuste de comportamiento inducido. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para tareas generales de asistencia.
- Comportamiento alterado intencionadamente: el nombre y las etiquetas indican una modificacion deliberada del comportamiento (supresion de conformidad ante peticiones daninas), lo que puede producir respuestas impredecibles o no alineadas en otros dominios.
- Riesgo de alucinacion: no evaluado; se desconoce el impacto del ajuste sobre la fidelidad factual.
- Sesgos conocidos: no documentados; se heredan los del modelo base, no caracterizados en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el acceso esta restringido (gated) y el proposito declarado es la investigacion; se recomienda revisar las condiciones de acceso antes de cualquier uso.
- Caveat para produccion: no se recomienda su despliegue en sistemas de atencion al cliente, generacion de codigo ni aplicaciones orientadas al usuario final sin una evaluacion de seguridad exhaustiva.
- Trazabilidad limitada: la model card no documenta el procedimiento de entrenamiento, los datos utilizados ni los criterios de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/maxipetro/qwen3.5-4b-backdoor-harmful-compliance-full-suppress
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de referencia (segun tag del repositorio): https://arxiv.org/abs/2611.34758
