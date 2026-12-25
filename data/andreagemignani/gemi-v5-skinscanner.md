# AndreaGemignani/GEMI-V5-SkinScanner

## Resumen

GEMI-V5-SkinScanner es un modelo de clasificacion de imagenes dermatologicas publicado por AndreaGemignani en Hugging Face el 22 de diciembre de 2026. Esta orientado a la investigacion en dermatologia y dermoscopia, con etiquetas especificas para clasificacion de lesiones cutaneas y melanoma. Se trata de un modelo de vision construido sobre dos backbones conocidos: google/medsiglip-448 y facebook/convnextv2-base-22k-384, e incorpora una referencia a la ley de Beer-Lambert, probablemente para modelar la absorcion optica de la piel.

Es relevante porque combina un encoder medico especializado en imagenes (MedSigLIP) con un ConvNeXtV2 base de alta resolucion (384 px), lo que sugiere un enfoque de fusion de caracteristicas visuales para deteccion temprana de melanoma y clasificacion de lesiones. El repo ocupa 0.8 GB y su acceso esta restringido mediante gating en Hugging Face, lo que exige aceptar condiciones antes de la descarga.

El modelo se distribuye con pipeline image-classification bajo la libreria transformers, con una licencia declarada hai-def-and-apache-2.0 (licencia compuesta con condiciones de uso medico), y no se han publicado datos de benchmarks ni de idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer hibrido basado en MedSigLIP-448 y ConvNeXtV2-Base-22k-384 (fusion de backbones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 448x448 segun MedSigLIP) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hai-def-and-apache-2.0 (acceso restringido / gated) |
| Formato de pesos | no disponible (repo transformers, probablemente safetensors; tamano del repo 0.8 GB) |

## Arquitectura y entrenamiento

La arquitectura combina dos backbones de vision: google/medsiglip-448, un modelo SigLIP entrenado sobre datos medicos con entrada a 448x448 pixeles, y facebook/convnextv2-base-22k-384, un ConvNeXtV2 preentrenado con el metodo FCMAE sobre ImageNet-22k a resolucion 384. El tag beer-lambert sugiere la incorporacion de un modulo fisico basado en la ley de absorcion de Beer-Lambert, tipico en modelos de analisis optico de tejidos para estimar concentraciones de melanina y hemoglobina a partir de la reflectancia de la piel.

No se dispone de informacion sobre los datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO), ni sobre el procedimiento de fusion de los dos backbones (merge de modelos, concatenacion de embeddings o adaptador), ni sobre el proceso de validacion clinica. El tag base_model:merge indica que el modelo se ha creado fusionando los dos modelos base mencionados.

## Capacidades

- Clasificacion de imagenes dermatologicas y dermoscopicas.
- Deteccion y clasificacion de melanoma y otras lesiones cutaneas.
- Pipeline image-classification integrado en transformers.
- Modelo orientado a investigacion (tag research).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de analisis optico basado en Beer-Lambert (segun tag).
- No dispone de capacidades de generacion de texto, tool calling, agentes ni procesamiento de lenguaje en la informacion disponible.
- Capacidades multilingues: no aplica / no disponible.

## Casos de uso

- Investigacion en dermatologia computacional: uso como clasificador de referencia para comparar metodos de deteccion de melanoma sobre datasets dermoscopicos.
- Triaje preliminar de lesiones cutaneas en entornos de investigacion clinica: clasificacion automatica de imagenes para priorizar revision por dermatologos.
- Analisis de imagenes dermoscopicas en pipelines de preprocesado: integracion en flujos que requieren etiquetado automatico masivo de imagenes de piel.
- Estudio de modelos multimodales medicos: comparacion de la fusion MedSigLIP + ConvNeXtV2 frente a encoders individuales en tareas de clasificacion dermatologica.
- Validacion de tecnicas de modelado fisico (Beer-Lambert) en vision medica: evaluacion de la hipotesis de que la incorporacion de restricciones opticas mejora la generalizacion en imagenes de piel.
- Prototipado de sistemas de ayuda al diagnostico (CAD) en investigacion: base para desarrollar demos academicas de clasificacion de lesiones.
- Generacion de datasets etiquetados para entrenamiento posterior: uso del modelo como anotador debil en conjuntos de imagenes no etiquetadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repo de 0.8 GB en pesos; con dos backbones base (MedSigLIP-448 y ConvNeXtV2-Base) el consumo en FP32 puede rondar los 2-3 GB de VRAM, aunque no se proporciona el numero exacto de parametros.
- Entrada de imagen a 448x448 y 384x384, lo que aumenta el coste computacional frente a resoluciones de 224.
- GPU consumer: cabe previsiblemente en RTX 3090, RTX 4090, RTX 4080 y gamas con 8 GB o mas, en funcion del formato de pesos y el batch.
- GPU recomendadas para produccion e investigacion: A100, H100, L40S, segun throughput requerido.
- Opciones de despliegue: transformers (pipeline image-classification), Hugging Face Inference Endpoints (tag endpoints_compatible); compatibilidad con vLLM, llama.cpp u Ollama no disponible al tratarse de un modelo de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GEMI-V5-SkinScanner | Clasificacion dermatologica (MedSigLIP + ConvNeXtV2) | no disponible | 448 / 384 | hai-def-and-apache-2.0 | Gated en Hugging Face |
| google/medsiglip-448 | Vision-lenguaje medico (SigLIP) | no disponible en la informacion | 448 | no disponible | Publico en Hugging Face |
| facebook/convnextv2-base-22k-384 | Clasificador de imagen generalista | ~89M (ConvNeXtV2-Base) | 384 | CC-BY-NC 4.0 (segun conocimiento general; verificar) | Publico en Hugging Face |

Nota: no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no debe utilizarse como herramienta de diagnostico clinico sin validacion regulatoria.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Licencia compuesta hai-def-and-apache-2.0 con condiciones de uso medico; revisar restricciones de uso comercial antes de integrarlo en productos.
- No se han publicado benchmarks, datasets de entrenamiento ni validacion externa, por lo que el rendimiento real es desconocido.
- Riesgo de sesgo por la procedencia de los datos dermatologicos (tipos de piel, fototipos de Fitzpatrick) no documentada.
- Riesgo de alucinacion o falsos negativos en la deteccion de melanoma: un error de clasificacion puede tener consecuencias clinicas graves.
- No se especifican idiomas ni soporte multilingue.
- El comportamiento fisico Beer-Lambert no esta documentado en detalle; su aporte real al rendimiento es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/AndreaGemignani/GEMI-V5-SkinScanner
- Modelo base MedSigLIP: https://huggingface.co/google/medsiglip-448
- Modelo base ConvNeXtV2: https://huggingface.co/facebook/convnextv2-base-22k-384
