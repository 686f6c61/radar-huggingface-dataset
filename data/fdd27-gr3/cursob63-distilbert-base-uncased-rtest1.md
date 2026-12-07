# fdd27-gr3/cursob63-distilbert-base-uncased-rtest1

## Resumen

El modelo `cursob63-distilbert-base-uncased-rtest1` es un clasificador binario de discurso de odio (hate speech) obtenido mediante ajuste fino supervisado de `distilbert/distilbert-base-uncased`. Lo desarrolla el grupo 3 de la asignatura FDD (UDC, curso 2026/2027) dentro de un ejercicio academico, y se publica bajo licencia Apache 2.0 en Hugging Face. Su proposito es etiquetar textos en ingles como "no hate speech" (0) o "hate speech" (1), truncando la entrada a 256 tokens.

Arquitectonicamente es un transformer encoder de tipo DistilBERT, una destilacion de BERT-base, con 66.955.010 parametros totales y una ventana de contexto de 512 posiciones nativas (aunque el pipeline de entrenamiento trunca a 256). El ajuste se realizo con LoRA sobre 480 filas de entrenamiento durante una unica epoca, fusionando despues los pesos en el modelo final. No se trata de un modelo generativo ni conversacional: es un clasificador discriminativo de una sola etiqueta por secuencia.

