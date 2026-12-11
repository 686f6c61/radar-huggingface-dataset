# musleh/kudu-sentiment-lora

## Resumen

Kudu sentiment LoRA es un adaptador LoRA de rango 8 entrenado sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment, un BERT en variante CAMeL-BERT especializado en dialectos y variedades del arabe. Lo desarrolla el usuario musleh y resuelve una tarea concreta: clasificacion de sentimiento (negativo, neutro, positivo) sobre resenas de Google Maps en arabe de la cadena de restauracion Kudu. El adaptador se entrena sobre 2.000 resenas y se evalua en 300 resenas reservadas, donde mejora la exactitud del modelo base del 71 % al 79 %.

Se trata de un artefacto de PEFT (Parameter-Efficient Fine-Tuning) de tamano minimo (el repositorio ocupa 0,0 GB) que no contiene pesos completos, sino unicamente los tensores del adaptador LoRA. Para usarlo es imprescindible cargar el modelo base CAMeL-BERT mix sentiment y superponer el adaptador. Su relevancia es acotada: es un ejemplo practico de ajuste eficiente sobre un dominio muy especifico (resenas de restaurantes en arabe) y no un modelo de proposito general.

El modelo no publica pipeline declarado, no tiene descargas ni likes, y su licencia es Apache 2.0. La fecha de creacion indicada es 2026-12-11. Toda la informacion disponible proviene de la model card del autor y de los metadatos del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre BERT en variante CAMeL-BERT (transformer encoder) |
| Parametros totales | No disponible (el adaptador LoRA con r=8 es de orden de decenas de miles de parametros; el modelo base no se especifica en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base CAMeL-BERT, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors del adaptador; no se documentan cuantizaciones) |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment, un encoder transformer de la familia BERT entrenado por CAMeL Lab sobre corpus arabes mixtos (mezcla de variedades y dialectos) y ajustado para sentimiento. Sobre esa base se entrena un adaptador LoRA de rango 8 (r=8), lo que congela los pesos del modelo base y solo actualiza matrices de baja dimension. La model card no detalla en que modulos se inyecta el adaptador ni el valor de alpha, la tasa de aprendizaje u otros hiperparametros.

El conjunto de entrenamiento son 2.000 resenas en arabe de Google Maps de la cadena Kudu, con etiquetas derivadas de la puntuacion en estrellas: 1-2 estrellas se mapean a negativo, 3 a neutro y 4-5 a positivo. No se documenta el numero de tokens, la composicion exacta del dataset ni si hubo tecnicas adicionales de regularizacion o aumento de datos. La evaluacion se realiza sobre 300 resenas reservadas, sin que se detalle la particion exacta ni la semilla.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) sobre texto en arabe.
- Especializacion en resenas de Google Maps de la cadena de restauracion Kudu.
- Aprovecha el conocimiento linguistico del modelo base CAMeL-BERT sobre variedades del arabe.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un clasificador, no un modelo generativo.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al arabe; no se declaran otros idiomas.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Monitorizacion de reputacion de la cadena Kudu: procesar en lote las resenas de Google Maps y clasificar su polaridad para detectar caidas de satisfaccion por local o periodo. El adaptador esta entrenado exactamente sobre este dominio, por lo que la distribucion de entrada coincide con la de produccion.
- Enrutado de resenas a equipos de atencion al cliente: las resenas clasificadas como negativas se derivan automaticamente a soporte, reduciendo el tiempo de respuesta ante quejas.
- Analisis de sentimiento por sucursal: agregar las predicciones por local para comparar el rendimiento percibido entre restaurantes y priorizar auditorias operativas.
- Cuadro de mando de experiencia de cliente: alimentar un panel con la proporcion de resenas positivas, neutras y negativas a lo largo del tiempo.
- Filtrado previo en pipelines de mineria de opiniones: usar el clasificador como primera etapa para separar resenas negativas sobre las que aplicar analisis mas costosos (extraccion de aspectos, topic modeling).
- Prototipado rapido de clasificadores de sentimiento en arabe: servir como punto de partida y referencia para comparar con otros adaptadores o modelos base en tareas de resenas de dominio restringido.

## Benchmarks y rendimiento

| Modelo | Exactitud en 300 resenas reservadas |
|---|---|
| Modelo base (CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment) | 71 % |
| Este adaptador LoRA | 79 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un BERT base con un adaptador LoRA de rango 8, la huella es la del modelo base, del orden de cientos de MB en fp32 y menos en fp16, pero el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles; cualquier GPU consumer moderna es probablemente suficiente para un encoder BERT de este tamano, pero no se documenta.
- Cabe en GPU consumer: muy probablemente si, dado el tamano reducido del modelo base BERT y del adaptador, aunque no se aporta confirmacion.
- Opciones de despliegue: la libreria declarada es PEFT, por lo que el flujo natural es transformers + peft; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| musleh/kudu-sentiment-lora | Adaptador LoRA r=8 sobre CAMeL-BERT | No disponible | 79 % de exactitud en 300 resenas | Apache 2.0 | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment | BERT base (tamano no declarado en la informacion) | No disponible | 71 % de exactitud en el mismo conjunto | No disponible en la informacion | Hugging Face |
| Alternativas de clasificacion de sentimiento en arabe | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Las etiquetas se derivan de la puntuacion en estrellas, que es ruidosa: una resena de 4 estrellas puede contener criticas y una de 2 puede incluir elogios.
- Las resenas muy cortas, los elogios breves y las resenas compuestas solo por emojis son dificiles de clasificar correctamente, segun reconoce el autor.
- El entrenamiento se limita a una unica cadena de restauracion (Kudu); la generalizacion a otros dominios o negocios no esta validada.
- El conjunto de evaluacion es pequeno (300 resenas), por lo que la estimacion del 79 % tiene un margen de error considerable.
- Solo cubre arabe; no se declara soporte para otras lenguas ni para mezcla de codigos.
- Riesgo de sesgo derivado del dominio y de la distribucion de resenas de Google Maps, no analizado en la model card.
- No se documentan limitaciones de contexto, cuantizacion ni latencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia, que debe verificarse por separado antes de desplegar en produccion.
- El repositorio no contiene pesos completos: es obligatorio cargar el modelo base para poder usar el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/musleh/kudu-sentiment-lora
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment
- Dataset de entrenamiento: https://huggingface.co/datasets/Musaed1/kudu-google-maps-reviews
