# asm3515/gpt2-sst2-lora

## Resumen

gpt2-sst2-lora es un adaptador LoRA de rango 8 sobre openai-community/gpt2, publicado por el autor asm3515, que convierte el modelo base en un clasificador binario de sentimiento para frases de resenas de cine en ingles. Se entrenó sobre el dataset SST-2 (Stanford Sentiment Treebank 2) y su salida se mapea a dos etiquetas: LABEL_0 para negativo y LABEL_1 para positivo.

El adaptador se aplica sobre la cabeza de clasificacion de secuencias de GPT-2 (124 millones de parametros en el modelo base) y anade un numero reducido de parametros entrenables en las proyecciones c_attn y c_proj de la atencion, con rango 8, alpha 32 y dropout 0.1. Su interes no es la clasificacion per se, sino servir como pieza reproducible para investigar la robustez adversarial de los metodos de ajuste eficiente en parametros (PEFT), que es el eje de la tesis y del articulo IEEE SoutheastCon 2026 de sus autores.

Es relevante ahora porque la model card documenta un resultado de 90,4 % de accuracy y 0,904 de F1 macro en el conjunto de validacion de SST-2, y porque el trabajo asociado concluye que LoRA no es sistematicamente mas vulnerable a ataques adversariales que el ajuste completo: en 54 comparativas directas, el ajuste completo gano 27, LoRA 26 y hubo un empate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) con adaptador LoRA de rango 8 sobre c_attn y c_proj y cabeza de clasificacion de secuencias con 2 etiquetas |
| Parametros totales | No disponible (adaptador LoRA de rango 8; el modelo base openai-community/gpt2 tiene 124 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en la evaluacion reportada; el modelo base GPT-2 admite hasta 1024 tokens |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas del adaptador) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors, compatible con PEFT (se puede fusionar con merge_and_unload) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 8 con alpha 32 y dropout 0.1 inyectado en las matrices c_attn y c_proj de la atencion del modelo base openai-community/gpt2, manteniendo congelado el resto de los pesos. La clasificacion se realiza con AutoModelForSequenceClassification y num_labels=2, de modo que el adaptador y la cabeza entrenada se cargan mediante PeftModel.from_pretrained sobre el modelo base. El adaptador puede fusionarse y descargarse como modelo unico si se necesita inferencia sin la libreria peft.

El entrenamiento uso el dataset stanfordnlp/sst2 durante 3 epochs, con learning rate 5e-05, batch size 16, optimizador Adam y semilla 42. Los registros por epoch muestran una perdida de entrenamiento de 0.3415 en el epoch 1 (4210 pasos), 0.2495 en el epoch 2 (8420 pasos) y 0.2442 en el epoch 3 (12630 pasos), con perdidas de validacion de 0.2571, 0.2831 y 0.2664 respectivamente. La accuracy de validacion se mantuvo entre 0.9025 y 0.9048 a lo largo de los tres epochs, y la model card advierte de que el modelo guardado puede proceder de un epoch anterior al ultimo.

El resultado de 0,9037 de accuracy y F1 macro se midio sobre el conjunto de validacion completo de SST-2 (872 ejemplos) en diciembre de 2026, truncando el texto a 512 tokens. La evaluacion esta marcada como no verificada en el model-index.

## Capacidades

- Clasificacion binaria de sentimiento en ingles sobre frases y resenas de cine: devuelve LABEL_0 (negativo) o LABEL_1 (positivo) como prediccion.
- Inferencia sobre texto de hasta 512 tokens por secuencia en las condiciones medidas.
- Carga y uso mediante la libreria peft combinada con transformers, con opcion de fusionar el adaptador al modelo base.
- Ajuste eficiente en parametros como objeto de estudio: el adaptador permite reproducir experimentos de robustez adversarial sobre SST-2.
- Funcionamiento como base para ataques adversariales de sustitucion de palabras, segun el estudio asociado al modelo.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre robustez adversarial en PEFT: usar el adaptador como referencia publica para aplicar ataques de sustitucion de palabras sobre SST-2 y medir la caida de accuracy frente al modelo con ajuste completo, tal como plantea la tesis de Purdue asociada.
- Reproduccion de experimentos: cargar exactamente esta configuracion (rango 8, alpha 32, dropout 0.1, 3 epochs, semilla 42) para replicar la comparativa de 54 pruebas cara a cara entre LoRA y ajuste completo.
- Clasificacion de sentimiento en frases cortas de resenas en ingles dentro de un entorno controlado: por ejemplo, etiquetar un corpus interno de criticas de cine en lotes de 512 tokens, asumiendo que nadie manipulara las entradas.
- Docencia y practicas de PEFT: ejemplo minimo y autocontenido para aprender a inyectar un adaptador LoRA sobre un transformer de 124 millones de parametros y fusionarlo después.
- Linea base en evaluaciones academicas: benchmark rapido (872 ejemplos de validacion, 90,4 % de accuracy) para comparar nuevas tecnicas de clasificacion de sentimiento con bajo coste de almacenamiento (adaptador de pocos MB) y sin reentrenar el modelo base.
- Deteccion de fragilidad lingueistica: someter las frases a pequenas reformulaciones y comparar las predicciones para localizar sesgos y palabras clave sensibles que el adaptador explota al clasificar.

