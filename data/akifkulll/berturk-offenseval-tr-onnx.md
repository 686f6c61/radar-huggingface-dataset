# akifkulll/berturk-offenseval-tr-onnx

## Resumen

berturk-offenseval-tr-onnx es un clasificador binario de lenguaje ofensivo en turco, exportado a ONNX en dos precisiones (FP32 e INT8) por el desarrollador akifkulll. Se trata de un fine-tuning de BERTurk (`dbmdz/bert-base-turkish-cased`) sobre el corpus OffensEval-TR 2020, orientado a moderación de contenido en tiempo real sobre servidores sin GPU. El modelo etiqueta cada mensaje como NOT (limpio) u OFF (ofensivo) y está pensado como filtro de primera pasada en chats y comentarios.

La relevancia práctica del artefacto está en su empaquetado: la versión INT8 ocupa 106,8 MB frente a los 423,0 MB de FP32, con una pérdida de solo 0,0014 puntos de macro-F1 y una latencia media de 10,09 ms por mensaje en CPU de portátil (Intel Core i5-12500H, ONNX Runtime, sin GPU). Esto lo hace desplegable en infraestructura modesta, algo poco habitual en clasificadores de toxicidad que suelen asumir acelerador.

El modelo es un transformer encoder de tipo BERT base, con 128 tokens de longitud máxima de entrada, vocabulario WordPiece turco y licencia CC-BY-4.0. No es un modelo generativo ni un LLM: es un clasificador de dos clases con umbral de decisión calibrado a 0,35 sobre P(ofensivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTurk, `dbmdz/bert-base-turkish-cased`) con cabeza de clasificación |
| Parametros totales | no disponible (BERT base turco, del orden de 110 M; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncación en preprocesado) |
| Tipos de cuantizacion | FP32 y INT8 (cuantización dinámica de ONNX Runtime, pesos QInt8, activaciones cuantizadas en vuelo) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp32.onnx`) + tokenizer WordPiece en JSON |

## Arquitectura y entrenamiento

El modelo base es BERTurk en variante cased, un encoder transformer BERT base entrenado sobre corpus turcos. Sobre él se añadió una cabeza de clasificación de dos clases y se hizo fine-tuning sobre OffensEval-TR 2020 con AdamW, learning rate 2e-5, batch 32, 3 épocas y precisión bf16 en una A100 de Colab. Se conservó la época con mejor macro-F1 de validación (época 2, 0,831). El checkpoint PyTorch resultante es `akifkulll/berturk-offenseval-tr`.

La exportación a ONNX se realizó con el exportador basado en `torch.export` de PyTorch, verificando que las probabilidades ONNX y PyTorch coinciden hasta tres decimales. La cuantización es dinámica de ONNX Runtime: los pesos se almacenan como enteros de 8 bits y las activaciones se cuantizan en tiempo de ejecución, sin datos de calibración ni reentrenamiento. El texto de entrenamiento se normalizó ligeramente: menciones sustituidas por `@user`, enlaces eliminados, letras repetidas tres o más veces colapsadas (`amkkkk` → `amk`) y leetspeak corregido (`s1kt1r` → `siktir`). El repositorio incluye `thresholds.json` con el umbral 0,35 elegido en validación para maximizar macro-F1.

## Capacidades

- Clasificación binaria de texto en turco: NOT (limpio) frente a OFF (ofensivo).
- Salida de logits `[batch, 2]`; el índice 0 corresponde a NOT y el 1 a OFF, con probabilidad derivable por softmax.
- Entrada con batch y longitud de secuencia dinámicos (`input_ids`, `attention_mask`, `token_type_ids` en int64).
- Inferencia solo en CPU mediante ONNX Runtime, con latencia de decenas de milisegundos por mensaje.
- Umbral de decisión configurable externamente (0,35 por defecto, calibrado en validación).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No es multilingüe: únicamente turco.
- No procesa contexto conversacional: clasifica mensajes individuales de forma aislada.

## Casos de uso

- Moderación de chat en tiempo real: el modelo clasifica cada mensaje entrante en unos 10 ms en CPU, lo que permite integrarlo en el bucle de recepción de un chat sin añadir latencia perceptible y enmascarar o marcar mensajes ofensivos antes de mostrarlos.
- Filtro de primera pasada en comentarios de plataformas turcas: dado su bajo coste computacional, puede aplicarse a todo el volumen de comentarios y derivar solo los casos con P(ofensivo) por encima del umbral a revisión humana, reduciendo la carga de moderadores.
- Enrutado a colas de revisión humana: usando el umbral 0,35 y la probabilidad continua, se pueden definir bandas (claro, dudoso, limpio) para priorizar la revisión manual de los mensajes ambiguos.
- Despliegue en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU y ocupar 106,8 MB en INT8, encaja en contenedores pequeños o instancias de bajo coste, sin necesidad de aceleradores.
- Preprocesado de datasets turcos para investigación: sirve para etiquetar automáticamente grandes volúmenes de texto turco con una etiqueta de ofensividad y filtrar corpus antes de otros análisis.
- Detección temprana en foros y comunidades de videojuegos: aunque entrenado con tuits, puede usarse como señal inicial en comunidades turcas, aplicando la normalización de texto del autor (`for_bert` en `src/normalize.py`) para reducir falsos negativos con jerga y leetspeak.
- Componente de un pipeline de seguridad de contenido más amplio: combinado con un clasificador de tópicos o un modelo generativo, actúa como guardarraíl barato que descarta mensajes claramente limpios antes de etapas más caras.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test oficial de OffensEval-TR 2020 (3.528 tuits, 20,3 % ofensivos), umbral 0,35. No verificados de forma independiente.

| Metrica | INT8 | FP32 |
|---|---:|---:|
| Macro-F1 | 0,8102 | 0,8116 |
| Accuracy | 0,8784 | 0,8781 |
| Precision OFF | 0,7059 | 0,6997 |
| Recall OFF | 0,6872 | 0,6997 |
| F1 OFF | 0,6964 | 0,6997 |
| Tamano del fichero | 106,8 MB | 423,0 MB |
| Latencia media / p95 en CPU (batch 1) | 10,09 / 18,08 ms | 19,13 / 34,75 ms |

Comparativas del propio autor en el mismo test y CPU: una línea base TF-IDF + regresión logística alcanza 0,7715 de macro-F1 en 1,44 ms, y un léxico artesanal con distancia de edición 0,6669 en 3,67 ms. Las latencias se midieron en un Intel Core i5-12500H (Windows 11, ONNX Runtime, sin GPU), con preprocesado incluido, media sobre los 3.528 mensajes de test tras 20 ejecuciones de calentamiento.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU. En GPU, el consumo sería mínimo (menos de 1 GB en FP32), pero no es el escenario previsto.
- CPU: funciona en procesadores de portátil convencionales; el autor reporta 10,09 ms de media y 18,08 ms de p95 en un Intel Core i5-12500H.
- GPU recomendadas: no disponibles ni necesarias; cualquier GPU con soporte de ONNX Runtime podría ejecutarlo, pero no aporta ventaja frente a CPU para este tamaño.
- Cabe en cualquier equipo consumer: 106,8 MB en INT8 y 423,0 MB en FP32, sin requisitos de memoria relevantes.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), con el tokenizer de Hugging Face (`transformers.AutoTokenizer`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tarea.
- Throughput estimado: aproximadamente 99 mensajes por segundo en INT8 en el hardware de referencia (a partir de la latencia media de 10,09 ms), sin paralelización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (OffensEval-TR 2020) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berturk-offenseval-tr-onnx (INT8) | no disponible (BERT base turco) | 128 tokens | 0,8102 | CC-BY-4.0 | Hugging Face, ONNX |
| berturk-offenseval-tr (PyTorch, FP32) | no disponible (BERT base turco) | 128 tokens | 0,8116 | no disponible en la informacion proporcionada | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica | no aplica | 0,7715 | no disponible | Código del proyecto |
| Léxico artesanal con distancia de edición (línea base del autor) | no aplica | no aplica | 0,6669 | no disponible | Código del proyecto |

No se dispone de datos de otros clasificadores turcos de lenguaje ofensivo en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Entrenado sobre tuits, no sobre chat de videojuegos ni conversaciones; la jerga y los temas pueden diferir y degradar el rendimiento en dominios distintos.
- Clasifica mensajes aislados: no ve el contexto de la conversación, por lo que puede pasar por alto insultos que dependen del hilo y marcar como ofensivas bromas inocentes.
- Ruido en las etiquetas: el propio autor señala inconsistencias en las etiquetas gold del dataset, de modo que algunas "falsas alarmas" del test podrían ser en realidad aciertos.
- Errores típicos documentados: cadenas de teclado que empiezan como un insulto (`aqsdf`) y mensajes burlones.
- Sensible a la normalización del texto: para reproducir las métricas reportadas sobre texto ruidoso hay que aplicar el mismo preprocesado (`for_bert`), incluyendo la sustitución de menciones, la eliminación de enlaces, el colapso de letras repetidas y la corrección de leetspeak.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar las condiciones de atribución en el producto final.
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente (`verified: false`).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de validación por terceros.
- Solo turco; no debe usarse con otros idiomas sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akifkulll/berturk-offenseval-tr-onnx
- Checkpoint base PyTorch: https://huggingface.co/akifkulll/berturk-offenseval-tr
- Repositorio del proyecto (código, app, benchmark): https://github.com/akifkulll/LLM_Homework
- Script de normalización: https://github.com/akifkulll/LLM_Homework/blob/main/src/normalize.py
- Resultados de evaluación: https://github.com/akifkulll/LLM_Homework/blob/main/results/results.json
- Vídeo de demostración (2 minutos): https://drive.google.com/file/d/1EwK2Mm5Jr0UVTSTYXPAr6FbwNsmDo5yj/view
- Dataset OffensEval-TR 2020: https://huggingface.co/datasets/coltekin/offenseval2020_tr
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-cased
