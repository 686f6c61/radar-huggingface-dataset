# heli2062/lakeshore-ticket-sorter

## Resumen

Lakeshore ticket sorter es un modelo de clasificación de texto obtenido mediante un ajuste fino completo (*full fine-tune*) de DistilBERT-base-uncased, publicado por el usuario heli2062 en Hugging Face. Su función concreta es sugerir una de cuatro colas de atención al cliente (facturación, avería de bicicleta, estación y cuenta) para mensajes cortos de soporte de la empresa ficticia Lakeshore Bike Share. No es un modelo generativo ni un asistente conversacional: es un clasificador de cuatro clases con una única etiqueta de salida por entrada.

El modelo parte de la arquitectura DistilBERT, una destilación de BERT-base con 6 capas de transformer y 66.956.548 parámetros totales, lo que lo sitúa en la gama ligera y permite inferencia en CPU o en GPU de consumo con un coste mínimo. El repositorio ocupa 0,3 GB y los pesos se distribuyen en formato safetensors. La licencia es Apache 2.0.

Su relevancia es acotada y de carácter demostrativo: el propio autor documenta que el conjunto de entrenamiento se generó con un script (1.200 mensajes inventados, de los cuales se usaron 300 para el ajuste) y que las métricas probablemente sobrestiman el rendimiento en mensajes reales. Resulta útil como referencia de un pipeline de clasificación de tickets de bajo coste, no como componente listo para producción sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT-base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | ingles unicamente (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DistilBERT es un encoder transformer de 6 capas obtenido por destilación de conocimiento desde BERT-base (12 capas), con la mitad de parámetros y una velocidad de inferencia aproximadamente el doble. Sobre esta base, el autor aplicó un ajuste fino completo (no LoRA ni adaptadores) para una tarea de clasificación de secuencias con cuatro etiquetas: `billing`, `bike_fault`, `station` y `account`. La cabeza de clasificación se inicializa aleatoriamente y se entrena junto con el resto del encoder.

El conjunto de entrenamiento consta de 300 mensajes, muestra estratificada con semilla 42 de un corpus de 1.200 mensajes generados por el script `tickets_data.py` y divididos 60/20/20 (entrenamiento/validación/prueba). Los hiperparámetros documentados son: tasa de aprendizaje 5e-05, 5 épocas y tamaño de lote 16. No se menciona uso de RLHF, DPO ni ningún esquema de aumento de datos; tampoco se detalla la composición lingüística más allá de que el texto es en inglés. La innovación técnica es inexistente por diseño: se trata de un ajuste fino estándar sobre un modelo preentrenado pequeño, y su interés está en la comparación controlada con líneas base (TF-IDF y clasificador mayoritario) que el autor incluye en la model card.

## Capacidades

- Clasificación de texto en cuatro categorías cerradas: facturación, avería de bicicleta, estación y cuenta.
- Asignación de una única etiqueta por mensaje, con distribución de probabilidad sobre las cuatro clases.
- Procesamiento de mensajes cortos de soporte en inglés.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento (*thinking*) ni de capacidades de visión o audio.
- No es multilingüe: solo inglés.
- No genera texto: es exclusivamente un clasificador.

## Casos de uso

- Triaje de tickets de soporte en una mesa de ayuda: el modelo asigna una cola a cada mensaje entrante para que el agente humano lo revise antes de responder, tal como indica el uso previsto en la model card.
- Enrutamiento previo a un sistema de colas: integrado como paso de preprocesado, reduce el tiempo de clasificación manual en entornos con volumen moderado de mensajes cortos en inglés.
- Etiquetado asistido para construir un corpus supervisado: las predicciones del modelo pueden servir como sugerencias que un humano corrige, generando datos de entrenamiento para iteraciones posteriores.
- Línea base en experimentos de clasificación: sirve como referencia de ajuste fino completo frente a enfoques clásicos (TF-IDF) en conjuntos pequeños, gracias a la comparación documentada en la model card.
- Filtrado y priorización de incidencias: la clase `bike_fault` permite separar mensajes que describen averías del resto para dirigirlos a un equipo técnico.
- Prototipado rápido de un clasificador de tickets: al ocupar 0,3 GB y ejecutarse en CPU, permite validar un flujo de clasificación en entornos de desarrollo sin GPU.
- Demostración docente de ajuste fino de DistilBERT: el repositorio documenta hiperparámetros y métricas de forma reproducible, lo que lo hace útil como ejemplo en materiales formativos.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todos los métodos se entrenaron con los mismos 300 ejemplos y se evaluaron sobre las mismas 240 filas de prueba; la última columna corresponde a 40 mensajes escritos a mano.

| Metodo | Exactitud en test | F1 macro en test | Exactitud en 40 mensajes propios |
|---|---|---|---|
| Ajuste fino completo (este modelo) | 0,8917 | 0,8936 | 0,8500 |
| TF-IDF | 0,8583 | 0,8581 | 0,7250 |
| Clase mayoritaria | 0,2917 | 0,1129 | 0,2500 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (FP32), dado que el modelo tiene 66,9 millones de parámetros (unos 268 MB en FP32 y unos 134 MB en FP16).
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo no requiere A100 ni H100. Una RTX 4090 o una T4 están sobredimensionadas para esta carga.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3060, etc.) y también en CPU.
- Opciones de despliegue: inferencia directa con `transformers` (pipeline `text-classification`), exportación a ONNX Runtime o TorchScript, y servicio mediante FastAPI o similar. No se documentan artefactos para vLLM, llama.cpp, Ollama ni TGI, que en general no están orientados a encoders de clasificación de este tamaño.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por petición en CPU moderna y throughput alto en lote, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore ticket sorter (este modelo) | 66,9 M | no disponible (hasta 512 tokens en la base) | Clasificacion de 4 clases, ingles | Apache 2.0 | Hugging Face, 21 descargas |
| distilbert-base-uncased (modelo base) | 66,9 M | 512 tokens | Modelo preentrenado general | Apache 2.0 | Hugging Face, ampliamente usado |
| BERT-base-uncased | 110 M | 512 tokens | Modelo preentrenado general | Apache 2.0 | Hugging Face, ampliamente usado |
| TF-IDF + clasificador lineal (linea base del autor) | no aplica | no aplica | Clasificacion de 4 clases, ingles | no aplica | Implementacion propia |

