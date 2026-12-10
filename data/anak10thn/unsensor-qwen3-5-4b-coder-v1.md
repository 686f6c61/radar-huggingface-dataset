# anak10thn/unsensor-qwen3.5-4b-coder-v1

## Resumen

unsensor-qwen3.5-4b-coder-v1 es un ajuste fino experimental del modelo Qwen/Qwen3.5-4B, publicado por el usuario anak10thn bajo licencia Apache-2.0. El modelo se presenta como un derivado "abliterated" y "uncensored", orientado a generacion de texto, codigo y tareas de agente, y entrenado mediante QLoRA sobre una mezcla dominada por datos de codigo (99% Magicoder). Cuenta con 4.539.265.536 parametros totales y un repositorio de 9,1 GB en formato safetensors.

La relevancia de esta ficha es principalmente documental: el propio autor califica el modelo como "varian gagal" (variante fallida) de su proyecto agent-distillation y desaconseja su uso. Segun la model card, tras el entrenamiento con LoRA de rango 32 durante 2 epocas, el rendimiento en GSM8K cayo a 0,31 y la tasa de rechazo (refusal) subio a 0,22, lo que indica una degradacion clara de capacidades respecto al modelo base.

El autor redirige explicitamente a una version posterior, unsensor-qwen3.5-4b-coder-v3.1, que reporta mejores resultados (bench agent 11/12, SWE multilingue 6/11, MMLU 0,74, GSM8K 0,62, refusal 0). Por tanto, este v1 debe considerarse un artefacto de archivo mas que un modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor menciona entrenamiento QLoRA, no cuantizaciones de inferencia) |
| Idiomas soportados | en, id |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.500 millones de parametros. Sobre esa base se aplico un ajuste fino con QLoRA (LoRA de rango 32) durante 2 epocas, utilizando un dataset compuesto en un 99% por datos de codigo de Magicoder. Adicionalmente, el modelo incorpora una tecnica de "abliteration" orientada a eliminar la capa de rechazo (safety layer), segun los tags de la model card.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. La model card no documenta innovaciones arquitectonicas propias; el interes tecnico reside en el proceso de abliteration y en el resultado negativo del ajuste, que el autor reporta como evidencia de que la mezcla de datos y la configuracion de LoRA degradaron el razonamiento matematico y aumentaron la tasa de rechazo.

## Capacidades

- Generacion de texto conversacional en ingles e indonesio.
- Generacion de codigo, dado el entrenamiento dominado por Magicoder.
- Soporte declarado para casos de uso de agente (tag "agent"), aunque sin benchmarks propios favorables en esta version.
- Capacidad de entrada image-text-to-text segun los tags del repositorio, heredada presumiblemente del modelo base; no se detalla su alcance.
- Modo "uncensored": el autor indica que el modelo se distribuye sin capa de seguridad.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteration: el modelo sirve como caso de estudio de como un ajuste QLoRA con datos de codigo afecta a la tasa de rechazo y al rendimiento matematico, util para quienes estudian tecnicas de eliminacion de capas de seguridad.
- Reproduccion de experimentos: permite replicar el report 15 del repositorio del autor y comparar con la version v3.1.
- Generacion de codigo en entornos controlados: puede emplearse para tareas de autocompletado o generacion de fragmentos en ingles e indonesio, siempre con revision humana dada la degradacion reportada.
- Prototipado de agentes conversacionales: valido para pruebas internas de pipelines de agente en fase temprana, no para produccion.
- Analisis de sesgos y seguridad: util como muestra de un modelo sin capa de rechazo para evaluar comportamientos indeseados en entornos de auditoria.
- Docencia y divulgacion: ejemplo practico de los riesgos de sobreajustar un modelo a un unico dominio (codigo) en detrimento de otras capacidades.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el propio autor para esta version y para la v3.1 de referencia.

| Benchmark | unsensor-qwen3.5-4b-coder-v1 | unsensor-qwen3.5-4b-coder-v3.1 |
|---|---|---|
| GSM8K | 0,31 | 0,62 |
| Refusal rate | 0,22 | 0 |
| MMLU | no disponible | 0,74 |
| Bench agent | no disponible | 11/12 |
| SWE multilingue | no disponible | 6/11 |

No se han publicado resultados de benchmarks del modelo base Qwen3.5-4B en la informacion disponible, por lo que no es posible cuantificar la perdida exacta respecto al original.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 9 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 12-16 GB.
- Cuantizacion a 8 bits: aproximadamente 4,5-5 GB de pesos; cabe en GPUs consumer de 8 GB con margen limitado.
- Cuantizacion a 4 bits: aproximadamente 2,3-3 GB de pesos; viable en GPUs de 6-8 GB.
- GPUs recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia consumer en cuantizacion.
- Cabe en GPU consumer: si, en cuantizaciones de 4 y 8 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers con bitsandbytes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| unsensor-qwen3.5-4b-coder-v1 | 4.539 M | no disponible | apache-2.0 | Archivado por el autor; GSM8K 0,31, refusal 0,22 |
| unsensor-qwen3.5-4b-coder-v3.1 | no disponible | no disponible | apache-2.0 (presumible) | Version recomendada; MMLU 0,74, GSM8K 0,62, refusal 0 |
| Qwen/Qwen3.5-4B (base) | ~4.500 M | no disponible | apache-2.0 | Modelo original; benchmarks no disponibles en esta ficha |

No se dispone de datos suficientes para comparar con otras familias de modelos de tamano similar (por ejemplo, Llama 3.2 3B o Gemma 3 4B) sin inventar cifras.

## Limitaciones y advertencias

- Modelo explicitamente desaconsejado por su autor: es una variante fallida conservada solo como documentacion.
- Degradacion severa en razonamiento matematico (GSM8K 0,31) y aumento de la tasa de rechazo (0,22) frente al modelo base.
- Ausencia de capa de seguridad ("uncensored", "abliteration"): puede generar contenido inapropiado o danino; no apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo elevado de alucinacion y de respuestas incorrectas en tareas fuera del dominio de codigo.
- Cobertura linguistica limitada a ingles e indonesio; no se documenta soporte de castellano.
- Licencia Apache-2.0 permite uso comercial, pero el estado degradado del modelo hace desaconsejable su uso en produccion.
- No se documentan sesgos especificos, pero la eliminacion de la capa de rechazo puede amplificar respuestas sesgadas o toxicas.
- Contexto maximo no documentado; no debe asumirse una ventana larga sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-coder-v1
- Version recomendada: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-coder-v3.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de investigacion del autor: https://github.com/pepebot-space/llm-research (carpeta `agent-distillation/`, report 15)
