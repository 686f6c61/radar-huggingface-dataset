# nancyahmed114/arabizi-sentiment-lora-nilechat2

## Resumen

`nancyahmed114/arabizi-sentiment-lora-nilechat2` es un adaptador LoRA (PEFT) sobre el modelo base `MBZUAI-Paris/Nile-Chat-4B` para clasificacion de sentimiento en tres clases (negativo, neutro, positivo) de texto escrito en *arabizi*, la romanizacion del arabe egipcio usada habitualmente en redes sociales y mensajeria. Lo publica el usuario `nancyahmed114` y esta pensado para resolver un problema muy concreto: el analisis de sentimiento en dialectos arabes escritos con caracteres latinos y cifras (por ejemplo, `3`, `7`), un dominio mal cubierto por los modelos de sentimiento en arabe estandar.

El adaptador ocupa 0,2 GB, se distribuye en formato safetensors bajo la libreria `peft` y se aplica sobre el checkpoint base cargado en 4 bits NF4 mediante BitsAndBytes. Segun la model card, mejora la linea base del modelo sin adaptar desde un Macro F1 de 0,799 hasta 0,948 y la exactitud de 0,799 a 0,947. Es relevante porque demuestra que un ajuste LoRA de rango bajo (r=8) sobre un modelo arabe de 4B puede resolver una tarea de clasificacion dialectal con muy poco coste de almacenamiento y entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `MBZUAI-Paris/Nile-Chat-4B` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit NF4 con BitsAndBytes (configuracion de ejemplo en la model card); el adaptador en si son pesos LoRA en safetensors |
| Idiomas soportados | Arabe (`ar`), con foco en arabe egipcio romanizado (arabizi) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Configuracion LoRA | r=8, alpha=16, target `q_proj` + `v_proj` |
| Tamano del repositorio | 0,2 GB |
| Libreria | peft |
| Descargas / likes | 78 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 aplicado sobre las proyecciones `q_proj` y `v_proj` de las capas de atencion del modelo base `Nile-Chat-4B`, un modelo de lenguaje causal de 4.000 millones de parametros orientado al arabe. El adaptador se entrena con cuantizacion 4-bit NF4 de BitsAndBytes, lo que permite el ajuste con huella de memoria reducida, y se sirve junto al checkpoint base cuantizado en el mismo formato.

El entrenamiento se realizo durante 4 epocas con parada temprana (paciencia 3) y muestreo ponderado por frecuencia inversa calculado automaticamente a partir del recuento de clases del conjunto de entrenamiento, para compensar el desbalance entre las clases negativa, neutra y positiva. La tarea se formula como clasificacion en tres etiquetas (0 = negative, 1 = neutral, 2 = positive). No se detalla en la informacion disponible el numero de ejemplos de entrenamiento, la composicion del dataset ni si hubo tecnicas adicionales como RLHF o DPO.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) sobre texto en arabizi egipcio.
- Procesamiento de texto romanizado con digitos usados como sustitutos de letras arabes (por ejemplo, `3` para ain, `7` para ha).
- Reutilizacion del conocimiento linguistico del modelo base `Nile-Chat-4B` sobre arabe, transferido mediante LoRA.
- Inferencia en 4 bits con BitsAndBytes, lo que reduce los requisitos de memoria frente al modelo base en precision completa.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Monitorizacion de redes sociales en Egipto: clasificar comentarios y publicaciones escritos en arabizi para medir la polaridad de la conversacion sobre una marca o un tema, aprovechando que el adaptador esta entrenado especificamente en ese registro.
- Analisis de encuestas abiertas y formularios: procesar respuestas de texto libre de usuarios egipcios que escriben en caracteres latinos y agregar el sentimiento en informes automaticos.
- Moderacion de comunidades: priorizar revision humana de mensajes negativos detectados en foros, chats o plataformas de atencion al cliente donde el arabizi es frecuente.
- Analisis de opinion de producto en comercio electronico: etiquetar resenas y comentarios de compradores en dialecto egipcio romanizado para alimentar paneles de satisfaccion.
- Investigacion en PLN dialectal: usar el adaptador como punto de partida o linea base reproducible para experimentos de sentimiento en arabizi, dado que el repositorio documenta hiperparametros y metricas.
- Clasificacion por lotes en pipelines de datos: integrar el adaptador en un flujo de procesamiento offline con el modelo base cuantizado en 4 bits para etiquetar grandes volumenes de texto con requisitos de memoria moderados.
- Deteccion temprana de crisis o quejas: marcar mensajes negativos en canales de soporte para escalarlos con mayor rapidez.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Metrica | Linea base (Nile-Chat-4B sin adaptador) | Fine-tuned (con LoRA) |
|---|---|---|
| Macro F1 | 0,799 | 0,948 |
| Accuracy | 0,799 | 0,947 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de terceros.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base `Nile-Chat-4B` debe cargarse adicionalmente.
- Con cuantizacion 4-bit NF4 (configuracion recomendada en la model card) se estima un consumo de VRAM del orden de 3-4 GB para el modelo base de 4B, mas el overhead de activaciones y del adaptador; la cifra exacta no esta publicada.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; tambien en GPU de datacenter como A100 o H100 si se busca mayor throughput.
- Despliegue: la model card muestra carga con `transformers` + `peft` + `BitsAndBytesConfig`. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nancyahmed114/arabizi-sentiment-lora-nilechat2` (este) | Adaptador LoRA sobre base de 4B | No disponible | Macro F1 0,948; Accuracy 0,947 | No disponible | Hugging Face (78 descargas) |
| `MBZUAI-Paris/Nile-Chat-4B` (modelo base, sin adaptador) | 4B | No disponible | Macro F1 0,799; Accuracy 0,799 | No disponible | Hugging Face |
| Otros clasificadores de sentimiento en arabe/arabizi | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria, por lo que la comparativa se limita al modelo base frente al adaptador.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; antes de un uso comercial es necesario verificar los terminos del repositorio y los del modelo base `MBZUAI-Paris/Nile-Chat-4B`.
- El adaptador esta especializado en arabizi egipcio; su rendimiento fuera de ese dialecto o en arabe estandar no esta documentado.
- Es un clasificador de tres clases: no genera texto ni respuestas abiertas, y su salida debe interpretarse segun el mapeo de etiquetas de la model card.
- No se detalla el tamano ni la composicion del conjunto de entrenamiento, por lo que no se puede evaluar el riesgo de sobreajuste a un dominio concreto.
- Riesgo de sesgo derivado del dataset de entrenamiento (no documentado) y de la distribucion de clases original, parcialmente mitigado con muestreo ponderado por frecuencia inversa.
- La evaluacion se limita a Macro F1 y Accuracy; no hay analisis por clase, matriz de confusion ni pruebas de robustez frente a ruido ortografico del arabizi.
- El uso requiere cargar el modelo base de 4B, por lo que no es un modelo autonomo de 0,2 GB.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/nancyahmed114/arabizi-sentiment-lora-nilechat2
- Modelo base: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria BitsAndBytes: https://github.com/TimDettmers/bitsandbytes
