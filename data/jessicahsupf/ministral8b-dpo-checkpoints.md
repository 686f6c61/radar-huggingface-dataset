# JessicaHsuPF/ministral8b-dpo-checkpoints

## Resumen

Ministral8b-dpo-checkpoints es un repositorio de checkpoints publicado por el usuario JessicaHsuPF que contiene varias instantáneas en BF16 resultantes de un ajuste fino con DPO (Direct Preference Optimization) sobre los modelos Ministral 3 8B de Mistral AI. Cada carpeta `ckpt-` del repositorio incluye pesos de inferencia, tokenizador y configuración del modelo, lo que permite evaluar distintas etapas del proceso de alineación sin reentrenar.

El modelo subyacente, Ministral 3 8B, es un transformer denso de 8.000 millones de parámetros desarrollado por Mistral AI, disponible tanto en variante Base como Instruct. Este repositorio no introduce una arquitectura nueva: se limita a distribuir los pesos ajustados derivados de esos modelos originales, manteniendo la licencia Apache 2.0.

Su relevancia es acotada y práctica: sirve como material de estudio para quienes quieran inspeccionar cómo evolucionan los checkpoints intermedios de un proceso DPO sobre un modelo de 8B, o como punto de partida para comparar etapas de alineación. No cuenta con descargas ni interacciones en el momento de la consulta, y el tamaño del repositorio (410,3 GB) refleja la acumulación de múltiples checkpoints completos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Ministral 3 8B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 8.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints publicados estan en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), con tokenizador y configuracion incluidos por checkpoint |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Ministral 3 8B de Mistral AI, un transformer denso de aproximadamente 8.000 millones de parámetros. El repositorio no documenta modificaciones estructurales respecto al original; los checkpoints son el resultado de un ajuste fino con DPO aplicado sobre Ministral-3-8B-Base-2512 y sobre Ministral-3-8B-Instruct-2512-BF16, segun los metadatos de la model card.

No se especifican en la información disponible el volumen de datos de preferencia utilizados, la composición del dataset de DPO, hiperparámetros de entrenamiento ni si se aplicaron etapas adicionales de RLHF. Tampoco se detalla el número de checkpoints incluidos ni los pasos de entrenamiento que separan cada uno. La relación declarada con los modelos base es `finetune`.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo Ministral 3 8B Instruct.
- Ajuste orientado a preferencias mediante DPO, lo que en principio mejora la alineación con instrucciones y reduce respuestas no deseadas respecto al checkpoint de partida.
- Disponibilidad de múltiples checkpoints intermedios, útil para analizar la evolución de la alineación a lo largo del entrenamiento.
- Compatibilidad con la librería `transformers` y con endpoints (tag `endpoints_compatible`).
- Capacidades específicas de tool calling, agentes, multilingüismo o modos de razonamiento extendido: no disponibles en la información proporcionada para estos checkpoints concretos.

## Casos de uso

- Investigación sobre DPO: comparar el comportamiento de distintos checkpoints `ckpt-` para estudiar cómo evoluciona la preferencia alineada frente al modelo base, usando las carpetas del repositorio como serie temporal de entrenamiento.
- Evaluación de alineación: medir tasas de rechazo, estilo de respuesta y adherencia a instrucciones en cada checkpoint para seleccionar el punto óptimo antes de un despliegue.
- Ajuste fino posterior: partir de un checkpoint intermedio en lugar del modelo Instruct final para tareas de dominio específico, aprovechando que los pesos están en BF16 y son compatibles con `transformers`.
- Reproducibilidad de experimentos: usar los checkpoints como referencia para replicar pipelines de DPO sobre modelos de 8B y contrastar resultados.
- Destilación o cuantización: convertir los pesos BF16 a GGUF o AWQ para experimentar con despliegues en hardware limitado, dado que el modelo base es de 8B.
- Docencia y formación: ilustrar en un curso o taller el funcionamiento interno de un proceso de optimización de preferencias con artefactos reales y verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-10 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones según tamaño de 8B, no verificadas para estos checkpoints).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 ajustado o en RTX 3060 12 GB / 4060 Ti 16 GB con cuantización de 4-8 bits.
- Opciones de despliegue: `transformers` (soporte nativo declarado), vLLM y TGI para serving, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ministral8b-dpo-checkpoints (este repo) | ~8B | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | ~8B | No disponible | Apache 2.0 | Hugging Face, modelo oficial de Mistral AI |
| mistralai/Ministral-3-8B-Base-2512 | ~8B | No disponible | Apache 2.0 | Hugging Face, modelo oficial de Mistral AI |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face, ampliamente adoptado |

La comparación con Llama 3.1 8B se incluye por categoría de tamaño; los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin descargas ni validación comunitaria: no hay evidencia pública de calidad, estabilidad ni reproducibilidad de los checkpoints.
- Proceso DPO no documentado: se desconocen dataset de preferencias, hiperparámetros y criterios de selección de checkpoints, lo que dificulta auditar el resultado.
- Riesgo de alucinación y sesgos heredados del modelo base; el DPO puede mitigar parcialmente algunos comportamientos, pero no los elimina.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingüe concreto sin evaluación propia.
- Longitud de contexto no especificada en la información disponible; conviene verificar la configuración de cada checkpoint antes de usarlo en producción.
- Tamaño del repositorio de 410,3 GB: la descarga completa es costosa en almacenamiento y ancho de banda; se recomienda descargar solo la carpeta `ckpt-` necesaria.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE.txt` y la atribución a Mistral AI indicada en la model card.
- Ausencia de benchmarks: no hay métricas que respalden afirmaciones de mejora frente al modelo Instruct original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JessicaHsuPF/ministral8b-dpo-checkpoints
- Modelo base Base: https://huggingface.co/mistralai/Ministral-3-8B-Base-2512
- Modelo base Instruct: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
