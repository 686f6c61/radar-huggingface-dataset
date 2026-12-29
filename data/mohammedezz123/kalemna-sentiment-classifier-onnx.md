# Mohammedezz123/kalemna-sentiment-classifier-onnx

## Resumen

Kalemna Sentiment Classifier (ONNX) es un clasificador de sentimiento y emociones en ingles, afinado a partir de `FacebookAI/roberta-base` y exportado a ONNX Runtime con cuantizacion dinamica INT8 mediante Optimum. Lo publica el usuario Mohammedezz123 como componente del proyecto Kalemna AI Customer Support, una plataforma multiagente de atencion al cliente construida con LangGraph, FastAPI, vLLM y Clean Architecture. El modelo resuelve una subtarea concreta dentro de ese sistema: etiquetar el texto entrante del usuario en una de siete emociones antes de que el orquestador de agentes decida la respuesta.

El modelo tiene alrededor de 125 millones de parametros (herencia de RoBERTa-base), trabaja en CPU con `CPUExecutionProvider` y no necesita GPU. Su propuesta de valor es el rendimiento en inferencia: segun la model card, la variante INT8 tarda 1,66 ms de media en CPU frente a 12,38 ms de PyTorch FP32, una mejora de 7,45x. Es relevante ahora porque encaja en el patron de desplegar modelos pequenos cuantizados en el mismo nodo de backend que atiende las peticiones, evitando dependencias de GPU y latencia de red.

La publicacion es muy reciente (creada el 2026-12-29) y no registra descargas ni likes. No se especifica licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder), exportado a ONNX O2 y cuantizado a INT8 dinamico |
| Parametros totales | Aproximadamente 125 millones (derivados de RoBERTa-base; el modelo base no se declara explicitamente en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens como limite arquitectonico de RoBERTa-base; en el ejemplo de uso se trunca a 128 tokens |
| Tipos de cuantizacion | FP32 (PyTorch), ONNX O2 y ONNX INT8 dinamico |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`model.onnx`, `sentiment_quantized_onnx.onnx`), configuracion en `config.json` y `ort_config.json` |

## Arquitectura y entrenamiento

La base es RoBERTa-base de Facebook AI, un transformer encoder bidireccional de 12 capas con aproximadamente 125 millones de parametros, afinado como clasificador de secuencias sobre siete etiquetas emocionales: anger (0), disgust (1), fear (2), joy (3), neutral (4), sadness (5) y surprise (6). La model card indica que el ajuste fino se realizo sobre `FacebookAI/roberta-base` y que posteriormente se exporto con Optimum a ONNX formato O2, con una segunda variante de cuantizacion dinamica INT8 (`sentiment_quantized_onnx.onnx`) destinada a produccion.

No se detallan los datos de entrenamiento: no hay informacion sobre el corpus, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, algo poco habitual en un clasificador. La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline de compresion: la cuantizacion dinamica INT8 reduce el fichero de pesos de aproximadamente 313,3 MB (`model.onnx`) a 78,6 MB e incrementa la velocidad 3,34x respecto al ONNX O2 y 7,45x respecto a PyTorch FP32, manteniendo una precision casi identica o superior en el conjunto de evaluacion.

## Capacidades

- Clasificacion de texto en siete clases emocionales (anger, disgust, fear, joy, neutral, sadness, surprise) para textos en ingles.
- Inferencia en CPU mediante ONNX Runtime con `CPUExecutionProvider`, sin necesidad de GPU.
- Compatible con la libreria Optimum (`ORTModelForSequenceClassification`) y con el tokenizador de `FacebookAI/roberta-base`.
- Truncado y padding gestionados por el tokenizador; el ejemplo oficial usa `max_length=128`.
- No incluye funcionalidades de generacion de texto, razonamiento multi-paso, tool calling, vision, audio ni decodificacion especulativa.
- Capacidad multilingue: solo ingles; no hay soporte declarado para otros idiomas.
- Uso previsto como preprocesador de senales emocionales dentro de un orquestador de agentes.

## Casos de uso

- Enrutamiento de conversaciones en atencion al cliente: antes de lanzar el agente generativo, el clasificador etiqueta el mensaje en 1-2 ms y el orquestador (por ejemplo, LangGraph) deriva los casos de `anger` o `frustration` a un flujo prioritario con escalado humano. El coste en CPU permite ejecutarlo en cada turno sin penalizar la latencia.
- Moderacion y triaje de tickets: procesar por lotes miles de mensajes de soporte para preclasificar el estado emocional y priorizar la cola de atencion en funcion de `anger`, `disgust` o `sadness`, reduciendo el tiempo de primera respuesta en incidencias criticas.
- Enriquecimiento de analitica de experiencia de cliente: almacenar la etiqueta emocional junto a cada interaccion para construir series temporales de satisfaccion por producto, region o canal, con un modelo que corre en el mismo backend FastAPI del que ya dispone el equipo.
- Servicio en contenedor sin GPU: al ocupar unos 78,6 MB en INT8 y consumir unicamente CPU, el modelo puede desplegarse en el mismo `docker-compose` del proyecto Kalemna o en nodos edge con recursos limitados, sin provisionar aceleradores.
- Filtro previo a un LLM grande: clasificar la emocion del prompt antes de llamar a un modelo de lenguaje de mayor coste, de forma que el prompt enriquecido incluya la etiqueta y se mejore la coherencia de la respuesta generada sin aumentar el numero de llamadas al LLM.
- Prototipado rapido de sistemas de soporte: al cargarse con `ORTModelForSequenceClassification` y el tokenizador de RoBERTa, un desarrollador puede integrar la clasificacion emocional en un script de Python en pocas lineas y validar el diseno del flujo de agentes antes de invertir en modelos propios.
- Evaluacion comparativa de pipelines ONNX: las dos variantes publicadas (O2 e INT8) permiten medir en el propio entorno la latencia y la fidelidad de la cuantizacion antes de decidir que fichero usar en produccion.

