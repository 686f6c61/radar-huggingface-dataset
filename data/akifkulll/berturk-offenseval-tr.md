# akifkulll/berturk-offenseval-tr

## Resumen

berturk-offenseval-tr es un clasificador binario de lenguaje ofensivo en turco, obtenido mediante fine-tuning de BERTurk (`dbmdz/bert-base-turkish-cased`) sobre el corpus OffensEval-TR 2020. Lo desarrolla Akif Kul como proyecto académico (SWE015 – Introduction to Large Language Models) y su propósito es servir como filtro de primera pasada en moderación de chat y comentarios en tiempo real. Distingue entre mensajes limpios (NOT) y ofensivos (OFF) con una única etiqueta por mensaje.

El modelo tiene 110.618.882 parámetros y una arquitectura transformer encoder de tipo BERT en variante cased (distingue mayúsculas y minúsculas), con un contexto máximo de 128 tokens por mensaje. Es un modelo pequeño: el repo pesa 0,4 GB y existe una versión ONNX INT8 de 106,8 MB pensada para despliegue en CPU. Su relevancia práctica está en que ofrece un clasificador turco específico, con umbral de decisión calibrado (0,35) para clases desbalanceadas, y un coste de inferencia muy bajo.

El rendimiento declarado por el autor es de 0,8116 de macro-F1 sobre el conjunto de test oficial de OffensEval-TR 2020 (3.528 tuits, 20,3 % ofensivos), frente a 0,7715 de una línea base TF-IDF + regresión logística y 0,6669 de un léxico artesanal. No es un modelo generativo ni un LLM: es un clasificador discriminativo de una sola etiqueta, sin capacidad de conversación, tool calling ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERTurk, variante cased) con cabeza de clasificación |
| Parametros totales | 110.618.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | ONNX INT8 disponible en `akifkulll/berturk-offenseval-tr-onnx`; pesos originales en FP32/bf16 |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo principal), ONNX (repo derivado) |

## Arquitectura y entrenamiento

Se parte de `dbmdz/bert-base-turkish-cased`, un encoder BERT de 12 capas y ~110 M de parámetros, al que se añade una cabeza de clasificación binaria. El ajuste fino se realizó sobre el fichero de entrenamiento de OffensEval-TR 2020, con 28.601 ejemplos de entrenamiento y 3.155 de validación, separados mediante un hash MD5 del identificador del tuit para evitar fuga de datos. Se usó AdamW con learning rate 2e-5, weight decay 0,01, scheduler lineal con 6 % de warm-up, batch de 32, longitud máxima de 128 tokens, precisión bf16 y 3 épocas sobre una NVIDIA A100 (Colab), con un tiempo total de unos 2,5 minutos. Se conservó el checkpoint de la época 2, que alcanzó 0,831 de macro-F1 en validación (época 1: 0,820; época 3: 0,831 con pérdida menor pero sin mejora de F1).

El texto de entrenamiento se normalizó ligeramente: menciones sustituidas por `@user`, enlaces eliminados, letras repetidas 3 o más veces colapsadas (`amkkkk` → `amk`) y leetspeak corregido (`s1kt1r` → `siktir`). Esa misma limpieza debe aplicarse en inferencia (función `for_bert` en `src/normalize.py` del repositorio). No se menciona uso de RLHF, DPO ni aumentación de datos; el desbalance de clases (≈20 % ofensivos) se aborda en inferencia mediante un umbral de decisión de 0,35 sobre P(OFF), elegido en validación para maximizar macro-F1.

## Capacidades

- Clasificación binaria de texto turco en dos etiquetas: `0 = NOT` (limpio) y `1 = OFF` (ofensivo).
- Detección de lenguaje ofensivo en mensajes cortos de redes sociales (tuiter).
- Salida de probabilidad por clase, lo que permite ajustar el umbral según la política de moderación (precisión frente a recall).
- Procesamiento de una única frase o mensaje por inferencia; no mantiene estado conversacional.
- Normalización de texto integrada en el pipeline de entrenamiento (menciones, enlaces, repeticiones, leetspeak).
- Inferencia rápida en CPU mediante la variante ONNX INT8 (~10 ms por mensaje según el autor).
- Integración con `transformers` mediante `pipeline("text-classification")` y compatibilidad con Text Embeddings Inference / endpoints.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Moderación de chat en tiempo real: el modelo clasifica cada mensaje entrante y, con el umbral de 0,35, marca los que superan P(OFF) para ocultarlos o enviarlos a revisión humana. Su latencia de ~10 ms en CPU permite procesar flujos de chat sin GPU.
- Filtro de primera pasada en comentarios de foros o redes: se aplica antes de un revisor humano para reducir el volumen de mensajes que requieren atención, dado su macro-F1 de 0,8116 sobre tuits.
- Enmascarado automático de mensajes ofensivos en comunidades turcas: el clasificador devuelve la probabilidad y la plataforma decide entre ocultar, difuminar o etiquetar el contenido.
- Priorización de colas de revisión: ordenar los mensajes por P(OFF) descendente para que los moderadores atiendan primero los casos más probables, ajustando el umbral según la capacidad del equipo.
- Señalización en pipelines de análisis de toxicidad: agregar las predicciones por usuario o canal para detectar patrones recurrentes, siempre con revisión humana antes de cualquier sanción.
- Despliegue en entornos sin GPU: la versión ONNX INT8 de 106,8 MB cabe en un portátil o en un contenedor pequeño, lo que permite moderación local o en el borde sin infraestructura dedicada.
- Evaluación comparativa de sistemas de moderación en turco: sirve como línea base reproducible (TF-IDF 0,7715, léxico 0,6669) para medir mejoras de modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente). Conjunto de test oficial de OffensEval-TR 2020: 3.528 tuits, 20,3 % ofensivos, umbral 0,35, evaluado con ONNX Runtime FP32.

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,8116 |
| Accuracy | 0,8781 |
| Precisión OFF | 0,6997 |
| Recall OFF | 0,6997 |
| F1 OFF | 0,6997 |

