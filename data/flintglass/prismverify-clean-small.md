# flintglass/PrismVerify-Clean-Small

## Resumen

PrismVerify-Clean-Small es un clasificador de texto encoder-only desarrollado por Flintglass Labs, afinado a partir de `jhu-clsp/mmBERT-small`, un modelo multilingüe de la familia ModernBERT con 140,6 millones de parámetros. Su función es verificar la fidelidad (groundedness) de afirmaciones generadas por sistemas RAG frente a un contexto de referencia, clasificando cada par afirmación-contexto en tres categorías: `FAITHFUL`, `CONTRADICTION` o `UNSUPPORTED`. Resuelve un problema concreto en pipelines de generación aumentada por recuperación: detectar alucinaciones y afirmaciones no respaldadas por las fuentes recuperadas antes de devolver la respuesta al usuario.

El modelo se entrena exclusivamente con corpus sintéticos contrafactuales bajo licencia Apache-2.0 (PrismVerify-Clean-Corpus y PrismVerify-Hard-Corpus), sin contaminación de conjuntos como RAGTruth, HaluEval o DocNLI. Esto permite una licencia permisiva limpia y un uso comercial sin restricciones, algo poco habitual en herramientas de detección de alucinaciones.

Su relevancia actual radica en la combinación de tres factores: contexto de 8K tokens, soporte declarado de más de 1.800 idiomas (heredado del tokenizador de mmBERT) y una exportación ONNX INT8 de 534,3 MB con latencia de 52,7 ms en CPU para batch de 2. Esto lo posiciona como una capa de triaje ultrarrápida en CPU, previa a verificadores generativos más costosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT, base `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.642.691 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (declarado en model card; uso recomendado con `max_length=2048` en el ejemplo) |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 (per-channel QUInt8) |
| Idiomas soportados | en, multilingual (más de 1.800 idiomas según model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de la familia ModernBERT, concretamente el checkpoint pequeño multilingüe `jhu-clsp/mmBERT-small` (140,6 M de parámetros), adaptado como clasificador de secuencias con tres etiquetas de salida. La tarea se formula como clasificación de pares (afirmación, contexto) con truncación únicamente en el segundo segmento, lo que preserva íntegra la afirmación a verificar.

El entrenamiento se realizó sobre dos corpus sintéticos propios: `PrismVerify-Clean-Corpus/train` (4.000 pares contrafactuales, 8.000 filas) y `PrismVerify-Hard-Corpus/train` (2.536 pares, 5.072 filas). La función de pérdida combina entropía cruzada de tres clases con una pérdida de margen de ranking por pares contrafactuales, lo que fuerza al modelo a separar la versión fiel de la versión manipulada de una misma afirmación. La selección de checkpoint se hizo estrictamente sobre el split de validación de PrismVerify-Clean (n = 800, pairwise 64,75%), con una única evaluación posterior sobre los splits de test intactos. No se documenta uso de RLHF ni DPO, al tratarse de un encoder de clasificación.

## Capacidades

- Clasificación de fidelidad en tres clases (`FAITHFUL`, `CONTRADICTION`, `UNSUPPORTED`) para pares afirmación-contexto.
- Detección de alucinaciones y afirmaciones no respaldadas en pipelines RAG.
- Verificación de groundedness con contexto de hasta 8K tokens.
- Soporte multilingüe declarado (más de 1.800 idiomas vía tokenizador mmBERT).
- Inferencia ultrarrápida en CPU mediante exportación ONNX INT8 (52,7 ms por batch de 2).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un generador.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Triaje de respuestas RAG en producción: cada respuesta generada por un LLM se empareja con el contexto recuperado y se clasifica en milisegundos; las marcadas como `CONTRADICTION` o `UNSUPPORTED` se derivan a un verificador generativo o se bloquean antes de mostrarse al usuario.
- Filtrado previo a verificación costosa: al ejecutarse en CPU con 52,7 ms por batch de 2, actúa como primera etapa que descarta el grueso de casos fáciles y reserva el verificador grande (por ejemplo, `PrismVerify-Clean-27B`) solo para los casos dudosos.
- Moderación de contenido factual en asistentes: comprobar que las afirmaciones de un chatbot sobre documentación interna están respaldadas por la base de conocimiento antes de publicarlas.
- Validación de resúmenes automáticos: verificar que cada frase de un resumen generado tiene soporte en el documento original, marcando las no sustentadas para revisión humana.
- Control de calidad en pipelines de anotación: preetiquetar pares afirmación-evidencia como fieles o contradictorios para acelerar la revisión manual en proyectos de datos.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de consumo con cuantización INT8, es adecuado para servicios edge o contenedores sin GPU dedicada.
- Verificación multilingüe en atención al cliente: comprobar que las respuestas automatizadas en distintos idiomas se ajustan a la documentación de producto recuperada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre splits de test intactos:

| Modelo | Clean pairwise | Clean F1 | Clean FPR | Clean 3-class | Clean FinQA pairwise | Hard pairwise | Hard F1 | Tamano ONNX INT8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **PrismVerify-Clean-Small** (mmBERT-small) | 60,00% | 76,28% | 13,20% | 77,70% | 41,63% | 77,30% | 88,21% | 534,3 MB |
| PrismVerify-Clean-Multilingual (mmBERT-base) | 70,60% | 82,43% | 8,40% | 83,10% | 51,67% | 83,49% | 91,21% | 1114,4 MB |
| PrismVerify-Clean-Large (ModernBERT-large) | 80,20% | 89,07% | 6,60% | 89,00% | 61,24% | 89,31% | 94,67% | 1320,6 MB |

El propio autor advierte que en verificación aritmética multistep (`financial_numerical_qa`) los clasificadores encoder-only tienen un techo inherente: 41,63% pairwise frente al 96,17% de `PrismVerify-Clean-35B-A3B` y el 95,69% de `PrismVerify-Clean-27B` en FinQA.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (140,6 M de parámetros); en torno a 0,6 GB en INT8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo e incluso en CPU exclusivamente.
- Opciones de despliegue: ONNX Runtime (recomendado para CPU), Transformers con PyTorch, y exportación a otros runtimes compatibles con ONNX.
- Latencia medida: 52,7 ms por batch de 2 en CPU con el modelo ONNX INT8; el FP32 presenta una diferencia máxima absoluta de 5,48e-06 frente a PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clean pairwise | Hard pairwise | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismVerify-Clean-Small | 140,6 M | 8K | 60,00% | 77,30% | Apache-2.0 | Hugging Face |
| PrismVerify-Clean-Multilingual | base (mmBERT-base) | 8K | 70,60% | 83,49% | Apache-2.0 | Hugging Face |
| PrismVerify-Clean-Large | large (ModernBERT-large) | 8K | 80,20% | 89,31% | Apache-2.0 | Hugging Face |

Las tres variantes comparten familia, licencia y metodología de entrenamiento; la elección depende del equilibrio entre latencia, tamaño y precisión. No se dispone de comparación con detectores de alucinación de terceros en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado en verificación aritmética o numérica multistep (41,63% pairwise en FinQA), por debajo de verificadores generativos.
- Entrenado exclusivamente con datos sintéticos; puede presentar sesgo de distribución frente a texto real de producción y generalizar peor en dominios alejados del pipeline generador.
- Falsos positivos del 13,20% en el split Clean, el más alto de la suite; puede marcar como no fieles afirmaciones correctas.
- No es un generador: no produce explicaciones ni razonamiento, solo etiquetas de clase y probabilidades.
- El soporte de más de 1.800 idiomas proviene del tokenizador base y no está validado con benchmarks por idioma en la información disponible.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene revisar la procedencia de los corpus sintéticos si se redistribuye el modelo.
- La model card no documenta evaluaciones de sesgo demográfico ni de robustez frente a ataques adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Clean-Small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Corpus de entrenamiento Clean: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Corpus de entrenamiento Hard: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Verificador generativo 35B-A3B: https://huggingface.co/flintglass/PrismVerify-Clean-35B-A3B
- Verificador generativo 27B: https://huggingface.co/flintglass/PrismVerify-Clean-27B
