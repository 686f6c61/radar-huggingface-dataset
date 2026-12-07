# MohamedSayed112/sst2-distilbert-LoRA

## Resumen

El modelo `MohamedSayed112/sst2-distilbert-LoRA` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre `distilbert/distilbert-base-uncased` para clasificación binaria de sentimiento (0 = negativo, 1 = positivo) en el subconjunto SST-2 del benchmark GLUE. Lo desarrolla el usuario MohamedSayed112 y se publica como un experimento de ajuste fino eficiente en parámetros, no como un modelo completo: el repositorio contiene únicamente los pesos del adaptador y su configuración, no los pesos del modelo base.

La relevancia práctica es doble. Por un lado, sirve como referencia reproducible de cómo aplicar LoRA a una tarea de clasificación de texto corto con un coste de entrenamiento mínimo: solo 887.042 parámetros entrenables (1,3075 % del total de 67.842.052). Por otro, permite comparar directamente contra el baseline de ajuste fino completo del mismo autor sobre la misma tarea y dataset, lo que lo convierte en una pieza útil para quien evalúe el compromiso entre rendimiento y eficiencia.

Arquitectura DistilBERT (transformer encoder de 6 capas, destilado de BERT-base), contexto de 512 tokens en el modelo base, aunque el adaptador se entrenó con longitud máxima de 128. El tokenizador es WordPiece sin distinción de mayúsculas y el modelo está orientado exclusivamente a inglés. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas) con adaptador LoRA |
| Parametros totales | 67.842.052 (modelo base + clasificador) |
| Parametros activos | 887.042 entrenables en el adaptador (1,3075 % del total) |
| Longitud de contexto | 512 tokens en el modelo base; 128 tokens de longitud máxima en entrenamiento del adaptador |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rank LoRA (`r`) | 16 |
| LoRA alpha | 16 |
| LoRA dropout | 0,1 |
| Modulos objetivo | `q_lin`, `v_lin` |
| Modulos guardados | `classifier` |
| Etiquetas | 2 (negativo, positivo) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DistilBERT, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. LoRA congela los pesos del modelo base e inyecta matrices de baja descomposición en las proyecciones de query y value (`q_lin`, `v_lin`) de la atención, con rango 16, alpha 16 y dropout 0,1. El clasificador de secuencia se guarda completo como módulo entrenable, de modo que la cabeza de clasificación se ajusta junto con el adaptador.

El entrenamiento se realizó sobre el split `train` de SST-2 (`nyu-mll/glue`), con 3 épocas, batch size 16, learning rate 2e-4, weight decay 0,01, longitud máxima de 128 tokens y semilla 42. La evaluación se hizo sobre el split `validation`, ya que GLUE no publica las etiquetas de test de SST-2. No se documenta uso de RLHF, DPO ni aumentación de datos; es un ajuste supervisado estándar con entropía cruzada sobre clasificación binaria.

## Capacidades

- Clasificación binaria de sentimiento en texto corto en inglés (positivo/negativo).
- Salida de logits y probabilidades por clase mediante softmax, apta para umbralización ajustable.
- Entrenamiento y despliegue eficientes en parámetros: el adaptador ocupa del orden de megabytes y se puede intercambiar sobre el mismo modelo base.
- Compatible con el ecosistema PEFT y Transformers (`PeftModel.from_pretrained`).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta generación de texto, código, matemáticas ni visión.
- No soporta agentes ni modos de razonamiento extendido (thinking mode).
- Capacidad multilingüe: no, entrenado y evaluado solo en inglés.

## Casos de uso

