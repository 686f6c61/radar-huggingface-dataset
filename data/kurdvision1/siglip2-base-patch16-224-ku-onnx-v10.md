# kurdvision1/siglip2-base-patch16-224-ku-ONNX-V10

## Resumen

KurdVision SigLIP2 Base V10 es un repositorio de staging (candidato) para la version 10 del modelo SigLIP2 adaptado al kurdo por el autor kurdvision1. Se trata de un modelo vision-lenguaje basado en la arquitectura SigLIP2 de Google, en su variante base con patch size de 16 y resolucion de 224 pixeles, exportado a formato ONNX. El repositorio corresponde a un candidato de destilacion entrenado en Kaggle con dos GPU T4 y todavia no ha superado la evaluacion offline de su predecesor, V9 Pro.

El modelo parte como warm-start del checkpoint V9 y se entrena mediante el script `train_siglip2_ku.py` con la version de pipeline v10. Su proposito es la alineacion imagen-texto en kurdo, presumiblemente para tareas de recuperacion multimodal, clasificacion zero-shot o captioning en ese idioma, aunque la model card no detalla las tareas concretas ni los datos de entrenamiento empleados.

La relevancia de este repositorio es limitada en su estado actual: se trata de un candidato en staging que no reemplaza a la version en produccion (V9 Pro) hasta que supere las metricas de evaluacion. No se han publicado resultados de benchmarks, tamanos de dataset ni detalles de la composicion del entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 (vision-lenguaje, transformer con atencion sigmoide), variante base patch16-224 |
| Parametros totales | no disponible (la familia SigLIP2 base ronda los 200M, pero no se confirma en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportado a ONNX, sin detallar precisiones) |
| Idiomas soportados | kurdo (etiqueta `kurdish`); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en SigLIP2, la evolucion de SigLIP que sustituye la perdida softmax de CLIP por una perdida sigmoide por pares, lo que permite entrenar con batches mas grandes y mejora la calidad de los embeddings imagen-texto. La variante base con patch size 16 y resolucion 224 es la configuracion ligera de la familia, adecuada para inferencia en hardware modesto.

Segun la model card, el entrenamiento se realiza mediante destilacion en Kaggle con dos GPU T4, usando el script `scripts/train_siglip2_ku.py` con `--pipeline-version v10`. El modelo parte como warm-start del checkpoint V9 (`checkpoints/v9_latest`). No se especifica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de alineacion vision-lenguaje). Las salidas candidatas se almacenan en `candidates/v10/` y `checkpoints/v10_latest/` hasta que la evaluacion offline supere a V9 Pro.

## Capacidades

- Alineacion imagen-texto en kurdo: generacion de embeddings conjuntos para recuperacion y similitud multimodal.
- Clasificacion zero-shot de imagenes mediante prompts textuales en kurdo (presumible, no confirmado en la model card).
- Recuperacion imagen-texto y texto-imagen (image-text retrieval).
- Exportacion a ONNX para despliegue en entornos de inferencia sin dependencia de PyTorch.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo de instrucciones).
- Capacidades multilingues: solo se declara kurdo; el resto no disponible.
- Capacidades especiales (thinking mode, vision, audio): vision si (modelo vision-lenguaje); audio y thinking mode no disponibles.

## Casos de uso

- Busqueda multimodal en kurdo: indexar un corpus de imagenes con embeddings SigLIP2 y permitir consultas en lenguaje natural en kurdo, aprovechando la alineacion especifica al idioma que el autor ha entrenado.
- Moderacion de contenido visual con etiquetas en kurdo: clasificacion zero-shot de imagenes usando descripciones textuales en kurdo, util para plataformas que operan en esa lengua.
- Organizacion automatica de archivos fotograficos: agrupacion por similitud semantica mediante embeddings, con etiquetado en kurdo para usuarios de esa comunidad.
- Accesibilidad: generacion de descripciones alternativas (alt text) para imagenes en kurdo, integrado en CMS o aplicaciones web.
- Investigacion linguistica computacional: evaluacion de la calidad de la alineacion imagen-texto en kurdo, comparando V10 con V9 Pro para estudiar el efecto del pipeline de destilacion.
- Prototipado en entornos sin GPU: al estar exportado a ONNX, puede desplegarse en CPUs o GPUs de gama baja con ONNX Runtime, adecuado para demos y validacion temprana.
- Filtrado de datasets multimodales: uso de los embeddings para detectar pares imagen-texto mal alineados en corpus kurdos antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el candidato V10 permanece en staging hasta que la evaluacion offline supere a V9 Pro, pero no se aportan metricas numericas (Recall@K, mAP, etc.) ni el conjunto de evaluacion utilizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un SigLIP2 base patch16-224 en FP16 se puede estimar en torno a 1-2 GB, pero es una estimacion de la familia, no un dato confirmado para este checkpoint.
- GPU recomendadas: el entrenamiento se realizo en Kaggle T4x2 (16 GB por GPU). Para inferencia, cualquier GPU con al menos 4 GB de VRAM es suficiente en la mayoria de configuraciones de la familia base.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en GPUs integradas via ONNX Runtime con CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), posible conversion a otros runtimes; vLLM y llama.cpp no aplican a este tipo de modelo vision-lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KurdVision SigLIP2 Base V10 (este) | no disponible | no disponible | Apache 2.0 | ONNX | Candidato en staging, especializado en kurdo |
| SigLIP2 base patch16-224 (Google) | ~200M (familia) | no disponible | Apache 2.0 | safetensors, ONNX | Modelo original multilingue, sin ajuste especifico al kurdo |
| SigLIP base patch16-224 | ~200M (familia) | no disponible | Apache 2.0 | safetensors | Predecesor arquitectonico, perdida softmax en lugar de sigmoide |
| KurdVision SigLIP2 Base V9 Pro | no disponible | no disponible | Apache 2.0 | ONNX | Version en produccion del mismo autor, referencia a batir por V10 |

## Limitaciones y advertencias

- Repositorio de staging: el modelo no ha superado la evaluacion offline frente a V9 Pro y no debe considerarse listo para produccion.
- Ausencia de benchmarks: no hay metricas publicadas que permitan validar la calidad del ajuste al kurdo.
- Datos de entrenamiento no documentados: se desconoce el volumen, la procedencia y la licencia del corpus utilizado, lo que dificulta evaluar sesgos y cobertura dialectal.
- Riesgo de sesgos: al ser un ajuste sobre SigLIP2 con datos no especificados, puede heredar sesgos de genero, etnia o representacion cultural del corpus original y del dataset kurdo empleado.
- Alucinacion: en tareas de clasificacion zero-shot o captioning, el modelo puede asignar etiquetas incorrectas con alta confianza; no es un modelo generativo de texto libre.
- Cobertura limitada de idiomas: solo se declara kurdo; el rendimiento en otras lenguas no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre los datos de entrenamiento.
- Formato ONNX sin precisiones documentadas: conviene verificar el tipo de dato (FP32, FP16, INT8) antes de desplegar, ya que afecta a la latencia y a la fidelidad de los embeddings.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kurdvision1/siglip2-base-patch16-224-ku-ONNX-V10
- Version en produccion (V9 Pro): https://huggingface.co/kurdvision1/siglip2-base-patch16-224-ku-ONNX-V9
- Paper de SigLIP2: no disponible en la informacion proporcionada
- Repositorio de codigo del autor: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