La comparación relevante es interna al repositorio: frente a TF-IDF, el ajuste fino mejora la exactitud de 0,8583 a 0,8917 en test y de 0,7250 a 0,8500 en los 40 mensajes escritos a mano, con un coste de entrenamiento e inferencia mayor. No se dispone de comparaciones con otros clasificadores de tickets publicados.

## Limitaciones y advertencias

- Los datos de entrenamiento son inventados por un script y repiten un conjunto reducido de patrones de frase; las métricas probablemente sean superiores a las que se obtendrían con mensajes reales de clientes.
- Aproximadamente uno de cada ocho mensajes no indica su tema, por lo que ningún modelo puede acertar siempre; se espera un suelo de error irreducible.
- El modelo solo conoce cuatro colas y solo texto en inglés; cualquier mensaje en otro idioma o fuera de esas categorías se clasificará incorrectamente sin aviso.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsa confianza: la salida siempre es una de las cuatro clases, aunque la entrada no encaje en ninguna.
- Sesgos conocidos: no documentados en la model card; al provenir de texto sintético, el modelo puede reflejar los patrones del generador y no la distribución real de tickets.
- Uso previsto limitado a sugerencia con revisión humana; el autor indica explícitamente que una persona debe comprobar la cola antes de responder.
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo sobre datos reales no está validada, por lo que su uso en producción exigiría reentrenamiento y evaluación con datos propios.
- El repositorio tiene 21 descargas y 0 likes, sin evidencia de uso o validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heli2062/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