Su relevancia es limitada fuera del contexto del curso: se publica con 0 descargas y 0 likes, un conjunto de evaluacion de solo 60 filas y una unica epoca de entrenamiento. Resulta util como referencia didactica de un pipeline de clasificacion con `transformers` y como punto de partida reproducible, pero no esta pensado para despliegues en produccion sin una validacion adicional mucho mas amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens nativos de DistilBERT; la model card indica truncado a 256 tokens en entrenamiento e inferencia |
| Tipos de cuantizacion | no disponible (no se documentan pesos cuantizados; al ser safetensors FP32/FP16 es convertible a INT8/INT4 con herramientas externas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder de 6 capas y 12 cabezas de atencion que reduce BERT-base a aproximadamente la mitad de parametros manteniendo cerca del 97 % del rendimiento en GLUE segun su publicacion original. Sobre esa base se anade una cabeza de clasificacion con dos etiquetas. El ajuste fino se realizo con LoRA y posterior fusion de pesos (weights merged), lo que produce un unico checkpoint safetensors de 0,3 GB listo para cargar con `AutoModelForSequenceClassification`.

Los datos de entrenamiento son escasos: 480 filas del dataset interno `original` (version no disponible), de las que el 80 % se emplearon para entrenar, con 1 sola epoca y una tasa de aprendizaje de 0,0002. No se documenta composicion del corpus, balance de clases, ni si hubo aumentacion o limpieza. Tampoco se menciona RLHF, DPO ni ninguna innovacion de decodificacion (no aplica, al ser un clasificador). El split de evaluacion consta de 60 filas no vistas ni usadas para seleccionar epoca.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve una etiqueta (0 = no hate speech, 1 = hate speech) con su score de confianza.
- Clasificacion de secuencias cortas: entradas truncadas a 256 tokens, adecuado para comentarios, tweets o mensajes breves.
- Extraccion de embeddings contextuales de 768 dimensiones mediante el encoder subyacente (uso no documentado por el autor, pero tecnicamente posible).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue nula: solo ingles; el tokenizador es `uncased` y no cubre otros idiomas de forma fiable.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de comentarios en foros y comunidades en ingles: el modelo clasifica cada mensaje en una sola pasada y permite filtrar o marcar contenido para revision humana antes de publicacion, con un umbral de score ajustable.
- Pre-filtrado en pipelines de moderacion a gran escala: al tener 67 M de parametros y caber en CPU, puede procesar lotes de miles de comentarios por minuto antes de pasar los casos dudosos a un modelo mayor.
- Etiquetado asistido de datasets: util para anotar preliminarmente corpus de hate speech y reducir el trabajo manual, siempre con revision humana del 100 % de las etiquetas positivas.
- Filtrado de toxicidad en sistemas de atencion al cliente: clasificar mensajes entrantes de usuarios en ingles para enrutar casos abusivos a un flujo separado.
- Demo educativa y material docente: ejemplo reproducible de ajuste fino con LoRA y despliegue con `pipeline("text-classification")` en un curso de NLP.
- Investigacion de sesgos en clasificadores de hate speech: su tamano reducido y su licencia permisiva permiten auditar el comportamiento del modelo en subgrupos y comparar con otros clasificadores.
- Clasificacion en dispositivos con recursos limitados: al ser un DistilBERT, puede ejecutarse en Raspberry Pi o moviles con cuantizacion INT8 mediante ONNX Runtime.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de 60 filas:

| Metrica | Valor |
|---|---|
| Accuracy | 0,7167 |
| F1 (macro) | 0,7128 |
| F1 clase 1 | 0,7463 |
| Precision clase 1 | 0,6757 |
| Recall clase 1 | 0,8333 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El tamano del conjunto de evaluacion (60 filas) implica un margen de error muy alto: con 60 muestras, un intervalo de confianza aproximado del 95 % para la accuracy ronda +/- 11 puntos porcentuales, por lo que estos numeros deben interpretarse como orientativos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (0,27 GB de pesos); alrededor de 0,15 GB en FP16 y 0,07 GB en INT8.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo no necesita A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GTX 1650 lo ejecutan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de memoria, y tambien en CPU.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (etiqueta `text-embeddings-inference` en el repo), ONNX Runtime, y exportacion a GGUF para llama.cpp si se convierte manualmente. No se documenta soporte nativo en vLLM ni TGI para clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, en CPU moderna se espera del orden de milisegundos por secuencia de 256 tokens, pero es una estimacion, no un dato medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cursob63-distilbert-base-uncased-rtest1 | 66,9 M | 512 (truncado a 256) | Clasificacion hate speech binaria | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,9 M | 512 | Modelo base general (MLM) | Apache 2.0 | Ampliamente usado |
| bert-base-uncased | 110 M | 512 | Modelo base general (MLM) | Apache 2.0 | Ampliamente usado |
| roberta-base | 125 M | 512 | Modelo base general (MLM) | MIT | Ampliamente usado |

La comparacion de rendimiento frente a alternativas especificas de hate speech no esta disponible en la informacion proporcionada. Frente al modelo base del que deriva, la unica diferencia es la cabeza de clasificacion y el ajuste con 480 filas; frente a BERT-base y RoBERTa-base, este modelo ofrece menor coste computacional a cambio de capacidad representacional reducida por la destilacion.

## Limitaciones y advertencias

- Entrenado con solo 480 filas y 1 epoca: riesgo alto de sobreajuste y de baja generalizacion a dominios distintos del corpus original.
- Evaluacion sobre 60 filas: los resultados tienen un margen de error muy amplio y no permiten conclusions robustas.
- Sesgos conocidos: no se documenta ninguna auditoria de sesgos; los clasificadores de hate speech suelen sobrerrepresentar ciertos grupos dialectales o minorias, y este modelo no aporta evidencia en contra.
- Riesgo de alucinacion: no aplica en sentido estricto (es un clasificador), pero puede producir falsos positivos y falsos negativos con confianza alta; el recall de la clase 1 (0,8333) es superior a la precision (0,6757), lo que indica tendencia a sobreretiquetar como hate speech.
- Limitacion de idioma: solo ingles; su uso en castellano u otros idiomas no es fiable.
- Limitacion de contexto: truncado a 256 tokens, por lo que textos largos pierden informacion relevante.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; para produccion conviene validar con un conjunto representativo propio.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo dia: no hay evidencia de uso ni de mantenimiento.
- No se documenta el dataset de entrenamiento, lo que impide reproducir el ajuste o auditar su procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/fdd27-gr3/cursob63-distilbert-base-uncased-rtest1
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentacion de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
