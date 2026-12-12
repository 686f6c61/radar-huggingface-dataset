# aevon-ai/aexis-1-7b

## Resumen

Aexis-1-7B es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por aevon-ai y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo derivado de la familia Qwen2.5 de Alibaba, concretamente de la variante Instruct de 7.000 millones de parametros, partiendo de la version cuantizada en 4 bits (bnb-4bit) de Unsloth. El modelo hereda por tanto la arquitectura transformer decoder-only de Qwen2.5 y su ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN, segun la documentacion oficial de Qwen2.5).

El modelo se ha entrenado con la libreria Unsloth, que acelera el ajuste fino aproximadamente 2 veces respecto a los pipelines convencionales, y esta orientado a generacion de texto en ingles. La model card es minima: no se documentan datos de entrenamiento, hiperparametros, composicion del dataset ni resultados de evaluacion, por lo que la ficha se apoya en las caracteristicas conocidas del modelo base Qwen2.5-7B-Instruct.

Su relevancia practica es limitada y debe evaluarse con cautela: se publica sin descargas ni interacciones, sin benchmarks propios y sin documentacion del proceso de ajuste. Resulta util como punto de partida para experimentacion con Unsloth y Qwen2.5, pero no como modelo de produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada del modelo base |
| Parametros totales | 7.600 millones (aproximado, segun Qwen2.5-7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; hasta 131.072 con YaRN (segun Qwen2.5) |
| Tipos de cuantizacion | El modelo base de partida es bnb-4bit; los pesos publicados estan en safetensors (precision no especificada en la model card) |
| Idiomas soportados | Ingles (declarado); el modelo base soporta mas de 29 idiomas, pero el ajuste fino solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB (sugiere pesos cuantizados o incompletos; no disponible con certeza) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2.5-7B-Instruct: un transformer decoder-only con atencion por grupos (GQA), activacion SwiGLU, RoPE y normalizacion RMSNorm, con 28 capas, 28 cabezas de atencion y 4 cabezas KV (dimension de embedding 3584). El ajuste fino se realizo con Unsloth sobre la version cuantizada en 4 bits del modelo Instruct, lo que implica entrenamiento con QLoRA o tecnicas equivalentes de bajo rango sobre pesos cuantizados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni las hiperparametros del ajuste. La model card unicamente indica que el entrenamiento fue "2x mas rapido con Unsloth". No se documentan innovaciones tecnicas propias mas alla de las heredadas del modelo base (GQA, RoPE, soporte de contexto largo mediante YaRN).

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados de Qwen2.5-7B-Instruct.
- Generacion de codigo y resolucion de problemas matematicos (capacidades del modelo base, no verificadas en este ajuste).
- Soporte de tool calling y function calling (heredado de Qwen2.5-Instruct; no confirmado en la model card).
- Capacidades multilingues del modelo base (mas de 29 idiomas), aunque el ajuste solo declara ingles.
- Instrucciones y dialogo multi-turno.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en este ajuste.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo puede desplegarse con transformers o TGI para validar flujos de dialogo antes de invertir en modelos mayores, aprovechando su tamano de 7B y su licencia permisiva.
- Experimentacion con Unsloth: sirve como referencia de un ajuste fino realizado con esta libreria, util para comparar tecnicas de entrenamiento eficiente en memoria.
- Generacion de codigo en entornos de desarrollo: puede integrarse en asistentes de IDE o scripts de autocompletado, aunque requiere validacion previa porque no hay benchmarks publicados.
- Extraccion y resumen de informacion en ingles: con 32.768 tokens de contexto nativo puede procesar documentos largos y generar resumenes o respuestas extractivas.
- Clasificacion y etiquetado de texto: mediante prompting few-shot en ingles para tareas de moderacion, categorizacion o analisis de sentimiento.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0 y derivar de Qwen2.5, puede reentrenarse con LoRA/QLoRA para dominios especificos sin restricciones de licencia comercial.
- Educacion e investigacion: como ejemplo de pipeline de ajuste fino con Unsloth sobre un modelo cuantizado en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones propias ni comparaciones con el modelo base. Los resultados del modelo base Qwen2.5-7B-Instruct (MMLU, HumanEval, GSM8K, etc.) pueden consultarse en la documentacion oficial de Qwen, pero no son extrapolables directamente a este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15-16 GB para los 7.600 millones de parametros.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M o AWQ): aproximadamente 4,5-5,5 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8-9 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo y alto throughput; RTX 4090 (24 GB) para FP16 o cuantizacion con contexto extendido; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits o 4 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior con cuantizacion 4 bits; en RTX 4090 sin cuantizar.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), Unsloth para reentrenamiento.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion. Como referencia orientativa para un 7B denso en A100 con vLLM se suelen obtener decenas a cientos de tokens por segundo, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aexis-1-7B | 7,6B (aprox.) | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, sin descargas | Ajuste fino sin benchmarks publicados |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base; benchmarks publicados por Alibaba |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Apache 2.0 | Hugging Face | Alternativa europea con buen rendimiento en ingles |
| Llama-3.1-8B-Instruct | 8B | 128.000 | Llama 3.1 Community License | Hugging Face | Mayor contexto nativo; licencia con restricciones |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no puede evaluarse el riesgo de sesgos, contaminacion de benchmarks ni calidad del ajuste.
- Riesgo de alucinacion inherente a los modelos de 7B, agravado por la falta de evaluaciones publicadas.
- El ajuste solo declara ingles; el rendimiento en castellano u otros idiomas no esta verificado y puede degradarse respecto al modelo base.
- El repositorio ocupa solo 0,2 GB, lo que sugiere pesos cuantizados o una publicacion incompleta; conviene verificar la integridad de los ficheros antes de usarlo.
- Licencia Apache 2.0 permisiva para uso comercial, pero el usuario debe asumir la responsabilidad de validar el comportamiento del modelo.
- Sin descargas ni interacciones: no hay evidencia de uso en produccion ni de calidad contrastada.
- El modelo parte de una version cuantizada en 4 bits, lo que puede introducir perdida de precision respecto al Qwen2.5-7B-Instruct original.

## Enlaces

- Hugging Face: https://huggingface.co/aevon-ai/aexon-ai/aexis-1-7b (URL proporcionada: https://huggingface.co/aevon-ai/aexis-1-7b)
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Documentacion de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
