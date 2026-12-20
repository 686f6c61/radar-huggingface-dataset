# Hooshaai/svd-linear-attention-distilbert-agnews-full-soa-fused-attention

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-soa-fused-attention` es un clasificador de texto en inglés derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai bajo licencia MIT. Consiste en un DistilBERT de 6 capas Transformer, 12 cabezas de atención y dimensión oculta de 768, sobre el que se ha aplicado una técnica de compresión post-entrenamiento basada en factorización SVD de las proyecciones lineales de atención (Q, K, V, O).

El objetivo declarado es reducir la huella estructurada del modelo mediante truncamiento de subespacios (rango adaptativo) manteniendo la representación, con asignación simétrica √Σ de valores singulares para estabilidad numérica en FP16. El repositorio se etiqueta como validado (PASS) y se asocia al benchmark GLUE, aunque la model card no publica métricas finales numéricas.

Su relevancia es metodológica más que de rendimiento: documenta un pipeline de factorización SVD sobre atención en un transformer encoder pequeño, útil para experimentar con compresión post-entrenamiento en tareas de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, 12 cabezas, dimension oculta 768 |
| Parametros totales | 66.955.779 (modelo denso antes de factorizar); parametros despues de factorizar: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en FP32/FP16 segun el checkpoint `weights.pt`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La columna vertebral es DistilBERT (`distilbert-base-uncased`): 6 capas de transformer encoder, 12 cabezas de atención y 768 dimensiones ocultas, con 66.955.779 parametros en su version densa. Sobre esa base se aplica una etapa de factorizacion post-entrenamiento: las proyecciones lineales de atencion (Q, K, V y O) se descomponen mediante SVD y se truncan a un rango adaptativo, con una asignacion simetrica √Σ de los valores singulares para preservar la estabilidad numerica en FP16 sin perder rango de representacion.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset (solo se cita GLUE como dataset de referencia) ni si hubo ajuste fino supervisado, RLHF o DPO. Tampoco detalla el modulo de atencion lineal mas alla de la factorizacion de proyecciones. La validacion reportada es binaria (PASS) y el ratio de compresion declarado es 1.00x, lo que sugiere que el checkpoint publicado conserva la huella del modelo denso original.

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Clasificacion de secuencias con `AutoModelForSequenceClassification` de transformers.
- Inferencia compatible con Text Embeddings Inference (tag `text-embeddings-inference`).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de generacion, razonamiento multi-paso, codigo, matematicas, vision, audio, tool calling ni modo thinking.
- Soporte multilingue: no, solo ingles.

## Casos de uso

- Clasificacion de resenas o comentarios en ingles: el modelo puede etiquetar polaridad o categoria en pipelines de `text-classification` de transformers, aprovechando que DistilBERT base maneja hasta 512 tokens de contexto.
- Moderacion de contenido textual: uso como clasificador binario o multiclase de mensajes en ingles, con despliegue via Text Embeddings Inference para latencia baja en CPU.
- Enrutamiento de tickets de soporte: clasificacion de incidencias por categoria antes de asignarlas a un agente, integrable como paso previo en un pipeline de atencion al cliente.
- Filtrado de documentos en pipelines de datos: descarte o etiquetado de articulos en ingles durante la construccion de datasets, dado el bajo coste de inferencia de un encoder de 6 capas.
- Investigacion en compresion de modelos: uso como referencia reproducible para comparar tecnicas de factorizacion SVD de proyecciones de atencion frente al modelo denso original.
- Clasificacion de titulares o noticias (el nombre del repositorio referencia AG News): etiquetado tematico de textos cortos en ingles en tareas de analitica de medios.
- Evaluacion comparativa en GLUE: banco de pruebas para medir el impacto de la factorizacion en accuracy y F1 frente a `distilbert-base-uncased`.

## Benchmarks y rendimiento

La model card incluye una tabla con valores medidos marcados como "N/A" y solo proporciona referencias del baseline denso. No se han publicado resultados de benchmarks numericos del modelo factorizado en la informacion disponible.

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representacion preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1,00x | 1,00x | Reduccion estructurada de huella |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el baseline denso declara 420,0 MB de VRAM pico, por lo que el modelo factorizado deberia situarse en ese orden o por debajo.
- GPU recomendadas: no se especifican; por tamano (66,9 M de parametros en el denso) es viable en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, con margen amplio; tambien en CPU para lotes pequenos.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints de Hugging Face (`endpoints_compatible`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (marcados como N/A en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-soa-fused-attention | 66,9 M (denso de referencia); factorizado: no disponible | no disponible (base: 512) | MIT | Hugging Face, 3 descargas | Factorizacion SVD de atencion, metricas N/A |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base sin factorizar |
| bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Hugging Face | Encoder BERT estandar, mayor tamano |
| roberta-base | 125 M | 512 tokens | MIT | Hugging Face | Encoder alternativo, mayor tamano |

## Limitaciones y advertencias

- La model card no publica metricas numericas del modelo factorizado (accuracy, F1, parametros tras compresion, VRAM, throughput): no hay evidencia cuantitativa del impacto de la factorizacion.
- El ratio de compresion declarado es 1,00x, por lo que no se demuestra una reduccion efectiva de la huella frente al modelo denso.
- Solo soporta ingles; no es adecuado para tareas multilingues.
- Riesgo de alucinacion no aplica directamente por ser un clasificador, pero si el riesgo de clasificaciones erroneas sin calibracion documentada.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al derivar de `distilbert-base-uncased` hereda los sesgos del corpus de entrenamiento original.
- El checkpoint se distribuye como `weights.pt` (state dict de PyTorch), no como safetensors, lo que requiere `torch.load` y atencion a la carga de pesos no confiables.
- El repositorio tiene 0,0 GB de tamano declarado y 3 descargas, lo que sugiere que los pesos pueden no estar completos o no ser verificables; conviene comprobar la integridad antes de uso en produccion.
- La cita asociada es un preprint de 2026 sin DOI ni enlace verificable en la informacion proporcionada.
- Uso comercial permitido por licencia MIT, pero sin garantias de rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-soa-fused-attention
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
