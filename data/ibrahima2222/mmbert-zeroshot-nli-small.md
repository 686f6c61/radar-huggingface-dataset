# ibrahima2222/mmbert-zeroshot-nli-small

## Resumen

mmbert-zeroshot-nli-small es un modelo de clasificación zero-shot basado en inferencia de lenguaje natural (NLI) entrenado por el usuario ibrahima2222 a partir de jhu-clsp/mmBERT-small. Con 140,6 millones de parámetros y una ventana de contexto de 1.024 tokens (con RoPE nativo de 8.192), resuelve el problema de clasificar texto en etiquetas arbitrarias sin necesidad de entrenamiento especifico por tarea: dado un texto y un conjunto de categorias candidatas, devuelve la probabilidad de cada una como entailment, neutral o contradiction.

La relevancia inmediata del modelo reside en su combinacion de licencia Apache-2.0, soporte para 15 idiomas, exports verificados en ONNX FP32 y QUInt8, y compatibilidad directa con `transformers.js` y la pipeline `zero-shot-classification` de Hugging Face. Esto lo convierte en una opcion ligera para despliegues web o en el navegador sin GPU.

El modelo se ha entrenado conjuntamente con MNLI, XNLI (15 idiomas), ANLI (R1-R3 adversariales) y WANLI, sumando 381.865 pares de entrenamiento. Su hermano de mayor tamano, mmbert-zeroshot-nli-base (307,5M), mejora moderadamente el rendimiento medio pero el small prioriza latencia y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, RoPE) |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de contexto efectivo; RoPE nativo hasta 8.192 tokens |
| Tipos de cuantizacion | FP32, QUInt8 (ONNX); no disponible en GGUF |
| Idiomas soportados | Multilingue (15 idiomas: ar, bg, de, el, en, es, fr, hi, ru, sw, th, tr, ur, vi, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y QUInt8) |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT optimizado para eficiencia en secuencias moderadas y con embeddings posicionales rotatorios (RoPE) que le permiten escalar la longitud de contexto hasta 8.192 tokens. La cabeza de clasificacion se entrena como tarea triple de NLI (`0=entailment, 1=neutral, 2=contradiction`), lo que habilita la clasificacion zero-shot por agregacion de logits sobre las etiquetas candidatas.

El entrenamiento combina 381.865 pares de datos: MNLI (ingles, dominio general), XNLI en sus 15 idiomas, ANLI R1-R3 (ejemplos adversariales) y WANLI (raciocinio NLI). Todos los conjuntos de test se mantienen estrictamente fuera del entrenamiento. No se ha publicado informacion detallada sobre fases de RLHF/DPO ni sobre composicion ponderada del dataset; el codigo de reproduccion esta disponible en el repositorio github.com/ibusnowden/cookbook.

## Capacidades

- Clasificacion zero-shot de texto con etiquetas arbitrarias mediante la pipeline `zero-shot-classification`.
- Inferencia de lenguaje natural (entailment, neutral, contradiction) en 15 idiomas.
- Clasificacion multilingue sin necesidad de finetuning por idioma.
- Compatible con Hugging Face `transformers` y con `transformers.js` a traves de los exports ONNX.
- Exports ONNX FP32 y QUInt8 con acuerdo 100,00% frente a PyTorch.
- No incluye capacidades de generacion de texto, tool calling, vision, audio ni modo de razonamiento largo.
- No se menciona soporte explicito de agentes ni de multi-step reasoning.

## Casos de uso

- Clasificacion de tickets de soporte multilingues: el modelo puede asignar categorias arbitrarias ("facturacion", "incidencia tecnica", "baja") sin entrenamiento previo, gracias a la ventana de 1.024 tokens que cubre descripciones largas de incidencias.
- Moderacion de contenido por etiquetas configurables: clasificar comentarios en categorias personalizadas ("spam", "acoso", "promocion") en varios idiomas sin reentrenamiento.
- Enrutado de correo y formularios: decidir el departamento adecuado a partir de etiquetas definidas por el operador, con una latencia de 62-70 ms en CPU para secuencias de 128 tokens.
- Anotacion asistida de corpus multilingues: etiquetar grandes volumenes de texto en 15 idiomas como paso previo a modelos supervisados, aprovechando el bajo coste en CPU.
- Clasificacion de noticias o publicaciones por tematica en aplicaciones del navegador: los exports ONNX y la integracion con `transformers.js` permiten ejecucion local sin backend.
- Filtrado previo en pipelines de busqueda y RAG: descartar pasajes irrelevantes mediante etiquetas como "relevante" o "no relevante" antes de pasarlos a un LLM generativo.

