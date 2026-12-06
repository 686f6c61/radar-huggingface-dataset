# Imoutocon/finetunefleet-sms-spam

## Resumen

FineTuneFleet-sms-spam es un modelo de clasificacion de texto binaria obtenido por ajuste fino de DistilBERT-base-uncased sobre el corpus UCI SMS Spam Collection, con el objetivo de distinguir mensajes SMS legitimos (ham) de spam. Lo desarrolla el usuario Imoutocon como proyecto de curso (CST-435, Grand Canyon University), y su interes no reside en la novedad arquitectonica sino en la metodologia: cuantifica de forma rigurosa cuanto aporta el ajuste fino frente a un clasificador zero-shot sobre la misma tarea, con intervalos de confianza y bootstrap pareado en lugar de cifras aisladas.

El modelo emplea la arquitectura DistilBERT (transformer encoder destilado de BERT-base, 6 capas, 66.955.010 parametros) con una cabeza de clasificacion de dos etiquetas y una longitud maxima de 64 tokens, elegida porque el percentil 95 del corpus es de 54 tokens. Alcanza un macro-F1 de 0,9766 (IC 95%: 0,9595-0,9911) en el split de test retenido de 776 mensajes, frente a 0,6624 de un clasificador NLI zero-shot, una diferencia de +0,3142 en macro-F1 con intervalo de confianza que excluye el cero.

Es relevante ahora como ejemplo reproducible de evaluacion honesta en clasificacion de texto: documenta la deduplicacion previa al split (414 duplicados eliminados, 7,4%), el barrido de hiperparametros con seleccion en validacion, el umbral de decision ajustado (0,17) y el efecto real de la cuantizacion int8 dinamica (compresion 1,93x, sin coste medible de accuracy). Su licencia Apache 2.0 y su tamano reducido lo hacen facil de desplegar, aunque el propio autor lo define explicitamente como demostracion docente y no como filtro de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, 6 capas) con cabeza de clasificacion binaria |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | int8 dinamica (solo capas Linear); pesos fp32 e int8 disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB); version int8 de 138,7 MB |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un encoder transformer de 6 capas y 66,9 M de parametros obtenido por destilacion de BERT-base. Sobre esa base se anade una cabeza de clasificacion de dos clases (ham/spam) y se ajusta de extremo a extremo. La matriz de embeddings representa aproximadamente 23,4 M de parametros (el 35% del total) y permanece en float32 incluso tras la cuantizacion dinamica, lo que explica que la compresion int8 sea de 1,93x y no del 4x teorico.

Los datos de entrenamiento son los 5.574 mensajes del UCI SMS Spam Collection, deduplicados por texto antes del split (se eliminaron 414 duplicados, un 7,4%). Los 5.160 mensajes restantes se dividieron 70/15/15 de forma estratificada por etiqueta con semilla 42, con una asercion que garantiza que ningun mensaje aparece en dos splits. Se probaron cuatro configuraciones de hiperparametros; la ganadora fue lr 3e-5, batch 16, 3 epocas, sin ponderacion de clases, con umbral de decision de 0,17 seleccionado en validacion. La configuracion con perdida ponderada por clase obtuvo mejor macro-F1 en validacion (0,9848) pero a un umbral no calibrado de 0,50, y las dos mejores configuraciones quedaron empatadas dentro del ruido (0,0001 de diferencia sobre 773 filas de validacion). No se documenta uso de RLHF ni DPO, por tratarse de una tarea de clasificacion supervisada.

## Capacidades

- Clasificacion binaria de texto corto en ingles: etiqueta cada mensaje como ham (0) o spam (1).
- Deteccion de spam en SMS con precision de 0,949 y recall de 0,969 en el punto de operacion documentado.
- Salida de probabilidad calibrable mediante umbral ajustable (el autor selecciono 0,17 en validacion).
- Inferencia de baja latencia: 17,9 ms p50 por mensaje en la version int8 y 19,0 ms en fp32.
- Despliegue en entornos con recursos muy limitados: la version int8 esta pensada para un objetivo de 512 MB de RAM.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingue nula mas alla del ingles; el corpus y el tokenizador estan en ingles.

## Casos de uso

- Filtrado de spam en pasarelas SMS: el modelo clasifica cada mensaje entrante en menos de 20 ms, lo que permite evaluarlo en linea dentro del flujo de un agregador de SMS sin anadir latencia perceptible al enrutamiento.
- Moderacion de formularios de contacto y mensajes cortos: con un umbral ajustable, el operador puede priorizar recall (capturar mas spam) o precision (reducir falsos positivos) segun el coste del error en su dominio.
- Etiquetado previo en pipelines de datos: sirve como primer clasificador barato para separar mensajes sospechosos antes de una revision humana o de un modelo mas caro, reduciendo el volumen a revisar.
- Despliegue en dispositivos edge o contenedores con poca memoria: la version int8 de 138,7 MB cabe en entornos con 512 MB de RAM, como funciones serverless de gama baja o dispositivos embebidos.
- Base para experimentos de evaluacion: su documentacion de bootstrap pareado, intervalos de confianza y seleccion de umbral lo convierte en una referencia util para comparar metodologias de evaluacion en clasificacion desbalanceada.
- Prototipado rapido de clasificadores de texto corto: el mismo pipeline (DistilBERT + cabeza de clasificacion + split deduplicado) se puede replicar para otras tareas binarias de mensajes cortos en ingles.
- Docencia y formacion: el repositorio de origen y la model card ilustran el ciclo completo de ajuste fino, barrido de hiperparametros y cuantizacion con medicion del impacto.