## Benchmarks y rendimiento

La model card publica resultados en CPU de latencia y precision sobre un conjunto de casos limite, no benchmarks estandar como MMLU o GLUE.

| Variante | Latencia media (100 ejecuciones) | Aceleracion frente a PyTorch | Precision |
|---|---|---|---|
| PyTorch FP32 | 12,38 ms | 1,00x | 76,2 % |
| `model.onnx` (ONNX O2) | 5,55 ms | 2,23x | 76,2 % |
| `sentiment_quantized_onnx.onnx` (INT8) | 1,66 ms | 7,45x | 81,0 % (95,2 % de coincidencia con PyTorch) |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, F1 por clase, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo esta disenado para `CPUExecutionProvider` y no requiere GPU.
- Memoria RAM aproximada: unos 78,6 MB de fichero de pesos en INT8 y unos 313,3 MB en ONNX O2, mas el overhead de ONNX Runtime y del tokenizador.
- GPU recomendadas: no aplica; no se documenta ejecucion en CUDA.
- Encaje en GPU de consumo: irrelevante, ya que el caso de uso es CPU.
- Opciones de despliegue: ONNX Runtime (via `optimum.onnxruntime.ORTModelForSequenceClassification`), integracion en un backend FastAPI o en un `docker-compose` con `huggingface-cli download`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para un clasificador encoder.
- Latencia y throughput estimados: 1,66 ms de media por inferencia con la variante INT8 y 5,55 ms con O2 en el hardware de referencia del autor (no se especifica CPU); no se publica throughput en peticiones por segundo ni tamaños de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kalemna Sentiment Classifier (ONNX, este modelo) | ~125 M (RoBERTa-base) | 512 tokens | 76,2-81,0 % de precision en el conjunto propio del autor; 1,66 ms por inferencia en CPU (INT8) | No disponible | Hugging Face, ficheros ONNX O2 e INT8 |
| `FacebookAI/roberta-base` | ~125 M | 512 tokens | Modelo base sin ajuste para clasificacion de emociones; no directamente comparable | MIT (segun la propia ficha del modelo base) | Hugging Face |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | 512 tokens | Clasificacion en 3 clases (negativo, neutro, positivo); no se dispone de metricas comparativas en esta ficha | No verificado en la informacion disponible | Hugging Face |
| Clasificadores de emociones basados en DeBERTa-v3 | ~184 M (base) | 512 tokens | No disponible | No verificado | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas: la model card no reporta F1 por clase ni evaluaciones en conjuntos publicos, y el conjunto de evaluacion propio (accuracy del 76,2-81,0 %) no permite comparacion directa.

## Limitaciones y advertencias

- El conjunto de evaluacion es propio y de casos limite, con solo un valor de accuracy agregado; no hay F1 por clase, matriz de confusion ni evaluacion en datasets publicos, por lo que el rendimiento real en produccion es incierto.
- La cuantizacion INT8 reporta una precision superior a FP32 (81,0 % frente a 76,2 %) con un 95,2 % de coincidencia con PyTorch; la diferencia sugiere un conjunto de evaluacion pequeno y no debe interpretarse como mejora sistematica de calidad.
- El modelo solo cubre ingles; textos en castellano u otros idiomas no estan soportados.
- Es un clasificador, no un generador: puede alucinar etiquetas en textos ambiguos o muy cortos y no ofrece justificacion ni puntuaciones de confianza calibradas mas alla de los logits.
- El nombre del repositorio indica `sentiment-classifier`, pero el modelo clasifica siete emociones, no polaridad positiva/negativa; integrarlo como analisis de sentimiento binario requiere mapear manualmente las clases.
- No hay licencia declarada, lo que impide asumir permisos de uso comercial o de redistribucion; conviene contactar con el autor antes de desplegarlo en produccion.
- El modelo base (`FacebookAI/roberta-base`) se cita en la model card pero no se referencia su licencia en el repositorio; la trazabilidad de la licencia efectiva es debil.
- El modelo es un contribuyente individual sin descargas ni likes, y el commit de actualizacion es tres segundos posterior a la creacion: es un artefacto muy reciente, sin historial de mantenimiento.
- Al ser un componente de un sistema mayor, su comportamiento esta calibrado para el dominio de atencion al cliente; en otros dominios (redes sociales, prensa) la distribucion de etiquetas puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohammedezz123/kalemna-sentiment-classifier-onnx
- Repositorio del proyecto Kalemna AI Customer Support: https://github.com/mo-ezz-eldin/Kalemna
- Documentacion de Optimum: https://huggingface.co/docs/optimum
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