Comparación con líneas base del propio autor sobre el mismo test:

| Sistema | Macro-F1 |
|---|---|
| berturk-offenseval-tr (umbral 0,35) | 0,8116 |
| TF-IDF + regresión logística | 0,7715 |
| Léxico artesanal con distancia de edición | 0,6669 |

Evolución en validación durante el entrenamiento:

| Epoca | Perdida de entrenamiento | Macro-F1 validacion |
|---:|---:|---:|
| 1 | 0,336 | 0,820 |
| 2 | 0,210 | 0,831 (checkpoint conservado) |
| 3 | 0,134 | 0,831 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para el modelo completo (~110 M de parámetros); en la práctica cabe en cualquier GPU consumer, incluso integradas.
- GPU recomendadas: no requiere GPU. Funciona en CPU; para lotes grandes se puede usar cualquier GPU (RTX 3060, RTX 4090, A100) sin ser necesaria.
- Cabe en GPU consumer: sí, en todas (GTX 1650, RTX 3050, RTX 4090, etc.), con un consumo de memoria mínimo.
- Opciones de despliegue: `transformers` (pipeline de clasificación), ONNX Runtime (variante INT8), Text Embeddings Inference, endpoints compatibles de Hugging Face.
- Latencia y throughput: ~10 ms por mensaje en CPU de portátil con la versión ONNX INT8 según el autor; el entrenamiento completo requirió ~2,5 minutos en una A100. No se publican cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (OffensEval-TR 2020) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berturk-offenseval-tr | 110,6 M | 128 tokens | 0,8116 | CC-BY-4.0 | Hugging Face (repo principal y ONNX) |
| TF-IDF + regresión logística (línea base del autor) | no aplica | no aplica | 0,7715 | no disponible | Código en el repositorio del proyecto |
| Léxico artesanal con distancia de edición (línea base del autor) | no aplica | no aplica | 0,6669 | no disponible | Código en el repositorio del proyecto |
| BERTurk base (`dbmdz/bert-base-turkish-cased`) | ~110 M | 512 tokens | no disponible (sin fine-tuning para esta tarea) | no disponible en la información | Hugging Face |

No se dispone de comparación con otros clasificadores turcos de lenguaje ofensivo en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre tuits, no sobre chat de videojuegos ni otros dominios: la jerga y los temas pueden diferir y degradar el rendimiento.
- Procesa un mensaje aislado: no ve la conversación, por lo que puede perder insultos dependientes del contexto y marcar bromas como ofensivas.
- Ruido en las etiquetas: algunas anotaciones del corpus de origen son inconsistentes, lo que limita el techo de rendimiento.
- Errores típicos: cadenas de teclado que empiezan como un insulto (`aqsdf`) y mensajes burlones sin palabras ofensivas.
- El umbral de 0,35 está calibrado para macro-F1; para otras políticas (por ejemplo, maximizar precisión) hay que recalibrarlo.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se especifican restricciones adicionales, pero conviene revisar los términos de la licencia del corpus y del modelo base.
- No debe usarse como única base para decisiones sobre personas (baneos, sanciones) sin revisión humana.
- Es un clasificador binario: no distingue tipos o gravedad de ofensa, ni ofrece explicaciones.
- Solo turco; no soporta otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akifkulll/berturk-offenseval-tr
- Versión ONNX INT8: https://huggingface.co/akifkulll/berturk-offenseval-tr-onnx
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Repositorio del proyecto (código, app Gradio, benchmark): https://github.com/akifkulll/LLM_Homework
- Script de normalización: https://github.com/akifkulll/LLM_Homework/blob/main/src/normalize.py
- Resultados del proyecto: https://github.com/akifkulll/LLM_Homework/blob/main/results/results.json
- Vídeo de demostración (2 minutos): https://drive.google.com/file/d/1EwK2Mm5Jr0UVTSTYXPAr6FbwNsmDo5yj/view
- Dataset OffensEval-TR 2020: https://huggingface.co/datasets/coltekin/offenseval2020_tr
- Paper del corpus: Çağrı Çöltekin. 2020. *A Corpus of Turkish Offensive Language on Social Media.* LREC 2020.
