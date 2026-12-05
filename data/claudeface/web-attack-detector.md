# Claudeface/web-attack-detector

## Resumen

Claudeface/web-attack-detector es un modelo de clasificación de texto obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased` sobre un corpus de peticiones HTTP y texto tipo log. Su tarea es binaria: etiquetar cada entrada como *payload* (ataque) o *benign* (tráfico legítimo). Lo publica el usuario Claudeface en Hugging Face bajo licencia Apache 2.0 y con el inglés como único idioma declarado.

El modelo parte de DistilBERT, un transformer encoder de 6 capas y 66,96 millones de parámetros, destilado de BERT-base. Hereda la tokenización WordPiece sin distinción de mayúsculas y una ventana de 512 tokens, suficiente para la mayoría de líneas de log y cabeceras HTTP, pero no para cuerpos de petición extensos. El repositorio ocupa 0,3 GB y contiene pesos en safetensors.

Su relevancia es acotada: el propio autor lo describe como un prototipo docente para un trabajo universitario y advierte explícitamente de que no es un control de seguridad para producción. Aun así, sirve como referencia para quien quiera experimentar con detección de ataques web basada en clasificación de texto y como punto de partida para fine-tunings propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (maximo de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible en la model card; al ser DistilBERT es compatible con cuantizacion dinamica INT8 en PyTorch y con GGUF via conversiones de terceros |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo DistilBERT, con 6 capas, 12 cabezas de atencion y dimension oculta de 768, destilado de BERT-base. Sobre esa base se anade una cabeza de clasificacion de secuencia con dos etiquetas (payload y benign). El modelo base es `distilbert/distilbert-base-uncased`, por lo que la tokenizacion es WordPiece y no distingue mayusculas.

El fine-tuning se realizo con 10.000 filas balanceadas para entrenamiento y 5.000 para validacion, semilla 42, truncado a 512 tokens y 4 epocas. La model card no detalla la composicion del dataset, la procedencia de las muestras ni si hubo aumento de datos, regularizacion o ajuste de hiperparametros mas alla de lo indicado. Tampoco menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador. Sobre el conjunto de test reservado (10.000 filas balanceadas) el autor reporta una exactitud del 99,26 %.

## Capacidades

- Clasificacion binaria de texto: distingue entre payload de ataque y trafico benigno en peticiones HTTP y lineas de log.
- Procesamiento de entradas de hasta 512 tokens, adecuado para lineas de log, cabeceras y fragmentos de peticion.
- Inferencia rapida y ligera gracias al tamano reducido del modelo (67 M de parametros).
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al ingles; el vocabulario uncased de BERT cubre otros idiomas de forma parcial, pero el modelo no fue entrenado para ellos.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtrado previo en un WAF experimental: el modelo puede puntuar cada peticion HTTP entrante y marcar como sospechosas aquellas con probabilidad alta de payload, como primera capa de un pipeline de deteccion antes de reglas mas costosas.
- Analisis de logs de servidor web: clasificar lineas de acceso o error para separar intentos de explotacion (SQLi, XSS, path traversal) de trafico normal en tareas de auditoria o formacion.
- Etiquetado asistido de datasets de seguridad: usar el modelo para preetiquetar grandes volumenes de peticiones y reducir el trabajo manual de anotacion antes de una revision humana.
- Docencia y practicas universitarias: sirve como ejemplo completo de fine-tuning de un transformer pequeno para una tarea de clasificacion binaria, con metricas y particiones documentadas.
- Prototipos de deteccion en entornos de laboratorio: desplegarlo en un entorno controlado para medir falsos positivos y falsos negativos sobre trafico simulado antes de plantear alternativas mas robustas.
- Baseline en investigacion: comparar contra el nuevos enfoques de deteccion de ataques web con un modelo ligero y reproducible como referencia.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Exactitud | 99,26 % | Test reservado, 10.000 filas balanceadas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la exactitud sobre el test del propio autor, sin comparacion con lineas base externas ni desglose de precision, recall o F1 por clase.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 270 MB de pesos mas activaciones; en FP16 aproximadamente 135 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; RTX 3060, RTX 4090, T4, A10 o A100 son mas que suficientes. Tambien funciona en CPU con latencia aceptable para volumenes moderados.
- Cabe en GPU consumer sin problema, incluidas GTX 1050 o integradas con suficiente memoria compartida.
- Opciones de despliegue: Hugging Face `transformers` con `pipeline("text-classification")`, TorchServe, ONNX Runtime, o conversion a GGUF para llama.cpp aunque no es el flujo habitual para un encoder. vLLM y TGI no estan pensados para este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Claudeface/web-attack-detector | 66,96 M | 512 tokens | Clasificacion binaria payload/benign | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,96 M | 512 tokens | Modelo base generico | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base generico | Apache 2.0 | Hugging Face |
| Modelos de deteccion de ataques web especializados | no disponible | no disponible | Deteccion de intrusiones | variable | no disponible |

La comparacion con alternativas especificas de deteccion de ataques web no esta disponible en la informacion proporcionada. Frente a sus modelos base, la unica diferencia es el fine-tuning sobre la tarea concreta y las metricas reportadas por el autor.

## Limitaciones y advertencias

- El autor indica explicitamente que es un prototipo docente para un trabajo universitario y no un control de seguridad para produccion.
- La exactitud del 99,26 % procede de un test del propio autor sin validacion externa; no hay garantia de que se mantenga en trafico real con distribucion distinta.
- Solo soporta ingles; peticiones o logs en otros idiomas pueden degradar el rendimiento.
- Ventana de 512 tokens: los cuerpos de peticion o logs mas largos se truncan y pueden perder la parte relevante del ataque.
- Riesgo de alucinacion y de falsos negativos: un clasificador puede etiquetar como benigno un ataque novedoso no representado en el entrenamiento.
- No se documentan sesgos conocidos ni la composicion del dataset, lo que dificulta evaluar su cobertura frente a familias de ataques concretas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor desaconseja el uso como control de seguridad real.
- No dispone de mecanismos de calibracion documentados ni de umbrales recomendados para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Claudeface/web-attack-detector
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