## Benchmarks y rendimiento

| Benchmark (Accuracy) | small (141M) | base (307M) | mDeBERTa-v3-XNLI (279M) | XLM-R-Large-XNLI (560M) | DeBERTa-v3-ANLI (184M, EN) |
|---|---:|---:|---:|---:|---:|
| XNLI 15 idiomas, test oficial (6.000) | 0,7092 | 0,7618 | 0,8143 | 0,9910 | 0,6195 |
| MNLI Mismatched (3.000) | 0,8203 | 0,8317 | 0,8720 | 0,8713 | 0,9007 |
| ANLI R1+R2+R3 (3.200) | 0,4331 | 0,4238 | 0,3125 | 0,3275 | 0,5781 |
| WANLI (3.000) | 0,6693 | 0,6797 | 0,6043 | 0,6030 | 0,6453 |
| Media macro (4 benchmarks) | 0,6580 | 0,6742 | 0,6508 | 0,6982 | 0,6859 |

Precision por idioma en XNLI (test oficial): ar 0,6925; bg 0,7250; de 0,7325; el 0,7025; en 0,7900; es 0,7750; fr 0,7450; hi 0,6725; ru 0,6825; sw 0,6025; th 0,7000; tr 0,7175; ur 0,6475; vi 0,7350; zh 0,7175.

Artefactos ONNX:

| Artefacto | Tamano | Acuerdo vs PyTorch | Latencia CPU (128 tok, 4 hilos) |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 563,1 MB | 100,00% | 70,02 ms |
| `onnx/model_quantized.onnx` (QUInt8) | 268,4 MB | 100,00% | 62,18 ms |

## Requisitos de hardware

- Inferencia en CPU: latencias de 62-70 ms para 128 tokens con 4 hilos; viable en portatiles y contenedores sin GPU.
- VRAM estimada: menos de 1 GB en FP32 y aproximadamente 300 MB en QUInt8, por lo que cabe en cualquier GPU consumer, incluida una RTX 3060 o inferior.
- GPU recomendadas: innecesaria para produccion a baja escala; para alto throughput, cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, `transformers.js`, y teoricamente servidores compatibles con ONNX; vLLM y llama.cpp no aplican por su naturaleza de encoder de clasificacion.
- Latencia y throughput: 62-70 ms por 128 tokens en CPU segun la model card; throughput para lotes grandes no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | XNLI | MNLI MM | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| mmbert-zeroshot-nli-small | 140,6M | 1.024 tok (RoPE 8.192) | 0,7092 | 0,8203 | Apache-2.0 | Hugging Face, ONNX |
| mmbert-zeroshot-nli-base | 307,5M | no disponible | 0,7618 | 0,8317 | no disponible | Hugging Face |
| mDeBERTa-v3-XNLI | 278,8M | no disponible | 0,8143 | 0,8720 | no disponible | Hugging Face |
| XLM-R-Large-XNLI | 559,9M | no disponible | 0,9910 | 0,8713 | no disponible | Hugging Face |

## Limitaciones y advertencias

- En XNLI multilingue, el modelo queda por detras de mDeBERTa-v3-XNLI y muy lejos de XLM-R-Large-XNLI (0,7092 frente a 0,8143 y 0,9910), por lo que no es apto para tareas criticas en idiomas distintos del ingles sin evaluacion previa.
- El rendimiento en ANLI adversarial es bajo (0,4331), lo que implica vulnerabilidad frente a ejemplos disenados para enganar al modelo.
- El suajili es el idioma con peor precision (0,6025), seguido de urdu (0,6475) e hindi (0,6725).
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base jhu-clsp/mmBERT-small debe verificarse individualmente para confirmar compatibilidad completa.
- La clasificacion zero-shot depende de la eleccion de las etiquetas; etiquetas ambiguas o solapadas degradan la calidad de la prediccion.
- Las metricas publicadas corresponden a la model card; no se ha realizado una validacion independiente en este documento.
- El contexto de 1.024 tokens puede ser insuficiente para documentos largos; el RoPE nativo de 8.192 requiere evaluacion adicional para confirmar calidad en esa longitud.

## Enlaces

- Hugging Face: https://huggingface.co/ibrahima2222/mmbert-zeroshot-nli-small
- Repositorio de codigo: https://github.com/ibusnowden/cookbook
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Hermano base: https://huggingface.co/ibrahima2222/mmbert-zeroshot-nli-base