- Moderación de reseñas de producto: clasificar automáticamente comentarios de usuarios en positivos y negativos para priorizar la revisión humana de los negativos. El adaptador es ligero y permite procesar lotes grandes con coste mínimo.
- Análisis de opiniones en redes sociales: puntuar publicaciones cortas en inglés y agregar la señal por marca o campaña. La ventana de 128 tokens cubre la mayoría de tuits y comentarios.
- Filtrado previo en pipelines de datos: descartar o etiquetar reseñas negativas antes de pasarlas a un modelo mayor de análisis, reduciendo el coste computacional del sistema completo.
- Comparación académica de métodos PEFT: usar el adaptador como referencia reproducible frente al ajuste fino completo del mismo autor (accuracy 0,9197) para estudiar el compromiso rendimiento/eficiencia.
- Clasificación de encuestas de satisfacción: procesar respuestas abiertas breves en inglés y convertir la señal de sentimiento en una métrica numérica agregable.
- Prototipado rápido en entornos con pocos recursos: al requerir solo el adaptador y el modelo base DistilBERT, se puede desplegar en CPU o en GPU de gama baja para validar una idea de producto antes de invertir en un modelo mayor.
- Enseñanza de NLP: ejemplo didáctico de fine-tuning con LoRA sobre una tarea estándar de GLUE, con configuración de entrenamiento y métricas documentadas.

## Benchmarks y rendimiento

Evaluación sobre el split `validation` de SST-2 según la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9002 |
| Precision (clase positiva) | 0,8906 |
| Recall (clase positiva) | 0,9167 |
| Macro F1 | 0,9001 |

Matriz de confusión (validation):

| | Predicho negativo | Predicho positivo |
|---|---:|---:|
| Real negativo | 378 | 50 |
| Real positivo | 37 | 407 |

Comparación con el baseline de ajuste fino completo del mismo autor (`MohamedSayed112/sst2-distilbert-full-ft`): accuracy 0,9197 frente a 0,9002 del adaptador LoRA, una diferencia de aproximadamente 1,95 puntos porcentuales a favor del ajuste completo, con un coste de entrenamiento mucho mayor.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para el modelo base DistilBERT más el adaptador; el adaptador en sí ocupa del orden de megabytes.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona sin problema en T4, RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: Transformers + PEFT en Python, integración con pipelines de Hugging Face, exportación a ONNX o TorchScript para servir; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo (66 M de parámetros) se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 (validation) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sst2-distilbert-LoRA (este) | 67,8 M totales, 887 K entrenables | 128 en entrenamiento (512 base) | 0,9002 | apache-2.0 | Hugging Face, adaptador PEFT |
| sst2-distilbert-full-ft (mismo autor) | 67,8 M | 128 en entrenamiento (512 base) | 0,9197 | no disponible en la información | Hugging Face |
| DistilBERT-base-uncased sin ajustar | 66 M | 512 | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores LoRA comparables en la información proporcionada.

## Limitaciones y advertencias

- Contiene únicamente los pesos del adaptador; es obligatorio cargar primero `distilbert/distilbert-base-uncased` con `num_labels=2` para poder usarlo.
- Entrenado estrictamente con fragmentos de reseñas de cine en inglés; puede rendir peor en sarcasmo, ironía o texto de dominios muy distintos (legal, médico, técnico).
- Longitud máxima de 128 tokens en el entrenamiento: textos más largos se truncan y pueden perder información relevante para la clasificación.
- Solo inglés; no se ha validado en otros idiomas.
- Métricas reportadas sobre el split de validación, no sobre test, porque GLUE retiene las etiquetas de test; la comparación con la literatura debe hacerse con cautela.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas con alta confianza en entradas ambiguas o fuera de distribución.
- Sesgos: no se documenta análisis de sesgo; al entrenarse con reseñas de cine, puede reflejar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de GLUE/SST-2 para el caso de uso concreto.
- El repositorio tiene un tamaño de 0,0 GB y muy pocas descargas (64) y likes (1), lo que sugiere poca validación externa; no se recomienda como dependencia crítica en producción sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MohamedSayed112/sst2-distilbert-LoRA
- Baseline de ajuste fino completo del mismo autor: https://huggingface.co/MohamedSayed112/sst2-distilbert-full-ft
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE (subconjunto SST-2): https://huggingface.co/datasets/nyu-mll/glue
- Librería PEFT: https://github.com/huggingface/peft