## Benchmarks y rendimiento

| Conjunto | Ejemplos | Accuracy | F1 macro | Verificado |
|---|---|---|---|---|
| SST-2 validation | 872 | 0.9037 | 0.9037 | No |

Registro por epoch reportado en la model card (validacion):

| Perdida de entrenamiento | Epoch | Paso | Perdida de validacion | Accuracy | F1 | Precision | Recall |
|---|---|---|---|---|---|---|---|
| 0.3415 | 1.0 | 4210 | 0.2571 | 0.9048 | 0.9058 | 0.9130 | 0.8986 |
| 0.2495 | 2.0 | 8420 | 0.2831 | 0.9025 | 0.9073 | 0.8795 | 0.9369 |
| 0.2442 | 3.0 | 12630 | 0.2664 | 0.9048 | 0.9075 | 0.8985 | 0.9167 |

La model card resume el resultado como 90,4 % de accuracy y 0,904 de F1 macro en los 872 ejemplos de validacion de SST-2, medido en diciembre de 2026 con truncado a 512 tokens. No se publican resultados de ataques adversariales concretos (tasas de exito por ataque) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en precision completa para el modelo base de 124 millones de parametros mas la cabeza de clasificacion, y aproximadamente 0,5 GB en fp16; el adaptador LoRA apenas anade unos pocos MB.
- GPU recomendadas: cualquier GPU con 2 GB de VRAM o mas es suficiente, incluidas GTX 1650, RTX 3060, RTX 4090, A100 y H100; tambien funciona en CPU para lotes pequenos.
- Cabe sin problemas en GPU de consumo: si, en practicamente cualquier tarjeta actual, incluso en iGPU con memoria compartida para inferencia de una sola frase.
- Opciones de despliegue: transformers junto con peft (ruta de referencia de la model card); tras merge_and_unload, el modelo fusionado se puede servir como un clasificador de transformers con text-classification pipelines; otras opciones como vLLM, TGI, llama.cpp u Ollama no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles; no se publican mediciones de latencia ni de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-sst2-lora (este) | Adaptador LoRA rango 8 sobre GPT-2 (124 millones en base) | 512 tokens en evaluacion (1024 en base) | Accuracy 0,9037 / F1 macro 0,9037 | MIT | Hugging Face, libreria peft |
| GPT-2 equivalente con ajuste completo sobre SST-2 | 124 millones | 1024 tokens en base | No disponible en la informacion | No disponible | No disponible |
| Otros adaptadores LoRA sobre GPT-2 para clasificacion | No disponible | No disponible | No disponible | No disponible | No disponible |

En la informacion disponible no hay cifras de modelos comparables de la misma tarea; fuera de esta ficha, el estudio asociado reporta que, en 54 comparativas directas, LoRA y el ajuste completo quedaron practicamente empatados (27 a 26 con un empate), y que los ataques fuertes rompen ambos enfoques.

## Limitaciones y advertencias

- Vulnerabilidad adversarial: la model card advierte de que pequenas reformulaciones pueden alterar la prediccion; no debe desplegarse donde un usuario malintencionado pueda manipular las entradas sin proteccion adicional.
- Dominio estrecho: entrenado solo con frases de resenas de cine en ingles de SST-2; el rendimiento sera menor en otros dominios (redes sociales, opiniones de producto, texto largo) y previsiblemente nulo en otros idiomas.
- Sesgos no evaluados: el autor indica explicitamente que el modelo se creo para investigacion y no se ha comprobado su comportamiento frente a sesgos.
- Estado del modelo guardado: la model card avisa de que el checkpoint persistido puede corresponder a un epoch anterior al ultimo y que las metricas por epoch no identifiquen necesariamente ese checkpoint.
- Metricas no verificadas: el model-index marca la accuracy y el F1 como no verificados y el autor no publica protocolo detallado de evaluacion mas alla de los 872 ejemplos de validacion truncados a 512 tokens y la fecha de medicion.
- Licencia MIT: permite uso comercial, pero no se anaden condiciones de responsabilidad sobre el uso; la tarea de estudio (robustez adversarial) esta reproducida en un articulo y una tesis con sus propios terminos.
- Contexto limitado: el modelo base tiene 1024 tokens de ventana, y la evaluacion se realizo truncando a 512; resenas mas largas pierden informacion.
- No es un modelo generativo ni un asistente: no se le puede pedir razonamiento, tool calling ni conversacion; su uso incorrecto como modelo de chat producira salidas sin sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/gpt2-sst2-lora
- Modelo base: https://huggingface.co/openai-community/gpt2
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Articulo IEEE SoutheastCon 2026 (Is Adversarial Vulnerability a Real Trade-Off in LoRA Fine-Tuned Models?): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Investigating the Robustness of Parameter Efficient Fine Tuning Methods Against Adversarial Attacks in Natural Language Processing, Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados en GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
