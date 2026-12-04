# igebrel/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto obtenido por fine-tuning completo de DistilBERT-base-uncased sobre un conjunto sintético de tickets de soporte al cliente de un servicio de bicicletas compartidas. Lo desarrolla Ibrahim F. Gebrel como proyecto educativo para la asignatura AIGC 5005 de Humber College, y su función es enrutar mensajes de usuarios hacia cuatro colas de servicio: facturación (billing), avería de bicicleta (bike_fault), estación (station) y cuenta (account).

El modelo parte de DistilBERT-base-uncased, un transformer encoder destilado de BERT-base con 66,96 millones de parámetros (seis capas, 768 dimensiones ocultas, 12 cabezas de atención) y una ventana de contexto de 512 tokens. Sobre esa base se añade una cabeza de clasificación de cuatro clases entrenada con 300 mensajes sintéticos, tres épocas, semilla 2027 y tasa de aprendizaje 5e-5.

Su relevancia es acotada y fundamentalmente metodológica: sirve como ejemplo reproducible de comparación entre líneas base (mayoría, TF-IDF y entrenamiento solo de la cabeza) y fine-tuning completo en un escenario de pocos datos. No es un modelo listo para producción en atención al cliente real, ya que el propio autor advierte que el rendimiento sobre tickets auténticos es desconocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT-base-uncased) con cabeza de clasificación de 4 clases |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de DistilBERT-base-uncased) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32; admite cuantización dinámica a int8 vía PyTorch, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas de salida | billing, bike_fault, station, account |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamano del repo | 0,3 GB |
| Descargas / likes | 31 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de seis capas con 768 dimensiones ocultas y 12 cabezas de atención, resultado de la destilación de BERT-base, al que se le superpone una capa densa de proyección a cuatro logits. No hay decodificador ni generación de texto: el modelo produce una distribución de probabilidad sobre las cuatro colas de servicio a partir del token de clasificación.

El entrenamiento se realizó mediante fine-tuning completo sobre 1.200 tickets sintéticos generados con el script tickets_data.py, divididos de forma estratificada 60/20/20 (720 de entrenamiento, 240 de validación, 240 de test). El experimento compara tres tamaños de entrenamiento (50, 100 y 300 ejemplos) y tres semillas (2026, 2027, 2028) frente a tres líneas base: clasificador mayoritario, TF-IDF con modelo lineal y entrenamiento solo de la cabeza. El modelo publicado corresponde a 300 mensajes de entrenamiento, tres épocas, semilla 2027 y learning rate 5e-5. Se reservaron además 40 mensajes para una evaluación final independiente. No se documenta uso de RLHF, DPO ni aumentación de datos.

## Capacidades

- Clasificación de texto en cuatro categorías cerradas: billing, bike_fault, station y account.
- Enrutamiento de tickets de soporte de un servicio de bicicletas compartidas.
- Salida de logits y probabilidades por clase, apta para umbrales de confianza y revisión humana.
- Funciona con mensajes cortos en inglés dentro del límite de 512 tokens.
- No soporta generación de texto, razonamiento multi-paso, matemáticas ni código.
- No soporta tool calling ni function calling.
- No soporta agentes ni planificación.
- No tiene capacidades multimodales (visión o audio).
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Enrutamiento automático de tickets en una mesa de ayuda de bicicletas compartidas: el modelo asigna cada mensaje entrante a una de las cuatro colas con una precisión del 88,33% en el conjunto de test sintético, lo que permite priorizar la asignación manual.
- Triaje previo a la revisión humana: al devolver probabilidades por clase, se puede fijar un umbral de confianza y derivar a un agente humano los casos dudosos, reduciendo el volumen de clasificación manual.
- Etiquetado asistido de históricos: usar el modelo para preetiquetar lotes de tickets antiguos y acelerar la construcción de un dataset real etiquetado por humanos.
- Filtrado por categoría en paneles de analítica: agregar los tickets por cola (billing, bike_fault, station, account) para medir la distribución de incidencias por periodo.
- Base para experimentos docentes de comparación de métodos: sirve como referencia reproducible frente a TF-IDF y entrenamiento solo de cabeza en escenarios de pocos datos.
- Prototipo de clasificador en un servicio HTTP ligero: con 67 millones de parámetros y pesos fp32 de unos 0,27 GB, se puede servir en CPU con latencia de decenas de milisegundos por petición.
- Detección de desviaciones en el soporte: comparar la distribución de predicciones con la asignación real de los agentes para detectar categorías mal definidas o mensajes ambiguos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre validación, test y un conjunto propio de 40 mensajes. La métrica es accuracy y macro F1.

