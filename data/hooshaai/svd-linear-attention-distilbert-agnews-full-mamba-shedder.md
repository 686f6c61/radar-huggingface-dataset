# Hooshaai/svd-linear-attention-distilbert-agnews-full-mamba-shedder

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-mamba-shedder` es un checkpoint de DistilBERT publicado por Hooshaai (Hoosha AI Research Team) que aplica una etapa de compresion post-entrenamiento denominada "shedder" junto con una factorizacion por descomposicion en valores singulares (SVD) de las proyecciones de atencion (Q, K, V y O). El modelo base es `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas, 12 cabezas y dimension oculta de 768, con 66.955.779 parametros en su version densa.

La ficha declara la tarea `text-classification` y esta etiquetado para el dataset AG News (segun el identificador del repositorio), aunque los metadatos de la model card citan GLUE como dataset de referencia. El interes practico esta en la tecnica: comprimir un encoder pequeno mediante SVD con asignacion simetrica de valores singulares (raiz de Sigma) para mantener estabilidad numerica en FP16 sin perder rango de representacion.

No obstante, la model card presenta valores "N/A" en casi todas las metricas de rendimiento (accuracy, F1, parametros tras compresion, VRAM pico, throughput) y un ratio de compresion declarado de 1,00x, lo que indica que el artefacto esta en un estado de validacion preliminar y no ofrece evidencia cuantitativa de mejora o degradacion frente al baseline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimension oculta) con factorizacion SVD de proyecciones de atencion |
| Parametros totales | 66.955.779 (modelo denso base); parametros tras factorizacion: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base: 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atencion y dimension oculta de 768, destilado desde BERT-base. Sobre ese backbone se aplica un modulo denominado `shedder` que realiza compresion post-entrenamiento y factoriza las proyecciones Q, K, V y O mediante SVD, con asignacion simetrica de la raiz de Sigma para preservar la condicion numerica en FP16. La model card cita un rango de descomposicion "adaptive" frente a un rango completo de 768.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla el procedimiento de destilacion ni el algoritmo concreto de "shedder". La unica referencia bibliografica es una cita a un preprint de 2026 titulado "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", sin enlace verificable.

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Clasificacion de noticias, segun el identificador del repositorio (AG News).
- Representaciones de texto mediante el encoder DistilBERT subyacente.
- Inferencia en FP16 con estabilidad numerica declarada gracias a la asignacion simetrica de valores singulares.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Clasificacion de titulares y noticias en ingles: el modelo puede etiquetar articulos en las categorias tipicas de AG News (mundo, deportes, negocios, tecnologia) con un coste de inferencia bajo al tratarse de un encoder de 6 capas.
- Moderacion de contenido en plataformas en ingles: como clasificador de secuencias cortas, puede integrarse en un pipeline de filtrado previo a revision humana.
- Enrutamiento de tickets de soporte: clasificar mensajes entrantes por categoria antes de asignarlos a un equipo, aprovechando la latencia reducida de un modelo de 67M de parametros.
- Analisis de sentimiento en resenas o comentarios: fine-tuning adicional sobre el checkpoint factorizado para tareas de polaridad en ingles.
- Experimentacion en investigacion sobre compresion de modelos: el checkpoint sirve como punto de partida para reproducir y evaluar la tecnica de factorizacion SVD y el modulo "shedder" en encoders pequenos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 67M de parametros, cabe en CPU y en GPU consumer, lo que permite servir clasificacion en edge o en contenedores pequenos.
- Generacion de embeddings para busqueda semantica: usar las representaciones del encoder como base para recuperacion de documentos en ingles.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero todos los valores medidos estan marcados como "N/A". Los unicos datos numericos son los del baseline denso:

| Metrica | Valor medido | Baseline (denso) |
|---|---|---|
| Accuracy | N/A | ~82,00% |
| F1 | N/A | ~0,8190 |
| Rango SVD | adaptive | 768 (completo) |
| Ratio de compresion | 1,00x | 1,00x |
| Parametros (antes) | 66.955.779 | 66.955.779 |
| Parametros (despues) | N/A | 66.955.779 |
| VRAM pico | N/A MB | 420,0 MB |
| Throughput | N/A tok/s | Baseline |

No se han publicado resultados de benchmarks verificables en la informacion disponible. El estado "Verification: PASS" del badge no viene acompanado de cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el baseline denso declara 420,0 MB de VRAM pico en FP16.
- GPU recomendadas: no disponible; por tamano (67M de parametros), cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (carga via `AutoModelForSequenceClassification` y `hf_hub_download` de `weights.pt`); el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints gestionados, aunque no se documenta el procedimiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (marcados como "N/A tok/s" en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-mamba-shedder | 66.955.779 (denso base) | no disponible | MIT | Hugging Face |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110M | 512 tokens | Apache 2.0 | Hugging Face |
| roberta-base | 125M | 512 tokens | MIT | Hugging Face |

El checkpoint de Hooshaai comparte arquitectura y numero de parametros con `distilbert-base-uncased`, su modelo base, pero no publica metricas que permitan comparar rendimiento tras la factorizacion. Frente a `bert-base-uncased` y `roberta-base`, ofrece un tamano menor (67M frente a 110M y 125M) a costa de una arquitectura mas ligera; no hay datos de rendimiento comparativo disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Metricas no verificadas: accuracy, F1, parametros tras compresion, VRAM y throughput figuran como "N/A", por lo que no hay evidencia cuantitativa de que la factorizacion preserve el rendimiento del baseline.
- Ratio de compresion declarado de 1,00x: no se demuestra reduccion real de huella frente al modelo denso.
- Solo ingles: no se declara soporte multilingue.
- Contexto: no se especifica en la ficha; el limite tipico de DistilBERT es de 512 tokens, lo que restringe documentos largos.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se manifiesta como etiquetas erroneas en entradas fuera de dominio, no como texto generado.
- Sesgos: no se documentan sesgos conocidos; hereda los del corpus de preentrenamiento de DistilBERT (texto web en ingles).
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `distilbert-base-uncased` (Apache 2.0).
- Estado del artefacto: el repositorio tiene 1 descarga y 0 likes, con un tamano declarado de 0,0 GB, lo que sugiere que los pesos pueden no estar completos o que el artefacto es preliminar.
- La cita biblica referencia un preprint de 2026 sin enlace verificable; no se ha podido comprobar la existencia de la publicacion.
- No se documenta el procedimiento de carga completo: la model card descarga `weights.pt` como state dict, pero no indica como integrarlo en `AutoModelForSequenceClassification`.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-mamba-shedder
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