## Benchmarks y rendimiento

Resultados en el split de test retenido (776 mensajes), segun la model card:

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,9766 (IC 95%: 0,9595-0,9911) |
| Macro-F1 en argmax | 0,9764 |
| Accuracy | 0,9897 |
| Precision (spam) | 0,949 |
| Recall (spam) | 0,969 |
| Umbral de decision | 0,17 |
| Macro-F1 del baseline zero-shot (distilbert-base-uncased-mnli) | 0,6624 |
| ROC-AUC del baseline zero-shot | 0,7099 |
| Diferencia de macro-F1 (ajuste fino - zero-shot) | +0,3142 (IC 95% excluye el cero) |

Comparativa fp32 frente a int8 dinamica:

| Metrica | fp32 | int8 |
|---|---|---|
| Pesos en disco | 267,8 MB | 138,7 MB |
| Macro-F1 | 0,9766 | 0,9795 |
| Latencia p50 por mensaje | 19,0 ms | 17,9 ms |
| Predicciones alteradas | - | 1 de 776 |

El bootstrap pareado sobre la diferencia fp32/int8 incluye el cero, por lo que no hay evidencia de coste ni de ganancia de accuracy a este tamano de test. Nota metodologica: la clase mayoritaria (ham) representa el 87,6% del corpus, de modo que predecir siempre ham da 87,6% de accuracy pero solo 0,4667 de macro-F1.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 y alrededor de 0,5 GB en int8, incluyendo activaciones y tokenizador.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria; el modelo no necesita GPU dedicada. Funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090) y en CPU. La version int8 esta disenada para un objetivo de 512 MB de RAM.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers con pipeline de text-classification, TorchScript, ONNX Runtime, y servidores de inferencia ligeros. vLLM y TGI estan pensados para modelos generativos y no aportan ventaja aqui.
- Latencia documentada: 17,9 ms p50 por mensaje en int8 y 19,0 ms en fp32 sobre el hardware de referencia del autor (no especificado). El throughput escala de forma casi lineal con el numero de hilos de CPU disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FineTuneFleet-sms-spam (este) | 66,9 M | 64 tokens | 0,9766 | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-mnli (zero-shot) | ~67 M | 512 tokens | 0,6624 | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (sin ajustar) | 66,9 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |
| BERT-base-uncased ajustado para spam | ~110 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparacion directa disponible es contra el clasificador NLI zero-shot, donde el ajuste fino aporta +0,3142 de macro-F1 con intervalo de confianza que excluye el cero. No se han publicado en la informacion proporcionada resultados de otros modelos ajustados especificamente sobre este corpus con la misma metodologia, por lo que la comparativa con alternativas ajustadas queda como no disponible.

## Limitaciones y advertencias

- El propio autor la define como demostracion docente, no como filtro de produccion. No deberia usarse para decisiones que afecten a personas sin revision humana.
- En el punto de operacion documentado, aproximadamente 1 de cada 135 mensajes legitimos se clasifica erroneamente como spam (falso positivo).
- Longitud maxima de 64 tokens: no es adecuada para correo electronico, chats largos ni textos que superen ese limite. El modelo fue entrenado con ese recorte.
- Solo ingles. No soporta otros idiomas ni variantes linguisticas.
- El corpus (UCI SMS Spam Collection) es anterior a la mensajeria basada en aplicaciones, por lo que los patrones de spam aprendidos pueden estar desactualizados frente a campanas actuales.
- El corpus esta desbalanceado (12,4% spam); la accuracy es enganosa como metrica y debe usarse macro-F1.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de clasificacion erronea por sobreajuste a patrones del corpus.
- La cuantizacion int8 solo afecta a capas Linear; la matriz de embeddings permanece en float32, de modo que la compresion real es de 1,93x.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la calidad y la vigencia del modelo no estan garantizadas para produccion sin una reevaluacion sobre datos actuales del dominio objetivo.
- El servicio construido alrededor del modelo almacena hashes SHA-256 de los mensajes, no el texto; conviene mantener esa practica si se reutiliza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Imoutocon/finetunefleet-sms-spam
- Repositorio de codigo fuente: https://github.com/SamRuata/fine-tune-fleet
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Baseline zero-shot citado: https://huggingface.co/typeform/distilbert-base-uncased-mnli
- Dataset UCI SMS Spam Collection: no disponible enlace directo en la informacion proporcionada; el corpus se cita por su nombre en la model card.