| Dataset | Metodo | Accuracy | Macro F1 |
|---|---|---:|---:|
| validation | majority | 28,75% | 11,17% |
| validation | tfidf | 87,50% | 87,67% |
| validation | full (modelo publicado) | 91,25% | 91,59% |
| test | majority | 29,17% | 11,29% |
| test | tfidf | 83,75% | 83,67% |
| test | full (modelo publicado) | 88,33% | 88,53% |
| own_messages | majority | 25,00% | 10,00% |
| own_messages | tfidf | 82,50% | 82,43% |
| own_messages | full (modelo publicado) | 95,00% | 94,84% |

Comparación por tamaño de entrenamiento (accuracy media de validación sobre tres semillas):

| Tamano | majority | tfidf | head_only | full |
|---:|---:|---:|---:|---:|
| 50 | 28,75% | 67,08% | 55,83% | 74,86% |
| 100 | 28,75% | 77,64% | 69,44% | 84,44% |
| 300 | 28,75% | 86,53% | 75,42% | 90,69% |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB de pesos más activaciones; en la práctica cabe en menos de 1 GB.
- Cuantización a int8 dinámica reduce el peso a unos 0,07 GB, sin datos publicados de impacto en precisión.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona igualmente bien en CPU. No requiere A100 ni H100.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, GTX 1650 o incluso iGPU modernas.
- Opciones de despliegue: transformers con pipeline de text-classification, TorchServe, FastAPI con PyTorch, ONNX Runtime y TGI (soporte de modelos de clasificación limitado). llama.cpp y Ollama no aplican porque no hay pesos GGUF ni arquitectura generativa.
- Latencia y throughput: no publicados por el autor; en CPU es habitual un orden de magnitud de decenas de milisegundos por mensaje corto, y en GPU de pocos milisegundos, pero son estimaciones no verificadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Lakeshore Ticket Sorter (este) | 66,96 M | 512 | Clasificación de tickets en 4 clases | apache-2.0 | Hugging Face, 31 descargas |
| distilbert-base-uncased (base) | 66,96 M | 512 | Modelo base sin cabeza de clasificación | apache-2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 | Modelo base, fine-tuneable para clasificación | apache-2.0 | Hugging Face |
| TF-IDF + clasificador lineal (línea base del autor) | no aplica | no aplica | Clasificación de tickets | no aplica | Reproducible con scikit-learn |

El modelo supera a TF-IDF en validación (91,25% frente a 87,50%) y en el conjunto propio (95,00% frente a 82,50%), pero la ventaja en test es menor (88,33% frente a 83,75%). No hay comparación publicada con clasificadores basados en modelos encoder más grandes ni con LLM en modo zero-shot.

## Limitaciones y advertencias

- El conjunto de entrenamiento son mensajes inventados; las plantillas repetidas pueden inflar las métricas de evaluación.
- El rendimiento sobre tickets reales de clientes es desconocido según el propio autor.
- Los mensajes ambiguos pueden clasificarse incorrectamente entre categorías cercanas (por ejemplo, station frente a bike_fault).
- El conjunto de evaluación propio contiene solo 40 mensajes, por lo que la precisión del 95,00% tiene un intervalo de confianza amplio.
- El modelo solo entiende inglés y está limitado a 512 tokens; mensajes largos se truncan.
- Las cuatro clases son cerradas: no hay categoría de "otros" ni capacidad de rechazar entradas fuera de dominio.
- No debe sustituir la revisión humana; el autor lo plantea explícitamente como apoyo al triaje.
- Licencia apache-2.0 permite uso comercial, pero la calidad sobre datos reales no está validada, por lo que su uso en producción requiere evaluación propia.
- Riesgo de sesgo por el proceso de generación sintética: la distribución de temas y estilos del dataset no refleja necesariamente la de un servicio real.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí de falsos positivos con alta confianza en entradas ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igebrel/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
- Documentación de Transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
